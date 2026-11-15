#!/usr/bin/env node
// verify_production_gate_probe.js - Sonde deterministe Pre-Production (Bloc 06 : Infra x IA + Clean Code 85/15)
// Audite un Projet [X] sur les piliers critiques avant mise en production :
// 0. Maturite MODEL -> REAL PRODUCT (rejet SPEC_ONLY) & Hygiene Clean Code 85/15 (modularite <= 300/400 lignes, separation LLM / SQL)
// 1. JWT & Sessions (anti-decode sans verify, anti-getSession serveur seul, anti-fallback secret, anti-localStorage/AsyncStorage clair)
// 2. Secrets & Historique Git (scan working tree + git log contre les fuites de cles/secrets)
// 3. Logs & Redaction (detection de console.log exposant headers/password/token et de fuites error.stack HTTP)
// 4. Sauvegardes & Restore Drill (proportionne aux Profils A a E ; bloque --strict-prod si Restore Drill non teste)
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const args = process.argv.slice(2);
const strictProd = args.includes('--strict-prod');
const strictClean = args.includes('--strict-clean');
const profileArg = args.find((a) => a.startsWith('--profile='));
const targetArg = args.find((a) => !a.startsWith('--')) || process.cwd();
const targetDir = path.resolve(targetArg);

if (!fs.existsSync(targetDir)) {
  console.error(`[PROD-GATE : FAIL] Dossier introuvable : ${targetDir}`);
  process.exit(1);
}

const failures = [];
const warnings = [];
const notVerified = [];
const checks = [];

function reportCleanIssue(msg) {
  if (strictClean) {
    failures.push(msg);
  } else {
    warnings.push(msg);
  }
}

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

const RUNTIME_CODE_EXTS = new Set(['.js', '.ts', '.tsx', '.jsx', '.mjs', '.cjs', '.py']);
const EXEC_PRODUCT_EXTS = new Set([
  ...RUNTIME_CODE_EXTS,
  '.html',
  '.htm',
  '.sql',
  '.prisma',
  '.php',
  '.go',
  '.rs',
  '.dart',
  '.swift',
  '.kt',
  '.vue',
  '.svelte',
  '.astro',
]);
const ALL_SCAN_EXTS = new Set([
  ...RUNTIME_CODE_EXTS,
  '.html',
  '.htm',
  '.sql',
  '.prisma',
  '.json',
  '.env',
  '.yaml',
  '.yml',
  '.toml',
  '.md',
]);

const INTERNAL_ARCH_PREFIXES = [
  '.agents/',
  '.github/',
  'docs/agent-architecture/',
  '00_FONDATIONS/',
  '06_ECOSYSTEME/',
  '_RESSOURCES/',
];

function isInternalArchPath(relPath) {
  const norm = relPath.replace(/\\/g, '/');
  if (norm === 'AGENTS.md' || norm === '.onograph-training-sample') return true;
  return INTERNAL_ARCH_PREFIXES.some((prefix) => norm.startsWith(prefix));
}

function walkFiles(dir, list = []) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const e of entries) {
    if (IGNORED_DIRS.has(e.name)) continue;
    const full = path.join(dir, e.name);
    if (e.isDirectory()) {
      walkFiles(full, list);
    } else {
      const ext = path.extname(e.name).toLowerCase();
      if (ALL_SCAN_EXTS.has(ext) || e.name.startsWith('.env')) {
        list.push(full);
      }
    }
  }
  return list;
}

function isSelfProbeScript(relPath) {
  const norm = relPath.replace(/\\/g, '/');
  return (
    norm.endsWith('verify_production_gate_probe.js') ||
    norm.endsWith('verify_ai_engineering_probe.js') ||
    norm.endsWith('validate_architecture.js') ||
    norm.endsWith('zero_error_gate.js')
  );
}

// Detection du Profil Technologique (A -> E)
let detectedProfile = profileArg ? `PROFIL ${profileArg.split('=')[1].trim().toUpperCase().replace(/^PROFIL\s+/i, '')}` : null;

