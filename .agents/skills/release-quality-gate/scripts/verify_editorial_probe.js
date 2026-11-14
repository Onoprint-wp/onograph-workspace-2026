#!/usr/bin/env node
// verify_editorial_probe.js - Sonde deterministe de Clarte Editoriale & Gouvernance i18n (ONOGRAPH)
// Scanne uniquement les surfaces visibles par l'utilisateur final (dictionnaires i18n, UI, emails/SMS,
// fiches metiers 02_FICHES_METIERS_PAR_ROLE) sans jamais bloquer les specs techniques ni le SEO BLUF :
// - Niveau 1 (FAIL immediat, 100 % deterministe) :
//     1. Encodage UTF-8 integre (zero mojibake / U+FFFD) et JSON i18n valide sans valeur vide
//     2. Parite exacte des variables dynamiques ({var}, {{var}}, %s, <0>) entre toutes les langues
//     3. Zero tiret long interdit (U+2014 / U+2013) et zero cliche IA universel
// - Niveau 2 (Post-Stop Gate #2, contextuel) :
//     4. Controle du GLOSSAIRE_EDITORIAL.json du projet s'il existe (WARN par defaut, FAIL avec --strict-glossary)
// - Niveau 3 (WARN ergonomique uniquement) :
//     5. Signalement des phrases i18n > 35 mots (hors mentions legales/SEO) et libelles boutons > 22 car.
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const strictGlossary = args.includes('--strict-glossary');
const targetArg = args.find((a) => !a.startsWith('--')) || process.cwd();
const targetDir = path.resolve(targetArg);

if (!fs.existsSync(targetDir)) {
  console.error(`[EDITORIAL-GATE : NO-GO] Dossier introuvable : ${targetDir}`);
  process.exit(1);
}

const errors = [];
const warnings = [];
const checks = [];

const IGNORED_DIRS = new Set([
  '.git',
  'node_modules',
  '.next',
  'dist',
  'build',
  '.expo',
  '.vercel',
  'coverage',
  '_ARCHIVE_DEBUG',
  '_COFFRE_ACCES_HORS_GIT',
  '.agents',
  'docs',
  'prisma',
  'migrations',
  'scripts',
  'evals',
  '00_FONDATIONS',
  '06_ECOSYSTEME',
  '01_CADRAGE_ET_STACK',
  '01-audit-technique',
  '02-schemas-jsonld',
  '04-mesure-kpis',
  '05-qa',
  '__tests__',
  'tests',
  'test',
  'e2e',
  'cypress',
]);

const IGNORED_FILE_PATTERNS = [
  /^ADR_/i,
  /^CONTRAT_DONNEES/i,
  /^PRODUCTION_READINESS\.md$/i,
  /^DECISIONS\.md$/i,
  /^AGENTS\.md$/i,
  /^README\.md$/i,
  /^HANDOFF\.md$/i,
  /^LESSONS_LEARNED\.md$/i,
  /^PLAN_CONCEPTION\.md$/i,
  /^BRIEF_CLIENT\.md$/i,
  /^00_CADRAGE_METIER/i,
  /^PROJET_COMPLET_/i,
  /^00_ENTITY_TRUTH/i,
  /^00_entity_truth/i,
  /^GLOSSAIRE_EDITORIAL\.json$/i,
  /^tokens\.json$/i,
  /^package(-lock)?\.json$/i,
  /^tsconfig.*\.json$/i,
  /^app\.json$/i,
  /^eas\.json$/i,
  /^manifest\.json$/i,
  /^llms\.txt$/i,
  /^agents\.txt$/i,
  /^robots\.txt$/i,
  /^sitemap\.xml$/i,
  /^01_DOSSIER_STRATEGIQUE/i,
  /^03_WORKFLOWS_ONBOARDING/i,
  /^05_DOSSIER_TECHNIQUE/i,
  /^06_PV_RECETTE/i,
  /\.(test|spec|config)\.[a-z0-9]+$/i,
  /\.d\.ts$/i,
];

