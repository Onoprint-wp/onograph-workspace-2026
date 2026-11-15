#!/usr/bin/env node
/**
 * verify_design_system_probe.js - Verifie la presence et la conformite du Design System :
 * - Niveau 1 (FAIL immediat) : tokens.json present et JSON valide, 0 tiret U+2014 / U+2013
 *   dans tokens.json, .stitch/DESIGN.md et 02_CHARTE_GRAPHIQUE_ET_MOTION_2026.md.
 * - Niveau 2 (Audit CSS/UI post-SOP-03 : WARN par defaut, FAIL avec --strict-polish) :
 *   presence de tabular-nums, text-wrap: balance (ou text-balance), prefers-reduced-motion
 *   si animations actives, absence de selecteurs de cartes imbriquees (.card .card) et
 *   absence de transitions CPU globales (transition: all ou layout width/height/top/left/margin/padding).
 */
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const strictPolish = args.includes('--strict-polish');
const targetArg = args.find((a) => !a.startsWith('--')) || process.cwd();
const targetDir = path.resolve(targetArg);

const IGNORED_DIRS = new Set([
  '.git',
  'node_modules',
  '.next',
  'dist',
  'build',
  '.expo',
  '.vercel',
  'coverage',
  '_ARCHIVE_DEBUG',
  '_COFFRE_ACCES_HORS_GIT',
  '.agents',
  '.stitch',
  'docs',
  '07_LIVRABLES_CLIENT',
  '01_CADRAGE_ET_STACK'
]);

const STYLE_EXTS = new Set(['.css', '.scss']);
const UI_EXTS = new Set(['.css', '.scss', '.tsx', '.jsx', '.html']);

function collectUiFiles(dir, styleFiles, uiFiles) {
  if (!fs.existsSync(dir)) return;
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    if (IGNORED_DIRS.has(ent.name)) continue;
    const full = path.join(dir, ent.name);
    if (ent.isDirectory()) {
      collectUiFiles(full, styleFiles, uiFiles);
    } else {
      const ext = path.extname(ent.name).toLowerCase();
      if (STYLE_EXTS.has(ext)) styleFiles.push(full);
      if (UI_EXTS.has(ext)) uiFiles.push(full);
    }
  }
}

