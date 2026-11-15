#!/usr/bin/env node
// verify_ai_engineering_probe.js - Sonde deterministe d'ingenierie IA ONOGRAPH
// Verifie sur n'importe quel Projet [X] :
// 1. Absence totale de cles LLM exposees cote client (NEXT_PUBLIC_, VITE_, EXPO_PUBLIC_) ou en clair
// 2. Absence de tirets interdits U+2014 / U+2013 dans les fichiers evals/
// 3. Coherence du mode IA declare dans ADR_00_STACK_DECISION.md (si present)
// 4. Conformite de evals/golden_cases.json (>= 10 cas + 5 categories critiques) si present ou requis (--require-evals)
// 5. Politique optimiste de gestion des tokens (evals/token_policy.json : cascade Tier 0/1/2 + quotas 80%/100%, ou bornes max_output_tokens), bloquante sous --strict-tokens
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const requireEvalsFlag = args.includes('--require-evals');
const strictTokensFlag = args.includes('--strict-tokens');
const targetArg = args.find((a) => !a.startsWith('--')) || process.cwd();
const targetDir = path.resolve(targetArg);

if (!fs.existsSync(targetDir)) {
  console.error(`[AI-ENGINEERING-GATE : NO-GO] Dossier introuvable : ${targetDir}`);
  process.exit(1);
}

const errors = [];
const warnings = [];
const checks = [];
const VALID_MODES = new Set([
  'NONE',
  'BUILD_TIME',
  'PUBLIC_READONLY',
  'TENANT_RAG_HITL',
  'OFFLINE_ASYNC_QUEUE',
  'BATCH_WORKFLOW',
]);
const RUNTIME_MODES = new Set([
  'PUBLIC_READONLY',
  'TENANT_RAG_HITL',
  'OFFLINE_ASYNC_QUEUE',
  'BATCH_WORKFLOW',
]);

const IGNORED_DIRS = new Set([
  '.git',
  'node_modules',
  '.next',
  'dist',
  'build',
  '.expo',
  '.vercel',
  '_ARCHIVE_DEBUG',
]);

const CODE_EXTS = new Set(['.js', '.ts', '.tsx', '.jsx', '.mjs', '.cjs', '.py', '.json', '.md', '.env.example']);
const SOURCE_ONLY_EXTS = new Set(['.js', '.ts', '.tsx', '.jsx', '.mjs', '.cjs', '.py']);

function walkFiles(dir, list = []) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const e of entries) {
    if (IGNORED_DIRS.has(e.name)) continue;
    const full = path.join(dir, e.name);
    if (e.isDirectory()) {
      walkFiles(full, list);
    } else if (CODE_EXTS.has(path.extname(e.name).toLowerCase()) || e.name === '.env.example') {
      list.push(full);
    }
  }
  return list;
}

// 1. Scan de securite : zero cle API LLM publique ou codee en dur + detection bornes max_output_tokens
const publicKeyRegex = /\b(NEXT_PUBLIC_|VITE_|EXPO_PUBLIC_|PUBLIC_)[A-Z0-9_]*(OPENAI|GEMINI|ANTHROPIC|CLAUDE|GROQ|MISTRAL|DEEPSEEK|COHERE|OPENROUTER)[A-Z0-9_]*\s*=/i;
const rawSecretRegex = /\b(sk-proj-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z-_]{35})\b/;
const outputBoundRegex = /\b(max_output_tokens|maxOutputTokens|max_completion_tokens|maxTokens)\b/;
const excessiveTopKRegex = /\b(top_k|topK)\s*[:=]\s*([2-9]\d|\d{3,})\b/;

const files = walkFiles(targetDir);
let hasExplicitOutputTokenBound = false;
const excessiveTopKHits = [];

for (const file of files) {
  const rel = path.relative(targetDir, file).replace(/\\/g, '/');
  // Ne pas auto-signaler le code des sondes elles-memes
  if (rel.includes('scripts/verify_ai_engineering_probe.js')) continue;
  const content = fs.readFileSync(file, 'utf8');
  if (publicKeyRegex.test(content)) {
    errors.push(`Variable publique exposant une cle LLM cote client detectee dans ${rel}`);
  }
  if (rawSecretRegex.test(content)) {
    errors.push(`Cle API LLM codee en clair detectee dans ${rel}`);
  }
  const ext = path.extname(file).toLowerCase();
  if (SOURCE_ONLY_EXTS.has(ext)) {
    if (outputBoundRegex.test(content)) {
      hasExplicitOutputTokenBound = true;
    }
    if (excessiveTopKRegex.test(content)) {
      excessiveTopKHits.push(rel);
    }
  }
}
if (errors.length === 0) {
  checks.push(`[PASS] Zero cle API LLM exposee cote client sur ${files.length} fichier(s) inspecte(s)`);
}

