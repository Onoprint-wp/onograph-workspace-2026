# 🏛️ LIVRE MAÎTRE DE L'ARCHITECTURE INDUSTRIELLE : 18 SKILLS (`15 MODULAIRES + 3 SKILL MASTERS A-À-Z`)
*Document de Référence Intégral - Écosystème Multi-Agents Antigravity (ONOGRAPH / ONOPRINT / ACASIA)*

---

## 🧭 1. Vue d'Ensemble de l'Architecture Gigogne (`3 Skill Masters` au-dessus de `15 Skills Modulaires` & `Stage-Gate 4 Sorties`)

Notre usine de production logicielle, stratégique et créative repose sur **18 Skills** gouvernés par `SKILL_ROUTING_MATRIX.json` et le contrôleur `Stage-Gate` (`_shared_stage_gates/`), organisés en **2 niveaux complémentaires** :
1. **Les 3 "SKILL MASTERS" d'Orchestration Bout-en-Bout (`A à Z`)** : Une seule commande pour piloter l'intégralité d'un projet (`T0 ➔ T1 ➔ T1.5 ➔ T2A‖T2B‖T2C ➔ T3 ➔ T4 ➔ T5`) selon sa typologie :
   - 🌐 **`/master-web-az`** : Conception de A à Z d'un Site Vitrine / Landing Page / Catalogue Corporate (`01_SITES_WEB/`)
   - 💻 **`/master-saas-az`** : Conception de A à Z d'un SaaS Web / ERP / Dashboard / POS (`05_APPLICATIONS/`)
   - 📱 **`/master-mobile-az`** : Conception de A à Z d'une Application Mobile (`Expo / React Native / PWA Offline-First`)
2. **Les 15 Skills Modulaires Spécialisés (`T0` à `T5` + Filières Stratégiques & Éditoriales)** : Invocables individuellement sur n'importe quel `Projet [X]` existant, en ingénierie logicielle comme en études stratégiques, livres blancs ou production créative à 4 sorties normalisées.

```mermaid
flowchart TD
    T0["🛡️ T0 CONSTITUTION PERMANENTE : /agency-guardrails-zero-error<br/>(Les 8 Lois Inviolables + zero_error_gate.js + LESSONS_LEARNED.md)"]
    
    T0 --> T1["⏱️ T1 CADRAGE 360° : /agency-cadrage-360<br/>(NotebookLM PESTEL/Porter/Océan Bleu/AMDEC/JTBD + 6 CDC + HANDOFF.md <= 150L)"]
    T1 --> T15["🧭 T1.5 ORIENTATION TECH & LANGAGES : /agency-tech-radar<br/>(6 Critères Décisionnels -> Profils A à E -> ADR_00_STACK_DECISION.md)"]
    
    T15 --> T2A["🎨 T2A DESIGN & MOTION : /agency-design-system<br/>(tokens.json 60-30-10, Light/Dark OLED/Sun, 60fps GPU, StitchMCP & FOGRA39)"]
    T15 --> T2B["✍️ T2B COPY, MARKETING & GEO : /agency-copy-geo-2026<br/>(7 Paramètres [X], 00_ENTITY_TRUTH.json, llms.txt, JSON-LD @graph, BLUF/AEO, 3 Cerveaux)"]
    T15 --> T2C["🗄️ T2C DATA, PRISMA, SUPABASE & VERCEL : /agency-data-devops<br/>(Stitch -> Prisma/SQLite Offline -> Supabase RLS -> SyncQueue -> GitHub/Vercel/EAS)"]
    
    T2A --> T3["🏗️ T3 BUILD CODE CLOISONNÉ (workspace: share)<br/>/web-builder-pro | /saas-builder-pro | /mobile-builder-pro"]
    T2B --> T3
    T2C --> T3
    
    T3 --> T4["🛡️ T4 RECETTE QA 6 PILIERS + AUTO-FIX + JUMEAU NUMÉRIQUE<br/>/web-qa-auditor | /saas-qa-auditor | /mobile-qa-auditor"]
    T4 --> T5["📦 T5 USINE À LIVRABLES CODE-FIRST & PV OHADA<br/>/agency-livrables-pro (07_LIVRABLES_CLIENT/)"]
```