const adrCandidates = [
  path.join(targetDir, 'ADR_00_STACK_DECISION.md'),
  path.join(targetDir, '01_CADRAGE_ET_STACK', 'ADR_00_STACK_DECISION.md'),
];
const adrPath = adrCandidates.find((p) => fs.existsSync(p)) || null;
const prodManifestRoot = path.join(targetDir, 'PRODUCTION_READINESS.md');
const prodManifestDocs = path.join(targetDir, 'docs', 'PRODUCTION_READINESS.md');
const prodManifestPath = fs.existsSync(prodManifestRoot)
  ? prodManifestRoot
  : fs.existsSync(prodManifestDocs)
  ? prodManifestDocs
  : null;

if (!detectedProfile && adrPath) {
  const adrTxt = fs.readFileSync(adrPath, 'utf8');
  const m = adrTxt.match(/\bPROFIL\s+([A-E])\b/i);
  if (m) detectedProfile = `PROFIL ${m[1].toUpperCase()}`;
}
if (!detectedProfile && prodManifestPath) {
  const manTxt = fs.readFileSync(prodManifestPath, 'utf8');
  const m = manTxt.match(/\bPROFIL\s+([A-E])\b/i);
  if (m) detectedProfile = `PROFIL ${m[1].toUpperCase()}`;
}
const allFiles = walkFiles(targetDir);
const projectFiles = allFiles.filter((f) => {
  const rel = path.relative(targetDir, f);
  return !isSelfProbeScript(rel) && !isInternalArchPath(rel);
});
const projectExecFiles = projectFiles.filter((f) => EXEC_PRODUCT_EXTS.has(path.extname(f).toLowerCase()));
const projectSpecFiles = projectFiles.filter((f) => {
  const base = path.basename(f).toLowerCase();
  return path.extname(f).toLowerCase() === '.md' && base !== 'readme.md';
});

if (!detectedProfile) {
  const normTarget = targetDir.replace(/\\/g, '/');
  const hasExpo =
    fs.existsSync(path.join(targetDir, 'app.json')) ||
    fs.existsSync(path.join(targetDir, 'eas.json'));
  const hasPrismaOrSupabase =
    fs.existsSync(path.join(targetDir, 'prisma', 'schema.prisma')) ||
    fs.existsSync(path.join(targetDir, 'supabase'));
  const hasPkg = fs.existsSync(path.join(targetDir, 'package.json'));

  let specProfileHint = null;
  if (projectExecFiles.length === 0 || hasPkg) {
    for (const sf of projectSpecFiles) {
      const sfTxt = fs.readFileSync(sf, 'utf8');
      if (/\b(Expo|React\s+Native|AsyncStorage|SQLite\s+Offline)\b/i.test(sfTxt)) {
        specProfileHint = 'PROFIL D';
        break;
      }
      if (/\b(SaaS|RBAC|Multi-R[ôo]les|ERP|POS|Portail\s+Client|Portail\s+Maintenance|Multi-Tenant)\b/i.test(sfTxt)) {
        specProfileHint = 'PROFIL C';
        break;
      }
    }
  }

  if (hasExpo || specProfileHint === 'PROFIL D') {
    detectedProfile = 'PROFIL D';
  } else if (hasPrismaOrSupabase || normTarget.includes('/05_APPLICATIONS/') || specProfileHint === 'PROFIL C') {
    detectedProfile = 'PROFIL C';
  } else if (normTarget.includes('/04_AUTOMATISATION_DATA/')) {
    detectedProfile = 'PROFIL E';
  } else if (hasPkg) {
    detectedProfile = 'PROFIL B';
  } else {
    detectedProfile = 'PROFIL A';
  }
}

checks.push(`[INFO] Profil technologique evalue : ${detectedProfile} (mode ${strictProd ? 'STRICT-PROD' : 'AUDIT'}${strictClean ? ' + STRICT-CLEAN' : ''})`);

