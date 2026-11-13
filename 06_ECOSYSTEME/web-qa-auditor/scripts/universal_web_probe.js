#!/usr/bin/env node
/**
 * universal_web_probe.js (v2.0) — Sonde statique & empreinte de purge (diff === 0)
 * pour tout projet Site Web / Landing Page (01_SITES_WEB/).
 * Contrôle : HTML/SEO, Schema.org, GEO IA (agents.txt), tokens.json,
 * absence de tirets IA (U+2014 === 0), absence de secrets et résidus [TEST_QA].
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());

function walkFiles(dir, extList = ['.html', '.css', '.js', '.json', '.md', '.txt'], fileList = []) {
  if (!fs.existsSync(dir)) return fileList;
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    if (['node_modules', '.git', '.next', 'dist', 'build'].includes(entry.name)) continue;
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkFiles(fullPath, extList, fileList);
    } else if (extList.includes(path.extname(entry.name).toLowerCase())) {
      fileList.push(fullPath);
    }
  }
  return fileList;
}

function runWebProbe() {
  const report = {
    probe: 'universal_web_probe_v2',
    targetDir,
    timestamp: new Date().toISOString(),
    checks: {
      hasIndexHtml: false,
      hasTokensJson: false,
      hasAgentsTxt: false,
      hasStitchDesigns: false,
      h1Count: 0,
      hasMetaDescription: false,
      hasOpenGraph: false,
      hasSchemaOrgJsonLd: false,
      hasWhatsAppLink: false,
      emDashU2014Count: 0,
      testQaResiduesCount: 0,
      exposedSecretsCount: 0
    },
    emDashFiles: [],
    failures: []
  };

  const indexHtmlPath = path.join(targetDir, 'index.html');
  report.checks.hasIndexHtml = fs.existsSync(indexHtmlPath);
  report.checks.hasTokensJson = fs.existsSync(path.join(targetDir, 'tokens.json'));
  report.checks.hasAgentsTxt =
    fs.existsSync(path.join(targetDir, 'agents.txt')) ||
    fs.existsSync(path.join(targetDir, 'public', 'agents.txt')) ||
    fs.existsSync(path.join(targetDir, 'llms.txt'));
  report.checks.hasStitchDesigns = fs.existsSync(path.join(targetDir, '.stitch'));

  if (report.checks.hasIndexHtml) {
    const html = fs.readFileSync(indexHtmlPath, 'utf8');
    const h1Matches = html.match(/<h1[\s>]/gi) || [];
    report.checks.h1Count = h1Matches.length;
    report.checks.hasMetaDescription = /<meta\s+name=["']description["']/i.test(html);
    report.checks.hasOpenGraph = /<meta\s+property=["']og:title["']/i.test(html) && /<meta\s+property=["']og:image["']/i.test(html);
    report.checks.hasSchemaOrgJsonLd = /application\/ld\+json/i.test(html);
    report.checks.hasWhatsAppLink = /wa\.me\/|api\.whatsapp\.com/i.test(html);

    if (report.checks.h1Count !== 1) {
      report.failures.push(`index.html doit contenir exactement 1 balise <h1> (trouvé : ${report.checks.h1Count}).`);
    }
    if (!report.checks.hasMetaDescription) {
      report.failures.push('Balise <meta name="description"> manquante dans index.html.');
    }
    if (!report.checks.hasSchemaOrgJsonLd) {
      report.failures.push('Données structurées Schema.org (application/ld+json) manquantes.');
    }
  } else {
    report.failures.push('Fichier index.html introuvable à la racine du projet.');
  }

  if (!report.checks.hasAgentsTxt) {
    report.failures.push('Fichier GEO IA agents.txt (ou llms.txt) manquant à la racine.');
  }

  const allFiles = walkFiles(targetDir);
  const secretRegex = /(sk_live_[0-9a-zA-Z]{10,}|service_role["']?\s*[:=]\s*["']eyJ[0-9a-zA-Z._-]+)/g;

  for (const file of allFiles) {
    const content = fs.readFileSync(file, 'utf8');
    const rel = path.relative(targetDir, file);

    const emCount = (content.match(/\u2014/g) || []).length;
    if (emCount > 0) {
      report.checks.emDashU2014Count += emCount;
      report.emDashFiles.push({ file: rel, count: emCount });
    }

    const qaCount = (content.match(/\[TEST_QA\]/g) || []).length;
    if (qaCount > 0) {
      report.checks.testQaResiduesCount += qaCount;
    }

    const secretMatches = content.match(secretRegex) || [];
    if (secretMatches.length > 0) {
      report.checks.exposedSecretsCount += secretMatches.length;
    }
  }

  if (report.checks.emDashU2014Count > 0) {
    report.failures.push(`Présence de ${report.checks.emDashU2014Count} tiret(s) cadratin(s) IA interdit(s) (U+2014).`);
  }
  if (report.checks.testQaResiduesCount > 0) {
    report.failures.push(`Purge incomplète (diff !== 0) : ${report.checks.testQaResiduesCount} résidu(s) [TEST_QA] détecté(s).`);
  }
  if (report.checks.exposedSecretsCount > 0) {
    report.failures.push(`ALERTE SÉCURITÉ : ${report.checks.exposedSecretsCount} clé(s) secrète(s) exposée(s).`);
  }

  report.status = report.failures.length === 0 ? 'PASS' : 'FAIL';
  console.log(JSON.stringify(report, null, 2));
  process.exit(report.failures.length === 0 ? 0 : 1);
}

runWebProbe();
