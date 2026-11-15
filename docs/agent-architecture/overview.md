# ONOGRAPH Agent Architecture v1.0 - Vue d'Ensemble & Inventaires

Ce document présente l'architecture agentique déployée dans le workspace `FORMATION ANTIGRAVITY` pour piloter les projets web, applicatifs, UX/UI et data de l'agence **ONOGRAPH** sous **Google Antigravity (`agy 1.3.5+`)**.

---

## 1. Schéma d'Architecture Final (5 Niveaux)

> **Référentiels visuels inclus** :
> - Affiche haute résolution aux couleurs souveraines ONOGRAPH : `docs/agent-architecture/visuel-onograph-architecture-v1.png`
> - Plan interactif HTML cliquable : `docs/agent-architecture/visuel-onograph-architecture-v1.html`

```mermaid
flowchart TD
    L1["NIVEAU 1 : HUMAN ARCHITECT (Objectifs, priorites, arbitrage et acceptation finale)"]
    L2["NIVEAU 2 : PRINCIPAL ORCHESTRATOR (Cycle 6 etapes : Understand -> Plan -> Execute -> Observe -> Verify -> Deliver)"]

    subgraph L3["NIVEAU 3 : SPECIALIZED AGENTS (7 Responsabilites Logiques)"]
        A1["Agent 01 : Product & Business Analyst"]
        A2["Agent 02 : UX/UI & Design System"]
        A3["Agent 03 : Front-end Engineer"]
        A4["Agent 04 : Back-end & Data Engineer"]
        A5["Agent 05 : QA & Security Engineer"]
        A6["Agent 06 : Browser & Visual Validation"]
        A7["Agent 07 : Documentation & Release"]
    end

    subgraph L4["NIVEAU 4 : SHARED CAPABILITIES (Workspace Priority #1)"]
        R["AGENTS.md + .agents/rules/*.md (6 regles modulaires)"]
        S[".agents/skills/*/SKILL.md (8 skills) + .agents/skills.json"]
        M["Serveurs MCP actifs + Git (main / share / branch) + DECISIONS.md"]
    end

    L5["NIVEAU 5 : HUMAN VALIDATION & DELIVERY (Preuves verifiees : PASS / PASS WITH WARNINGS / FAIL / NOT VERIFIED)"]

    L1 <-->|"Brief, @mentions, Validation Artefact"| L2
    L2 -->|"Delegation ciblee (invoke_subagent / swarm)"| L3
    L3 -->|"Compte rendu structure (6 rubriques)"| L2
    L2 <--> L4
    L3 <--> L4
    L2 -->|"Preuves d'execution"| L5
    L5 -->|"Acceptation"| L1
```

---

## 2. Arborescence Installée

```text
FORMATION ANTIGRAVITY/
├── .gitignore
├── AGENTS.md
├── .agents/
│   ├── hooks.json
│   ├── skills.json
│   ├── scripts/
│   │   └── pre_tool_guard.js
│   ├── rules/
│   │   ├── architecture.md
│   │   ├── code-quality.md
│   │   ├── collaboration.md
│   │   ├── design-system.md
│   │   ├── security.md
│   │   └── testing.md
│   └── skills/
│       ├── project-audit/
│       │   ├── SKILL.md
│       │   └── scripts/audit_workspace.ps1
│       ├── digital-product-blueprint/
│       │   ├── SKILL.md
│       │   ├── references/
│       │   ├── templates/
│       │   └── scripts/ (assess.py, scaffold.py, check_blueprint.py)
│       ├── ux-ui-review/
│       │   ├── SKILL.md
│       │   └── resources/template_glossaire_editorial.json
│       ├── frontend-implementation/
│       │   └── SKILL.md
│       ├── backend-review/
│       │   └── SKILL.md
│       ├── ai-production-engineering/
│       │   ├── SKILL.md
│       │   ├── resources/template_golden_evals.json
│       │   └── scripts/verify_ai_engineering_probe.js
│       ├── visual-validation/
│       │   └── SKILL.md
│       └── release-quality-gate/
│           ├── SKILL.md
│           ├── resources/template_production_readiness.md
│           └── scripts/
│               ├── validate_architecture.js
│               ├── verify_editorial_probe.js
│               └── verify_production_gate_probe.js
└── docs/
    └── agent-architecture/
        ├── overview.md
        ├── agent-responsibilities.md
        ├── delegation-protocol.md
        ├── quality-gates.md
        ├── operations-guide.md
        ├── DECISIONS.md
        ├── audit-and-validation-report.md
        ├── visuel-onograph-architecture-v1.png
        ├── visuel-onograph-architecture-v1.html
        ├── install-onograph-architecture.ps1
        └── rollback-architecture.ps1
```

---

## 3. Inventaire des Règles Persistantes