// 2. Inspection ADR_00_STACK_DECISION.md si present
let declaredMode = null;
const adrFiles = [
  path.join(targetDir, 'ADR_00_STACK_DECISION.md'),
  path.join(targetDir, '01_CADRAGE_ET_STACK', 'ADR_00_STACK_DECISION.md'),
];
for (const adrPath of adrFiles) {
  if (fs.existsSync(adrPath)) {
    const adrContent = fs.readFileSync(adrPath, 'utf8');
    const m = adrContent.match(/Mode d'Ing[ée]nierie IA Retenu\*\*\s*:\s*`?([A-Z_]+)`?/i);
    if (m) {
      const candidate = m[1].trim().toUpperCase();
      if (!VALID_MODES.has(candidate)) {
        errors.push(`Mode IA inconnu '${candidate}' dans ${path.relative(targetDir, adrPath)}`);
      } else {
        declaredMode = candidate;
        checks.push(`[PASS] Mode IA valide verrouille dans ${path.relative(targetDir, adrPath)} : ${declaredMode}`);
      }
      break;
    }
  }
}

// 3. Verification de la suite d'evaluation evals/golden_cases.json
const evalsPath = path.join(targetDir, 'evals', 'golden_cases.json');
const runtimeActive = Boolean(declaredMode && RUNTIME_MODES.has(declaredMode));
const evalsRequired = requireEvalsFlag || runtimeActive;

if (fs.existsSync(evalsPath)) {
  try {
    const rawEvals = fs.readFileSync(evalsPath, 'utf8');
    if (rawEvals.includes('\u2014') || rawEvals.includes('\u2013')) {
      errors.push('Caractere U+2014 ou U+2013 interdit dans evals/golden_cases.json');
    }
    const parsed = JSON.parse(rawEvals);
    const cases = Array.isArray(parsed.cases) ? parsed.cases : [];
    if (cases.length < 10) {
      errors.push(`evals/golden_cases.json contient ${cases.length} cas (minimum requis : 10)`);
    }
    const categories = new Set(cases.map((c) => c.category));
    const requiredCategories = [
      'nominal',
      'abstention_missing_or_stale',
      'tenant_isolation',
      'indirect_prompt_injection',
      'deterministic_calculation_boundary',
    ];
    let evalOk = cases.length >= 10;
    for (const reqCat of requiredCategories) {
      if (!categories.has(reqCat)) {
        evalOk = false;
        errors.push(`Categorie critique manquante dans evals/golden_cases.json : '${reqCat}'`);
      }
    }
    if (evalOk) {
      checks.push(`[PASS] Suite evals/golden_cases.json conforme (${cases.length} cas, 5 categories critiques couvertes)`);
    }
  } catch (err) {
    errors.push(`evals/golden_cases.json invalide : ${err.message}`);
  }
} else if (evalsRequired) {
  errors.push("Fichier evals/golden_cases.json manquant alors qu'un mode IA runtime est actif ou --require-evals est exige");
} else {
  checks.push('[PASS] Aucun mode IA runtime actif (evals/golden_cases.json non requis)');
}

// 4. Verification de la Politique Optimiste de Gestion des Tokens
const policyCandidates = [
  path.join(targetDir, 'evals', 'token_policy.json'),
  path.join(targetDir, '01_CADRAGE_ET_STACK', 'token_policy.json'),
  path.join(targetDir, 'config', 'token_policy.json'),
];
const foundPolicyPath = policyCandidates.find((p) => fs.existsSync(p));

function reportTokenIssue(msg) {
  if (strictTokensFlag) {
    errors.push(msg);
  } else {
    warnings.push(msg);
  }
}

if (foundPolicyPath) {
  const relPolicy = path.relative(targetDir, foundPolicyPath).replace(/\\/g, '/');
  try {
    const rawPolicy = fs.readFileSync(foundPolicyPath, 'utf8');
    if (rawPolicy.includes('\u2014') || rawPolicy.includes('\u2013')) {
      errors.push(`Caractere U+2014 ou U+2013 interdit dans ${relPolicy}`);
    }
    const policy = JSON.parse(rawPolicy);
    const tier0 = policy.cascade && policy.cascade.tier_0_deterministic;
    const tier1 = policy.cascade && policy.cascade.tier_1_fast_path;
    const tier2 = policy.cascade && policy.cascade.tier_2_escalation;
    const quota = policy.optimistic_quota && policy.optimistic_quota.thresholds_pct;

    let policyValid = true;
    if (!tier0 || tier0.enabled !== true) {
      policyValid = false;
      errors.push(`${relPolicy} : cascade.tier_0_deterministic.enabled doit valoir true (filtrage 0 token en amont)`);
    }
    if (!tier1 || typeof tier1.default_max_output_tokens !== 'number' || tier1.default_max_output_tokens <= 0 || tier1.default_max_output_tokens > 4096) {
      policyValid = false;
      errors.push(`${relPolicy} : cascade.tier_1_fast_path.default_max_output_tokens doit etre compris entre 1 et 4096`);
    }
    if (!tier1 || typeof tier1.rag_top_k_max !== 'number' || tier1.rag_top_k_max < 1 || tier1.rag_top_k_max > 8) {
      policyValid = false;
      errors.push(`${relPolicy} : cascade.tier_1_fast_path.rag_top_k_max doit etre borne entre 1 et 8`);
    }
    if (!tier2 || typeof tier2.max_retries !== 'number' || tier2.max_retries > 2 || !Array.isArray(tier2.allowed_triggers) || tier2.allowed_triggers.length === 0) {
      policyValid = false;
      errors.push(`${relPolicy} : cascade.tier_2_escalation requiert allowed_triggers non vide et max_retries <= 2`);
    }
    if (
      !quota ||
      typeof quota.soft_cap_pct !== 'number' ||
      typeof quota.hard_cap_pct !== 'number' ||
      quota.soft_cap_pct < 50 ||
      quota.soft_cap_pct >= quota.hard_cap_pct ||
      quota.hard_cap_pct !== 100
    ) {
      policyValid = false;
      errors.push(`${relPolicy} : optimistic_quota.thresholds_pct requiert 50 <= soft_cap_pct < hard_cap_pct === 100`);
    }

    if (policyValid) {
      checks.push(
        `[PASS] Politique optimiste des tokens validee (${relPolicy} : Tier 0/1/2, Top-K <= ${tier1.rag_top_k_max}, Soft/Hard Cap ${quota.soft_cap_pct}%/${quota.hard_cap_pct}%)`
      );
    }
  } catch (err) {
    errors.push(`${relPolicy} invalide : ${err.message}`);
  }
} else if (runtimeActive || strictTokensFlag) {
  if (hasExplicitOutputTokenBound && !strictTokensFlag) {
    checks.push('[PASS] Bornes explicites max_output_tokens detectees dans le code (ajouter evals/token_policy.json recommande avant --strict-tokens)');
  } else {
    reportTokenIssue(
      'Politique optimiste evals/token_policy.json absente (copier .agents/skills/ai-production-engineering/resources/template_token_policy.json et borner max_output_tokens)'
    );
  }
} else {
  checks.push('[PASS] Politique token_policy.json non requise hors mode IA runtime');
}

if (excessiveTopKHits.length > 0) {
  reportTokenIssue(`Parametre RAG top_k >= 20 detecte (approche pessimiste couteuse) dans : ${excessiveTopKHits.join(', ')}`);
}

console.log('=== SONDE AI PRODUCTION ENGINEERING (ONOGRAPH) ===');
checks.forEach((c) => console.log('  ' + c));

if (warnings.length > 0) {
  console.log('\nAvertissements :');
  warnings.forEach((w) => console.log('  [WARN] ' + w));
}

if (errors.length > 0) {
  console.error(`\n[AI-ENGINEERING-GATE : NO-GO] ${errors.length} anomalie(s) bloquante(s) :`);
  errors.forEach((e) => console.error('  - ' + e));
  process.exit(1);
}

console.log(`\n[AI-ENGINEERING-GATE : ${warnings.length > 0 ? 'GO WITH WARNINGS' : 'GO'}] Conformite IA Production validee.`);
process.exit(0);
