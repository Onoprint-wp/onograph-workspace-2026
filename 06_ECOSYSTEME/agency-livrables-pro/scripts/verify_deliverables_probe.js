#!/usr/bin/env node
/**
 * verify_deliverables_probe.js - Vérifie que le dossier 07_LIVRABLES_CLIENT/
 * respecte la politique Zero-Fluff (Fiches Métiers <= 80 lignes) et Zéro Tiret IA (U+2014 / U+2013 === 0).
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());
const deliverablesDir = path.join(targetDir, '07_LIVRABLES_CLIENT');

function walkMdFiles(dir, fileList = []) {
  if (!fs.existsSync(dir)) return fileList;
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkMdFiles(fullPath, fileList);
    } else if (entry.name.endsWith('.md')) {
      fileList.push(fullPath);
    }
  }
  return fileList;
}

function runDeliverablesProbe() {
  const report = {
    probe: 'verify_deliverables_probe',
    targetDir,
    deliverablesDir,
    timestamp: new Date().toISOString(),
    checks: {
      exists: fs.existsSync(deliverablesDir),
      totalDeliverableFiles: 0,
      emDashU2014Count: 0,
      oversizedFicheMetierCount: 0
    },
    failures: []
  };

  if (!report.checks.exists) {
    report.failures.push('Le dossier 07_LIVRABLES_CLIENT/ est introuvable.');
  } else {
    const files = walkMdFiles(deliverablesDir);
    report.checks.totalDeliverableFiles = files.length;

    const requiredPrefixes = [
      '01_DOSSIER_STRATEGIQUE',
      '03_WORKFLOWS_ONBOARDING',
      '04_KIT_TERRAIN',
      '05_DOSSIER_TECHNIQUE',
      '06_PV_RECETTE_OHADA'
    ];
    for (const prefix of requiredPrefixes) {
      const found = files.some((f) => path.basename(f).startsWith(prefix));
      if (!found) {
        report.failures.push(`Livrable obligatoire manquant dans 07_LIVRABLES_CLIENT/ : ${prefix}*.md`);
      }
    }

    for (const file of files) {
      const content = fs.readFileSync(file, 'utf8');
      const rel = path.relative(targetDir, file);
      const lines = content.split(/\r?\n/).length;
      const emCount = (content.match(/[\u2014\u2013]/g) || []).length;

      if (emCount > 0) {
        report.checks.emDashU2014Count += emCount;
        report.failures.push(`${rel} contient ${emCount} tiret(s) long(s) IA interdit(s) (U+2014 / U+2013).`);
      }

      if (rel.includes('02_FICHES_METIERS') && lines > 80) {
        report.checks.oversizedFicheMetierCount++;
        report.failures.push(`Règle "1 Page = 1 Rôle" violée : ${rel} fait ${lines} lignes (max autorisé : 80 lignes).`);
      }
    }
  }

  report.status = report.failures.length === 0 ? 'PASS' : 'FAIL';
  console.log(JSON.stringify(report, null, 2));
  process.exit(report.failures.length === 0 ? 0 : 1);
}

runDeliverablesProbe();
