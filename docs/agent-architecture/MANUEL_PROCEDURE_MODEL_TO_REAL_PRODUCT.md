# Manuel de Procédure Opérationnelle (SOP) : `MODEL -> REAL PRODUCT`

Ce manuel constitue la **procédure opérationnelle standard unique (Runbook)** du système universel **ONOGRAPH v1.0**. Il relie de manière chronologique :
1. **La doctrine fondamentale** (`00_FONDATIONS/FICHE_01` à `FICHE_04`),
2. **L'usine de production multi-agents `T0 -> T5`** (`06_ECOSYSTEME/`),
3. **La gouvernance et les sondes déterministes `Bloc 06`** (`AGENTS.md`, `.agents/` et `docs/agent-architecture/`).

> **Principe Directeur `MODEL -> REAL PRODUCT`** : un échange dans le chat, un prompt ou un cahier des charges Markdown (`SPEC_ONLY`) n'est **jamais** un produit. Un `Projet [X]` ne devient un **Produit Réel (`REAL PRODUCT`)** qu'après franchissement vérifié des **7 procédures séquentielles (`SOP-00` à `SOP-06`)**, remise des **3 Lots de Livrables** et signature des **3 Stop Gates Humains**.
>
> **Guide Opérateur Pas-à-Pas (Comment l'appliquer clic par clic dans Antigravity)** : consultez `docs/agent-architecture/MODE_EMPLOI_MODEL_TO_REAL_PRODUCT.md` (prompts prêts à copier-coller pour `CU-A` à `CU-E` et reprise `SPEC_ONLY`).

---

## 0. Familles de Produits Finaux (`Profils A à E`) & Orientation par Parcours

### 0.1 Les 5 Familles de Produits Finaux Couvertes par ce Manuel

Chaque famille est outillée au cadrage et à la conception par la fiche correspondante du skill transversal **`.agents/skills/digital-product-blueprint/` (`UDPF`)** :

| Profil | Famille de Produit Final | Cas d'Usage Concrets (`Projet [X]`) | Parcours & Fiche `UDPF` |
| :---: | :--- | :--- | :--- |
| **`Profil A`** | **Sites Vitrines & Landing Pages Haute Conversion** | Landing page d'acquisition, site institutionnel, page d'offre événementielle ultra-rapide (`< 500 ms`, bascule optique `20px`, entonnoir 7 temps, `Mode IA : NONE` ou `BUILD_TIME`). | **Parcours 1 (Court)**<br/>`references/profiles/A-vitrine.md` |
| **`Profil B`** | **Plateformes Web Dynamiques & E-Commerce** | Site Next.js/Astro administrable, boutique en ligne, réservation, catalogue connecté ou assistant FAQ public encadré par **AI Gateway** (`PUBLIC_READONLY`). | **Parcours 2 (Standard)**<br/>`references/profiles/B-transaction.md` |
| **`Profil C`** | **Logiciels Métiers SaaS, ERP, POS & Portails Multi-Rôles** | Portail client/prestataire `RBAC`, caisse/stock multi-boutiques, CRM/facturation entière `*_int`, base SQL `RLS`, `AuditLog` immuable et RAG privé (*HITL* / `TENANT_RAG_HITL`). | **Parcours 3 (Critique)**<br/>`references/profiles/C-saas.md` |
| **`Profil D`** | **Applications Mobiles Natives & PWA *Offline-First*** | App iOS / Android (`Expo / React Native`) opérant même sans réseau (`SQLite local` + `SyncQueue`), stockage chiffré `expo-secure-store` et paiement mobile/carte (`OFFLINE_ASYNC_QUEUE`). | **Parcours 3 (Critique)**<br/>`references/profiles/D-offline.md` |
| **`Profil E`** | **Pipelines d'Automatisation, Data & Agents IA Batch** | Extraction documentaire structurée, connecteurs API/webhooks vérifiés HMAC, traitements batch (`BATCH_WORKFLOW`) et tableaux de bord décisionnels. | **Parcours 3 (Critique)**<br/>`references/profiles/E-automation.md` |

### 0.2 Les 3 Parcours Opérationnels Proportionnés

| Parcours | Profils | Séquence Obligatoire | Exigence Clé de Mise en Production (`SOP-05`) |
| :--- | :---: | :--- | :--- |
| **1. Parcours Court** | **`A`** | `SOP-00` -> `SOP-01` -> `SOP-02 (T2A+T2B)` -> `SOP-03` -> `SOP-04` -> `SOP-05` -> `SOP-06` | Fichiers exécutables présents + `zero_error_gate.js` + `verify_production_gate_probe.js => PASS` + `07_LIVRABLES_CLIENT/` |
| **2. Parcours Standard** | **`B`** | Cycle complet `SOP-00` à `SOP-06` (+ **AI Gateway** si IA active) | `PRODUCTION_READINESS.md` + *Restore Drill* daté + `--strict-prod => PASS` + `07_LIVRABLES_CLIENT/` |
| **3. Parcours Critique** | **`C, D, E`** | Cycle intégral incluant `RLS`, `AuditLog` immuable, `evals/golden_cases.json` (`>= 20` cas) et *HITL* | `PRODUCTION_READINESS.md` (4 actifs) + *Restore Drill* validé + `--strict-prod => PASS` + `07_LIVRABLES_CLIENT/` |

---

## 1. Les 7 Procédures Opérationnelles Standard (`SOP-00` à `SOP-06`)

Chaque procédure applique la règle invariable des **5 éléments** : `Entrants` -> `Action / Commande` -> `Preuves sur disque` -> `Sonde déterministe` -> `Décision Humaine`.

---

### `SOP-00` : Amorçage, Coffre Hors-Git & Isolation du `Projet [X]` (`J0 - 5 min`)

1. **Entrants requis** :
   - Nom normalisé du projet (`mon-projet-x`, sans espaces ni accents) et documents bruts transmis par le client (notes, tarifs, logos, accès).
2. **Actions & Commandes exactes** :
   - **Cas A (Sous-projet dans ce workspace maître)** : créer le sous-dossier dédié dans `01_SITES_WEB/<nom-projet-x>` ou `05_APPLICATIONS/<nom-projet-x>`, puis initialiser l'arborescence `T0 -> T5` :
     ```powershell
     pwsh -NoProfile -File "06_ECOSYSTEME/init_or_clean_project.ps1" -ProjectPath "<chemin_du_projet_x>"
     ```
   - **Cas B (Nouveau workspace autonome hors de ce dépôt)** : déployer en 1 commande toute la gouvernance ONOGRAPH v1.0 + Git :
     ```powershell
     pwsh -NoProfile -File "docs/agent-architecture/install-onograph-architecture.ps1" -TargetWorkspace "<chemin_workspace_cible>" -Apply -InitGitIfMissing
     ```
     *Important (`ADR-006`) : après un `git init` initial sur un nouveau workspace, effectuez un premier commit puis réouvrez la fenêtre Antigravity (`Reload Window`) avant d'utiliser `workspace: "share"` ou `"branch"`.*
   - Placer immédiatement tout secret ou identifiant reçu dans `00_BRIEF_ET_INTRANTS/_COFFRE_ACCES_HORS_GIT/` (jamais dans un fichier versionné).
3. **Preuves physiques produites sur disque** :
   - Dossiers `00_BRIEF_ET_INTRANTS/_COFFRE_ACCES_HORS_GIT/`, `01_CADRAGE_ET_STACK/`, `07_LIVRABLES_CLIENT/`, `.agents/teamwork/LESSONS_LEARNED.md` et `.gitignore` durci.
4. **Sondes de contrôle déterministes** :
   ```powershell
   node ".agents/skills/release-quality-gate/scripts/validate_architecture.js" "."
   node "06_ECOSYSTEME/agency-guardrails-zero-error/scripts/zero_error_gate.js" "<chemin_du_projet_x>"
   ```
5. **Décision de passage** : passage immédiat à `SOP-01` dès que les deux sondes affichent `PASS` / `GO`.

---

### `SOP-01` : Cadrage 360° & Qualification sur les 7 Critères Tech + IA (`T1 -> T1.5`)

1. **Entrants requis** :
   - Dossier `00_BRIEF_ET_INTRANTS/` alimenté (brief client, objectifs commerciaux, contraintes métier et zone géographique/juridique).
2. **Actions & Prompts exacts dans Antigravity** :
   - **Étape `T1` (Cadrage & 6 Cahiers des Charges)** :
     ```text
     /plan
     Exécute /agency-cadrage-360 sur @[chemin_du_projet_x] :
     1. Analyse les intrants métier et la psychologie cible.
     2. Produis les 6 Cahiers des Charges (CCTP, CCAG/PI, CCSE, CCÉditorial, CCGraphique, CCTMA) et initialise .agents/teamwork/HANDOFF.md (<= 150 lignes).
     ```
   - **Étape `T1.5` (Triage de Risque `UDPF D1-D9`, Arbitrage Stack & Architecture IA)** :
     ```text
     /plan
     Exécute /agency-tech-radar et le skill digital-product-blueprint (UDPF G0/G1) sur @[chemin_du_projet_x] :
     1. Qualifie la matrice D1-D9 (en distinguant VERIFIE, OBSERVE, HYPOTHESE et INCONNU) et génère le dossier 01_CADRAGE_ET_STACK/udpf/ (via scaffold.py + assess.py sur les 8 facteurs de risque 0-24 et hard stops).
     2. Évalue les 7 critères décisionnels (dont le Critère n°7 d'Ingénierie IA de FICHE_03) et verrouille le Profil Technologique (A à E), le Parcours (1 Court, 2 Standard, 3 Critique) ainsi que le Mode IA dans ADR_00_STACK_DECISION.md. Interdiction de tout fine-tuning prématuré.
     ```
3. **Preuves physiques produites sur disque** :
   - `01_CADRAGE_ET_STACK/` complet (incluant `01_CADRAGE_ET_STACK/udpf/project_assessment.json` et `01_diagnostic.md`), `.agents/teamwork/HANDOFF.md` (`<= 150` lignes) et `ADR_00_STACK_DECISION.md` mentionnant explicitement :
     - `PROFIL A`, `PROFIL B`, `PROFIL C`, `PROFIL D` ou `PROFIL E` (et son parcours `1`, `2` ou `3`),
     - `Mode IA` : `NONE` (`0/5`), `BUILD_TIME` (`1/5`), `PUBLIC_READONLY` (`2/5`), `TENANT_RAG_HITL` (`3/5`), `OFFLINE_ASYNC_QUEUE` (`4/5`) ou `BATCH_WORKFLOW` (`5/5`).
4. **Sondes de contrôle déterministes** :
   ```powershell
   python ".agents/skills/digital-product-blueprint/scripts/assess.py" "<chemin_du_projet_x>/01_CADRAGE_ET_STACK/udpf/project_assessment.json"
   node "06_ECOSYSTEME/agency-cadrage-360/scripts/init_cadrage_probe.js" "<chemin_du_projet_x>"
   node "06_ECOSYSTEME/agency-tech-radar/scripts/verify_tech_radar_probe.js" "<chemin_du_projet_x>"
   node "06_ECOSYSTEME/agency-guardrails-zero-error/scripts/zero_error_gate.js" "<chemin_du_projet_x>"
   ```
5. **STOP GATE HUMAIN #1 (Validation Stratégique & Stack)** :
   - **Le *Human Architect* vérifie et valide** : le périmètre fonctionnel, la grille tarifaire réelle, le `Profil A-E` choisi et le plafond budgétaire mensuel IA éventuel. **Aucune ligne de code applicatif n'est écrite avant ce feu vert.**

---

### `SOP-02` : Fondations Parallèles Design Optique, Copy/GEO & Données (`T2A || T2B || T2C`)

1. **Entrants requis** :
   - `ADR_00_STACK_DECISION.md` et `HANDOFF.md` validés au **Stop Gate #1**.
2. **Actions & Prompts exacts (exécutables en parallèle sans collision de fichiers)** :
   - **Volet `T2A` - Design System & Typographie Optique (`FICHE_04`)** :
     ```text
     Exécute /agency-design-system sur @[chemin_du_projet_x] :
     Génère tokens.json (règle 60-30-10, tabular-nums sur tous les montants, contraste --text-muted >= 4.5:1), sélectionne l'Archétype A à E adapté au secteur sans écraser une charte cliente validée, et applique l'échelle optique au seuil de 20px.
     ```
   - **Volet `T2B` - Copywriting Persuasif en 7 Temps, Clarté Éditoriale & Référencement IA (`GEO 2026`)** :
     ```text
     Exécute /agency-copy-geo-2026 sur @[chemin_du_projet_x] :
     Produis 00_ENTITY_TRUTH.json, 01_CADRAGE_ET_STACK/GLOSSAIRE_EDITORIAL.json (registre tu/vous par surface + table Jargon banni -> Mot simple), public/llms.txt, le balisage JSON-LD @graph et la copie structurée selon l'entonnoir en 7 temps (cadrage prix inversé, accroche <= 12 mots ponctuée d'un point, tandem Double CTA Pilule + Chevron, preuves BLUF logées en SSR dans les tiroirs Bento '+').
     ```
   - **Volet `T2C` - Cartographie Relationnelle `UDPF (G2/G3)`, Schéma de Données, `RLS` & Contrat Front/Back** *(obligatoire pour `Profils B, C, D, E`)* :
     ```text
     Exécute /agency-data-devops et digital-product-blueprint (Gates G2/G3) sur @[chemin_du_projet_x] :
     1. Formalise le Registre Relationnel (ACTEUR -> ACTION/EVENT -> RESSOURCE -> ETAT sous POLITIQUE/PERMISSION avec identifiants stables ACT-, REL-, DATA-, API-, EVT-, TEST-, en séparant Commande et Événement) dans 01_CADRAGE_ET_STACK/udpf/02_relational_blueprint.md et 05_data_contract.md.
     2. Fige CONTRAT_DONNEES_FRONT_BACK.md (montants en entiers *_int, zéro flottant financier), le schéma SQL/Prisma avec Row Level Security (RLS) actif par tenant_id et la table immuable AuditLog.
     ```
3. **Preuves physiques produites sur disque** :
   - `tokens.json`, `GLOSSAIRE_EDITORIAL.json`, fichiers de copie et `public/llms.txt`, `01_CADRAGE_ET_STACK/udpf/02_relational_blueprint.md`, `CONTRAT_DONNEES_FRONT_BACK.md`, `prisma/schema.prisma` ou migrations SQL `RLS` (selon profil).
4. **Sondes de contrôle déterministes** :
   ```powershell
   python ".agents/skills/digital-product-blueprint/scripts/check_blueprint.py" "<chemin_du_projet_x>"
   node "06_ECOSYSTEME/agency-design-system/scripts/verify_design_system_probe.js" "<chemin_du_projet_x>"
   node "06_ECOSYSTEME/agency-copy-geo-2026/scripts/verify_geo_deliverables.js" "<chemin_du_projet_x>"
   # Pour Profils B à E :
   node "06_ECOSYSTEME/agency-data-devops/scripts/verify_data_devops_probe.js" "<chemin_du_projet_x>"
   ```
5. **STOP GATE HUMAIN #2 (Validation Créative, Clarté Éditoriale & Contrat de Données)** :
   - **Le *Human Architect* valide** : le respect de l'identité visuelle client, l'exactitude des tarifs/promesses dans `00_ENTITY_TRUTH.json`, le registre `tu`/`vous` et les termes simples de `GLOSSAIRE_EDITORIAL.json`, ainsi que le contrat JSON Front/Back avant le lancement du chantier de code.

---

### `SOP-03` : Construction du Produit Exécutable & Ingénierie IA (`T3 : SPEC -> REAL PRODUCT`)

> C'est ici que le projet quitte le stade **`SPEC_ONLY`** (`NOT VERIFIED`) pour devenir un **logiciel exécutable réel**.

1. **Entrants requis** :
   - Livrables `T2A`, `T2B` et `T2C` validés au **Stop Gate #2**.
2. **Actions & Prompts exacts** :
   - **Cadence proportionnée anti-*Context-Collapse* (`Politique Clean Slices 85/15`)** :
     - **`Profils A & B`** : construction directe en **1 passe unique** après le **Stop Gate #2** (`/web-builder-pro` + `frontend-implementation`).
     - **`Profils C, D & E`** : interdiction de coder l'application d'un seul bloc ; découper `CONTRAT_DONNEES_FRONT_BACK.md` et `02_relational_blueprint.md` en **3 à 5 Tranches Verticales (*Vertical Slices*)** cadrées par le gabarit `.agents/skills/digital-product-blueprint/templates/agent-task.md` (`04_agent_task.md`) et livrées séquentiellement :
       1. *Tranche 1* : Schéma de données, Authentification, `RLS` & permissions `RBAC`,
       2. *Tranche 2* : Référentiels & lectures métier déterministes,
       3. *Tranche 3* : Flux transactionnels (`*_int`), `AuditLog` immuable (`+ SyncQueue` en `Profil D`),
       4. *Tranche 4* : Adaptateur `AI Gateway` + `evals/golden_cases.json` + `evals/token_policy.json` (si `Critère n°7 >= 1`).
       Chaque tranche valide sa compilation, ses tests unitaires sur le noyau pur et un commit Git ciblé avant d'exécuter `/compact`.
   - **Architecture `Clean Code 85/15` obligatoire** :
     - Séparer physiquement le **Noyau Métier Pur (`85 %`, `domain/`)** `100 %` déterministe et testable hors réseau des **Adaptateurs I/O & IA (`15 %`, `adapters/`)**, avec clauses de garde plates (*early return*), *Rule of Three* et cible **`<= 300` lignes par fichier applicatif** (hors migrations et types générés).
   - Choisir le constructeur correspondant au profil verrouillé :
     - `Profil A / B` : `/web-builder-pro` (+ `frontend-implementation`)
     - `Profil C` : `/saas-builder-pro` (+ `frontend-implementation` & `backend-review` en mode `workspace: "share"` sur périmètres disjoints)
     - `Profil D` : `/mobile-builder-pro`
   - **Exigences obligatoires de construction** :
     - **Garde-fous UX/UI, Passe de Finition & Clarté Éditoriale** : `<input>` / `<select>` / `<textarea>` à **`>= 16px`** sur mobile (zéro zoom forcé iOS), cibles tactiles **`>= 48x48px`**, séparation stricte Vitrine Marketing vs Interfaces Métier `/dashboard` ou `/pos` (pas de Hero `80px` ni de *Cross-sell* dans un outil de gestion), passe finale en 4 temps **`Distill -> Clarify -> Polish -> Harden`** (`ux-ui-review` §3 : `text-wrap: balance`, zéro cartes imbriquées, transitions 100 % GPU, 10 règles `unslop`), et respect de `GLOSSAIRE_EDITORIAL.json` sur toute la micro-copie applicative (erreurs `4xx/5xx` lisibles sans jargon serveur, boutons courts `<= 15 car.`, SMS `<= 160 car.` et parité stricte des variables `{var}` entre langues `i18n`).
     - **Garde-fous IA en Production (`ai-production-engineering`, si `Critère n°7 >= 1`)** :
       1. Passer 100 % des appels modèles par une **AI Gateway serveur** (timeout, budget mensuel dur, cache, *fallback* modèle secondaire).
       2. Injecter `{ user_id, tenant_id, role }` **côté serveur hors du prompt** dans les filtres `SQL/pgvector` et les outils (anti-*Confused Deputy*).
       3. Encadrer les documents externes contre la *Prompt Injection*, valider les sorties JSON par schéma strict (`Zod`/`Pydantic`) et imposer une confirmation humaine (*HITL*) avant toute écriture ou transaction critique.
       4. Journaliser chaque exécution IA avec un `trace_id` masqué (*redacted*) et créer `evals/golden_cases.json` (`>= 20` cas représentatifs, pièges métier et attaques).
   - **Coupe-circuit d'auto-correction (`AGENTS.md` §2)** : après **3 tentatives infructueuses** sur un même blocage technique, arrêter immédiatement les essais, exposer un diagnostic factuel et demander l'arbitrage du *Human Architect*.
3. **Preuves physiques produites sur disque** :
   - Code source applicatif complet et compilable (`src/`, `app/`, `index.html`, routes serveur, tests, et `evals/golden_cases.json` si IA active).
4. **Sondes de contrôle déterministes** :
   ```powershell
   # Compilation / build selon la stack + sonde de build du profil :
   npm run build   # (ou tsc --noEmit)
   node "06_ECOSYSTEME/web-builder-pro/scripts/verify_web_build_probe.js" "<chemin_du_projet_x>"
   # (ou verify_saas_build_probe.js / verify_mobile_build_probe.js selon le profil)
   ```
5. **Décision de passage** : build compilé avec `code retour 0` -> passage immédiat à la recette `SOP-04`.

---

### `SOP-04` : Recette Fonctionnelle, Validation Visuelle & Evals IA (`T4`)

1. **Entrants requis** :
   - Application compilable et exécutable localement issue de `SOP-03`.
2. **Actions & Commandes exactes** :
   - **Audit QA par typologie** : exécuter `/web-qa-auditor`, `/saas-qa-auditor` ou `/mobile-qa-auditor`.
   - **Validation visuelle réelle dans le navigateur (`visual-validation`, Agent 06)** :
     - Démarrer le serveur local et vérifier le rendu réel en **Desktop (`1440x900`)** et **Mobile (`390x844`)**.
     - Vérifier l'absence de débordement horizontal, l'absence d'erreur console/réseau (`HTTP 4xx/5xx`), le fonctionnement des tiroirs progressifs `+` et la présence des preuves factuelles (`BROWSER_HOST_FACTS` + captures).
   - **Exécution des sondes déterministes** :
     ```powershell
     # 1. Hygiène constitutionnelle, clarté éditoriale/i18n + sonde QA universelle du profil :
     node "06_ECOSYSTEME/agency-guardrails-zero-error/scripts/zero_error_gate.js" "<chemin_du_projet_x>"
     node ".agents/skills/release-quality-gate/scripts/verify_editorial_probe.js" "<chemin_du_projet_x>"
     node "06_ECOSYSTEME/web-qa-auditor/scripts/universal_web_probe.js" "<chemin_du_projet_x>"
     # (ou universal_saas_probe.js / universal_mobile_probe.js selon le profil)

     # 2. Sonde d'ingénierie IA (obligatoire avec --require-evals --strict-tokens dès que Critère n°7 >= 1 en mode runtime) :
     node ".agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js" "<chemin_du_projet_x>" --require-evals --strict-tokens
     ```
3. **Preuves physiques produites sur disque** :
   - Captures d'écran Desktop & Mobile vérifiées, suites de tests unitaires/E2E et rapport d'évaluation IA au vert.
4. **Sonde de contrôle déterministe** :
   - Code retour `0` sur le build, les tests et l'ensemble des sondes ci-dessus.
5. **Décision de passage** : zéro anomalie bloquante (`FAIL`) -> ouverture du verrou de pré-production et des livrables `SOP-05`.

---

### `SOP-05` : Verrou Pré-Production `Bloc 06`, *Restore Drill* & Remise Client (`T5`)

1. **Entrants requis** :
   - Produit validé en `SOP-04` et environnement cible préparé.
2. **Actions & Commandes exactes** :
   - **1. Dossier de Sûreté Pré-Production (`Profils B, C, D, E`)** :
     - Copier `.agents/skills/release-quality-gate/resources/template_production_readiness.md` vers `<chemin_du_projet_x>/PRODUCTION_READINESS.md`.
     - Définir `RPO` et `RTO`, documenter la sauvegarde des **4 actifs vitaux** (`1. Base SQL`, `2. Buckets fichiers sources RAG`, `3. Prompts/Schémas/Evals Git`, `4. Export local SyncQueue Offline`).
     - **Exécuter un véritable test de restauration (*Restore Drill*)** sur une instance isolée et renseigner la date réelle (`YYYY-MM-DD`) ainsi que `Statut Restore Drill : VALIDE`.
   - **2. Génération des 6 Packs Clé-en-Main Client (`07_LIVRABLES_CLIENT/` via `/agency-livrables-pro`)** :
     ```text
     Exécute /agency-livrables-pro sur @[chemin_du_projet_x] :
     Génère dans 07_LIVRABLES_CLIENT/ les 6 packs de remise client conformes au code réel (zéro tiret U+2014, fiches métiers <= 80 lignes).
     ```
   - **3. Exécution des deux coupe-circuits finaux** :
     ```powershell
     node ".agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js" "<chemin_du_projet_x>" --strict-prod
     node "06_ECOSYSTEME/agency-livrables-pro/scripts/verify_deliverables_probe.js" "<chemin_du_projet_x>"
     ```
3. **Preuves physiques produites sur disque** :
   - `PRODUCTION_READINESS.md` validé (`Profils B-E`), `07_LIVRABLES_CLIENT/` complet (6 packs vérifiés) et arbre Git propre (`git status --short` vide après commit ciblé fichier par fichier).
4. **Sondes de contrôle déterministes** :
   - `verify_production_gate_probe.js --strict-prod` (`VERDICT PRE-PROD : PASS`) **et** `verify_deliverables_probe.js` (`"status": "PASS"`).
5. **STOP GATE HUMAIN #3 (Autorisation Finale de Mise en Production & Handover)** :
   - **Seul le *Human Architect* autorise la mise en ligne et la remise finale** au vu du rapport `release-quality-gate`.

---

### `SOP-06` : Exploitation Continue & Surveillance Anti-Dérive (`Post-Livraison`)

Une fois le produit en service, la fiabilité dans le temps repose sur **2 rituels automatisés en lecture seule** (`0` fichier modifié) :

| Fréquence | Commande Exécutable (ou Automatisation Antigravity) | Ce qui est contrôlé automatiquement |
| :--- | :--- | :--- |
| **Chaque Semaine** *(Lundi 09h00)* | `pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Hebdomadaire` | Intégrité `.agents/`, zéro violation `zero_error_gate.js`, propreté Git, fraîcheur de `/llms.txt` (`<= 30 j`) et validité JSON de `evals/golden_cases.json`. |
| **Chaque Mois** *(1er du mois 09h00)* | `pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Mensuel` | Audit complet `MODEL -> REAL PRODUCT`, `Bloc 06` et non-dérive éditoriale/`i18n` (`verify_editorial_probe.js`) sur chaque projet actif + contrôle d'expiration du dernier *Restore Drill* (`<= 90 j`). |
| **À chaque cas limite en production** | Ajout d'une entrée dans `<projet>/evals/golden_cases.json` puis `verify_ai_engineering_probe.js --require-evals` | Empêche toute régression future lors d'un changement de prompt ou de version de modèle LLM. |

---

## 2. Référentiel Complet des Livrables Remis par `Projet [X]` (Les 3 Lots)

Chaque projet mené jusqu'au **Stop Gate #3 (`SOP-05`)** livre exactement **3 lots tangibles et audités** :

### Lot A : Produit Logiciel Exécutable, Design & Socle GEO/IA (`SOP-02` à `SOP-04`)

| Livrable Technique | Contenu & Preuve Attendue | Profils Concernés |
| :--- | :--- | :---: |
| **Code Applicatif Compilé** | Front-end (`>= 16px` sur inputs mobiles, cibles `>= 48px`), API/Back-end, tests automatisés et captures certifiées `1440x900` / `390x844`. | **`A, B, C, D, E`** |
| **Design System Sémantique** | `tokens.json` (`60-30-10`, entiers `tabular-nums`, contraste `--text-muted >= 4.5:1`, Bascule Optique `20px`). | **`A, B, C, D`** |
| **Pack Référencement & GEO IA** | `00_ENTITY_TRUTH.json`, `public/llms.txt` et balisage structuré `JSON-LD @graph` + blocs BLUF rendus en SSR. | **`A, B, C`** *(volet public)* |
| **Données, `RLS` & Auditabilité** | `CONTRAT_DONNEES_FRONT_BACK.md` (montants entiers `*_int`), schéma `SQL/Prisma` avec `RLS` par `tenant_id` et table immuable `AuditLog` (`+ SQLite/SyncQueue` en `Profil D`). | **`B, C, D, E`** |
| **Socle Ingénierie IA en Production** | **AI Gateway** serveur (plafond coût + cache + *fallback*), propagation `{ user_id, tenant_id, role }` hors prompt, `trace_id` masqué et `evals/golden_cases.json` (`>= 20` cas). | Tout projet avec **`Critère n°7 >= 1`** |

### Lot B : Dossier de Sûreté Pré-Production (`Bloc 06`)

| Livrable de Sûreté | Contenu & Preuve Attendue | Profils Concernés |
| :--- | :--- | :---: |
| **`PRODUCTION_READINESS.md`** | Objectifs `RPO` / `RTO`, sauvegarde coordonnée des **4 actifs vitaux** (`SQL`, `Buckets RAG`, `Git Prompts/Evals`, `SyncQueue`) et date réelle du dernier **test de restauration (*Restore Drill : VALIDE*)**. | **`B, C, D, E`** *(Git taggé suffisant en `Profil A`)* |
| **Certificat `verify_production_gate_probe.js`** | Preuve exécutable `PASS` sur les Piliers `0` (produit réel), `A` (JWT vérifiés), `B` (zéro secret working tree + `git log`), `C` (logs masqués) et `D` (*Restore Drill*). | **`A, B, C, D, E`** |

### Lot C : Les 6 Packs de Remise Clé-en-Main Client (`07_LIVRABLES_CLIENT/`)

Générés à partir du code réel par `/agency-livrables-pro` et contrôlés par `verify_deliverables_probe.js` :

| N° | Fichier / Dossier dans `07_LIVRABLES_CLIENT/` | Contenu Opérationnel Remis au Client | Règle de Contrôle |
| :---: | :--- | :--- | :--- |
| **1** | `01_DOSSIER_STRATEGIQUE_AMDEC_ET_PLAQUETTE.md` | Synthèse stratégique, matrice de maîtrise des risques (**AMDEC**) reliée aux garde-fous du code et **plaquette commerciale B2B** prête à diffuser. | Obligatoire (`0` tiret `U+2014`) |
| **2** | `02_FICHES_METIERS_PAR_ROLE/*.md` | **1 Fiche "1 Page Recto" par rôle réel** (Gérant, Caissier, Opérateur, Responsable `/admin`) : 5 actions clés, 3 interdits bloqués et arbre d'urgence. | Strictement **`<= 80` lignes** par fiche |
| **3** | `03_WORKFLOWS_ONBOARDING_ET_BASCULEMENT_J0.md` | Mode d'emploi autonome `/admin` (`tarifs_phares`, `disponibilite_active`), protocole de reprise sans coupure (**Cutover J-0**) et scripts d'avis clients. | Obligatoire (`0` tiret `U+2014`) |
| **4** | `04_KIT_TERRAIN_A5_AUDIO_ET_QUIZ.md` | Affichettes de poste **`A5`** en 5 étapes visuelles + QR code, script audio de prise en main (`3 min`) et **quiz de validation (10 questions)** avant remise des accès. | Obligatoire (`0` tiret `U+2014`) |
| **5** | `05_DOSSIER_TECHNIQUE_DESIGN_ET_PRINT.md` | Dossier d'architecture *Code-First*, passerelle **Print `FOGRA39`** (`HEX <-> CMJN <-> Pantone`), supports phygitaux QR `?utm_source=phygital_qr` (`Bleed 3 mm`, `300 DPI`), gabarits facture `A4` / ticket `80 mm` (ou kit App Store / Google Play en `Profil D`). | Obligatoire (`0` tiret `U+2014`) |
| **6** | `06_PV_RECETTE_OHADA_ET_CONTRAT_TMA.md` | **PV de Recette Définitive** avec **clause de réserve de propriété intellectuelle** jusqu'à paiement intégral, contrats-types récurrents et grille SLA/TMA. | Obligatoire (`0` tiret `U+2014`) |

---

## 3. Fiches d'Exécution & Livrables Spécifiques par Cas d'Usage (`CU-A` à `CU-E`)

Alors que les procédures `SOP-00` à `SOP-06` fixent l'ossature commune de gouvernance, chaque famille de `Projet [X]` mobilise des **orchestrateurs, garde-fous techniques, sondes et livrables proportionnés** afin d'éviter à la fois la sous-spécification (`SPEC_ONLY`) et la sur-ingénierie inutile.

### 3.0 Matrice Comparative Rapide (`CU-A` à `CU-E`)

| Code | Cas d'Usage Type | Dossier & Orchestrateur | Stack & Mode IA (`Critère n°7`) | Spécificités Lot A & Lot B (`Bloc 06`) | Spécificités Lot C (`07_LIVRABLES_CLIENT/`) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **`CU-A`** | **Site Vitrine, Landing Page & Offre Événementielle** (`Profil A`) | `01_SITES_WEB/`<br/>`/master-web-az` | HTML/CSS/JS ou Astro/Vite (`< 500 ms`), `/admin` JSON.<br/>IA : `NONE (0/5)` ou `BUILD_TIME (1/5)`. | Zéro `Prisma`/SQL ni `golden_cases.json`. Git taggé + `verify_production_gate_probe.js => PASS` (sans `PRODUCTION_READINESS.md`). | 2 fiches `<= 80 l.` (*Leads* & `/admin`), bascule DNS directe, plaquette PDF + Support Phygital QR (`Bleed 3 mm`). |
| **`CU-B`** | **Web Dynamique, E-Commerce, Réservation & FAQ IA** (`Profil B`) | `01_SITES_WEB/`<br/>`/master-web-az` *(SSR)* | `Next.js App Router` + `Supabase RLS` + Webhooks HMAC.<br/>IA : `NONE` ou `PUBLIC_READONLY (2/5)`. | Entiers `*_int`, **AI Gateway** publique (rate-limit + cache) + `evals >= 20`. `PRODUCTION_READINESS.md` + *Restore Drill* `VALIDE`. | 3 fiches `<= 80 l.` (*Catalogue, Commandes, SAV*), *Cutover J-0* CSV catalogue, bons `A4` & encarts colis QR avis. |
| **`CU-C`** | **Logiciel Métier SaaS, ERP, Caisse POS & Portail `RBAC`** (`Profil C`) | `05_APPLICATIONS/`<br/>`/master-saas-az` | `Next.js / Node TS` + `Prisma` + `PostgreSQL RLS`.<br/>IA : `NONE` ou `TENANT_RAG_HITL (3/5)`. | Scission Vitrine `!=` HUD `12-14px`, *Soft Delete*, `AuditLog`, tests E2E 4 rôles RBAC. `PRODUCTION_READINESS.md` + *Restore Drill* `VALIDE`. | 1 fiche `<= 80 l.` par rôle RBAC, *Cutover J-0* comptable/stock + double commande `48h`, Facture `A4` & Ticket `80 mm`. |
| **`CU-D`** | **App Mobile Native iOS/Android & PWA *Offline-First*** (`Profil D`) | `05_APPLICATIONS/`<br/>`/master-mobile-az` | `Expo / React Native` + `PWA` + `SQLite / SyncQueue`.<br/>IA : `NONE` ou `OFFLINE_ASYNC_QUEUE (4/5)`. | *Thumb-Zone* `<= 3 taps`, `expo-secure-store`, conflits idempotents. `PRODUCTION_READINESS.md` (export `SyncQueue`) + *Restore Drill* `VALIDE`. | Fiches terrain hors-ligne, mémo `A5` plastifiable + audio `3 min`, Kit **ASO App Store / Google Play** + QR d'installation. |
| **`CU-E`** | **Pipeline d'Automatisation, Data & Agent IA Batch** (`Profil E`) | `04_AUTOMATISATION_DATA/`<br/>`Data-DevOps` + `AI-Eng` | Workers `Node / Python`, Webhooks HMAC, SQL.<br/>IA : `BATCH_WORKFLOW (5/5)` (ou `NONE`). | Idempotence, `Zod/Pydantic`, file de quarantaine (*DLQ*), `evals >= 20` (sans `tokens.json` ni `llms.txt` si sans UI publique) + *Restore Drill*. | 2 fiches (*Superviseur Flux* & *Quarantaine HITL*), *Cutover J-0* en mode *Shadow 48h* (`écart === 0`), fiche *Kill-Switch*. |

---

### 3.1 Fiche `CU-A` : Site Vitrine, Landing Page Haute Conversion & Offre Événementielle (`Profil A`)

- **Cible & Emplacement** : `01_SITES_WEB/<nom-projet-x>` | **Parcours 1 (Court)** | Commande maître : `/master-web-az` | Fiche `UDPF` : `.agents/skills/digital-product-blueprint/references/profiles/A-vitrine.md`.
- **Architecture & Mode IA (`SOP-01`)** :
  - Stack statique ou hybride ultra-rapide (`HTML5/CSS3/JS` modulaire ou `Astro/Vite`, chargement `< 500 ms`), couplée à un pont d'administration léger `/admin` par contrat JSON (`tarifs_phares`, `disponibilite_active`, `bandeau_alerte`).
  - `Mode IA` verrouillé sur `NONE (0/5)` ou `BUILD_TIME (1/5)` : aucun appel LLM direct n'est exposé au visiteur en production.
- **Exécution Spécifique & Sondes (`SOP-02` à `SOP-04`)** :
  - **`T2A / T2B`** : application intégrale de `FICHE_04` (Bascule Optique au seuil `20px`, accroche Hero `<= 12 mots` ponctuée d'un point, cadrage prix inversé, tandem Double CTA `Pilule + Lien Chevron`, preuves BLUF `40-55 mots` rendues en SSR dans les tiroirs Bento `+`), `00_ENTITY_TRUTH.json`, `public/llms.txt` et `JSON-LD @graph`. *Pas de volet `T2C` SQL/Prisma.*
  - **`T3 / T4`** : `/web-builder-pro` puis `/web-qa-auditor` + validation navigateur réelle (`1440x900` et `390x844`, champs `<input >= 16px>`, cibles tactiles `>= 48x48px`).
  - **Chaîne de sondes** :
    ```powershell
    node "06_ECOSYSTEME/agency-design-system/scripts/verify_design_system_probe.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/agency-copy-geo-2026/scripts/verify_geo_deliverables.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/web-builder-pro/scripts/verify_web_build_probe.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/web-qa-auditor/scripts/universal_web_probe.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/master-web-az/scripts/master_web_pipeline_probe.js" "<chemin_du_projet_x>"
    ```
- **Livrables Spécifiques (`SOP-05`)** :
  - **Lot A** : code compilé + pont JSON `/admin` + `tokens.json` + pack GEO IA (`00_ENTITY_TRUTH.json`, `llms.txt`, `JSON-LD`). *Non requis : `schema.prisma`, `AuditLog` SQL, `evals/golden_cases.json`.*
  - **Lot B** : dépôt Git propre et taggé + `verify_production_gate_probe.js "<chemin_du_projet_x>"` (`PASS` sans obligation de `PRODUCTION_READINESS.md`).
  - **Lot C (`07_LIVRABLES_CLIENT/`)** :
    - `02_FICHES_METIERS_PAR_ROLE/` : 2 fiches `<= 80 lignes` (*Opérateur Réception Leads WhatsApp/Appel* et *Responsable Mise à Jour Tarifs `/admin`*).
    - `03_WORKFLOWS_ONBOARDING_ET_BASCULEMENT_J0.md` : check-list DNS/SSL sans coupure et test réel bout-en-bout des formulaires et liens profonds WhatsApp.
    - `05_DOSSIER_TECHNIQUE_DESIGN_ET_PRINT.md` : feuille `@media print` (plaquette B2B PDF), correspondances `FOGRA39` et **Support Phygital QR** (`?utm_source=phygital_qr` pour comptoir, vitrine ou carte de visite, `Bleed 3 mm`, `300 DPI`).

---

### 3.2 Fiche `CU-B` : Plateforme Web Dynamique, E-Commerce, Réservation & FAQ IA Publique (`Profil B`)

- **Cible & Emplacement** : `01_SITES_WEB/<nom-projet-x>` | **Parcours 2 (Standard)** | Commande maître : `/master-web-az` (profil `Next.js SSR` connecté) | Fiche `UDPF` : `.agents/skills/digital-product-blueprint/references/profiles/B-transaction.md`.
- **Architecture & Mode IA (`SOP-01`)** :
  - `Next.js App Router (SSR)` + `PostgreSQL / Supabase` avec `Row Level Security (RLS)` + passerelle de paiement ou d'agenda avec webhooks signés HMAC.
  - `Mode IA` : `NONE (0/5)` ou `PUBLIC_READONLY (2/5)` (assistant public de réponse sur catalogue/FAQ en lecture seule stricte, sans aucun outil d'écriture ou de modification de commande).
- **Exécution Spécifique & Sondes (`SOP-02` à `SOP-04`)** :
  - **`T2A / T2B / T2C`** : Design Optique `20px` + pack GEO IA complet + `CONTRAT_DONNEES_FRONT_BACK.md` (prix unitaires, remises, frais de livraison et acomptes stockés en entiers `*_int`), politiques `RLS` séparant lecture catalogue public et écritures authentifiées.
  - **`T3 / T4`** : si `PUBLIC_READONLY` est activé, passage obligatoire par une **AI Gateway serveur** (limitation de débit par IP, cache de réponses fréquentes, plafond budgétaire mensuel dur, filtrage anti-*Prompt Injection*) et création de `evals/golden_cases.json` (`>= 20` cas couvrant ruptures de stock, tarifs exacts et tentatives de manipulation de prix).
  - **Chaîne de sondes** : sondes complètes de `CU-A` **+** :
    ```powershell
    node "06_ECOSYSTEME/agency-data-devops/scripts/verify_data_devops_probe.js" "<chemin_du_projet_x>"
    # Si Mode IA PUBLIC_READONLY actif :
    node ".agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js" "<chemin_du_projet_x>" --require-evals
    ```
- **Livrables Spécifiques (`SOP-05`)** :
  - **Lot A** : plateforme SSR compilée + migrations SQL `RLS` + gestionnaire de webhooks idempotent + pack GEO IA (+ `AI Gateway` et `golden_cases.json` si IA active).
  - **Lot B** : `PRODUCTION_READINESS.md` renseigné (`RPO/RTO` sur commandes/réservations et médias) + **Restore Drill daté `VALIDE`** + `verify_production_gate_probe.js --strict-prod => PASS`.
  - **Lot C (`07_LIVRABLES_CLIENT/`)** :
    - `02_FICHES_METIERS_PAR_ROLE/` : 3 fiches `<= 80 lignes` (*Gestionnaire Catalogue & Prix*, *Opérateur Commandes / Planning*, *Agent SAV & Avoirs*).
    - `03_WORKFLOWS_ONBOARDING_ET_BASCULEMENT_J0.md` : **Cutover J-0** incluant le gel temporaire des stocks, l'import CSV initial des produits/tarifs et une transaction test réelle vérifiée avant ouverture publique.
    - `05_DOSSIER_TECHNIQUE_DESIGN_ET_PRINT.md` : gabarits de bon de commande/livraison `A4` et encarts colis / chevalets comptoir QR de collecte d'avis (`Bleed 3 mm`, `FOGRA39`).

---

### 3.3 Fiche `CU-C` : Logiciel Métier SaaS, ERP, Caisse POS & Portail Multi-Rôles `RBAC` (`Profil C`)

- **Cible & Emplacement** : `05_APPLICATIONS/<nom-projet-x>` | **Parcours 3 (Critique)** | Commande maître : `/master-saas-az` | Fiche `UDPF` : `.agents/skills/digital-product-blueprint/references/profiles/C-saas.md`.
- **Architecture & Mode IA (`SOP-01`)** :
  - `Next.js Fullstack / Node.js TypeScript` + `Prisma` + `PostgreSQL / Supabase` multi-tenant sous `RLS` strict.
  - `Mode IA` : `NONE (0/5)` ou `TENANT_RAG_HITL (3/5)` (assistant métier ou RAG privé filtré par `tenant_id` hors prompt, avec validation humaine *HITL* obligatoire avant toute écriture comptable, modification de statut critique ou envoi client).
- **Exécution Spécifique & Sondes (`SOP-02` à `SOP-04`)** :
  - **`T2A / T2C`** : **scission ergonomique absolue** entre une éventuelle page publique et le **HUD Métier** (`/dashboard`, `/pos`, `/tickets` : typographie `12px-14px`, alignement `tabular-nums`, raccourcis clavier `F1-F12`, zéro Hero `80px` ni bloc *Cross-sell*). Schéma `Prisma/SQL` imposant montants entiers `*_int`, *Soft Delete* (`deletedAt` + écritures d'avoir, zéro `DELETE` physique financier) et table immuable `AuditLog`.
  - **`T3 / T4`** : construction parallèle par périmètres isolés (`workspace: "share"`) via `/saas-builder-pro` et recette E2E multi-personas (*Opérateur/Caissier, Gérant, Comptable, Auditeur*) via `/saas-qa-auditor`, incluant les tests d'isolation anti-IDOR entre comptes et organisations.
  - **Chaîne de sondes** :
    ```powershell
    node "06_ECOSYSTEME/agency-data-devops/scripts/verify_data_devops_probe.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/saas-builder-pro/scripts/verify_saas_build_probe.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/saas-qa-auditor/scripts/universal_saas_probe.js" "<chemin_du_projet_x>"
    # Si Mode IA TENANT_RAG_HITL actif :
    node ".agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js" "<chemin_du_projet_x>" --require-evals
    node "06_ECOSYSTEME/master-saas-az/scripts/master_saas_pipeline_probe.js" "<chemin_du_projet_x>"
    ```
- **Livrables Spécifiques (`SOP-05`)** :
  - **Lot A** : application SaaS/ERP compilée + migrations `Prisma/RLS` + `AuditLog` + suite de tests RBAC (+ pack GEO IA uniquement si le portail inclut une vitrine publique d'acquisition).
  - **Lot B** : `PRODUCTION_READINESS.md` complet (`RPO <= 15 min`, sauvegarde coordonnée `SQL + Buckets pièces justificatives/RAG + Git Prompts/Evals`) + **Restore Drill daté `VALIDE`** sur instance isolée + `verify_production_gate_probe.js --strict-prod => PASS`.
  - **Lot C (`07_LIVRABLES_CLIENT/`)** :
    - `02_FICHES_METIERS_PAR_ROLE/` : **1 fiche `<= 80 lignes` par rôle exact de la matrice RBAC** (ex. *Administrateur*, *Opérateur Terrain / Caissier*, *Client Portail*, *Comptable*).
    - `03_WORKFLOWS_ONBOARDING_ET_BASCULEMENT_J0.md` : **Protocole Cutover J-0 industriel** (arrêt programmé de l'ancien tableur/logiciel, import CSV de la balance d'ouverture, des créances/dettes et de l'inventaire physique, marche en double commande pendant `48h`).
    - `05_DOSSIER_TECHNIQUE_DESIGN_ET_PRINT.md` : gabarits d'impression **Facture / Bon d'intervention `A4`**, **Ticket thermique `58 mm / 80 mm`** et étiquettes QR d'actifs/équipements (`Bleed 3 mm`).
    - `06_PV_RECETTE_OHADA_ET_CONTRAT_TMA.md` : PV de recette contradictoire par rôle RBAC, clause de réserve de propriété intellectuelle et grille SLA métier.

---

### 3.4 Fiche `CU-D` : Application Mobile Native iOS / Android & PWA *Offline-First* (`Profil D`)

- **Cible & Emplacement** : `05_APPLICATIONS/<nom-projet-x>` | **Parcours 3 (Critique)** | Commande maître : `/master-mobile-az` | Fiche `UDPF` : `.agents/skills/digital-product-blueprint/references/profiles/D-offline.md`.
- **Architecture & Mode IA (`SOP-01`)** :
  - `Expo / React Native (TypeScript)` + `PWA` compagnon, persistance locale `expo-sqlite / MMKV` + moteur de synchronisation `SyncQueue` vers `Supabase / API REST`.
  - `Mode IA` : `NONE (0/5)` ou `OFFLINE_ASYNC_QUEUE (4/5)` (enregistrement local immédiat hors réseau et enrichissement/traitement IA asynchrone côté serveur dès reprise de connexion).
- **Exécution Spécifique & Sondes (`SOP-02` à `SOP-04`)** :
  - **`T2A / T2C`** : ergonomie **Thumb-Zone** (`<= 3 taps` pour l'action principale, zones tactiles `>= 48x48dp`), respect strict des encoches (`SafeAreaView`), contraste plein soleil (*Sun Mode*) + thème Dark OLED `#09090B`, microcopy d'écran `<= 8 mots`. Contrat de synchronisation muni d'une clé d'idempotence (`idempotencyKey`) et d'une règle explicite de résolution de conflits sans perte silencieuse.
  - **`T3 / T4`** : stockage exclusif des jetons et secrets locaux dans **`expo-secure-store`** (zéro jeton en clair dans `AsyncStorage`), validation du cycle `Mode Avion -> Saisie locale -> Retour réseau -> SyncQueue vidée sans doublon`, contrôle visuel sur `375x812` et petit écran `320x568`.
  - **Chaîne de sondes** :
    ```powershell
    node "06_ECOSYSTEME/agency-design-system/scripts/verify_design_system_probe.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/agency-data-devops/scripts/verify_data_devops_probe.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/mobile-builder-pro/scripts/verify_mobile_build_probe.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/mobile-qa-auditor/scripts/universal_mobile_probe.js" "<chemin_du_projet_x>"
    # Si Mode IA OFFLINE_ASYNC_QUEUE actif :
    node ".agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js" "<chemin_du_projet_x>" --require-evals
    node "06_ECOSYSTEME/master-mobile-az/scripts/master_mobile_pipeline_probe.js" "<chemin_du_projet_x>"
    ```
- **Livrables Spécifiques (`SOP-05`)** :
  - **Lot A** : application mobile/PWA compilée (`tsc --noEmit`, configuration `app.json` / `eas.json`), base locale `SQLite` + `SyncQueue` testée hors-ligne, `tokens.json` mobile.
  - **Lot B** : `PRODUCTION_READINESS.md` couvrant obligatoirement le **4e actif vital (`Export local de secours de la SyncQueue Offline` avant toute migration de schéma mobile)** + **Restore Drill daté `VALIDE`** + `verify_production_gate_probe.js --strict-prod => PASS`.
  - **Lot C (`07_LIVRABLES_CLIENT/`)** :
    - `02_FICHES_METIERS_PAR_ROLE/` : fiches terrain `<= 80 lignes` (*Agent Terrain Mode Hors-Ligne*, *Superviseur Synchronisation / Back-Office*).
    - `04_KIT_TERRAIN_A5_AUDIO_ET_QUIZ.md` : mémo visuel **`A5` plastifiable** (5 gestes clés + procédure en zone blanche), audio `3 min` et quiz `10 questions`.
    - `05_DOSSIER_TECHNIQUE_DESIGN_ET_PRINT.md` : **Kit complet de soumission Apple App Store & Google Play** (métadonnées ASO, captures normalisées, politique de confidentialité et justification détaillée des permissions caméra/GPS/notifications) + **Affichette QR d'installation directe** (`Bleed 3 mm`).

---

### 3.5 Fiche `CU-E` : Pipeline d'Automatisation, Extraction Data & Agent IA Batch (`Profil E`)

- **Cible & Emplacement** : `04_AUTOMATISATION_DATA/<nom-projet-x>` | **Parcours 3 (Critique)** | Chaîne dédiée : `/agency-cadrage-360` -> `/agency-tech-radar` (`Profil E`) -> `/agency-data-devops` + `ai-production-engineering` + `backend-review` + `release-quality-gate` | Fiche `UDPF` : `.agents/skills/digital-product-blueprint/references/profiles/E-automation.md`.
- **Architecture & Mode IA (`SOP-01`)** :
  - Services et workers `Node.js / TypeScript` ou `Python`, connecteurs API / Webhooks signés HMAC, files de traitement asynchrones et persistance `PostgreSQL`.
  - `Mode IA` : `BATCH_WORKFLOW (5/5)` pour l'extraction documentaire, la classification ou le rapprochement structuré à grande échelle (ou `NONE` pour un pipeline ETL purement déterministe).
- **Exécution Spécifique & Sondes (`SOP-02` à `SOP-04`)** :
  - **`T2C`** : contrat de schéma d'entrée/sortie strict (`Zod` / `Pydantic`), clés d'idempotence sur chaque lot ou webhook entrant (zéro double exécution en cas de *retry*), table `AuditLog` et **file de quarantaine (*Dead-Letter Queue*)** isolant tout document ambigu ou corrompu sans interrompre le lot global.
  - **`T3 / T4`** : **AI Gateway serveur** avec plafond de coût par lot (*batch*), validation structurelle stricte des sorties JSON, routage automatique vers revue humaine (*HITL*) sous un seuil de confiance défini, masquage PII dans les traces (`trace_id` *redacted*) et jeu `evals/golden_cases.json` (`>= 20` documents/payloads représentatifs anonymisés, cas tordus et injections).
  - **Chaîne de sondes** :
    ```powershell
    node "06_ECOSYSTEME/agency-data-devops/scripts/verify_data_devops_probe.js" "<chemin_du_projet_x>"
    node "06_ECOSYSTEME/agency-guardrails-zero-error/scripts/zero_error_gate.js" "<chemin_du_projet_x>"
    node ".agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js" "<chemin_du_projet_x>" --require-evals
    ```
- **Livrables Spécifiques (`SOP-05`)** :
  - **Lot A** : code des workers, connecteurs et schémas `Zod/Pydantic` compilés et testés, migrations SQL `RLS`/`AuditLog`, `evals/golden_cases.json`. *Non requis en l'absence d'interface web publique : `tokens.json`, `public/llms.txt`, `JSON-LD`.*
  - **Lot B** : `PRODUCTION_READINESS.md` documentant la procédure de rejeu idempotent (*replay* sans doublon de facturation ni d'envoi externe), la sauvegarde SQL/fichiers sources et le **Restore Drill daté `VALIDE`** + `verify_production_gate_probe.js --strict-prod => PASS`.
  - **Lot C (`07_LIVRABLES_CLIENT/`)** :
    - `02_FICHES_METIERS_PAR_ROLE/` : 2 fiches `<= 80 lignes` (*Superviseur des Flux Automatisés* et *Opérateur de Traitement de la Quarantaine / Revue HITL*).
    - `03_WORKFLOWS_ONBOARDING_ET_BASCULEMENT_J0.md` : **Cutover J-0 en mode *Shadow / Dry-Run*** (exécution parallèle à blanc sur flux réel pendant `24h` à `48h`, vérification d'écart nul avant activation des écritures sortantes).
    - `05_DOSSIER_TECHNIQUE_DESIGN_ET_PRINT.md` : cartographie des flux/webhooks, table des codes d'alerte et fiche de poste `A4/A5` d'arrêt d'urgence (*Kill-Switch* opérationnel).

---

## 4. Grille de Décision Officielle & Gestion des Incidents

| Statut Officiel | Signification Opérationnelle | Action Requise |
| :---: | :--- | :--- |
| **`PASS`** | 100 % des preuves techniques, visuelles, sécurité `Bloc 06`, *Restore Drill* et `07_LIVRABLES_CLIENT/` sont vérifiées. | Prêt pour signature du *Human Architect* et mise en production. |
| **`PASS WITH WARNINGS`** | Contrôles critiques validés ; réserves mineures non bloquantes (ex. `llms.txt > 30 j` ou fichiers Git en attente). | Livraison possible après revue explicite des avertissements. |
| **`NOT VERIFIED`** | Produit encore au stade `SPEC_ONLY` (`0` code exécutable) **ou** preuve d'exploitation manquante (`Restore Drill` non testé/expiré, navigateur non vérifié). | **Mise en production interdite** : compléter la construction ou exécuter la preuve manquante. |
| **`FAIL`** | Au moins une faille bloquante détectée (erreur de build, secret exposé, `jwt.decode` sans `verify`, `U+2014`, fiche métier `> 80` lignes, régression fonctionnelle). | **Arrêt immédiat** : corriger l'anomalie et ré-exécuter les sondes `SOP-04` et `SOP-05`. |

### Procédure d'Urgence en Cas d'Incident ou Besoin de Retour Arrière
- **Code applicatif** : identifier le dernier commit sain via `git log --oneline -n 10` et effectuer un `git revert <hash>` ciblé (jamais de `git reset --hard` destructif).
- **Données & Actifs IA (`Profils B à E`)** : suivre la séquence documentée dans le `PRODUCTION_READINESS.md` du projet (restauration point-in-time SQL alignée sur l'instantané des buckets RAG et le tag Git des prompts).
- **Couche de gouvernance agentique seule** : `pwsh -NoProfile -File "docs/agent-architecture/rollback-architecture.ps1" -DryRun` (simulation sans suppression).