// Volet 0 : Verification d'existence d'un produit executable (principe MODEL -> REAL PRODUCT)
if (projectExecFiles.length === 0) {
  if (projectSpecFiles.length > 0) {
    notVerified.push(
      `[PRODUIT] Stade SPECIFICATION uniquement (0 fichier applicatif executable construit face a ${projectSpecFiles.length} document(s) de cadrage pour ${detectedProfile}) : conformement au principe MODEL -> REAL PRODUCT, une specification n'est pas un produit livrable`
    );
  } else {
    notVerified.push(
      `[PRODUIT] Aucun fichier applicatif executable detecte dans ce dossier pour ${detectedProfile} : produit non encore construit`
    );
  }
} else {
  checks.push(`[PASS] Produit executable detecte (${projectExecFiles.length} fichier(s) d'implementation applicative)`);
}

// Motifs critiques
const jwtFallbackRe = /\b(JWT_SECRET|AUTH_SECRET|NEXTAUTH_SECRET|SUPABASE_JWT_SECRET|SESSION_SECRET)\b[^\n;]{0,40}(\|\||\?\?)\s*['"`][^'"`]+['"`]/;
const jwtDecodeRe = /\bjwt\.decode\s*\(/;
const jwtVerifyRe = /\b(jwt\.verify|jwtVerify)\s*\(/;
const supaGetSessionRe = /\bauth\.getSession\s*\(/;
const supaGetUserRe = /\bauth\.getUser\s*\(/;
const webLocalTokenRe = /\blocalStorage\.setItem\s*\(\s*['"`][^'"`]*(jwt|access_token|refresh_token|id_token|auth_token)[^'"`]*['"`]/i;
const mobileAsyncTokenRe = /\bAsyncStorage\.setItem\s*\(\s*['"`][^'"`]*(jwt|access_token|refresh_token|id_token|auth_token)[^'"`]*['"`]/i;

const publicSecretEnvRe = /\b(NEXT_PUBLIC_|VITE_|EXPO_PUBLIC_)[A-Z0-9_]*(SECRET|PRIVATE|SERVICE_ROLE|DATABASE_URL|DIRECT_URL|JWT_SECRET|WEBHOOK_SECRET)[A-Z0-9_]*\s*=/i;
const liveKeyValuesRe = new RegExp(
  '(' +
    'sk' + '_live_[A-Za-z0-9]{16,}' + '|' +
    'rk' + '_live_[A-Za-z0-9]{16,}' + '|' +
    'sk-' + 'proj-[A-Za-z0-9_-]{20,}' + '|' +
    'sk-' + 'ant-[A-Za-z0-9_-]{20,}' + '|' +
    'AIza' + '[0-9A-Za-z-_]{35}' + '|' +
    '-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----' +
  ')'
);

const sensitiveLogRe = /\bconsole\.(log|info|debug|warn|error)\s*\([^)]*\b(req\.headers|request\.headers|authorization|password|mot_de_passe|jwt_secret|access_token|refresh_token|service_role)\b/i;
const stackLeakRe = /\b(res\.(?:status\([^)]+\)\.)?json|NextResponse\.json)\s*\([^)]*\b(err|error)\.stack\b/;
const llmSdkCallRe = /\b(new\s+OpenAI|new\s+Anthropic|GoogleGenerativeAI|generateText\s*\(|generateObject\s*\(|chat\.completions\.create)\b/;
const directSqlMutationRe = /\b(INSERT\s+INTO|UPDATE\s+\w+\s+SET|DELETE\s+FROM|\.\$executeRaw|\.\$queryRawUnsafe)\b/i;

for (const file of allFiles) {
  const rel = path.relative(targetDir, file);
  if (isSelfProbeScript(rel)) continue;

  const ext = path.extname(file).toLowerCase();
  const base = path.basename(file);
  const content = fs.readFileSync(file, 'utf8');
  const isRuntimeCode = RUNTIME_CODE_EXTS.has(ext);
  const normRel = rel.replace(/\\/g, '/');
  const isInternal = isInternalArchPath(normRel);
  const isGeneratedOrMinified =
    /\.(min|generated|bundle)\.[a-z0-9]+$/i.test(base) ||
    base.endsWith('.d.ts') ||
    /(^|\/)(migrations|generated|__generated__|vendor)\//i.test(normRel);

  const isServerFile =
    isRuntimeCode &&
    (/(^|\/)(api|server|middleware|actions|route|auth|backend)(\/|\.)/i.test(normRel) ||
      normRel.endsWith('middleware.ts') ||
      normRel.endsWith('middleware.js'));

  // Volet 0b : Hygiene Clean Code 85/15 sur le code produit
  if (isRuntimeCode && !isInternal && !isGeneratedOrMinified) {
    const lineCount = content.split(/\r?\n/).length;
    if (lineCount > 400) {
      reportCleanIssue(
        `[CLEAN-CODE] Fichier applicatif monolithique (${lineCount} lignes > 400 tolerees, cible <= 300) dans ${rel} : separer le noyau metier pur des adaptateurs I/O`
      );
    }
    if (llmSdkCallRe.test(content) && directSqlMutationRe.test(content)) {
      reportCleanIssue(
        `[CLEAN-CODE] Couplage direct appel SDK LLM + mutation SQL brute detecte dans ${rel} : isoler le modele dans un adaptateur AI Gateway hors du noyau metier`
      );
    }
  }

  // Volet 1 : JWT
  if (isRuntimeCode) {
    if (jwtFallbackRe.test(content)) {
      failures.push(`[JWT] Fallback de secret code en dur interdit dans ${rel}`);
    }
    if (jwtDecodeRe.test(content) && !jwtVerifyRe.test(content)) {
      failures.push(`[JWT] Appel jwt.decode() sans verification cryptographique jwt.verify() dans ${rel}`);
    }
    if (isServerFile && supaGetSessionRe.test(content) && !supaGetUserRe.test(content)) {
      failures.push(`[JWT] Route/middleware serveur utilisant auth.getSession() sans revalidation auth.getUser() dans ${rel}`);
    }
    if (webLocalTokenRe.test(content)) {
      failures.push(`[JWT] Stockage dangereux de jeton d'authentification dans localStorage detecte dans ${rel}`);
    }
    if (mobileAsyncTokenRe.test(content)) {
      failures.push(`[JWT] Stockage non chiffre de jeton dans AsyncStorage (utiliser expo-secure-store) dans ${rel}`);
    }
  }

  // Volet 2 : Secrets dans les fichiers
  if (base.startsWith('.env') && base !== '.env.example' && base !== '.env.sample' && base !== '.env.template') {
    try {
      const tracked = execFileSync('git', ['-C', targetDir, 'ls-files', rel], { stdio: ['ignore', 'pipe', 'ignore'] })
        .toString('utf8')
        .trim();
      if (tracked.length > 0) {
        failures.push(`[SECRETS] Fichier d'environnement reel suivi par Git : ${rel}`);
      }
    } catch (_) {
      // Pas de depot Git
    }
  } else {
    if (publicSecretEnvRe.test(content)) {
      failures.push(`[SECRETS] Secret critique expose dans une variable publique client dans ${rel}`);
    }
    if (liveKeyValuesRe.test(content)) {
      failures.push(`[SECRETS] Cle privee ou secret live en clair detecte dans ${rel}`);
    }
  }

  // Volet 3 : Logs & Stack Leaks
  if (isRuntimeCode) {
    if (sensitiveLogRe.test(content)) {
      failures.push(`[LOGS] Fuite potentielle de donnees sensibles/jetons dans console.* detectee dans ${rel}`);
    }
    if (stackLeakRe.test(content)) {
      failures.push(`[LOGS] Exposition directe de error.stack dans une reponse HTTP JSON detectee dans ${rel}`);
    }
  }
}