| Fichier | Type Antigravity | Mode d'activation | Objet principal |
|---|---|---|---|
| `AGENTS.md` | Règle hiérarchique racine | Active en permanence sur tout le workspace (sans frontmatter YAML) | Gouvernance 5 niveaux, cycle en 6 étapes, limite d'auto-correction (3 essais) et 10 contraintes absolues. |
| `.agents/rules/architecture.md` | Règle modulaire | `trigger: always_on` | Étanchéité inter-projets, préservation de l'existant, séparation Règles/Skills/MCP et hygiène Git. |
| `.agents/rules/security.md` | Règle modulaire | `trigger: always_on` | Protection des secrets, anti-IDOR, RLS, opérations de production interdites sans accord et arrêt devant CAPTCHA/paiement. |
| `.agents/rules/collaboration.md` | Règle modulaire | `trigger: model_decision` | Contrat de délégation en 6 champs, prévention des conflits d'écriture (`share`/`branch`) et compte rendu sous-agent. |
| `.agents/rules/code-quality.md` | Règle modulaire | `trigger: glob` (fichiers code/scripts/JSON) | Modularité, zéro élément mort, calculs monétaires en entiers (`XAF`/`EUR`), UTF-8 sans BOM et chemins Windows sécurisés. |
| `.agents/rules/design-system.md` | Règle modulaire | `trigger: glob` (fichiers UI/CSS/tokens) | Préservation des chartes clients vs charte ONOGRAPH, responsive 3 paliers, 4 états UI, WCAG 2.2 AA et élasticité `FR/EN`. |
| `.agents/rules/testing.md` | Règle modulaire | `trigger: model_decision` | Obligation de preuve réelle et classification Quality Gate (`PASS` / `PASS WITH WARNINGS` / `FAIL` / `NOT VERIFIED`). |

---

## 4. Catalogue des Skills Disponibles en Priorité Workspace

### 4.1 Les 8 Skills Transversaux (`.agents/skills/` - Priorité #1)
1. **`project-audit`** : audit initial en lecture seule d'un dossier projet (inclut `scripts/audit_workspace.ps1`).
2. **`digital-product-blueprint`** : cadre universel `UDPF` de diagnostic `D1-D9` (`VERIFIE / OBSERVE / HYPOTHESE / INCONNU`), triage de risque (`scripts/assess.py`), cartographie relationnelle (`ACT -> REL -> DATA -> EVT -> TEST`) et gouvernance `Gates G0-G7` pour les Profils `A` à `E` (`Parcours 1 à 3`).
3. **`ux-ui-review`** : audit et conception ergonomique, design tokens, responsive, accessibilité et conformité charte.
4. **`frontend-implementation`** : architecture de composants, intégration UI sans élément mort, performance et sécurité client.
5. **`backend-review`** : revue API, schémas de données, RBAC, anti-IDOR, précision comptable et secrets serveur.
6. **`ai-production-engineering`** : ingénierie IA universelle `MODEL -> REAL PRODUCT` déclinée selon les Profils `A` à `E` (fraîcheur données/RAG, refus du fine-tuning prématuré, AI Gateway/coûts/cache, `trace_id`, anti-Prompt Injection et sonde `scripts/verify_ai_engineering_probe.js`).
7. **`visual-validation`** : tests parcours et contrôle visuel desktop/mobile via sous-agent `browser` et `chrome-devtools-mcp`.
8. **`release-quality-gate`** : qualification finale de livraison et vérification structurelle (inclut `scripts/validate_architecture.js`).

### 4.2 Skills Métier Exposés via `.agents/skills.json` (Priorité #2)
- **Les 16 Skills d'usine `06_ECOSYSTEME/`** : `agency-guardrails-zero-error`, `agency-cadrage-360`, `agency-tech-radar`, `agency-design-system`, `agency-copy-geo-2026`, `agency-data-devops`, `web-builder-pro`, `saas-builder-pro`, `mobile-builder-pro`, `web-qa-auditor`, `saas-qa-auditor`, `mobile-qa-auditor`, `agency-livrables-pro`, `master-web-az`, `master-saas-az`, `master-mobile-az`.
- **Les 4 Skills souverains ONOGRAPH (`~/.gemini/config/skills/`)** : `onograph-brand-and-rules`, `onograph-client-portal-and-pdf`, `onograph-rbac-and-workflows`, `onograph-snapshot-guard`.

---

## 5. Inventaire des Outils MCP et Connecteurs

| Serveur / Outil | Statut vérifié | Usage recommandé dans l'architecture ONOGRAPH |
|---|---|---|
| `StitchMCP` | **Actif** (lazy) | Génération et itération d'écrans UI et systèmes de design (Agent 02). |
| `chrome-devtools-mcp` | **Actif** (lazy) | Inspection console/réseau, styles CSS calculés, snapshots DOM et audits Lighthouse (Agent 06). |
| `firebase-mcp-server` | **Actif** (lazy) | Gestion projets Firebase, règles de sécurité et documentation officielle Google Developer Knowledge (Agent 04). |
| `notebooklm` | **Actif** (lazy) | Synthèse documentaire, recherche de sources et supports de formation clients (Agents 01 & 07). |
| `stripe` | **Actif** (lazy, mode test) | Documentation et intégration d'API de paiement en environnement de test uniquement (Agent 04). |
| `gemini-api_gemini-api-docs` | **Actif** | Documentation officielle SDK Gemini (Agent 04). |
| Plugins Google Workspace (`gdocs`, `gsheets`, `gslides`, `gcalendar`) | **Actifs** (OAuth connecté) | Production et synchronisation de livrables bureautiques autorisés (Agent 07). |
| `prisma-mcp-server` | **Configuré, non monté** | Requiert un dossier projet contenant un schéma Prisma actif ; utiliser la CLI locale `npx prisma` en alternative directe. |
| `supabase` (MCP HTTP) | **Configuré, non monté** | Requiert une session d'authentification MCP Supabase active ; utiliser la CLI Supabase ou migrations SQL contrôlées en alternative. |
| GitHub CLI (`gh`) | **Absent du poste** | Utiliser les commandes `git` natives (`2.51.0`) ; installation optionnelle de `gh` si la gestion de Pull Requests en CLI est souhaitée. |