function runDesignProbe() {
  const report = {
    probe: 'verify_design_system_probe',
    targetDir,
    strictPolish,
    timestamp: new Date().toISOString(),
    checks: {
      hasTokensJson: false,
      hasValidJsonTokens: false,
      hasStitchDesignMd: false,
      hasCharteDocument: false,
      forbiddenDashCount: 0,
      uiFilesScanned: 0,
      hasTabularNums: null,
      hasTextWrapBalance: null,
      hasReducedMotionWhenAnimated: null,
      nestedCardSelectorsCount: 0,
      nonGpuTransitionCount: 0
    },
    warnings: [],
    failures: []
  };

  const tokensPath = path.join(targetDir, 'tokens.json');
  const stitchMdPath = path.join(targetDir, '.stitch', 'DESIGN.md');
  const chartePath = path.join(targetDir, '02_CHARTE_GRAPHIQUE_ET_MOTION_2026.md');
  const altChartePath = path.join(targetDir, '02_DIRECTIVES_DESIGN_ET_PRINT.md');

  report.checks.hasTokensJson = fs.existsSync(tokensPath);
  report.checks.hasStitchDesignMd = fs.existsSync(stitchMdPath);
  report.checks.hasCharteDocument = fs.existsSync(chartePath) || fs.existsSync(altChartePath);

  if (report.checks.hasTokensJson) {
    try {
      JSON.parse(fs.readFileSync(tokensPath, 'utf8'));
      report.checks.hasValidJsonTokens = true;
    } catch (e) {
      report.failures.push('Le fichier tokens.json contient une erreur de syntaxe JSON.');
    }
  } else {
    report.failures.push('Fichier tokens.json manquant a la racine du projet.');
  }

  for (const p of [tokensPath, stitchMdPath, chartePath, altChartePath]) {
    if (fs.existsSync(p)) {
      const content = fs.readFileSync(p, 'utf8');
      const dashCount = (content.match(/[\u2014\u2013]/g) || []).length;
      if (dashCount > 0) {
        report.checks.forbiddenDashCount += dashCount;
        report.failures.push(
          `${path.basename(p)} contient ${dashCount} tiret(s) long(s) interdit(s) (U+2014 / U+2013).`
        );
      }
    }
  }

  const styleFiles = [];
  const uiFiles = [];
  collectUiFiles(targetDir, styleFiles, uiFiles);
  report.checks.uiFilesScanned = uiFiles.length;

  if (uiFiles.length > 0) {
    const recordPolishIssue = (msg) => {
      if (strictPolish) {
        report.failures.push(msg);
      } else {
        report.warnings.push(msg);
      }
    };

    let combinedUi = '';
    for (const f of uiFiles) {
      combinedUi += '\n' + fs.readFileSync(f, 'utf8');
    }

    const hasTabular = /tabular-nums/.test(combinedUi);
    const hasBalance = /text-wrap\s*:\s*balance|\btext-balance\b/.test(combinedUi);
    const hasAnimations = /@keyframes\s+[A-Za-z0-9_-]+|\banimation\s*:|\banimate-/.test(combinedUi);
    const hasReducedMotion = /prefers-reduced-motion|\bmotion-reduce:/.test(combinedUi);

    report.checks.hasTabularNums = hasTabular;
    report.checks.hasTextWrapBalance = hasBalance;
    report.checks.hasReducedMotionWhenAnimated = !hasAnimations || hasReducedMotion;

    if (!hasTabular) {
      recordPolishIssue(
        'Polish UI : tabular-nums absent des feuilles CSS/composants (requis sur montants, KPIs et compteurs).'
      );
    }
    if (!hasBalance) {
      recordPolishIssue(
        'Polish UI (unslop #10) : text-wrap: balance (ou text-balance) absent pour eviter les mots orphelins dans les titres.'
      );
    }
    if (hasAnimations && !hasReducedMotion) {
      recordPolishIssue(
        'Accessibilite Motion : animations detectees sans garde-fou @media (prefers-reduced-motion: reduce).'
      );
    }

    for (const sf of styleFiles) {
      const css = fs.readFileSync(sf, 'utf8');
      const rel = path.relative(targetDir, sf).replace(/\\/g, '/');

      const nestedMatches =
        css.match(/\.[A-Za-z0-9_-]*card[A-Za-z0-9_-]*\s+\.[A-Za-z0-9_-]*card[A-Za-z0-9_-]*\s*\{/gi) || [];
      if (nestedMatches.length > 0) {
        report.checks.nestedCardSelectorsCount += nestedMatches.length;
        recordPolishIssue(
          `Polish UI (unslop #7) : ${nestedMatches.length} selecteur(s) de cartes imbriquees detecte(s) dans ${rel}.`
        );
      }

      const cpuTransMatches =
        css.match(/transition\s*:\s*([^;{}]*\b(?:all|width|height|top|left|margin|padding)\b[^;{}]*)/gi) || [];
      if (cpuTransMatches.length > 0) {
        report.checks.nonGpuTransitionCount += cpuTransMatches.length;
        recordPolishIssue(
          `Performance Motion : ${cpuTransMatches.length} transition(s) non-GPU (all ou layout CPU) dans ${rel} ; privilegier transform et opacity.`
        );
      }
    }
  }

  report.status =
    report.failures.length > 0
      ? 'FAIL'
      : report.warnings.length > 0
        ? 'PASS WITH WARNINGS'
        : 'PASS';

  console.log(JSON.stringify(report, null, 2));
  process.exit(report.failures.length === 0 ? 0 : 1);
}

runDesignProbe();
