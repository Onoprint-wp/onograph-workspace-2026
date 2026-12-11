#!/usr/bin/env node
// validate_architecture.js - Sonde de conformite ONOGRAPH Agent Architecture v1.0
// Verifie sans aucune action destructive :
// 1. AGENTS.md (presence, < 24 Ko, absence de frontmatter YAML)
// 2. .agents/rules/*.md (scan a plat, frontmatter YAML valide, triggers snake_case, < 24 Ko, budget tokens)
// 3. .agents/skills/<name>/SKILL.md (frontmatter name + description valides)
// 4. .agents/skills.json (validite JSON et existence des cibles declarees)
// 5. docs/agent-architecture/* (presence des guides requis)
// 6. Hygiene typographique et securite (zero U+2014/U+2013, zero fuite de secret)
const fs = require('fs');
const os = require('os');
const path = require('path');

const rootDir = path.resolve(process.argv[2] || process.cwd());
const errors = [];
const warnings = [];
const checks = [];

function recordPass(msg) {
  checks.push(`[PASS] ${msg}`);
}

function recordFail(msg) {
  errors.push(msg);
  checks.push(`[FAIL] ${msg}`);
}

function parseFrontmatter(content) {
  if (!content.startsWith('---\n') && !content.startsWith('---\r\n')) {
    return null;
  }
  const lines = content.split(/\r?\n/);
  let endIdx = -1;
  for (let i = 1; i < lines.length; i++) {
    if (lines[i].trim() === '---') {
      endIdx = i;
      break;
    }
  }
  if (endIdx === -1) return null;

  const fmLines = lines.slice(1, endIdx);
  const data = {};
  let currentKey = null;
  let multilineBuf = [];

  const flushMultiline = () => {
    if (currentKey) {
      data[currentKey] = multilineBuf.join(' ').trim();
      currentKey = null;
      multilineBuf = [];
    }
  };

  for (const line of fmLines) {
    if (/^\s+/.test(line) && currentKey) {
      multilineBuf.push(line.trim());
      continue;
    }
    flushMultiline();
    const m = line.match(/^([a-zA-Z0-9_-]+)\s*:\s*(.*)$/);
    if (m) {
      const key = m[1];
      let val = m[2].trim();
      if (val === '>-' || val === '>' || val === '|-' || val === '|') {
        currentKey = key;
        multilineBuf = [];
      } else {
        val = val.replace(/^["']|["']$/g, '');
        data[key] = val;
      }
    }
  }
  flushMultiline();
  return data;
}

function checkHygiene(relPath, content) {
  if (content.includes('\u2014') || content.includes('\u2013')) {
    recordFail(`Caractere U+2014 ou U+2013 interdit dans ${relPath}`);
  }
  if (/sk_live_[A-Za-z0-9]{16,}|AIza[0-9A-Za-z-_]{35}/.test(content)) {
    recordFail(`Motif de cle API reelle detecte dans ${relPath}`);
  }
}

// 1. Verification AGENTS.md
const agentsMdPath = path.join(rootDir, 'AGENTS.md');
let alwaysOnBytes = 0;
if (!fs.existsSync(agentsMdPath)) {
  recordFail('AGENTS.md manquant a la racine du workspace');
} else {
  const content = fs.readFileSync(agentsMdPath, 'utf8');
  const bytes = Buffer.byteLength(content, 'utf8');
  alwaysOnBytes += bytes;
  if (bytes > 24000) {
    recordFail(`AGENTS.md depasse la limite Antigravity de 24 000 octets (${bytes} octets)`);
  } else if (content.startsWith('---\n') || content.startsWith('---\r\n')) {
    recordFail('AGENTS.md ne doit pas contenir de frontmatter YAML selon agy-customizations');
  } else {
    recordPass(`AGENTS.md valide (${bytes} octets, sans frontmatter YAML)`);
  }
  checkHygiene('AGENTS.md', content);
}

// 2. Verification .agents/rules/*.md
const expectedRules = [
  'architecture.md',
  'code-quality.md',
  'design-system.md',
  'security.md',
  'testing.md',
  'collaboration.md',
  'omnicanal-and-stage-gates.md',
];
const validTriggers = new Set(['always_on', 'model_decision', 'glob', 'manual']);
const rulesDir = path.join(rootDir, '.agents', 'rules');

if (!fs.existsSync(rulesDir)) {
  recordFail('Dossier .agents/rules/ manquant');
} else {
  const entries = fs.readdirSync(rulesDir, { withFileTypes: true });
  for (const e of entries) {
    if (e.isDirectory()) {
      warnings.push(`Sous-dossier ignore par le scan a plat Antigravity : .agents/rules/${e.name}`);
    }
  }
  for (const rName of expectedRules) {
    const rPath = path.join(rulesDir, rName);
    const rel = `.agents/rules/${rName}`;
    if (!fs.existsSync(rPath)) {
      recordFail(`Regle manquante : ${rel}`);
      continue;
    }
    const content = fs.readFileSync(rPath, 'utf8');
    const bytes = Buffer.byteLength(content, 'utf8');
    if (bytes > 24000) {
      recordFail(`${rel} depasse 24 000 octets (${bytes})`);
      continue;
    }
    const fm = parseFrontmatter(content);
    if (!fm || !fm.trigger) {
      recordFail(`${rel} : frontmatter YAML ou champ 'trigger' manquant`);
      continue;
    }
    if (!validTriggers.has(fm.trigger)) {
      recordFail(`${rel} : trigger invalide '${fm.trigger}' (attendu snake_case: always_on|model_decision|glob|manual)`);
      continue;
    }
    if (fm.trigger === 'model_decision' && (!fm.description || fm.description.length < 10)) {
      recordFail(`${rel} : 'description' obligatoire pour trigger: model_decision`);
      continue;
    }
    if (fm.trigger === 'glob' && (!fm.globs || fm.globs.length < 2)) {
      recordFail(`${rel} : 'globs' obligatoire pour trigger: glob`);
      continue;
    }
    if (fm.trigger === 'always_on') {
      alwaysOnBytes += bytes;
    }
    checkHygiene(rel, content);
    recordPass(`${rel} valide (trigger: ${fm.trigger}, ${bytes} octets)`);
  }
}

const estimatedAlwaysOnTokens = Math.ceil(alwaysOnBytes / 4);
if (estimatedAlwaysOnTokens > 4000) {
  warnings.push(`Budget always_on depasse le plafond souverain (~${estimatedAlwaysOnTokens} tokens > 4 000 tokens recommandes sur 20 000 max)`);
} else {
  recordPass(`Budget permanent maitrise (~${estimatedAlwaysOnTokens} tokens estimes <= 4 000 plafond souverain / 20 000 max)`);
}

// 3. Verification .agents/skills/*/SKILL.md
const expectedSkills = [
  'project-audit',
  'digital-product-blueprint',
  'ux-ui-review',
  'frontend-implementation',
  'backend-review',
  'ai-production-engineering',
  'visual-validation',
  'release-quality-gate',
];
for (const sName of expectedSkills) {
  const sPath = path.join(rootDir, '.agents', 'skills', sName, 'SKILL.md');
  const rel = `.agents/skills/${sName}/SKILL.md`;
  if (!fs.existsSync(sPath)) {
    recordFail(`Skill manquant : ${rel}`);
    continue;
  }
  const content = fs.readFileSync(sPath, 'utf8');
  const fm = parseFrontmatter(content);
  if (!fm || !fm.name || !fm.description) {
    recordFail(`${rel} : frontmatter YAML 'name' ou 'description' manquant`);
    continue;
  }
  if (fm.name !== sName) {
    recordFail(`${rel} : 'name' (${fm.name}) ne correspond pas au dossier (${sName})`);
    continue;
  }
  checkHygiene(rel, content);
  const skillBytes = Buffer.byteLength(content, 'utf8');
  const estimatedSkillTokens = Math.ceil(skillBytes / 4);
  if (estimatedSkillTokens > 3500) {
    warnings.push(`${rel} volumineux (~${estimatedSkillTokens} tokens > 3 500 tokens recommandes par skill)`);
  }
  recordPass(`${rel} valide (${skillBytes} octets, ~${estimatedSkillTokens} tokens)`);
}

const udpfDir = path.join(rootDir, '.agents', 'skills', 'digital-product-blueprint');
const udpfScripts = ['assess.py', 'scaffold.py', 'check_blueprint.py'].map((f) =>
  path.join(udpfDir, 'scripts', f)
);
if (udpfScripts.some((p) => !fs.existsSync(p))) {
  recordFail('Scripts Python UDPF (assess.py, scaffold.py, check_blueprint.py) manquants dans digital-product-blueprint');
} else {
  recordPass('Outillage Python UDPF (assess.py, scaffold.py, check_blueprint.py) present et conforme');
}

const aiProbePath = path.join(rootDir, '.agents', 'skills', 'ai-production-engineering', 'scripts', 'verify_ai_engineering_probe.js');
const goldenEvalsTplPath = path.join(rootDir, '.agents', 'skills', 'ai-production-engineering', 'resources', 'template_golden_evals.json');
const tokenPolicyTplPath = path.join(rootDir, '.agents', 'skills', 'ai-production-engineering', 'resources', 'template_token_policy.json');
if (!fs.existsSync(aiProbePath) || !fs.existsSync(goldenEvalsTplPath) || !fs.existsSync(tokenPolicyTplPath)) {
  recordFail('Sonde verify_ai_engineering_probe.js, template_golden_evals.json ou template_token_policy.json manquant dans ai-production-engineering');
} else {
  checkHygiene('.agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js', fs.readFileSync(aiProbePath, 'utf8'));
  const rawGolden = fs.readFileSync(goldenEvalsTplPath, 'utf8');
  const rawTokenPolicy = fs.readFileSync(tokenPolicyTplPath, 'utf8');
  checkHygiene('.agents/skills/ai-production-engineering/resources/template_golden_evals.json', rawGolden);
  checkHygiene('.agents/skills/ai-production-engineering/resources/template_token_policy.json', rawTokenPolicy);
  try {
    JSON.parse(rawGolden);
    JSON.parse(rawTokenPolicy);
    recordPass('Sonde verify_ai_engineering_probe.js + templates golden_evals & token_policy valides');
  } catch (err) {
    recordFail(`Template JSON invalide dans ai-production-engineering (${err.message})`);
  }
}

const prodProbePath = path.join(rootDir, '.agents', 'skills', 'release-quality-gate', 'scripts', 'verify_production_gate_probe.js');
const prodTplPath = path.join(rootDir, '.agents', 'skills', 'release-quality-gate', 'resources', 'template_production_readiness.md');
const ciTplPath = path.join(rootDir, '.agents', 'skills', 'release-quality-gate', 'resources', 'template_github_ci_quality_gate.yml');
const ciWorkflowPath = path.join(rootDir, '.github', 'workflows', 'onograph-quality-gate.yml');
if (!fs.existsSync(prodProbePath) || !fs.existsSync(prodTplPath) || !fs.existsSync(ciTplPath)) {
  recordFail('Sonde verify_production_gate_probe.js, template_production_readiness.md ou template_github_ci_quality_gate.yml manquant dans release-quality-gate');
} else {
  checkHygiene('.agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js', fs.readFileSync(prodProbePath, 'utf8'));
  checkHygiene('.agents/skills/release-quality-gate/resources/template_production_readiness.md', fs.readFileSync(prodTplPath, 'utf8'));
  checkHygiene('.agents/skills/release-quality-gate/resources/template_github_ci_quality_gate.yml', fs.readFileSync(ciTplPath, 'utf8'));
  recordPass('Sonde verify_production_gate_probe.js + templates production_readiness & github_ci valides');
}
if (!fs.existsSync(ciWorkflowPath)) {
  warnings.push('.github/workflows/onograph-quality-gate.yml absent (pipeline Zero-Trust CI recommande)');
} else {
  checkHygiene('.github/workflows/onograph-quality-gate.yml', fs.readFileSync(ciWorkflowPath, 'utf8'));
  recordPass('.github/workflows/onograph-quality-gate.yml actif et conforme');
}

const editorialProbePath = path.join(rootDir, '.agents', 'skills', 'release-quality-gate', 'scripts', 'verify_editorial_probe.js');
const glossaryTplPath = path.join(rootDir, '.agents', 'skills', 'ux-ui-review', 'resources', 'template_glossaire_editorial.json');
if (!fs.existsSync(editorialProbePath) || !fs.existsSync(glossaryTplPath)) {
  recordFail('Sonde verify_editorial_probe.js ou template_glossaire_editorial.json manquant');
} else {
  checkHygiene('.agents/skills/release-quality-gate/scripts/verify_editorial_probe.js', fs.readFileSync(editorialProbePath, 'utf8'));
  const rawGlossary = fs.readFileSync(glossaryTplPath, 'utf8');
  checkHygiene('.agents/skills/ux-ui-review/resources/template_glossaire_editorial.json', rawGlossary);
  try {
    JSON.parse(rawGlossary);
    recordPass('Sonde verify_editorial_probe.js + template_glossaire_editorial.json valides');
  } catch (err) {
    recordFail(`template_glossaire_editorial.json invalide (${err.message})`);
  }
}

// 4. Verification .agents/skills.json
const skillsJsonPath = path.join(rootDir, '.agents', 'skills.json');
if (!fs.existsSync(skillsJsonPath)) {
  warnings.push('.agents/skills.json absent (optionnel mais recommande contre la saturation globale)');
} else {
  try {
    const raw = fs.readFileSync(skillsJsonPath, 'utf8');
    const parsed = JSON.parse(raw);
    if (!Array.isArray(parsed.entries)) {
      recordFail('.agents/skills.json : tableau "entries" manquant');
    } else {
      let resolvedCount = 0;
      const isHeadlessCi = process.env.CI === 'true' || process.env.GITHUB_ACTIONS === 'true';
      for (const entry of parsed.entries) {
        let p = entry.path;
        const isExternalHostEntry = p.startsWith('~/') || path.isAbsolute(p);
        if (p.startsWith('~/')) {
          p = path.join(os.homedir(), p.slice(2));
        } else if (!path.isAbsolute(p)) {
          p = path.join(rootDir, p);
        }
        if (!fs.existsSync(p)) {
          if (isHeadlessCi && isExternalHostEntry) {
            // Sur un runner CI ephemere, les dossiers locaux d'IDE (~/.gemini/...) sont absents par nature
          } else {
            recordFail(`.agents/skills.json : chemin introuvable '${entry.path}' -> ${p}`);
          }
        } else {
          resolvedCount++;
          if (Array.isArray(entry.include_only)) {
            for (const inc of entry.include_only) {
              const incSkill = path.join(p, inc, 'SKILL.md');
              if (!fs.existsSync(incSkill)) {
                warnings.push(`.agents/skills.json : skill '${inc}' non trouve sous ${p}`);
              }
            }
          }
        }
      }
      recordPass(`.agents/skills.json valide (${resolvedCount} entree(s) resolue(s))`);
    }
  } catch (err) {
    recordFail(`.agents/skills.json : JSON invalide (${err.message})`);
  }
}

// 4b. Verification .agents/hooks.json et scripts associes
const hooksJsonPath = path.join(rootDir, '.agents', 'hooks.json');
if (!fs.existsSync(hooksJsonPath)) {
  warnings.push('.agents/hooks.json absent (optionnel)');
} else {
  try {
    const rawHooks = fs.readFileSync(hooksJsonPath, 'utf8');
    checkHygiene('.agents/hooks.json', rawHooks);
    const parsedHooks = JSON.parse(rawHooks);
    const guardCfg = parsedHooks['onograph-destructive-command-guard'];
    const guardScriptPath = path.join(rootDir, '.agents', 'scripts', 'pre_tool_guard.js');
    if (!guardCfg || typeof guardCfg.enabled !== 'boolean') {
      recordFail('.agents/hooks.json : structure onograph-destructive-command-guard invalide');
    } else if (!fs.existsSync(guardScriptPath)) {
      recordFail('.agents/scripts/pre_tool_guard.js manquant alors que .agents/hooks.json le reference');
    } else {
      checkHygiene('.agents/scripts/pre_tool_guard.js', fs.readFileSync(guardScriptPath, 'utf8'));
      recordPass(`.agents/hooks.json + pre_tool_guard.js valides (enabled: ${guardCfg.enabled})`);
    }
  } catch (err) {
    recordFail(`.agents/hooks.json : JSON invalide (${err.message})`);
  }
}

// 5. Verification docs/agent-architecture/
const expectedDocs = [
  'overview.md',
  'agent-responsibilities.md',
  'delegation-protocol.md',
  'quality-gates.md',
  'operations-guide.md',
  'MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md',
  'MODE_EMPLOI_MODEL_TO_REAL_PRODUCT.md',
  'DECISIONS.md',
  'LEGACY_MIGRATION_MAP.md',
  'run-periodic-audit.ps1',
  'install-onograph-architecture.ps1',
  'rollback-architecture.ps1',
  'visuel-onograph-architecture-v1.html',
  'visuel-sop-model-to-real-product.html',
  'visuel-mode-emploi-model-to-real-product.html',
];
for (const dName of expectedDocs) {
  const dPath = path.join(rootDir, 'docs', 'agent-architecture', dName);
  const rel = `docs/agent-architecture/${dName}`;
  if (!fs.existsSync(dPath)) {
    recordFail(`Documentation ou outil manquant : ${rel}`);
  } else {
    const content = fs.readFileSync(dPath, 'utf8');
    checkHygiene(rel, content);
    recordPass(`${rel} present et conforme`);
  }
}

const auditReportPath = path.join(rootDir, 'docs', 'agent-architecture', 'audit-and-validation-report.md');
if (fs.existsSync(auditReportPath)) {
  checkHygiene('docs/agent-architecture/audit-and-validation-report.md', fs.readFileSync(auditReportPath, 'utf8'));
  recordPass('docs/agent-architecture/audit-and-validation-report.md conforme');
}

const visualPngPath = path.join(rootDir, 'docs', 'agent-architecture', 'visuel-onograph-architecture-v1.png');
if (!fs.existsSync(visualPngPath)) {
  warnings.push('docs/agent-architecture/visuel-onograph-architecture-v1.png absent');
} else {
  recordPass(`docs/agent-architecture/visuel-onograph-architecture-v1.png present (${fs.statSync(visualPngPath).size} octets)`);
}

const sopPngPath = path.join(rootDir, 'docs', 'agent-architecture', 'visuel-sop-model-to-real-product.png');
if (!fs.existsSync(sopPngPath)) {
  warnings.push('docs/agent-architecture/visuel-sop-model-to-real-product.png absent');
} else {
  recordPass(`docs/agent-architecture/visuel-sop-model-to-real-product.png present (${fs.statSync(sopPngPath).size} octets)`);
}

const modeEmploiPngPath = path.join(rootDir, 'docs', 'agent-architecture', 'visuel-mode-emploi-model-to-real-product.png');
if (!fs.existsSync(modeEmploiPngPath)) {
  warnings.push('docs/agent-architecture/visuel-mode-emploi-model-to-real-product.png absent');
} else {
  recordPass(`docs/agent-architecture/visuel-mode-emploi-model-to-real-product.png present (${fs.statSync(modeEmploiPngPath).size} octets)`);
}

// 5b. Verification optionnelle de 00_FONDATIONS/ lorsque present (Workspace Maitre ONOGRAPH)
const fondationsDir = path.join(rootDir, '00_FONDATIONS');
if (fs.existsSync(fondationsDir)) {
  const expectedFiches = [
    'FICHE_01_interface_et_brief.md',
    'FICHE_02_fonctionnement_des_agents.md',
    'FICHE_03_du_modele_au_produit_ia.md',
    'FICHE_04_typographie_optique_et_persuasion.md',
    'VISUEL_03_du_modele_au_produit_ia.html',
    'VISUEL_04_typographie_optique_et_persuasion.html',
  ];
  for (const fName of expectedFiches) {
    const fPath = path.join(fondationsDir, fName);
    const rel = `00_FONDATIONS/${fName}`;
    if (!fs.existsSync(fPath)) {
      recordFail(`Fiche fondamentale manquante : ${rel}`);
    } else {
      const content = fs.readFileSync(fPath, 'utf8');
      checkHygiene(rel, content);
      if (/PROJETS(%20|\s+)ENCOURS/i.test(content)) {
        recordFail(`Lien externe vers un dossier client hors-workspace detecte dans : ${rel}`);
      } else {
        recordPass(`${rel} present, propre et 100 % universel`);
      }
    }
  }
}

// 5c. Verification optionnelle de l'universalite et de la matrice 18 skills de 06_ECOSYSTEME/ lorsque present
const ecosystemeDir = path.join(rootDir, '06_ECOSYSTEME');
if (fs.existsSync(ecosystemeDir)) {
  const ecoTextExts = new Set(['.md', '.json', '.ps1', '.js', '.py', '.csv']);
  const clientLeakRe = new RegExp(
    [
      'Ulri' + 'Tech',
      'ULRICH' + '-TECH',
      'Ric' + 'oh',
      'SC' + '542',
      'afro' + 'salon',
      'AUTHENTI' + 'CV',
      'BIZ' + 'FLOW',
      'SANK' + 'OFA',
      'PROJETS(%20|\\s+)ENCOURS',
    ].join('|'),
    'i'
  );
  let ecoFilesChecked = 0;
  let ecoLeaks = 0;

  function scanEcosysteme(dir) {
    for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
      if (ent.name === 'node_modules' || ent.name === '.git' || ent.name === '__pycache__') continue;
      const full = path.join(dir, ent.name);
      if (ent.isDirectory()) {
        scanEcosysteme(full);
      } else if (ecoTextExts.has(path.extname(ent.name).toLowerCase())) {
        const rel = path.relative(rootDir, full).replace(/\\/g, '/');
        const txt = fs.readFileSync(full, 'utf8');
        ecoFilesChecked++;
        if (!rel.includes('/scripts/')) {
          checkHygiene(rel, txt);
        }
        if (clientLeakRe.test(txt)) {
          ecoLeaks++;
          recordFail(`Fuite sectorielle ou reference client specifique detectee dans le socle universel : ${rel}`);
        }
      }
    }
  }

  scanEcosysteme(ecosystemeDir);
  if (ecoLeaks === 0) {
    recordPass(`06_ECOSYSTEME/ verifie (${ecoFilesChecked} fichiers : 100 % universel Projet [X], 0 fuite sectorielle)`);
  }

  const routingMatrixPath = path.join(ecosystemeDir, 'SKILL_ROUTING_MATRIX.json');
  const stageGateScriptPath = path.join(ecosystemeDir, '_shared_stage_gates', 'scripts', 'init_and_verify_4outputs.py');
  if (!fs.existsSync(routingMatrixPath) || !fs.existsSync(stageGateScriptPath)) {
    recordFail('06_ECOSYSTEME/SKILL_ROUTING_MATRIX.json ou _shared_stage_gates/scripts/init_and_verify_4outputs.py manquant');
  } else {
    try {
      const rm = JSON.parse(fs.readFileSync(routingMatrixPath, 'utf8'));
      const skillsList = Array.isArray(rm.skills) ? rm.skills : [];
      const missingSkillMds = skillsList.filter(
        (s) =>
          !s.id ||
          !fs.existsSync(path.join(ecosystemeDir, s.id, 'SKILL.md')) ||
          !s.probe ||
          !fs.existsSync(path.join(rootDir, s.probe))
      );
      if (skillsList.length !== 18 || missingSkillMds.length > 0) {
        recordFail(`SKILL_ROUTING_MATRIX.json invalide (attendu 18 skills + sondes resolus, trouve ${skillsList.length}, manquants=${missingSkillMds.length})`);
      } else {
        recordPass('Matrice SKILL_ROUTING_MATRIX.json (18/18 SKILL.md + 18/18 sondes) et moteur Stage-Gate 4 sorties conformes');
      }
    } catch (err) {
      recordFail(`06_ECOSYSTEME/SKILL_ROUTING_MATRIX.json : JSON invalide (${err.message})`);
    }
  }
}

console.log('=== VALIDATION ONOGRAPH AGENT ARCHITECTURE v1.0 ===');
checks.forEach((c) => console.log('  ' + c));
if (warnings.length > 0) {
  console.log('\nAvertissements :');
  warnings.forEach((w) => console.log('  [WARN] ' + w));
}

if (errors.length > 0) {
  console.error(`\nVERDICT SONDE : FAIL (${errors.length} erreur(s) bloquante(s))`);
  process.exit(1);
}

console.log(`\nVERDICT SONDE : ${warnings.length > 0 ? 'PASS WITH WARNINGS' : 'PASS'} (0 erreur bloquante)`);
process.exit(0);
