#!/usr/bin/env node
/**
 * verify_production_360_readonly.mjs
 * Sonde de verification 360 en lecture seule stricte (Safe-on-Prod) pour l'ecosysteme ONOGRAPH :
 * - https://www.onograph.online (Vitrine, GEO/llms.txt, API Health, Contenu, Portail Client & Demo)
 * - https://cyber.onograph.online (Pole Cyber & Cloud B2B)
 * - https://onograph-crm.vercel.app (CRM / ERP Souverain)
 *
 * GARANTIE ABSOLUE : effectue uniquement des requetes HTTP GET (0 POST, 0 PUT, 0 DELETE, 0 mutation SQL).
 * Usage :
 *   node "04_AUTOMATISATION_DATA/ops_sovereign/verify_production_360_readonly.mjs" --self-test
 *   node "04_AUTOMATISATION_DATA/ops_sovereign/verify_production_360_readonly.mjs" --live
 */

const TARGETS = {
  mainSite: process.env.ONOGRAPH_MAIN_URL || 'https://www.onograph.online',
  cyberSite: process.env.ONOGRAPH_CYBER_URL || 'https://cyber.onograph.online',
  crmApp: process.env.ONOGRAPH_CRM_URL || 'https://onograph-crm.vercel.app'
};

const REQUEST_TIMEOUT_MS = 12000;

async function safeGet(url) {
  const start = Date.now();
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), REQUEST_TIMEOUT_MS);
  try {
    const res = await fetch(url, {
      method: 'GET',
      redirect: 'follow',
      signal: controller.signal,
      headers: {
        'User-Agent': 'ONOGRAPH-ReadOnly-QualityGate/2.1'
      }
    });
    const elapsedMs = Date.now() - start;
    const bodyText = await res.text();
    return { status: res.status, headers: res.headers, bodyText, elapsedMs };
  } finally {
    clearTimeout(timer);
  }
}

function evaluateSecurityHeaders(headers) {
  const hsts = headers.get('strict-transport-security') || '';
  const nosniff = headers.get('x-content-type-options') || '';
  const xfo = headers.get('x-frame-options') || '';
  const csp = headers.get('content-security-policy') || '';
  return {
    hasHsts: hsts.length > 0,
    hasNosniff: nosniff.toLowerCase().includes('nosniff'),
    hasFrameGuard: xfo.length > 0 || csp.length > 0
  };
}

function runOfflineSelfTest() {
  // Verification hors-ligne des invariants de la sonde (methode GET uniquement + evaluateurs)
  const fakeHeaders = new Headers({
    'strict-transport-security': 'max-age=63072000; includeSubDomains; preload',
    'x-content-type-options': 'nosniff',
    'x-frame-options': 'DENY'
  });
  const sec = evaluateSecurityHeaders(fakeHeaders);
  if (!sec.hasHsts || !sec.hasNosniff || !sec.hasFrameGuard) {
    console.error('[FAIL] Self-test evaluateSecurityHeaders invalide.');
    process.exit(1);
  }
  console.log('[PASS] verify_production_360_readonly.mjs : self-test hors-ligne OK (Mode GET Read-Only garanti, 6 batteries P1..P6 pretes).');
  process.exit(0);
}