---

## 📊 2. Cartographie Complète des 18 Skills Installés

| # | Nom du Skill | Couche / Temps | Rôle Exécutif & Sous-Agents | Sonde Déterministe Associée |
| :---: | :--- | :---: | :--- | :--- |
| **01** | **`/agency-guardrails-zero-error`** | `T0` (Constitution) | **1 Juge + 4 Sentinelles** : Bloque les 40 erreurs interdites (8 Tables de la Loi : `U+2014`, `Lorem Ipsum`, `Float` monétaire, oubli `RLS`, boutons morts, collisions Git) + mémoire `LESSONS_LEARNED.md` | `zero_error_gate.js` |
| **02** | **`/agency-cadrage-360`** | `T1` (Amont) | **1 Lead + 3 Agents** : Diagnostic Socratique ($\le 3\text{ questions}$), Carnet `NotebookLM`, 6 Cahiers des Charges (Grille `40/25/20/15`, Clause PI OHADA) et `.agents/teamwork/HANDOFF.md` ($\le 150\text{ lignes}$) | `init_cadrage_probe.js` |
| **03** | **`/agency-tech-radar`** | `T1.5` (Stack & Langages) | **1 Architecte + 2 Agents** : Évalue 7 critères dès le départ (dont Intensité IA) et verrouille le langage et la stack (**Profils A à E**) dans `ADR_00_STACK_DECISION.md` avant tout code | `verify_tech_radar_probe.js` |
| **04** | **`/agency-design-system`** | `T2A` (Design, Vidéo & Print) | **1 Directeur Artistique + 7 Agents (`SA1..SA7`)** : Archétypes A à E (`Optical Flagship`), `tokens.json` (`tabular-nums`), `.stitch/designs/`, Nano Banana 7 blocs, Packaging 3D, Flow/Veo 3 anti-deepfake & Print `CMJN FOGRA39` (`Bleed 3mm`) | `verify_design_system_probe.js` + `validate_creative_and_prepress.py` |
| **05** | **`/agency-copy-geo-2026`** | `T2B` (Copy, Omnicanal & GEO) | **1 Orchestrateur + 8 Agents (Fiches 00 à 08)** : `00_ENTITY_TRUTH.json`, `llms.txt`, JSON-LD `@graph`, BLUF/AEO, Copy `FR/EN`, Routage Omnicanal Multi-Marques *Draft-First*, anti-injection `<untrusted_data>` & Pont WhatsApp CRM | `verify_geo_deliverables.js` + `omnicanal_bridge_and_utm.py` |
| **06** | **`/agency-data-devops`** | `T2C` (DB & Cloud) | **1 Lead + 5 Agents** : Workflow majoritaire `Stitch ➔ Prisma + SQLite local (Offline) ➔ Supabase PostgreSQL (Auth SSR + RLS) ➔ SyncQueue ➔ GitHub Actions ➔ Vercel / EAS` | `verify_data_devops_probe.js` |
| **07** | **`/web-builder-pro`** | `T3A` (Build Cas 1) | **1 Lead + 4 Constructeurs (`share`)** : Shell `Zero-FOUC` & `i18n FR/EN (+30%)`, Sections conversion BLUF/Simulateur, Pont `/admin` $\leftrightarrow$ Front, Print `@media print` & Support Phygital QR | `verify_web_build_probe.js` |
| **08** | **`/saas-builder-pro`** | `T3B` (Build Cas 2) | **1 Lead + 5 Constructeurs (`share`)** : RBAC Multi-Tenant & `AuditLog`, Moteur Arithmétique `XAF` en entiers, UI POS/HUD `tabular-nums`, Sync *Offline* `IndexedDB`/`SQLite` & Tickets thermiques `80mm` | `verify_saas_build_probe.js` |
| **09** | **`/mobile-builder-pro`** | `T3C` (Build Cas 3) | **1 Lead + 5 Constructeurs (`share`)** : Navigation `SafeArea`/`KeyboardAvoiding`, Stockage `SQLite`/`MMKV` + `SyncQueue`, Écrans *Thumb-Zone* $\ge 48\text{dp}$ ($\le 3\text{ taps}$), Scanner QR/PDF WhatsApp/MoMo & `eas.json` | `verify_mobile_build_probe.js` |
| **10** | **`/web-qa-auditor`** | `T4A` (QA Cas 1) | **1 Lead + 6 Auditeurs (`inherit`) + 3 Fixers (`share`)** : Audit 6 piliers, Jumeau Numérique `browser` (`1440px`, `768px`, `375px`) & Purge `git status === 0` | `universal_web_probe.js` |
| **11** | **`/saas-qa-auditor`** | `T4B` (QA Cas 2) | **1 Lead + 6 Auditeurs (`inherit`) + 3 Fixers (`share`)** : Audit arithmétique/RBAC/Offline, Simulation E2E des 4 Personas (`Caissier`, `Gérant`, `Comptable`, `Auditeur`) & Purge `git status === 0` | `universal_saas_probe.js` |
| **12** | **`/mobile-qa-auditor`** | `T4C` (QA Cas 3) | **1 Lead + 6 Auditeurs (`inherit`) + 3 Fixers (`share`)** : Audit tactile `48dp`, Offline Airplane Mode, Viewports `375x812` & `320x568` & Purge `git status === 0` | `universal_mobile_probe.js` |
| **13** | **`/agency-livrables-pro`** | `T5` (Aval Client) | **1 Lead + 6 Rédacteurs *Code-First* (`share`)** : Génère `07_LIVRABLES_CLIENT/` (Synthèse/AMDEC, Fiches Métiers 1 page, Workflows/Cutover J-0, Affiches A5 + Audio/Quiz `NotebookLM`, Tech/Print `FOGRA39`, PV Recette OHADA) | `verify_deliverables_probe.js` |
| **14** | **`/master-web-az`** | **MASTER CAS 1 (`A-Z`)** | **1 Super-Orchestrateur + 6 Leads (N1) + 24 Sous-Agents (N2)** : Conception intégrale d'un Site Vitrine / Landing Page (`01_SITES_WEB/`) de `T0` à `T5` | `master_web_pipeline_probe.js` |
| **15** | **`/master-saas-az`** | **MASTER CAS 2 (`A-Z`)** | **1 Super-Orchestrateur + 6 Leads (N1) + 27 Sous-Agents (N2)** : Conception intégrale d'un SaaS Web / ERP / POS (`05_APPLICATIONS/`) de `T0` à `T5` | `master_saas_pipeline_probe.js` |
| **16** | **`/master-mobile-az`** | **MASTER CAS 3 (`A-Z`)** | **1 Super-Orchestrateur + 6 Leads (N1) + 26 Sous-Agents (N2)** : Conception intégrale d'une Application Mobile (`Expo / RN / PWA`) de `T0` à `T5` | `master_mobile_pipeline_probe.js` |
| **17** | **`/agency-business-plan-and-studies`** | `T1 / T5` (Études & Finance) | **1 Directeur d'Études + 6 Chapeaux De Bono CEMAC** : Études en marque blanche (4 phases), Notes Conceptuelles ONG/Institutions, Business Plan bancable 7 étapes + Moteur financier Python entier strict (`XAF` `TVA 19,25%` / `AIR 5,50%` & `EUR` Export UE) | `build_financial_model_xaf.py` |
| **18** | **`/agency-whitepaper-triz`** | `T2B / T5` (Édition Longue) | **5 Rôles Séquentiels (`Architect`, `Librarian`, `Storyteller`, `Sculptor`, `Guardian >= 8/10`)** : Livres Blancs B2B, Guides HCD & Ebooks 20-100 pages à mémoire persistante `BOOK_BIBLE.json` (zéro contradiction, plafond 3 essais/chapitre) | `verify_whitepaper_quality.py` |

