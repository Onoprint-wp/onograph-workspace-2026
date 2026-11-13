#!/usr/bin/env node
/**
 * master_web_pipeline_probe.js - Sonde de Recette Bout-en-Bout du SKILL MASTER /master-web-az (Cas 1)
 * Vérifie que les jalons clés de T1 à T5 sont présents dans le dossier cible.
 */
const fs = require('fs');
const path = require('path');

const targetDir = process.argv[2] || process.cwd();
if (!fs.existsSync(targetDir)) {
  console.error(`[MASTER-WEB-AZ : NO-GO] Dossier introuvable : ${targetDir}`);
  process.exit(1);
}

const checks = [
  { label: 'T1 - Contrat HANDOFF.md', rel: '.agents/teamwork/HANDOFF.md' },
  { label: 'T1.5 - Décision Stack ADR_00', rel: 'ADR_00_STACK_DECISION.md' },
  { label: 'T2A - Design Tokens (tokens.json)', rel: 'tokens.json' },
  { label: 'T5 - Dossier Livrables Client', rel: '07_LIVRABLES_CLIENT' }
];

const missing = [];
for (const c of checks) {
  if (!fs.existsSync(path.join(targetDir, c.rel))) {
    missing.push(`${c.label} (${c.rel})`);
  }
}

if (missing.length > 0) {
  console.warn(`[MASTER-WEB-AZ : EN COURS] Jalons restants à produire (${missing.length}) :`);
  missing.forEach((m) => console.warn(`  - ${m}`));
  process.exit(1);
}

console.log(`[MASTER-WEB-AZ : GO] Pipeline A-à-Z Cas 1 (Site Vitrine / Landing) 100% complet dans ${targetDir}`);
process.exit(0);
