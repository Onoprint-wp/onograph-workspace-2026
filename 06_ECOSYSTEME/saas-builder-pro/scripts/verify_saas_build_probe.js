#!/usr/bin/env node
/**
 * verify_saas_build_probe.js - Vérifie que le build de /saas-builder-pro est complet
 * avant de lancer /saas-qa-auditor.
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());
const hasTokens = fs.existsSync(path.join(targetDir, 'tokens.json')) || fs.existsSync(path.join(targetDir, '.stitch', 'DESIGN.md'));

const result = {
  probe: 'verify_saas_build_probe',
  targetDir,
  hasTokensOrDesign: hasTokens,
  status: hasTokens ? 'PASS' : 'FAIL'
};
console.log(JSON.stringify(result, null, 2));
process.exit(hasTokens ? 0 : 1);
