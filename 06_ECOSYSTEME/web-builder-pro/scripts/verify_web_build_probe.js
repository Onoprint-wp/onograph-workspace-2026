#!/usr/bin/env node
/**
 * verify_web_build_probe.js - Vérifie que le build de /web-builder-pro est complet
 * avant de lancer /web-qa-auditor.
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());
const required = ['index.html', 'tokens.json', 'agents.txt'];
const missing = required.filter((f) => !fs.existsSync(path.join(targetDir, f)) && !fs.existsSync(path.join(targetDir, 'public', f)));

const result = {
  probe: 'verify_web_build_probe',
  targetDir,
  missingFiles: missing,
  status: missing.length === 0 ? 'PASS' : 'FAIL'
};
console.log(JSON.stringify(result, null, 2));
process.exit(missing.length === 0 ? 0 : 1);