// Volet 2b : Scan des 30 derniers commits de l'historique Git sur ce perimetre
try {
  const gitHistory = execFileSync(
    'git',
    ['-C', targetDir, 'log', '-p', '-n', '30', '--', '.'],
    { stdio: ['ignore', 'pipe', 'ignore'], maxBuffer: 16 * 1024 * 1024 }
  ).toString('utf8');
  if (liveKeyValuesRe.test(gitHistory)) {
    failures.push('[SECRETS] Trace de cle live ou cle privee detectee dans l\'historique Git (git log -p)');
  } else {
    checks.push('[PASS] Historique Git inspecte (0 cle live ou cle privee detectee sur les 30 derniers commits)');
  }
} catch (_) {
  checks.push('[INFO] Scan git log ignore (aucun historique Git local sur cette cible)');
}

// Volet 3b : Presence AuditLog pour Profil C avec Prisma
if (detectedProfile === 'PROFIL C') {
  const prismaPath = path.join(targetDir, 'prisma', 'schema.prisma');
  if (fs.existsSync(prismaPath)) {
    const schemaTxt = fs.readFileSync(prismaPath, 'utf8');
    if (!/\bmodel\s+AuditLog\b/.test(schemaTxt)) {
      failures.push('[LOGS] Profil C avec Prisma : modele AuditLog manquant dans prisma/schema.prisma');
    } else {
      checks.push('[PASS] Modele metier immuable AuditLog present dans prisma/schema.prisma');
    }
  }
}

