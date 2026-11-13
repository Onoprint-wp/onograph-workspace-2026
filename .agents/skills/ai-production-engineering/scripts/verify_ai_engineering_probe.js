#!/usr/bin/env node
// verify_ai_engineering_probe.js - Sonde deterministe d'ingenierie IA ONOGRAPH
// Verifie sur n'importe quel Projet [X] :
// 1. Absence totale de cles LLM exposees cote client (NEXT_PUBLIC_, VITE_, EXPO_PUBLIC_) ou en clair
// 2. Absence de tiret cadratin interdit U+2014 dans les specs et fichiers evals/
// 3. Coherence du mode IA declare dans ADR_00_STACK_DECISION.md (si present)
// 4. Conformite de evals/golden_cases.json (>= 10 cas + categories critiques couvertes) si present ou requis (--require-evals)
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const requireEvalsFlag = args.includes('--require-evals');
const targetArg = args.find((a) => !a.startsWith('--')) || process.cwd();
const targetDir = path.resolve(targetArg);

if (!fs.existsSync(targetDir)) {
  console.error(`[AI-ENGINEERING-GATE : NO-GO] Dossier introuvable : ${targetDir}`);
  process.exit(1);
}

const errors = [];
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

// 1. Scan de securite : zero cle API LLM publique ou codee en dur
const publicKeyRegex = /\b(NEXT_PUBLIC_|VITE_|EXPO_PUBLIC_|PUBLIC_)[A-Z0-9_]*(OPENAI|GEMINI|ANTHROPIC|CLAUDE|GROQ|MISTRAL|DEEPSEEK|COHERE|OPENROUTER)[A-Z0-9_]*\s*=/i;
const rawSecretRegex = /\b(sk-proj-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z-_]{35})\b/;

const files = walkFiles(targetDir);
for (const file of files) {
  const rel = path.relative(targetDir, file);
  // Ne pas auto-signaler le code des sondes elles-memes
  if (rel.replace(/\\/g, '/').includes('scripts/verify_ai_engineering_probe.js')) continue;
  const content = fs.readFileSync(file, 'utf8');
  if (publicKeyRegex.test(content)) {
    errors.push(`Variable publique exposant une cle LLM cote client detectee dans ${rel}`);
  }
  if (rawSecretRegex.test(content)) {
    errors.push(`Cle API LLM codee en clair detectee dans ${rel}`);
  }
}
if (errors.length === 0) {
  checks.push(`[PASS] Zero cle API LLM exposee cote client sur ${files.length} fichier(s) inspecte(s)`);
}

// 2. Inspection ADR_00_STACK_DECISION.md si present
let declaredMode = null;
const adrPath = path.join(targetDir, 'ADR_00_STACK_DECISION.md');
if (fs.existsSync(adrPath)) {
  const adrContent = fs.readFileSync(adrPath, 'utf8');
  const m = adrContent.match(/Mode d'Ing[ée]nierie IA Retenu\*\*\s*:\s*`?([A-Z_]+)`?/i);
  if (m) {
    const candidate = m[1].trim().toUpperCase();
    if (!VALID_MODES.has(candidate)) {
      errors.push(`Mode IA inconnu '${candidate}' dans ADR_00_STACK_DECISION.md`);
    } else {
      declaredMode = candidate;
      checks.push(`[PASS] Mode IA valide verrouille dans ADR_00_STACK_DECISION.md : ${declaredMode}`);
    }
  }
}

// 3. Verification de la suite d'evaluation evals/golden_cases.json
const evalsPath = path.join(targetDir, 'evals', 'golden_cases.json');
const evalsRequired = requireEvalsFlag || (declaredMode && RUNTIME_MODES.has(declaredMode));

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
    for (const reqCat of requiredCategories) {
      if (!categories.has(reqCat)) {
        errors.push(`Categorie critique manquante dans evals/golden_cases.json : '${reqCat}'`);
      }
    }
    if (errors.length === 0) {
      checks.push(`[PASS] Suite evals/golden_cases.json conforme (${cases.length} cas, 5 categories critiques couvertes)`);
    }
  } catch (err) {
    errors.push(`evals/golden_cases.json invalide : ${err.message}`);
  }
} else if (evalsRequired) {
  errors.push('Fichier evals/golden_cases.json manquant alors qu\'un mode IA runtime est actif ou --require-evals est exige');
} else {
  checks.push('[PASS] Aucun mode IA runtime actif (evals/golden_cases.json non requis)');
}

console.log('=== SONDE AI PRODUCTION ENGINEERING (ONOGRAPH) ===');
checks.forEach((c) => console.log('  ' + c));

if (errors.length > 0) {
  console.error(`\n[AI-ENGINEERING-GATE : NO-GO] ${errors.length} anomalie(s) bloquante(s) :`);
  errors.forEach((e) => console.error('  - ' + e));
  process.exit(1);
}

console.log('\n[AI-ENGINEERING-GATE : GO] Conformite IA Production validee.');
process.exit(0);
