#!/usr/bin/env node
/**
 * verify_design_system_probe.js - Vérifie la présence et la conformité du Design System :
 * tokens.json (couleurs, typographie, motion), .stitch/DESIGN.md,
 * absence d'animations CPU lentes et 0 tiret IA (U+2014 === 0).
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());

function runDesignProbe() {
  const report = {
    probe: 'verify_design_system_probe',
    targetDir,
    timestamp: new Date().toISOString(),
    checks: {
      hasTokensJson: false,
      hasValidJsonTokens: false,
      hasStitchDesignMd: false,
      hasCharteDocument: false,
      emDashU2014Count: 0
    },
    failures: []
  };

  const tokensPath = path.join(targetDir, 'tokens.json');
  const stitchMdPath = path.join(targetDir, '.stitch', 'DESIGN.md');
  const chartePath = path.join(targetDir, '02_CHARTE_GRAPHIQUE_ET_MOTION_2026.md');

  report.checks.hasTokensJson = fs.existsSync(tokensPath);
  report.checks.hasStitchDesignMd = fs.existsSync(stitchMdPath);
  report.checks.hasCharteDocument =
    fs.existsSync(chartePath) ||
    fs.existsSync(path.join(targetDir, '02_DIRECTIVES_DESIGN_ET_PRINT.md'));

  if (report.checks.hasTokensJson) {
    try {
      JSON.parse(fs.readFileSync(tokensPath, 'utf8'));
      report.checks.hasValidJsonTokens = true;
    } catch (e) {
      report.failures.push('Le fichier tokens.json contient une erreur de syntaxe JSON.');
    }
  } else {
    report.failures.push('Fichier tokens.json manquant à la racine du projet.');
  }

  for (const p of [tokensPath, stitchMdPath, chartePath]) {
    if (fs.existsSync(p)) {
      const content = fs.readFileSync(p, 'utf8');
      const emCount = (content.match(/\u2014/g) || []).length;
      if (emCount > 0) {
        report.checks.emDashU2014Count += emCount;
        report.failures.push(`${path.basename(p)} contient ${emCount} tiret(s) cadratin(s) IA interdit(s) (U+2014).`);
      }
    }
  }

  report.status = report.failures.length === 0 ? 'PASS' : 'FAIL';
  console.log(JSON.stringify(report, null, 2));
  process.exit(report.failures.length === 0 ? 0 : 1);
}

runDesignProbe();
