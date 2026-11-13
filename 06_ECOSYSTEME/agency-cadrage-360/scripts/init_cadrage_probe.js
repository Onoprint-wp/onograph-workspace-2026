#!/usr/bin/env node
/**
 * init_cadrage_probe.js — Initialise et vérifie la gouvernance .agents/teamwork/
 * et le contrat pont HANDOFF.md (<= 150 lignes, 0 tiret IA U+2014).
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());
const verifyOnly = process.argv.includes('--verify');
const teamworkDir = path.join(targetDir, '.agents', 'teamwork');

function ensureTeamworkStructure() {
  if (!fs.existsSync(teamworkDir)) {
    fs.mkdirSync(teamworkDir, { recursive: true });
  }
  const files = {
    'BRIEFING.md': '# BRIEFING PROJET\n\n- Date : ' + new Date().toISOString() + '\n- Statut : INITIALISE\n',
    'DISPATCH.md': '# DISPATCH SOUS-AGENTS\n\n| Agent | Périmètre Exclusif | Statut |\n| :--- | :--- | :--- |\n',
    'progress.md': '# JOURNAL DE PROGRESSION INTER-AGENTS\n\n- [' + new Date().toISOString() + '] Porte 0 initialisée.\n'
  };
  for (const [name, content] of Object.entries(files)) {
    const filePath = path.join(teamworkDir, name);
    if (!fs.existsSync(filePath)) {
      fs.writeFileSync(filePath, content, 'utf8');
    }
  }
  const handoffPath = path.join(teamworkDir, 'HANDOFF.md');
  const templatePath = path.join(__dirname, '..', 'resources', 'template_handoff_150.md');
  if (!fs.existsSync(handoffPath) && fs.existsSync(templatePath)) {
    fs.copyFileSync(templatePath, handoffPath);
  }
}

function auditCadrage() {
  const report = {
    targetDir,
    timestamp: new Date().toISOString(),
    checks: {},
    errors: []
  };

  const handoffPath = path.join(teamworkDir, 'HANDOFF.md');
  if (!fs.existsSync(handoffPath)) {
    report.errors.push('Fichier .agents/teamwork/HANDOFF.md manquant.');
  } else {
    const content = fs.readFileSync(handoffPath, 'utf8');
    const lines = content.split(/\r?\n/).length;
    const emDashes = (content.match(/\u2014/g) || []).length;
    report.checks.handoffLines = lines;
    report.checks.handoffEmDashes = emDashes;
    if (lines > 150) {
      report.errors.push(`HANDOFF.md dépasse la limite de 150 lignes (${lines} lignes).`);
    }
    if (emDashes > 0) {
      report.errors.push(`HANDOFF.md contient ${emDashes} tiret(s) cadratin(s) IA interdit(s) (U+2014).`);
    }
  }

  report.status = report.errors.length === 0 ? 'PASS' : 'FAIL';
  console.log(JSON.stringify(report, null, 2));
  process.exit(report.errors.length === 0 ? 0 : 1);
}

if (!verifyOnly) {
  ensureTeamworkStructure();
}
auditCadrage();
