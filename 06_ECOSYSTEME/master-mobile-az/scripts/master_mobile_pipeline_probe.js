#!/usr/bin/env node
/**
 * master_mobile_pipeline_probe.js - Sonde de Recette Bout-en-Bout du SKILL MASTER /master-mobile-az (Cas 3)
 * Vérifie que les jalons clés de T1 à T5 d'une Application Mobile (Expo / RN / PWA) sont présents.
 */
const fs = require('fs');
const path = require('path');

const targetDir = process.argv[2] || process.cwd();
if (!fs.existsSync(targetDir)) {
  console.error(`[MASTER-MOBILE-AZ : NO-GO] Dossier introuvable : ${targetDir}`);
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
  console.warn(`[MASTER-MOBILE-AZ : EN COURS] Jalons restants à produire (${missing.length}) :`);
  missing.forEach((m) => console.warn(`  - ${m}`));
  process.exit(1);
}

console.log(`[MASTER-MOBILE-AZ : GO] Pipeline A-à-Z Cas 3 (Application Mobile Expo / PWA) 100% complet dans ${targetDir}`);
process.exit(0);
