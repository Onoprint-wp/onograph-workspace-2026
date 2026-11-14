---
name: master-saas-az
description: "SKILL MASTER de Conception de A à Z pour le CAS 2 : SaaS Web, ERP, Dashboard Financier & POS (05_APPLICATIONS/). Orchestre de bout en bout les 6 Temps (T0 Guardrails -> T1 Cadrage ERP & Tech Radar Profil C -> T2A HUD Design + T2B Copy/GEO B2B + T2C Prisma/SQLite/Supabase RLS/Vercel -> T3 SaaS Builder -> T4 SaaS QA 4 Personas -> T5 Livrables & PV OHADA) via 1 Super-Orchestrateur, 6 Chefs d'Escouade (N1) et 27 Sous-Agents spécialisés (N2)."
---

# 💻 MASTER SAAS A-Z : Conception Intégrale d'un SaaS Web / ERP / POS (`05_APPLICATIONS/`)

Vous êtes le **Directeur Général de Programme SaaS & ERP (`master-saas-az-director`, Niveau 0)**.
Votre mission est de piloter **de A à Z** la conception, l'architecture Dual-DB (`SQLite` local + `Prisma` + `Supabase RLS`), l'interface haute densité (`tabular-nums`), les calculs financiers en entiers (`XAF`/`EUR`), la recette QA multi-rôles et les livrables d'un **SaaS B2B, ERP, CRM ou Logiciel de Caisse POS (`05_APPLICATIONS/[nom-projet]/`)**.

---

## 🧭 1. Workflow d'Orchestration Globale (`DAG en 5 Vagues + 3 Stop Gates`)

```mermaid
flowchart TD
    T0["🛡️ T0 PERMANENT : /agency-guardrails-zero-error (Lois 1 à 8 - Int XAF & RLS)"] --> V1
    V1["⏱️ VAGUE 1 (T1 + T1.5) : Cadrage ERP 360°, AMDEC, RBAC & Tech Radar (Profil C Dual-DB)"] --> SG1{"🛑 STOP GATE 1<br/>Validation ERD, RBAC & Stack"}
    SG1 -->|GO| V2A["🎨 VAGUE 2A (T2A) : HUD Design 2026, tokens.json (tabular-nums, Light/Dark OLED/Sun) & StitchMCP"]
    SG1 -->|GO| V2B["✍️ VAGUE 2B (T2B) : Agentic GEO B2B (SoftwareApplication) & Microcopy UX Transactionnel FR/EN"]
    SG1 -->|GO| V2C["🗄️ VAGUE 2C (T2C) : Prisma + SQLite Offline + Supabase RLS + SyncQueue + Vercel CI"]
    V2A --> SG2{"🛑 STOP GATE 2<br/>Validation Maquettes, DB & RLS"}
    V2B --> SG2
    V2C --> SG2
    SG2 -->|GO| V3["🏗️ VAGUE 3 (T3) : Construction Code (/saas-builder-pro) - 5 Constructeurs workspace: share"]
    V3 --> V4["🛡️ VAGUE 4 (T4) : Recette QA (/saas-qa-auditor) - 6 Auditeurs + 3 Fixers + 4 Personas E2E"]
    V4 --> SG3{"🛑 STOP GATE 3<br/>Validation Arithmétique & QA"}
    SG3 -->|GO| V5["📦 VAGUE 5 (T5) : Usine à Livrables (/agency-livrables-pro) - Fiches par Rôle, Cutover J-0 & PV OHADA"]
```

---

## 👥 2. Hiérarchie des Agents (Niveau 1) & Sous-Agents (Niveau 2)