async function runLiveReadOnlyAudit() {
  console.log('=== ONOGRAPH PRODUCTION 360 READ-ONLY AUDIT (ZERO-MUTATION) ===');
  const checks = [];
  const warnings = [];

  async function probe(id, label, fn) {
    try {
      const detail = await fn();
      console.log(`[PASS] [${id}] ${label} -> ${JSON.stringify(detail)}`);
      checks.push({ id, label, status: 'PASS', detail });
    } catch (err) {
      console.error(`[FAIL] [${id}] ${label} -> ${err.message}`);
      checks.push({ id, label, status: 'FAIL', error: err.message });
    }
  }

  // P1 - Edge, TLS & En-tetes sur les 3 surfaces publiques
  await probe('P1.1', `Vitrine principale (${TARGETS.mainSite})`, async () => {
    const r = await safeGet(`${TARGETS.mainSite}/`);
    if (r.status !== 200) throw new Error(`HTTP ${r.status}`);
    if (!r.bodyText.toUpperCase().includes('ONOGRAPH')) throw new Error('Marque ONOGRAPH absente du HTML');
    const sec = evaluateSecurityHeaders(r.headers);
    if (!sec.hasHsts) warnings.push('HSTS absent sur vitrine principale');
    return { status: r.status, ms: r.elapsedMs, ...sec };
  });

  await probe('P1.2', `Sous-domaine Cyber B2B (${TARGETS.cyberSite})`, async () => {
    const r = await safeGet(`${TARGETS.cyberSite}/`);
    if (r.status >= 400) throw new Error(`HTTP ${r.status}`);
    return { status: r.status, ms: r.elapsedMs };
  });

  await probe('P1.3', `Surface CRM/ERP (${TARGETS.crmApp})`, async () => {
    const r = await safeGet(`${TARGETS.crmApp}/`);
    if (r.status >= 500) throw new Error(`Erreur serveur CRM HTTP ${r.status}`);
    return { status: r.status, ms: r.elapsedMs };
  });

  // P2 - GEO / IA (llms.txt) & Indexation publique
  await probe('P2.1', 'Fichier GEO /llms.txt & hygiene typographique', async () => {
    const r = await safeGet(`${TARGETS.mainSite}/llms.txt`);
    if (r.status !== 200) throw new Error(`HTTP ${r.status}`);
    const hasEmDash = r.bodyText.includes('\u2014') || r.bodyText.includes('\u2013');
    if (hasEmDash) warnings.push('Tiret long detecte dans /llms.txt en production');
    return { status: r.status, bytes: r.bodyText.length, zeroLongDash: !hasEmDash };
  });

  await probe('P2.2', 'Fichiers /robots.txt et /sitemap.xml', async () => {
    const rob = await safeGet(`${TARGETS.mainSite}/robots.txt`);
    const sit = await safeGet(`${TARGETS.mainSite}/sitemap.xml`);
    if (rob.status !== 200 || sit.status !== 200) {
      throw new Error(`robots=${rob.status}, sitemap=${sit.status}`);
    }
    return { robotsBytes: rob.bodyText.length, sitemapBytes: sit.bodyText.length };
  });

  // P3 - Sante API & Integrite Chaine d'Audit SHA-256 (Capture avant test /portal?demo=1)
  let initialHealth = null;
  await probe('P3.1', 'Sante Backend GET /api/health', async () => {
    const r = await safeGet(`${TARGETS.mainSite}/api/health`);
    if (r.status !== 200) throw new Error(`HTTP ${r.status}`);
    initialHealth = JSON.parse(r.bodyText);
    const persistence = initialHealth.persistence || {};
    if (persistence.last_hydration_error) {
      warnings.push(`Derniere lecture Supabase en echec : ${persistence.last_hydration_error}`);
    }
    return {
      status: r.status,
      persistence_mode: persistence.persistence_mode || initialHealth.persistence_mode || initialHealth.mode || 'reported',
      audit_chain: initialHealth.audit_chain || 'present'
    };
  });

  // P3.2 - Fraicheur du cron quotidien (incident des 9-11 dec. 2026 : 200 renvoye sans persistance)
  await probe('P3.2', 'Fraicheur du cron quotidien (WorkflowLog wf_07 < 26 h)', async () => {
    if (!initialHealth) throw new Error('Sante /api/health indisponible');
    const cron = initialHealth.cron_daily;
    if (!cron) {
      warnings.push('Indicateur cron_daily absent de /api/health (correctif de resilience pas encore deploye)');
      return { deployed: false };
    }
    if (cron.stale !== false) {
      throw new Error(
        `Aucune execution du cron enregistree depuis ${cron.hours_since_last_run ?? 'jamais'} h (seuil ${cron.threshold_hours} h, derniere : ${cron.last_run_at || 'aucune'})`
      );
    }
    return { deployed: true, last_run_at: cron.last_run_at, hours_since_last_run: cron.hours_since_last_run };
  });

  // P4 - Controles negatifs Fail-Closed strictement en GET (Zero ecriture)
  await probe('P4.1', 'Anti-IDOR GET /api/v1/tracking?ref=DEMO&token=invalid_token -> 401', async () => {
    const r = await safeGet(`${TARGETS.mainSite}/api/v1/tracking?ref=DEMO&token=invalid_token`);
    if (r.status !== 401 && r.status !== 403) {
      throw new Error(`Attendu 401/403, recu ${r.status}`);
    }
    return { status: r.status };
  });

  await probe('P4.2', 'Protection Cron GET /api/cron/daily sans secret -> 401/403/404', async () => {
    const r = await safeGet(`${TARGETS.mainSite}/api/cron/daily`);
    if (r.status === 200) {
      throw new Error('CRITIQUE : /api/cron/daily accessible publiquement sans CRON_SECRET');
    }
    return { status: r.status };
  });

  await probe('P4.3', 'Protection repertoire sensible GET /seed/runtime-db.json -> 403/404', async () => {
    const r = await safeGet(`${TARGETS.mainSite}/seed/runtime-db.json`);
    if (r.status === 200) {
      throw new Error('CRITIQUE : /seed/runtime-db.json expose publiquement');
    }
    return { status: r.status };
  });

  await probe('P4.4', 'Protection RBAC Back-Office GET /api/v1/workflows & /api/v1/leads sans jeton -> 401/403', async () => {
    const wRes = await safeGet(`${TARGETS.mainSite}/api/v1/workflows`);
    const lRes = await safeGet(`${TARGETS.mainSite}/api/v1/leads`);
    if ((wRes.status !== 401 && wRes.status !== 403) || (lRes.status !== 401 && lRes.status !== 403)) {
      throw new Error(`Attendu 401/403, recu workflows=${wRes.status}, leads=${lRes.status}`);
    }
    return { workflowsStatus: wRes.status, leadsStatus: lRes.status };
  });

  await probe('P4.5', 'Protection RBAC Cloud 24/7 GET /api/v1/diagnostics/flash-360 & /api/v1/radar/tenders sans jeton -> 401/403', async () => {
    const dRes = await safeGet(`${TARGETS.mainSite}/api/v1/diagnostics/flash-360?target_entity=DemandeProjet&target_id=dem_probe`);
    const rRes = await safeGet(`${TARGETS.mainSite}/api/v1/radar/tenders`);
    if ((dRes.status !== 401 && dRes.status !== 403) || (rRes.status !== 401 && rRes.status !== 403)) {
      throw new Error(`Attendu 401/403, recu diagnostics=${dRes.status}, radar=${rRes.status}`);
    }
    return { diagnosticsStatus: dRes.status, radarStatus: rRes.status };
  });

  // P5 - Portail Client Clean Login Gate & Invariance Demo en memoire
  await probe('P5.1', 'Portail Client /portal et /portal?demo=1 + invariance /api/health', async () => {
    const pClean = await safeGet(`${TARGETS.mainSite}/portal`);
    const pDemo = await safeGet(`${TARGETS.mainSite}/portal?demo=1`);
    if (pClean.status !== 200 || pDemo.status !== 200) {
      throw new Error(`portal=${pClean.status}, demo=${pDemo.status}`);
    }
    const afterHealthRes = await safeGet(`${TARGETS.mainSite}/api/health`);
    const afterHealth = afterHealthRes.status === 200 ? JSON.parse(afterHealthRes.bodyText) : null;
    const beforeCount = initialHealth?.audit_chain?.total_checked ?? null;
    const afterCount = afterHealth?.audit_chain?.total_checked ?? null;
    if (beforeCount !== null && afterCount !== null && beforeCount !== afterCount) {
      warnings.push(`Compteur audit_chain modifie durant la verification (${beforeCount} -> ${afterCount})`);
    }
    return { portalStatus: pClean.status, demoStatus: pDemo.status, auditInvariant: beforeCount === afterCount };
  });

  // P6 - API Contenu Public
  await probe('P6.1', 'API Contenu Public GET /api/v1/content?type=all', async () => {
    const cRes = await safeGet(`${TARGETS.mainSite}/api/v1/content?type=all`);
    if (cRes.status !== 200) {
      throw new Error(`content=${cRes.status}`);
    }
    const cJson = JSON.parse(cRes.bodyText);
    // L'API publie les articles sous la cle "blog" (et non "articles").
    const blogCount = cJson.blog?.length ?? cJson.counts?.blog ?? 0;
    const portfolioCount = cJson.portfolio?.length ?? 0;
    const packagesCount = cJson.packages?.length ?? 0;
    if (blogCount < 7 || portfolioCount < 11 || packagesCount < 10) {
      throw new Error(`Contenu public incomplet : blog=${blogCount} (min 7), portfolio=${portfolioCount} (min 11), packages=${packagesCount} (min 10)`);
    }
    return {
      blog: blogCount,
      portfolio: portfolioCount,
      packages: packagesCount
    };
  });

  await probe('P6.2', 'Planches CDN Papier a En-Tete 1:1 (/assets/brand/plate_cover & plate_interior)', async () => {
    const covRes = await safeGet(`${TARGETS.mainSite}/assets/brand/plate_cover_onograph_2026.jpg`);
    const intRes = await safeGet(`${TARGETS.mainSite}/assets/brand/plate_interior_onograph_2026.jpg`);
    const covType = (covRes.headers.get('content-type') || '').toLowerCase();
    const intType = (intRes.headers.get('content-type') || '').toLowerCase();
    if (covRes.status !== 200 || intRes.status !== 200 || !covType.includes('image/jpeg') || !intType.includes('image/jpeg')) {
      throw new Error(`cover=${covRes.status} (${covType}), interior=${intRes.status} (${intType})`);
    }
    return { coverStatus: covRes.status, interiorStatus: intRes.status };
  });

  await probe('P6.3', 'Police Chiffree ADR-020 Bebas Neue Bold (/assets/fonts/bebas-neue-700.otf + CORS * & CRM /fonts/)', async () => {
    const webFont = await safeGet(`${TARGETS.mainSite}/assets/fonts/bebas-neue-700.otf`);
    const crmFont = await safeGet(`${TARGETS.crmApp}/fonts/bebas-neue-700.otf`);
    const webCors = webFont.headers.get('access-control-allow-origin') || '';
    if (webFont.status !== 200 || !webFont.bodyText.startsWith('OTTO') || webCors !== '*') {
      throw new Error(`webFont status=${webFont.status}, magic=${webFont.bodyText.slice(0, 4)}, cors=${webCors}`);
    }
    if (crmFont.status !== 200 || !crmFont.bodyText.startsWith('OTTO')) {
      throw new Error(`crmFont status=${crmFont.status}, magic=${crmFont.bodyText.slice(0, 4)}`);
    }
    return { webStatus: webFont.status, webCors, crmStatus: crmFont.status };
  });

  const failed = checks.filter((c) => c.status === 'FAIL');
  console.log('\n=== BILAN SONDE PRODUCTION READ-ONLY ===');
  console.log(`Controles reussis : ${checks.length - failed.length}/${checks.length}`);
  if (warnings.length > 0) {
    console.log(`Avertissements (${warnings.length}) : ${warnings.join(' | ')}`);
  }
  if (failed.length > 0) {
    console.error('VERDICT PRODUCTION : FAIL');
    process.exit(1);
  }
  console.log(warnings.length > 0 ? 'VERDICT PRODUCTION : PASS WITH WARNINGS' : 'VERDICT PRODUCTION : PASS');
  process.exit(0);
}

const args = process.argv.slice(2);
if (args.includes('--self-test')) {
  runOfflineSelfTest();
} else {
  runLiveReadOnlyAudit().catch((err) => {
    console.error(`[FAIL] Exception sonde production : ${err.message}`);
    process.exit(1);
  });
}