// Motifs Mojibake UTF-8 courants (ecrits en echappements Unicode ASCII purs)
const MOJIBAKE_REGEX = new RegExp(
  [
    '\\uFFFD',
    '\\u00C3[\\u00A0\\u00A2\\u00A7\\u00A8\\u00A9\\u00AA\\u00AB\\u00AE\\u00AF\\u00B4\\u00B9\\u00BB\\u00BC]',
    '\\u00C2\\u00AB',
    '\\u00C2\\u00BB',
    '\\u00E2\\u20AC[\\u2122\\u201C\\u201D\\u2013\\u2014\\u00A6]',
  ].join('|')
);

// Cliches IA purs universellement interdits sur les surfaces utilisateur (comparaison normalisee sans accents)
const BANNED_AI_SLOP = [
  'dans un monde ou',
  'plongeons dans',
  'il est important de noter',
  'catalyseur de synergie',
  'paysage numerique',
];

function stripAccents(str) {
  return str.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
}

function isIgnoredFile(baseName) {
  return IGNORED_FILE_PATTERNS.some((re) => re.test(baseName));
}

function isI18nJsonPath(relPosix) {
  if (!relPosix.toLowerCase().endsWith('.json')) return false;
  return /(^|\/)(locales?|i18n|messages|translations|dictionaries)\//i.test(relPosix);
}

function isUserSurfaceFile(relPosix, baseName) {
  const ext = path.extname(baseName).toLowerCase();
  if (isI18nJsonPath(relPosix)) return true;
  if (/07_LIVRABLES_CLIENT\/(02_FICHES_METIERS|04_KIT_TERRAIN)/i.test(relPosix) && ext === '.md') {
    return true;
  }
  if (/(^|\/)(emails?|sms|whatsapp|notifications?)\//i.test(relPosix) && ['.md', '.txt', '.html', '.tsx', '.jsx', '.ts', '.js'].includes(ext)) {
    return true;
  }
  if (['.tsx', '.jsx', '.html', '.vue', '.svelte'].includes(ext)) {
    // Exclure les tableaux comparatifs SEO/GEO bruts si loges sous *-geo-2026/
    if (/-geo-2026\//i.test(relPosix)) return false;
    return true;
  }
  return false;
}

const i18nFiles = [];
const surfaceFiles = [];

function walkProject(dir) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    if (IGNORED_DIRS.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      // Ignorer les sous-projets d'entrainement marques .onograph-training-sample lors d'un scan racine
      if (fs.existsSync(path.join(full, '.onograph-training-sample')) && path.resolve(full) !== targetDir) {
        continue;
      }
      walkProject(full);
    } else {
      if (isIgnoredFile(entry.name)) continue;
      const relPosix = path.relative(targetDir, full).replace(/\\/g, '/');
      if (isI18nJsonPath(relPosix)) {
        i18nFiles.push({ full, relPosix });
      } else if (isUserSurfaceFile(relPosix, entry.name)) {
        surfaceFiles.push({ full, relPosix });
      }
    }
  }
}

walkProject(targetDir);

// Chargement optionnel de GLOSSAIRE_EDITORIAL.json s'il existe dans le projet
let glossary = null;
let glossaryRel = null;
const glossaryCandidates = [
  path.join(targetDir, 'GLOSSAIRE_EDITORIAL.json'),
  path.join(targetDir, '01_CADRAGE_ET_STACK', 'GLOSSAIRE_EDITORIAL.json'),
];
for (const cand of glossaryCandidates) {
  if (fs.existsSync(cand)) {
    try {
      glossary = JSON.parse(fs.readFileSync(cand, 'utf8'));
      glossaryRel = path.relative(targetDir, cand).replace(/\\/g, '/');
      checks.push(`[PASS] Glossaire projet charge : ${glossaryRel}`);
    } catch (err) {
      errors.push(`GLOSSAIRE_EDITORIAL.json invalide (${err.message})`);
    }
    break;
  }
}

function flattenJson(obj, prefix = '', out = {}) {
  if (obj === null || typeof obj !== 'object' || Array.isArray(obj)) {
    return out;
  }
  for (const [k, v] of Object.entries(obj)) {
    const nextKey = prefix ? `${prefix}.${k}` : k;
    if (typeof v === 'string') {
      out[nextKey] = v;
    } else if (v !== null && typeof v === 'object' && !Array.isArray(v)) {
      flattenJson(v, nextKey, out);
    }
  }
  return out;
}

