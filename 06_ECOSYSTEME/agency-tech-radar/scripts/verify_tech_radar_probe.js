#!/usr/bin/env node
/**
 * verify_tech_radar_probe.js - Sonde de validation du Temps T1.5 (/agency-tech-radar)
 * Vérifie la présence et la validité de ADR_00_STACK_DECISION.md
 */
const fs = require('fs');
const path = require('path');

const targetDir = process.argv[2] || process.cwd();
const adrPath = path.join(targetDir, 'ADR_00_STACK_DECISION.md');

if (!fs.existsSync(adrPath)) {
  console.error(`[TECH-RADAR : NO-GO] Fichier introuvable : ${adrPath}`);
  process.exit(1);
}

const content = fs.readFileSync(adrPath, 'utf8');
const issues = [];

if (content.includes('\u2014')) {
  issues.push('Présence de tiret cadratin interdit (U+2014) dans ADR_00_STACK_DECISION.md');
}
if (!/PROFIL\s+[A-E]/i.test(content)) {
  issues.push('Aucun profil technologique standard (PROFIL A à E) n\'est mentionné');
}
if (!/Langage Principal/i.test(content)) {
  issues.push('Section "Langage Principal" manquante dans ADR_00_STACK_DECISION.md');
}

if (issues.length > 0) {
  console.error('[TECH-RADAR : NO-GO] Anomalies détectées :');
  issues.forEach((i) => console.error(`  - ${i}`));
  process.exit(1);
}

console.log(`[TECH-RADAR : GO] ADR_00_STACK_DECISION.md validé avec succès dans ${targetDir}`);
process.exit(0);
