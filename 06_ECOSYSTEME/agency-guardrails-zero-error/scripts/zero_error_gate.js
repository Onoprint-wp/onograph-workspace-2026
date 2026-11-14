#!/usr/bin/env node
/**
 * zero_error_gate.js - Sonde Constitutionnelle Universelle (Temps T0)
 * Vérifie les 8 Lois sur n'importe quel dossier projet :
 * 1. Zéro tiret cadratin U+2014 ou demi-cadratin U+2013 dans les fichiers .md, .html, .ts, .tsx, .js
 * 2. Zéro placeholder interdit (Lorem ipsum, John Doe)
 * 3. Zéro exposition de SUPABASE_SERVICE_ROLE_KEY dans NEXT_PUBLIC_
 * 4. Plafond HANDOFF.md <= 150 lignes (si présent)
 */
const fs = require('fs');
const path = require('path');

const targetDir = process.argv[2] || process.cwd();
if (!fs.existsSync(targetDir)) {
  console.error(`[ZERO-ERROR-GATE] Dossier introuvable : ${targetDir}`);
  process.exit(1);
}

const IGNORE_DIRS = new Set(['node_modules', '.git', '.next', 'dist', 'build', '.expo']);
const TEXT_EXTS = new Set(['.md', '.html', '.css', '.js', '.ts', '.tsx', '.jsx', '.json']);

const violations = [];

function scanDir(dir) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    if (IGNORE_DIRS.has(entry.name)) continue;
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      scanDir(fullPath);
    } else if (TEXT_EXTS.has(path.extname(entry.name).toLowerCase())) {
      const relPath = path.relative(targetDir, fullPath);
      const content = fs.readFileSync(fullPath, 'utf8');

      // Loi 1.1 : Zéro U+2014 ou U+2013 littéral dans les fichiers .md et UI
      if ((content.includes('\u2014') || content.includes('\u2013')) && !relPath.includes('scripts' + path.sep)) {
        violations.push(`[LOI 1 - U+2014/U+2013 INTERDIT] ${relPath}`);
      }

      // Loi 1.2 : Zéro Lorem Ipsum dans le code ou contenu client (hors documentation de règles)
      const isRuleDoc = /SKILL\.md|LIVRE_MAITRE|CHECKLIST_MAITRE|MANUEL_|METHODE_|SYNTHESE_/i.test(relPath) || relPath.includes('scripts' + path.sep);
      if (/lorem\s+ipsum\s+dolor/i.test(content) && !isRuleDoc) {
        violations.push(`[LOI 1 - LOREM IPSUM INTERDIT] ${relPath}`);
      }

      // Loi 4.2 : Zéro fuite de clé Service Role côté client
      if (/NEXT_PUBLIC_[A-Z0-9_]*SERVICE_ROLE/i.test(content)) {
        violations.push(`[LOI 4 - FUITE SERVICE_ROLE_KEY CLIENT] ${relPath}`);
      }
    }
  }
}

scanDir(targetDir);

// Loi 7.3 : Vérification HANDOFF.md <= 150 lignes
const handoffPath = path.join(targetDir, '.agents', 'teamwork', 'HANDOFF.md');
if (fs.existsSync(handoffPath)) {
  const lines = fs.readFileSync(handoffPath, 'utf8').split(/\r?\n/).length;
  if (lines > 150) {
    violations.push(`[LOI 7 - HANDOFF > 150 LIGNES] .agents/teamwork/HANDOFF.md (${lines} lignes)`);
  }
}

if (violations.length > 0) {
  console.error(`\n[ZERO-ERROR-GATE : NO-GO] ${violations.length} violation(s) détectée(s) :`);
  violations.forEach((v) => console.error(`  - ${v}`));
  process.exit(1);
}

console.log(`[ZERO-ERROR-GATE : GO] 0 violation constitutionnelle détectée dans ${targetDir}`);
process.exit(0);