function extractPlaceholders(str) {
  const tokens = new Set();
  const doubleCurly = str.match(/\{\{\s*[a-zA-Z0-9_.-]+\s*\}\}/g) || [];
  for (const m of doubleCurly) {
    tokens.add(m.replace(/\s+/g, ''));
  }
  const stripped = str.replace(/\{\{\s*[a-zA-Z0-9_.-]+\s*\}\}/g, '');
  const singleCurly = stripped.match(/\{[a-zA-Z0-9_.-]+\}/g) || [];
  for (const m of singleCurly) {
    tokens.add(m);
  }
  const printfTokens = str.match(/%(\d+\$)?[sdif]/g) || [];
  for (const m of printfTokens) {
    tokens.add(m);
  }
  const tagTokens = str.match(/<\/?\d+>/g) || [];
  for (const m of tagTokens) {
    tokens.add(m);
  }
  return Array.from(tokens).sort();
}

function checkTextRules(relLabel, text) {
  if (MOJIBAKE_REGEX.test(text)) {
    errors.push(`Encodage UTF-8 corrompu (mojibake ou U+FFFD) detecte dans ${relLabel}`);
  }
  if (text.includes('\u2014') || text.includes('\u2013')) {
    errors.push(`Tiret long interdit (U+2014 ou U+2013) detecte dans ${relLabel}`);
  }
  const norm = stripAccents(text);
  for (const phrase of BANNED_AI_SLOP) {
    if (norm.includes(phrase)) {
      errors.push(`Tournure artificielle IA interdite ('${phrase}') detectee dans ${relLabel}`);
    }
  }
  if (glossary && Array.isArray(glossary.banned_technical_jargon)) {
    for (const item of glossary.banned_technical_jargon) {
      if (!item || !item.term) continue;
      const escaped = item.term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      const re = new RegExp(`\\b${escaped}\\b`, 'i');
      if (re.test(text)) {
        const msg = `Jargon banni par ${glossaryRel} ('${item.term}' -> preferer '${item.simple_replacement || 'mot simple'}') dans ${relLabel}`;
        if (strictGlossary) {
          errors.push(msg);
        } else {
          warnings.push(msg);
        }
      }
    }
  }
}

// 1. Analyse approfondie des dictionnaires i18n JSON
// Groupement par famille pour verifier la parite des cles et des variables {var} entre langues :
// ex. locales/fr.json <-> locales/en.json -> groupe "locales/*.json"
// ex. locales/fr/common.json <-> locales/en/common.json -> groupe "locales/*/common.json"
const i18nGroups = new Map();
const buttonMaxWarn = 22;
const sentenceMaxWords = (glossary && glossary.space_constraints && glossary.space_constraints.ui_sentence_warn_words) || 35;

for (const item of i18nFiles) {
  const raw = fs.readFileSync(item.full, 'utf8');
  if (MOJIBAKE_REGEX.test(raw)) {
    errors.push(`Encodage UTF-8 corrompu (mojibake ou U+FFFD) detecte dans ${item.relPosix}`);
  }
  let parsed;
  try {
    parsed = JSON.parse(raw);
  } catch (err) {
    errors.push(`JSON i18n invalide dans ${item.relPosix} : ${err.message}`);
    continue;
  }

  const flat = flattenJson(parsed);
  for (const [k, val] of Object.entries(flat)) {
    const label = `${item.relPosix}#${k}`;
    if (val.trim().length === 0) {
      errors.push(`Valeur i18n vide detectee dans ${label}`);
      continue;
    }
    checkTextRules(label, val);

    // Niveau 3 (WARN ergonomique uniquement) : phrases trop longues et boutons trop longs
    const isExemptLong = /(legal|terms|privacy|cgv|cgu|rgpd|gdpr|bluf|seo|schema|copyright)/i.test(k);
    if (!isExemptLong) {
      const segments = val.split(/[.!?:;\n]+/);
      for (const seg of segments) {
        const words = seg.trim().split(/\s+/).filter(Boolean);
        if (words.length > sentenceMaxWords) {
          warnings.push(`Phrase longue (${words.length} mots > ${sentenceMaxWords}) a decouper dans ${label}`);
          break;
        }
      }
    }
    if (/(^|\.)(btn|button|cta|tab|badge)(_|\.|[A-Z]|$)/.test(k) && val.trim().length > buttonMaxWarn) {
      warnings.push(`Libelle court potentiellement tronque sur mobile (${val.trim().length} car. > ${buttonMaxWarn}) dans ${label}`);
    }
  }

  // Deduction du groupe de langues homologues
  const parts = item.relPosix.split('/');
  let groupKey = null;
  let langCode = null;
  const baseNoExt = path.basename(item.relPosix, '.json');
  if (/^[a-z]{2}(-[A-Z]{2})?$/.test(baseNoExt)) {
    langCode = baseNoExt;
    groupKey = [...parts.slice(0, -1), '*.json'].join('/');
  } else {
    for (let idx = parts.length - 2; idx >= 0; idx--) {
      if (/^[a-z]{2}(-[A-Z]{2})?$/.test(parts[idx])) {
        langCode = parts[idx];
        const copy = [...parts];
        copy[idx] = '*';
        groupKey = copy.join('/');
        break;
      }
    }
  }
  if (groupKey && langCode) {
    if (!i18nGroups.has(groupKey)) i18nGroups.set(groupKey, []);
    i18nGroups.get(groupKey).push({ langCode, relPosix: item.relPosix, flat });
  }
}