---

## 🧭 3. Récapitulatif de la Matrice des Langages (`/agency-tech-radar` en `T1.5`)

- **🟢 PROFIL A (Landing / Vitrine Légère / Outil Monoposte)** : `HTML5` + `CSS3` Variables + `JS ES6+` Vanilla (ou `Vite`) + `localStorage` + Contrat JSON `/admin` $\leftrightarrow$ Front. Hébergement statique `0 FCFA`.
- **🔵 PROFIL B (Site Corporate Dynamique & Agentic GEO SSR)** : `TypeScript 5+` + `Next.js 15 (App Router SSR)` + `Tailwind CSS` + `Radix UI / shadcn` + `Framer Motion` + `Prisma` + `Supabase` + `Vercel`.
- **🟣 PROFIL C (SaaS B2B / ERP / POS Dual-DB Local + Cloud)** : `TypeScript 5+` + `Next.js 15` (ou `React + Vite`) + `Zustand` + `TanStack Query` + **Base Locale `SQLite` (`prisma/dev.db` ou `better-sqlite3` / `IndexedDB`)** + **Base Cloud `Supabase PostgreSQL` (`@supabase/ssr`, `RLS`)** + `SyncQueue` + `Vitest` & `Playwright`.
- **🟠 PROFIL D (Application Mobile Terrain Offline-First)** : `TypeScript 5+` + `React Native` + `Expo SDK 52+` (`Expo Router`, `Reanimated 60fps`) + `expo-sqlite`/`MMKV` + `SyncQueue` + `Supabase` + `EAS` (`eas.json`) & Fallback PWA.
- **🔴 PROFIL E (Data, IA, Automatisation & Audit GEO)** : `Python 3.11+` + `PowerShell 7` + `Node.js` + `SQLite` / `Supabase pgvector`.

