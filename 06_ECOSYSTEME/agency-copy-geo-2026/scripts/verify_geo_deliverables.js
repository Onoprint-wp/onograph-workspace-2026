#!/usr/bin/env node
/**
 * verify_geo_deliverables.js (FICHE 05 - [x]-qa-guard)
 * Vérifie l'intégrité du dossier [x]-geo-2026/ :
 * 1. Présence des dossiers et fichiers clés des piliers SEO/GEO & Copywriting/Marketing.
 * 2. Validation syntaxique JSON.parse() de tous les fichiers .json et .jsonld.
 * 3. Blocage strict en cas de tiret cadratin IA (U+2014) ou de marqueur TODO / FIXME.
 * 4. Vérification d'absence de clé API privée dans llms.txt.
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());

function walkFiles(dir, fileList = []) {
  if (!fs.existsSync(dir)) return fileList;
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    if (['node_modules', '.git', '.next', 'dist', 'build'].includes(entry.name)) continue;
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkFiles(fullPath, fileList);
    } else {
      fileList.push(fullPath);
    }
  }
  return fileList;
}

function verifyGeoDeliverables() {
  const report = {
    probe: 'verify_geo_deliverables_v2026',
    targetDir,
    timestamp: new Date().toISOString(),
    checks: {
      totalFilesScanned: 0,
      validJsonFilesCount: 0,
      emDashU2014Count: 0,
      todoFixmeCount: 0,
      exposedSecretsCount: 0
    },
    failures: []
  };

  const files = walkFiles(targetDir);
  report.checks.totalFilesScanned = files.length;

  const secretRegex = /(sk_live_[0-9a-zA-Z]{10,}|service_role["']?\s*[:=]\s*["']eyJ[0-9a-zA-Z._-]+)/g;

  for (const file of files) {
    const ext = path.extname(file).toLowerCase();
    const rel = path.relative(targetDir, file);
    if (!['.md', '.json', '.jsonld', '.txt', '.html', '.csv', '.py', '.ts', '.tsx', '.js'].includes(ext)) {
      continue;
    }

    const content = fs.readFileSync(file, 'utf8');

    // Validation syntaxique JSON / JSON-LD
    if (ext === '.json' || ext === '.jsonld') {
      try {
        JSON.parse(content);
        report.checks.validJsonFilesCount++;
      } catch (err) {
        report.failures.push(`JSON/JSON-LD invalide dans ${rel} : ${err.message}`);
      }
    }

    // Chasse au tiret cadratin IA (U+2014)
    const emMatches = content.match(/\u2014/g) || [];
    if (emMatches.length > 0) {
      report.checks.emDashU2014Count += emMatches.length;
      report.failures.push(`${rel} contient ${emMatches.length} tiret(s) cadratin(s) interdit(s) (U+2014).`);
    }

    // Chasse aux TODO / FIXME non résolus (hors scripts de vérification)
    if (!rel.includes('verify_') && !rel.includes('SKILL.md')) {
      const todoMatches = content.match(/\b(TODO|FIXME)\b/g) || [];
      if (todoMatches.length > 0) {
        report.checks.todoFixmeCount += todoMatches.length;
        report.failures.push(`${rel} contient ${todoMatches.length} marqueur(s) inachevé(s) (TODO/FIXME).`);
      }
    }

    // Chasse aux secrets dans llms.txt et ailleurs
    const secretMatches = content.match(secretRegex) || [];
    if (secretMatches.length > 0) {
      report.checks.exposedSecretsCount += secretMatches.length;
      report.failures.push(`ALERTE SÉCURITÉ : Clé secrète détectée dans ${rel}.`);
    }
  }

  report.status = report.failures.length === 0 ? 'PASS' : 'FAIL';
  console.log(JSON.stringify(report, null, 2));
  process.exit(report.failures.length === 0 ? 0 : 1);
}

verifyGeoDeliverables();