// Volet 4 : Sauvegardes des 4 actifs & Restore Drill (proportionne au Profil)
if (detectedProfile === 'PROFIL A') {
  if (projectExecFiles.length > 0) {
    checks.push('[PASS] Profil A statique : aucun backup SQL serveur requis (versionnement Git suffisant)');
  }
} else {
  if (!prodManifestPath) {
    notVerified.push(
      `[SAUVEGARDES] Manifeste PRODUCTION_READINESS.md absent pour ${detectedProfile} (RPO/RTO et preuve de Restore Drill non renseignes)`
    );
  } else {
    const manContent = fs.readFileSync(prodManifestPath, 'utf8');
    if (manContent.includes('\u2014') || manContent.includes('\u2013')) {
      failures.push('[HYGIENE] Caractere U+2014 ou U+2013 interdit dans PRODUCTION_READINESS.md');
    }
    const statusMatch = manContent.match(/Statut Restore Drill\*\*\s*:\s*`?([A-Z_]+)`?/i);
    const dateMatch = manContent.match(/Date Dernier Restore Drill\*\*\s*:\s*`?(\d{4}-\d{2}-\d{2})`?/);
    const drillStatus = statusMatch ? statusMatch[1].toUpperCase() : 'NON_TESTE';

    if (drillStatus === 'VALIDE' && dateMatch) {
      checks.push(`[PASS] Restore Drill reel atteste le ${dateMatch[1]} dans PRODUCTION_READINESS.md`);
    } else {
      notVerified.push(
        `[SAUVEGARDES] Restore Drill non encore execute ou non date dans PRODUCTION_READINESS.md (statut actuel : ${drillStatus})`
      );
    }
  }
}

if (failures.length === 0) {
  checks.push(`[PASS] Controles statiques JWT, Secrets et Logs conformes sur ${allFiles.length} fichier(s)`);
}

console.log('=== SONDE PRE-PRODUCTION ONOGRAPH (BLOC 06 : JWT / SECRETS / LOGS / SAUVEGARDES / CLEAN-CODE) ===');
checks.forEach((c) => console.log('  ' + c));

if (warnings.length > 0) {
  console.log('\nAvertissements Clean Code (85/15) :');
  warnings.forEach((w) => console.log('  [WARN] ' + w));
}

if (failures.length > 0) {
  console.error(`\nVERDICT PRE-PROD : FAIL (${failures.length} faille(s) bloquante(s))`);
  failures.forEach((f) => console.error('  - ' + f));
  process.exit(1);
}

if (notVerified.length > 0) {
  console.warn(`\nVERDICT PRE-PROD : NOT VERIFIED (${notVerified.length} prerequis de mise en ligne en attente de preuve reelle)`);
  notVerified.forEach((nv) => console.warn('  - ' + nv));
  if (strictProd) {
    console.error('Mode --strict-prod actif : mise en production bloquee tant que les preuves ci-dessus ne sont pas validees.');
    process.exit(1);
  }
  process.exit(0);
}

if (warnings.length > 0) {
  console.log('\nVERDICT PRE-PROD : PASS WITH WARNINGS (Controles critiques valides, points d\'hygiene Clean Code a traiter)');
  process.exit(0);
}

console.log('\nVERDICT PRE-PROD : PASS (Pret pour validation finale du Human Architect)');
process.exit(0);
