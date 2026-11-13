#!/usr/bin/env node
/**
 * verify_mobile_build_probe.js - Vérifie que le build de /mobile-builder-pro est complet
 * avant de lancer /mobile-qa-auditor.
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());
const hasMobileManifest =
  fs.existsSync(path.join(targetDir, 'app.json')) ||
  fs.existsSync(path.join(targetDir, 'pubspec.yaml')) ||
  fs.existsSync(path.join(targetDir, 'manifest.json')) ||
  fs.existsSync(path.join(targetDir, 'public', 'manifest.json'));

const result = {
  probe: 'verify_mobile_build_probe',
  targetDir,
  hasMobileManifest,
  status: hasMobileManifest ? 'PASS' : 'FAIL'
};
console.log(JSON.stringify(result, null, 2));
process.exit(hasMobileManifest ? 0 : 1);