// Verification de parite inter-langues (cles + variables {var})
for (const [groupKey, locales] of i18nGroups.entries()) {
  if (locales.length < 2) continue;
  // Choisir 'fr' comme reference si present, sinon le premier dictionnaire trie
  locales.sort((a, b) => (a.langCode.startsWith('fr') ? -1 : b.langCode.startsWith('fr') ? 1 : a.langCode.localeCompare(b.langCode)));
  const ref = locales[0];
  const refKeys = Object.keys(ref.flat);

  for (let i = 1; i < locales.length; i++) {
    const other = locales[i];
    for (const k of refKeys) {
      if (!(k in other.flat)) {
        errors.push(`Cle i18n manquante dans ${other.relPosix} (presente dans ${ref.relPosix}) : '${k}'`);
        continue;
      }
      const refVars = extractPlaceholders(ref.flat[k]);
      const otherVars = extractPlaceholders(other.flat[k]);
      if (refVars.join('|') !== otherVars.join('|')) {
        errors.push(
          `Placeholders dynamiques desalignes pour '${k}' entre ${ref.relPosix} ([${refVars.join(', ')}]) et ${other.relPosix} ([${otherVars.join(', ')}])`
        );
      }
    }
    for (const k of Object.keys(other.flat)) {
      if (!(k in ref.flat)) {
        errors.push(`Cle i18n orpheline dans ${other.relPosix} (absente de ${ref.relPosix}) : '${k}'`);
      }
    }
  }
  checks.push(`[PASS] Parite i18n controlee sur le groupe ${groupKey} (${locales.map((l) => l.langCode).join(', ')})`);
}

// 2. Analyse des autres surfaces utilisateur (UI, templates emails/SMS/WhatsApp, fiches metiers)
for (const item of surfaceFiles) {
  const content = fs.readFileSync(item.full, 'utf8');
  checkTextRules(item.relPosix, content);
}

const totalInspected = i18nFiles.length + surfaceFiles.length;
if (totalInspected === 0) {
  checks.push('[PASS] Aucun dictionnaire i18n ou fichier de surface utilisateur cible (profil sans UI ou stade amont)');
} else if (errors.length === 0) {
  checks.push(
    `[PASS] ${totalInspected} surface(s) utilisateur verifiee(s) (${i18nFiles.length} fichier(s) i18n, ${surfaceFiles.length} fichier(s) UI/templates/fiches)`
  );
}

console.log('=== SONDE CLARTE EDITORIALE & GOUVERNANCE I18N (ONOGRAPH) ===');
checks.forEach((c) => console.log('  ' + c));
if (warnings.length > 0) {
  console.log(`\nAvertissements ergonomiques (${warnings.length}) :`);
  warnings.forEach((w) => console.log('  [WARN] ' + w));
}

if (errors.length > 0) {
  console.error(`\n[EDITORIAL-GATE : NO-GO] ${errors.length} anomalie(s) bloquante(s) :`);
  errors.forEach((e) => console.error('  - ' + e));
  process.exit(1);
}

console.log(
  `\n[EDITORIAL-GATE : ${warnings.length > 0 ? 'PASS WITH WARNINGS' : 'GO'}] Conformite editoriale et i18n validee.`
);
process.exit(0);