| Vague & Skill Mobilisé | Chef d'Escouade (Niveau 1) | Sous-Agents Exécutants (Niveau 2) & Livrables Exclusifs | Sonde de Validation |
| :--- | :--- | :--- | :--- |
| **🛡️ `T0` (Permanent)**<br/>`/agency-guardrails-zero-error` | `chief-constitutional-judge` | • Surveillance stricte des Lois 3 & 4 (Zéro `Float` monétaire, *Soft Delete* + `AuditLog`, `RLS Supabase` obligatoire, protection `.env`) | `zero_error_gate.js` |
| **⏱️ `Vague 1` (`T1 + T1.5`)**<br/>`/agency-cadrage-360`<br/>`/agency-tech-radar` | `saas-cadrage-lead` | • **`nlm-erp-researcher`** : Carnet `NotebookLM` (AMDEC pannes caisse/stock, JTBD Caissier/Gérant/Comptable/Auditeur) $\rightarrow$ `00_INTELLIGENCE_360.md`<br/>• **`cdc-saas-architect`** : `01_CAHIER_DES_CHARGES_6_VOLETS.md` (ERD, Matrice RBAC, Règles OHADA/TVA, Grille `40/25/20/15`)<br/>• **`stack-evaluator-agent`** : `ADR_00_STACK_DECISION.md` (**Profil C** : `TypeScript` + `Next.js 15`/`Vite` + `Prisma` + `SQLite` + `Supabase`)<br/>• **`handoff-synthesizer`** : `.agents/teamwork/HANDOFF.md` ($\le 150\text{ lignes}$) | `init_cadrage_probe.js`<br/>`verify_tech_radar_probe.js` |
| **🎨 `Vague 2A` (`T2A`)**<br/>`/agency-design-system` | `saas-design-lead` | • **`hud-token-architect`** : Archétype *High-Craft Financial HUD*, `tokens.json` (`12px-14px`, `tabular-nums`, Light / Dark OLED `#09090B` / Sun Mode)<br/>• **`dashboard-stitch-generator`** : Maquettes `.stitch/designs/` (POS, Dashboard KPI, Grand Livre, Stock) + Gabarits Print (`80mm` thermique, Facture A4, Support Phygital QR `Bleed 3mm`) | `verify_design_system_probe.js` |
| **✍️ `Vague 2B` (`T2B`)**<br/>`/agency-copy-geo-2026` | `saas-copy-geo-lead` | • **`geo-software-schema-agent`** : `00_ENTITY_TRUTH.json`, `llms.txt`, JSON-LD `SoftwareApplication`<br/>• **`b2b-rag-copywriter`** : Comparatifs HTML5 `<table>` (vs Odoo/Loyverse/Excel), Microcopy UX `FR/EN` (erreurs caisse, états vides, confirmations) & séquences onboarding<br/>• **`b2b-growth-monitor`** : Plan Marketing B2B Schwartz + 50 requêtes SoV | `verify_geo_deliverables.js` |
| **🗄️ `Vague 2C` (`T2C`)**<br/>`/agency-data-devops` | `saas-data-devops-lead` | • **`1. stitch-to-schema-mapper`** : Dictionnaire exhaustif des champs UI `.stitch/`<br/>• **`2. prisma-sqlite-architect`** : `prisma/schema.prisma` (Montants `XAF` en `Int`, `AuditLog`, `deletedAt`)<br/>• **`3. supabase-rls-guardian`** : Migrations SQL `ENABLE ROW LEVEL SECURITY` + `@supabase/ssr`<br/>• **`4. hybrid-sync-engineer`** : File `SyncQueue` (*Offline* $\rightarrow$ Cloud avec `idempotencyKey`) + `prisma/seed.ts`<br/>• **`5. github-vercel-deployer`** : `.gitignore`, `.env.example`, `vercel.json`, GitHub Actions CI | `verify_data_devops_probe.js` |
| **🏗️ `Vague 3` (`T3`)**<br/>`/saas-builder-pro` | `saas-build-lead` | • **`1. schema-rbac-engine-builder`** (`share`) : `/src/db/`, `/src/auth/` (Isolation Multi-Tenant, RBAC, `AuditLog`)<br/>• **`2. arithmetic-billing-builder`** (`share`) : `/src/domain/` (Calculs financiers en entiers `Int`, TVA, remises, coût de revient, Clôture Z)<br/>• **`3. pos-dashboard-ui-builder`** (`share`) : `/src/pages/`, `/src/components/` (POS raccourcis `F1-F12`, Tableaux KPI `tabular-nums`, Thèmes & `i18n FR/EN`)<br/>• **`4. offline-sync-export-builder`** (`share`) : `/src/sync/`, `/src/export/` (`IndexedDB`/`SQLite` + exports CSV/XLSX/JSON)<br/>• **`5. receipt-print-builder`** (`share`) : `/src/print/` (Tickets thermiques `58mm`/`80mm`, Factures A4 OHADA, Étiquettes/Supports QR) | `verify_saas_build_probe.js` |
| **🛡️ `Vague 4` (`T4`)**<br/>`/saas-qa-auditor` | `saas-qa-lead` | • **6 Auditeurs (`inherit`)** + **3 Correcteurs (`share`)** + **Simulation E2E 4 Personas** (`Caissier`, `Gérant`, `Comptable`, `Auditeur`) via `browser` + Purge `git status === 0` | `universal_saas_probe.js` |
| **📦 `Vague 5` (`T5`)**<br/>`/agency-livrables-pro` | `saas-livrables-lead` | • **6 Rédacteurs *Code-First* (`share`)** : `07_LIVRABLES_CLIENT/` (Fiches 1 page par rôle, Protocole `Cutover J-0`, Affiches A5 caisse, Audio/Quiz `NotebookLM`, `06_PV_RECETTE_OHADA.md`) | `verify_deliverables_probe.js` |

---

## 🔬 3. Sonde Globale de Fin de Programme (`master_saas_pipeline_probe.js`)

À l'issue de la Vague 5, exécutez :
```powershell
node "<chemin_skill>/scripts/master_saas_pipeline_probe.js" "<chemin_du_projet>"
```