---

## 📜 4. Rappel des 8 Lois Constitutionnelles (`/agency-guardrails-zero-error` en `T0`)

1. **Loi 1 (Texte & Vérité)** : `0` tiret cadratin `U+2014`, `0` `Lorem Ipsum`, parité 100 % avec `00_ENTITY_TRUTH.json`, phrases d'action $\le 12\text{ mots}$.
2. **Loi 2 (Design, Motion & Print)** : `0` cliché néon violet IA (`unslop`), `tabular-nums` sur tous les chiffres, Dark OLED `#09090B` `Zero-FOUC`, animations GPU `60fps` (`transform`/`opacity`), Print `CMJN FOGRA39` avec `Bleed 3mm`.
3. **Loi 3 (Finance & OHADA)** : Montants `XAF`/`EUR` calculés exclusivement en **entiers (`Int`)** avec `Math.round()`, *Soft Delete* (`deletedAt`) + `AuditLog`, clause de réserve de propriété intellectuelle OHADA.
4. **Loi 4 (Base de Données & Secrets)** : `ENABLE ROW LEVEL SECURITY` sur 100 % des tables `Supabase`, `SERVICE_ROLE_KEY` strictement serveur, `.gitignore` protégeant `.env*` et `*.db`, pooler `pgbouncer=true` + `directUrl`.
5. **Loi 5 (Terrain, Mobile & `i18n`)** : Continuité *Offline* via `SyncQueue` idempotente, cibles tactiles $\ge 48\times 48\text{dp}$, élasticité bilingue `FR/EN +30 %`.
6. **Loi 6 (Code Propre & Pont `/admin`)** : `0` bouton mort/`TODO`, synchronisation temps réel `/admin` $\leftrightarrow$ Front.
7. **Loi 7 (Multi-Agents & Git)** : 1 sous-agent (`workspace: "share"`) = 1 périmètre exclusif de fichiers, `git add <f1> <f2>` chirurgical, `HANDOFF.md <= 150 lignes`, purge finale `git status --porcelain === 0`.
8. **Loi 8 (Windows 11 & Apprentissage)** : Chemins Windows entourés de guillemets, encodage `UTF-8 sans BOM`, capitalisation dans `.agents/teamwork/LESSONS_LEARNED.md`.
