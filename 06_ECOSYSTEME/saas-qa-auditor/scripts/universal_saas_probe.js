#!/usr/bin/env node
/**
 * universal_saas_probe.js (v2.0) — Sonde d'audit statique, sécurité & empreinte de purge (diff === 0)
 * pour toute Application Web SaaS, ERP ou POS (05_APPLICATIONS/).
 * Contrôle : Multi-Tenant (tenant_id/org_id), RBAC, secrets exposés,
 * absence de tirets IA (U+2014 === 0), résidus [TEST_QA] (diff === 0) et structure Back-Office.
 */
const fs = require('fs');
const path = require('path');

const targetDir = path.resolve(process.argv[2] || process.cwd());

function walkFiles(dir, extList = ['.ts', '.tsx', '.js', '.jsx', '.html', '.css', '.json', '.prisma', '.sql', '.md'], fileList = []) {
  if (!fs.existsSync(dir)) return fileList;
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    if (['node_modules', '.git', '.next', 'dist', 'build', 'coverage'].includes(entry.name)) continue;
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkFiles(fullPath, extList, fileList);
    } else if (extList.includes(path.extname(entry.name).toLowerCase())) {
      fileList.push(fullPath);
    }
  }
  return fileList;
}

function runSaasProbe() {
  const report = {
    probe: 'universal_saas_probe_v2',
    targetDir,
    timestamp: new Date().toISOString(),
    checks: {
      totalFilesScanned: 0,
      hasTenantIsolationPattern: false,
      hasRbacPattern: false,
      hasAuditLogPattern: false,
      hasTokensOrDesignSystem: false,
      hasTeamworkHandoff: false,
      emDashU2014Count: 0,
      testQaResiduesCount: 0,
      exposedSecretsCount: 0
    },
    emDashFiles: [],
    failures: []
  };

  report.checks.hasTokensOrDesignSystem =
    fs.existsSync(path.join(targetDir, 'tokens.json')) ||
    fs.existsSync(path.join(targetDir, '.stitch', 'DESIGN.md'));
  report.checks.hasTeamworkHandoff = fs.existsSync(path.join(targetDir, '.agents', 'teamwork', 'HANDOFF.md'));

  const files = walkFiles(targetDir);
  report.checks.totalFilesScanned = files.length;

  const secretRegex = /(sk_live_[0-9a-zA-Z]{10,}|service_role["']?\s*[:=]\s*["']eyJ[0-9a-zA-Z._-]+)/g;
  const tenantRegex = /\b(tenant_id|tenantId|org_id|organisationId|organizationId|entrepriseId)\b/;
  const rbacRegex = /\b(role|RBAC|sanitizeForRole|sanitizeDepenseForRole|hasPermission|requireRole)\b/i;
  const auditRegex = /\b(AuditEvent|audit_logs|auditLog|journalAudit|historique)\b/i;

  for (const file of files) {
    const content = fs.readFileSync(file, 'utf8');
    const rel = path.relative(targetDir, file);

    if (tenantRegex.test(content)) report.checks.hasTenantIsolationPattern = true;
    if (rbacRegex.test(content)) report.checks.hasRbacPattern = true;
    if (auditRegex.test(content)) report.checks.hasAuditLogPattern = true;

    const emCount = (content.match(/\u2014/g) || []).length;
    if (emCount > 0) {
      report.checks.emDashU2014Count += emCount;
      report.emDashFiles.push({ file: rel, count: emCount });
    }

    const qaCount = (content.match(/\[TEST_QA\]/g) || []).length;
    if (qaCount > 0 && !rel.includes('SKILL.md') && !rel.includes('template_rapport')) {
      report.checks.testQaResiduesCount += qaCount;
    }

    const secretMatches = content.match(secretRegex) || [];
    if (secretMatches.length > 0) {
      report.checks.exposedSecretsCount += secretMatches.length;
    }
  }

  if (!report.checks.hasTenantIsolationPattern) {
    report.failures.push('Aucune clé d\'isolation Multi-Tenant (tenant_id / org_id / organisationId) détectée.');
  }
  if (!report.checks.hasRbacPattern) {
    report.failures.push('Aucun mécanisme RBAC ou filtrage par rôle détecté.');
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

runSaasProbe();
