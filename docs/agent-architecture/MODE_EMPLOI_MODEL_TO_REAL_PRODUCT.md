# Mode d'Emploi Pratique : Piloter un `Projet [X]` de `J0` à la Mise en Production (`MODEL -> REAL PRODUCT`)

Ce document est le **guide opérateur pas-à-pas** destiné au *Human Architect* dans Google Antigravity (`agy`).
- Le **référentiel normatif** (`docs/agent-architecture/MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md`) définit **quoi** livrer et **quelles règles** contrôler pour chaque profil (`CU-A` à `CU-E`).
- Ce **mode d'emploi** montre **comment agir concrètement, clic par clic et commande par commande**, depuis la réception d'un besoin jusqu'à la remise client signée et la surveillance post-livraison.

---

## 0. Boussole de Démarrage en 30 Secondes

### 0.1 Choisissez votre situation de départ

| Votre Situation Actuelle | Par où commencer ? |
| :--- | :--- |
| **1. Nouveau `Projet [X]` client qui démarre de zéro** | Suivez dans l'ordre l'**Étape 1** (boîte étanche) puis copiez le prompt correspondant à votre cas (`CU-A` à `CU-E`) à l'**Étape 2**. |
| **2. Dossier `SPEC_ONLY` existant** *(brief ou cahier des charges Markdown déjà présent, mais `0` code exécutable / statut `NOT VERIFIED`)* | Vérifiez l'isolation à l'**Étape 1.3**, puis utilisez directement le **Prompt Spécial de Reprise `SPEC_ONLY -> REAL PRODUCT` (§2.6)**. |
| **3. Produit déjà codé à auditer, cartographier ou faire évoluer sans régression** | Lancez d'abord un audit en lecture seule (`/plan` + `project-audit` + `digital-product-blueprint` pour la matrice `D1-D9` et le Registre Relationnel `G2/G3`), ou utilisez directement la **Recette Spéciale Clarté Éditoriale & `i18n` (§2.7)** pour assainir les textes sans casser le code. |

### 0.2 Mémo des Commandes Rapides Antigravity (`Slash Commands`)

| Commande Chat | Quand l'utiliser concrètement ? |
| :--- | :--- |
| `/plan` | **Toujours au démarrage d'une étape structurante** : oblige l'agent à soumettre un plan vérifiable avant de toucher au code. |
| `/grill-me` | Lorsque le besoin client comporte encore des zones grises : l'agent vous pose les questions d'arbitrage avant de figer le cadrage. |
| `/teamwork` | Pour paralléliser proprement les vagues `T2A || T2B || T2C` ou Front/Back (`T3`) sur des périmètres de fichiers disjoints. |
| `/boost` | Sur une architecture complexe (`CU-C`, `CU-D`, `CU-E`) nécessitant une revue multi-perspectives approfondie. |
| `/browser` | Lors de la recette visuelle réelle (`SOP-04`) sur serveur local ou application web. |
| `/goal` | Pour confier un chantier long de construction/tests (`SOP-03` -> `SOP-04`) après validation du **Stop Gate #2**. |
| `/compact` | Dès qu'une session devient longue (par exemple après un Stop Gate validé) pour libérer la fenêtre de contexte sans perdre le fil. |
| `/schedule` | Pour programmer les rituels automatiques en lecture seule (`SOP-06` hebdomadaire et mensuel). |
| `/learn` | Après un arbitrage ou une résolution technique inédite que vous souhaitez capitaliser durablement. |

### 0.3 Règle d'Or d'Économie de Tokens (Politique Optimiste *Fast-Path First*)

- **Côté Conception Antigravity (`SOP-00` -> `SOP-06`)** : ne demandez jamais à l'agent de "tout relire par précaution". L'orchestrateur lit d'abord les contrats courts (`ADR_00`, `tokens.json`, `CONTRAT_DONNEES_FRONT_BACK.md`, `HANDOFF.md <= 150 lignes`), lance les **sondes déterministes à `0` token** (`node ..._probe.js`) avant toute relecture globale, et vous pouvez taper `/compact` après chaque **Stop Gate validé (`#1` et `#2`)** puisque l'état est sauvegardé sur disque.
- **Côté Produit IA en Production (`CU-B` à `CU-E` avec IA runtime)** : copiez `.agents/skills/ai-production-engineering/resources/template_token_policy.json` vers `<projet>/evals/token_policy.json` afin d'activer la cascade **`Tier 0` (`0` token : `Zod`/SQL/cache) -> `Tier 1` (`flash` + `Prompt caching` + `Top-K <= 5`) -> `Tier 2` (`pro` sur signal d'échec uniquement)** et les seuils optimistes de quota (`80 %` repli `Tier 1`, `100 %` repli déterministe `Tier 0`).

---

## Étape 1 (`Minute 0 -> 5`) : Préparer la Boîte Étanche du `Projet [X]` (`SOP-00`)

### 1.1 Choisir le bon dossier selon votre Cas d'Usage (`CU-A` à `CU-E`)
Nommez toujours le dossier en minuscules, sans accents ni espaces (ex. `portail-logistique-b2b`) :
- **`CU-A` (Site Vitrine / Landing Page)** ou **`CU-B` (Web Dynamique / E-Commerce / FAQ IA)** : `01_SITES_WEB/<nom-projet-x>`
- **`CU-C` (SaaS / ERP / POS / Portail RBAC)** ou **`CU-D` (App Mobile Native / PWA Offline)** : `05_APPLICATIONS/<nom-projet-x>`
- **`CU-E` (Pipeline d'Automatisation / Data / Agent IA Batch)** : `04_AUTOMATISATION_DATA/<nom-projet-x>`

### 1.2 Initialiser l'arborescence sécurisée en 1 commande (Terminal PowerShell)

- **Option A - Sous-projet créé à l'intérieur de ce workspace maître** :
  ```powershell
  pwsh -NoProfile -File "06_ECOSYSTEME/init_or_clean_project.ps1" -ProjectPath "05_APPLICATIONS/mon-projet-x"
  ```
- **Option B - Nouveau workspace autonome externe (recommandé pour un dépôt client dédié)** :
  ```powershell
  # 1. Tester d'abord à blanc (n'écrit rien) :
  pwsh -NoProfile -File "docs/agent-architecture/install-onograph-architecture.ps1" -TargetWorkspace "D:\MES_PROJETS\MON_PROJET_X" -DryRun

  # 2. Installer réellement la gouvernance ONOGRAPH v1.0 + initialiser Git :
  pwsh -NoProfile -File "docs/agent-architecture/install-onograph-architecture.ps1" -TargetWorkspace "D:\MES_PROJETS\MON_PROJET_X" -Apply -InitGitIfMissing
  ```
  *Règle importante (`ADR-006`) : sur un dépôt Git tout neuf, créez un premier commit initial puis réouvrez la fenêtre Antigravity (`Reload Window`) afin d'activer les espaces isolés `workspace: "share"` et `"branch"`.*

### 1.3 Déposer les documents du client sans exposer aucun secret
1. Glissez les documents non sensibles (brief, tarifs officiels, catalogue, logo vectoriel, photos) dans `<chemin_du_projet_x>/00_BRIEF_ET_INTRANTS/`.
2. Glissez **tous les identifiants, mots de passe, clés API ou jetons** exclusivement dans `<chemin_du_projet_x>/00_BRIEF_ET_INTRANTS/_COFFRE_ACCES_HORS_GIT/` (exclu de Git par `.gitignore`).

### 1.4 Vérifier que la boîte projet est propre avant de lancer l'agent
```powershell
node ".agents/skills/release-quality-gate/scripts/validate_architecture.js" "."
node "06_ECOSYSTEME/agency-guardrails-zero-error/scripts/zero_error_gate.js" "<chemin_du_projet_x>"
```
Dès que le terminal affiche `VERDICT SONDE : PASS` et `[ZERO-ERROR-GATE : GO]`, passez à l'**Étape 2**.

---

## Étape 2 : Copier-Coller le Prompt de Lancement dans Antigravity

Choisissez **un seul bloc** ci-dessous selon votre cas d'usage, remplacez les crochets `[...]` et envoyez-le dans le chat Antigravity.

### 2.1 Cas `CU-A` : Site Vitrine, Landing Page Haute Conversion ou Page Événementielle (`Profil A`)
```text
/plan /teamwork
Applique le manuel MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md (Fiche CU-A / Profil A) avec /master-web-az sur @[01_SITES_WEB/mon-projet-x] :
- Client & Activité : [Nom et métier du client]
- Objectif principal de conversion : [Ex. Appel direct / WhatsApp / Demande de devis]
- Mode IA : [NONE ou BUILD_TIME - aucun appel LLM au runtime visiteur]
Exécute d'abord uniquement SOP-01 (Cadrage 6 CDC + Tech Radar ADR_00_STACK_DECISION.md + HANDOFF.md <= 150 lignes), passe les sondes T1/T1.5 et arrête-toi au STOP GATE #1 pour ma validation avant toute suite.
```

### 2.2 Cas `CU-B` : Plateforme Web Dynamique, E-Commerce, Réservation ou FAQ IA Publique (`Profil B`)
```text
/plan /teamwork
Applique le manuel MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md (Fiche CU-B / Profil B) avec /master-web-az (mode Next.js SSR connecté) sur @[01_SITES_WEB/mon-projet-x] :
- Client & Modèle économique : [Boutique / Réservation / Catalogue dynamique - Devise entière *_int]
- Paiement / Connecteurs prévus : [Ex. Stripe / Mobile Money / Agenda - webhooks signés HMAC]
- Mode IA & Plafond mensuel : [NONE ou PUBLIC_READONLY derrière AI Gateway - Budget max : X EUR ou FCFA/mois]
Exécute uniquement SOP-01, vérifie les sondes init_cadrage_probe.js + verify_tech_radar_probe.js + zero_error_gate.js, puis attends mon feu vert au STOP GATE #1.
```

### 2.3 Cas `CU-C` : Logiciel Métier SaaS, ERP, Caisse POS ou Portail Multi-Rôles `RBAC` (`Profil C`)
```text
/plan /teamwork
Applique le manuel MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md (Fiche CU-C / Profil C) avec /master-saas-az sur @[05_APPLICATIONS/mon-projet-x] :
- Métier & Rôles RBAC attendus : [Ex. Administrateur, Opérateur/Caissier, Client Portail, Comptable]
- Règles financières : [Devise stockée en entiers *_int, Soft Delete obligatoire, table immuable AuditLog, isolation PostgreSQL RLS par tenant_id]
- Mode IA & Plafond mensuel : [NONE ou TENANT_RAG_HITL avec confirmation humaine obligatoire - Budget max : X/mois]
Exécute uniquement SOP-01, lance les sondes déterministes T1/T1.5 et présente-moi le dossier au STOP GATE #1 sans écrire de code applicatif.
```

### 2.4 Cas `CU-D` : Application Mobile Native iOS / Android & PWA *Offline-First* (`Profil D`)
```text
/plan /teamwork
Applique le manuel MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md (Fiche CU-D / Profil D) avec /master-mobile-az sur @[05_APPLICATIONS/mon-projet-x] :
- Usage terrain & Cibles : [Expo iOS/Android + PWA compagnon - utilisation possible hors réseau]
- Exigences critiques : [Thumb-Zone <= 3 taps, SQLite + SyncQueue idempotente, jetons dans expo-secure-store uniquement]
- Mode IA : [NONE ou OFFLINE_ASYNC_QUEUE]
Exécute uniquement SOP-01, passe les sondes T1/T1.5 et arrête-toi au STOP GATE #1 pour validation.
```

### 2.5 Cas `CU-E` : Pipeline d'Automatisation, Extraction Data & Agent IA Batch (`Profil E`)
```text
/plan
Applique le manuel MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md (Fiche CU-E / Profil E) sur @[04_AUTOMATISATION_DATA/mon-projet-x] :
- Flux entrant & Sortie attendue : [Ex. Webhooks / Documents PDF -> Extraction JSON structurée -> Base PostgreSQL]
- Garde-fous obligatoires : [Idempotence HMAC, validation stricte Zod/Pydantic, file de quarantaine DLQ + revue HITL, AI Gateway avec quota par lot]
Exécute d'abord SOP-01 (/agency-cadrage-360 + /agency-tech-radar Profil E), passe les sondes et soumets l'architecture au STOP GATE #1.
```

### 2.6 Recette Spéciale : Transformer un Dossier `SPEC_ONLY` Existant en `REAL PRODUCT`
Utilisez ce prompt lorsqu'un dossier contient déjà un plan ou des spécifications Markdown mais aucun logiciel compilé :
```text
/plan
Ce dossier @[chemin_du_projet_x] est actuellement au stade SPEC_ONLY (spécifications présentes, 0 code exécutable).
En suivant MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md et le skill digital-product-blueprint (UDPF) :
1. Audite l'existant sans rien supprimer (distingue VERIFIE, OBSERVE, HYPOTHESE, INCONNU sur les axes D1-D9) et identifie sa fiche exacte (CU-A à CU-E) ainsi que son parcours via scripts/assess.py.
2. Complète uniquement les pièces manquantes de SOP-01 et SOP-02 (01_CADRAGE_ET_STACK/udpf/, ADR_00_STACK_DECISION.md, tokens.json, 02_relational_blueprint.md et CONTRAT_DONNEES_FRONT_BACK.md) en préservant les règles métier et la charte déjà définies.
3. Soumets-moi le plan de construction exécutable (SOP-03) pour validation avant de générer le code source.
```

### 2.7 Recette Spéciale : Refonte « Clarté Éditoriale & Gouvernance Durable » sur Produit Existant (Zéro Régression)
Utilisez ce prompt en **Mode `BUILD_TIME`** pour assainir tous les textes visibles d'une application déjà codée (dictionnaires `i18n`, erreurs API/UI, e-mails/SMS/WhatsApp, fiches métiers) sans toucher à la logique métier :
```text
/plan
Exécute une refonte "Clarté Éditoriale & Gouvernance Durable" (Mode BUILD_TIME, 0 régression) sur @[chemin_du_projet_x] en 6 phases strictes :
1. Cartographie en lecture seule : recense les dictionnaires i18n, textes UI en dur, erreurs 4xx/5xx, e-mails/SMS/WhatsApp et métadonnées SEO, en excluant routes, clés JSON, colonnes SQL, enums techniques et docs d'architecture (ADR, CONTRAT_DONNEES, llms.txt BLUF).
2. Filet de sécurité : inventorie toutes les variables dynamiques ({var}, {{var}}, %s, <0>), sanctuarise 100 % des montants/dates/contacts/URLs, repère les tests E2E couplés au texte (getByText) et vérifie les zones courtes (boutons <= 15 car., SMS <= 160 car.).
3. Glossaire unique : crée 01_CADRAGE_ET_STACK/GLOSSAIRE_EDITORIAL.json depuis .agents/skills/ux-ui-review/resources/template_glossaire_editorial.json (registre tu/vous par surface + 10-30 termes Jargon technique -> Mot simple niveau 12 ans sans ton enfantin) et attends ma validation avant réécriture.
4. Réécriture incrémentale en 4 lots atomiques (Lot 1 i18n -> Lot 2 Parcours critiques -> Lot 3 Erreurs & SMS/Emails/WhatsApp -> Lot 4 Écrans secondaires & SEO), avec build + git diff après chaque lot (0 tiret U+2014/U+2013, 0 cliché IA).
5. Garde-fou CI : exécute node ".agents/skills/release-quality-gate/scripts/verify_editorial_probe.js" "<chemin_du_projet_x>" --strict-glossary (encodage UTF-8, parité exacte des placeholders entre langues, anti-slop).
6. Recette finale : build + tests unitaires/E2E + contrôle visuel Desktop 1440x900 & Mobile 390x844 + audit git diff confirmant 0 % de dérive sur les chiffres, prix, dates et variables dynamiques.
```

---

## Étape 3 : Piloter les 3 Stop Gates Humains (Vos Interventions Décisives)

À chaque Stop Gate, l'agent s'arrête et vous présente ses livrables et sorties de sondes. Voici votre check-list de décision en 2 minutes :

### 3.1 Au `STOP GATE #1` (Fin `SOP-01` : Stratégie, Triage `UDPF D1-D9` & Stack)
Ouvrez `<projet>/01_CADRAGE_ET_STACK/ADR_00_STACK_DECISION.md` (ainsi que `01_CADRAGE_ET_STACK/udpf/project_assessment.json` et `01_diagnostic.md`) et vérifiez 3 points :
1. Le cas d'usage retenu (`CU-A` à `CU-E`) et son parcours (`1 Court`, `2 Standard`, `3 Critique` calculé par `assess.py`) correspondent bien à la complexité et aux risques réels du besoin.
2. Les tarifs, devises et règles juridiques proviennent bien de vos documents clients (distinction explicite `VERIFIE / OBSERVE / HYPOTHESE / INCONNU`, aucun chiffre inventé).
3. Si l'IA est utilisée (`Critère n°7 >= 1`), le mode exact et le plafond budgétaire mensuel sont écrits noir sur blanc.

- **Pour autoriser la suite**, répondez dans le chat :
  ```text
  GO Stop Gate #1 validé. Lance maintenant SOP-02 (fondations T2A, T2B et T2C incluant le Registre Relationnel 02_relational_blueprint.md selon la fiche du projet), exécute les sondes correspondantes et arrête-toi au STOP GATE #2.
  ```

### 3.2 Au `STOP GATE #2` (Fin `SOP-02` : Design, Copy/GEO, Cartographie Relationnelle & Contrat de Données)
Vérifiez 3 points avant d'autoriser l'écriture du code :
1. **Identité visuelle (`tokens.json`)** : la charte du client est respectée, le contraste `--text-muted >= 4.5:1` et la Bascule Optique `20px` sont actifs.
2. **Vérité métier & Clarté éditoriale (`00_ENTITY_TRUTH.json` + `GLOSSAIRE_EDITORIAL.json`)** : l'accroche Hero (`<= 12 mots` avec point final), les preuves, les prix, le pronom d'adresse (`tu`/`vous`) et les remplacements simples sans jargon serveur sont exacts.
3. **Cartographie relationnelle & Contrat de données (`02_relational_blueprint.md` + `CONTRAT_DONNEES_FRONT_BACK.md`, si `CU-B` à `CU-E`)** : le registre `ACT -> REL -> DATA -> EVT -> TEST` distingue bien commandes et événements, tous les montants sont en entiers `*_int`, les politiques `RLS` et `AuditLog` sont définies.

- **Pour `CU-A` et `CU-B` (construction directe en 1 passe `SOP-03` -> `SOP-04`)**, répondez :
  ```text
  GO Stop Gate #2 validé. Exécute maintenant SOP-03 en 1 passe propre (frontière Clean Code 85/15, fichiers <= 300 lignes) puis SOP-04 (audit QA, validation navigateur Desktop 1440x900 & Mobile 390x844 et sondes déterministes). Présente-moi les preuves complètes avant SOP-05.
  ```
- **Pour `CU-C`, `CU-D` et `CU-E` (construction par Tranches Verticales sans dérive de contexte)**, répondez :
  ```text
  GO Stop Gate #2 validé. Découpe maintenant SOP-03 en 3 à 5 Tranches Verticales (1. Auth/RLS/RBAC -> 2. Référentiels -> 3. Flux *_int & AuditLog/SyncQueue -> 4. AI Gateway + evals/ si applicable), en respectant la frontière Noyau Pur 85% / Adaptateurs 15% (fichiers <= 300 lignes). Exécute d'abord la Tranche 1 (code + tests unitaires + build) et arrête-toi pour commit et /compact avant la Tranche 2.
  ```
  *(Astuce : tapez `/compact` avant d'envoyer ce message et après chaque tranche validée).*

### 3.3 Comment réagir si l'agent s'arrête pendant `SOP-03` ou `SOP-04` ?
Deux cas normaux de sécurité peuvent demander votre arbitrage :
- **Coupe-circuit des 3 essais** : si un bug résiste à 3 tentatives, l'agent stoppe ses modifications et expose les causes probables + options A/B. Tranchez simplement en 1 phrase (`"Applique l'option A"`).
- **Portail protégé, CAPTCHA ou paiement lors du test navigateur** : l'agent ne contourne jamais un contrôle d'accès. Complétez l'étape vous-même dans le navigateur intégré d'Antigravity puis écrivez : `"C'est fait dans l'onglet ouvert, reprends la vérification."`

---

## Étape 4 : Clôturer la Pré-Production (`SOP-05`) & Signer le `STOP GATE #3`

Une fois le code compilé et la recette `SOP-04` au vert :

### 4.1 Exécuter le *Restore Drill* (obligatoire pour `CU-B`, `CU-C`, `CU-D`, `CU-E` ; non requis pour `CU-A`)
1. Copiez le modèle officiel vers la racine du projet :
   ```powershell
   Copy-Item ".agents/skills/release-quality-gate/resources/template_production_readiness.md" "<chemin_du_projet_x>/PRODUCTION_READINESS.md"
   ```
2. Renseignez les objectifs `RPO` / `RTO` et la sauvegarde des actifs du projet (`SQL`, `Buckets fichiers/RAG`, `Git Prompts/Evals`, et `Export SyncQueue` en `CU-D`).
3. **Effectuez une vraie restauration test** de votre sauvegarde sur une base ou instance isolée de pré-production et vérifiez l'intégrité d'un enregistrement métier.
4. Dans `<chemin_du_projet_x>/PRODUCTION_READINESS.md`, inscrivez la date du jour (`YYYY-MM-DD`) et remplacez `NON TESTE` par :
   ```markdown
   - Statut Restore Drill : VALIDE
   - Date du dernier Restore Drill reussi : 2026-11-14
   ```

### 4.2 Générer les 6 Packs de Remise Client (`07_LIVRABLES_CLIENT/`)
Envoyez dans le chat Antigravity :
```text
Exécute SOP-05 avec /agency-livrables-pro sur @[chemin_du_projet_x] :
Génère les 6 packs adaptés à la fiche du projet dans 07_LIVRABLES_CLIENT/ (alignement strict sur le code réel, fiches par rôle <= 80 lignes, zéro tiret U+2014), puis lance verify_production_gate_probe.js --strict-prod et verify_deliverables_probe.js.
```

### 4.3 Contrôler vous-même les 2 coupe-circuits finaux dans le terminal
```powershell
# Pour CU-A (sans --strict-prod si pas de base de données) :
node ".agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js" "<chemin_du_projet_x>"

# Pour CU-B, CU-C, CU-D, CU-E (mode strict pré-production) :
node ".agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js" "<chemin_du_projet_x>" --strict-prod

# Pour TOUS les cas d'usage (CU-A à CU-E) :
node "06_ECOSYSTEME/agency-livrables-pro/scripts/verify_deliverables_probe.js" "<chemin_du_projet_x>"
```
- **Condition absolue du `STOP GATE #3`** : vous ne mettez en ligne que lorsque les sondes affichent **`PASS`** et que l'état Git est propre après un commit ciblé fichier par fichier (`git add "fichier1" "fichier2"` -> `git commit`).

---

## Étape 5 : Conduire la Remise Client en 30 Minutes & Activer `SOP-06`

### 5.1 Ordre recommandé en réunion de livraison client (`07_LIVRABLES_CLIENT/`)
1. **Minutes 0 -> 10 (Démonstration Live)** : parcours réel Desktop + Mobile sur l'application compilée (`Lot A`).
2. **Minutes 10 -> 20 (Prise en Main Équipe)** : remise des fiches `1 page <= 80 lignes` (`02_FICHES_METIERS_PAR_ROLE/`), du mémo `A5` + capsule audio `3 min` et validation du quiz `10 questions` avant remise des identifiants (`04_KIT_TERRAIN_A5_AUDIO_ET_QUIZ.md`).
3. **Minutes 20 -> 25 (Bascule Opérationnelle & Supports Physiques)** : application du protocole **Cutover J-0** (`03_WORKFLOWS...` : DNS direct en `CU-A`, CSV catalogue en `CU-B`, balance/stock + double commande `48h` en `CU-C`, Shadow `48h` en `CU-E`) et remise des supports Print `FOGRA39` / QR / Kit ASO (`05_DOSSIER_TECHNIQUE...`).
4. **Minutes 25 -> 30 (Clôture Juridique & TMA)** : signature contradictoire de `06_PV_RECETTE_OHADA_ET_CONTRAT_TMA.md` (incluant la **réserve de propriété intellectuelle jusqu'à complet paiement**) et démarrage du suivi SLA/TMA.

### 5.2 Activer l'exploitation continue en lecture seule (`SOP-06`)
- **En ligne de commande** ou via **`Automations -> Create with Prompt`** (prompts prêts dans `docs/agent-architecture/operations-guide.md` §3) :
  ```powershell
  # Chaque lundi à 09h00 :
  pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Hebdomadaire

  # Le 1er de chaque mois à 09h00 :
  pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Mensuel
  ```
- **À chaque cas limite IA découvert en exploitation** : ajoutez le cas dans `<projet>/evals/golden_cases.json` puis relancez :
  ```powershell
  node ".agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js" "<chemin_du_projet_x>" --require-evals --strict-tokens
  ```

---

## 6. Guide de Dépannage Express ("Symptôme -> Action Immédiate")

| Message ou Blocage Observé | Cause Exacte | Action Immédiate pour Débloquer |
| :--- | :--- | :--- |
| `NOT VERIFIED : Dossier au stade SPEC_ONLY (0 fichier executable)` | Le dossier ne contient encore que du Markdown, sans code applicatif. | Lancez le **Prompt Spécial §2.6** puis exécutez `SOP-03` (`/web`, `/saas` ou `/mobile-builder-pro`). |
| `NOT VERIFIED : Statut Restore Drill non valide` *(ou `> 90 jours`)* | `PRODUCTION_READINESS.md` absent, encore à `NON TESTE`, ou test de restauration trimestriel expiré. | Réalisez un test de restauration sur instance isolée et mettez à jour la date + `Statut Restore Drill : VALIDE` (§4.1). |
| `NO-GO : Politique optimiste evals/token_policy.json absente` | Un mode IA runtime est contrôlé sous `--strict-tokens` sans contrat de cascade ni bornes de sortie. | Copiez `.agents/skills/ai-production-engineering/resources/template_token_policy.json` vers `<projet>/evals/token_policy.json`, bornez `max_output_tokens` par route et relancez `verify_ai_engineering_probe.js`. |
| `FAIL : Caractere U+2014 ou U+2013 interdit` | Un tiret cadratin ou demi-cadratin s'est glissé dans un texte ou livrable. | Remplacez-le par un tiret standard `-` (`U+002D`) ou `:` puis relancez `zero_error_gate.js` et `verify_editorial_probe.js`. |
| `FAIL : Placeholders dynamiques desalignes` | Une traduction `i18n` a omis ou renommé une variable dynamique (`{amount}`, `{{count}}`, `%s`). | Alignez exactement les variables de la clé signalée sur le fichier de langue de référence puis relancez `verify_editorial_probe.js`. |
| `FAIL : Encodage UTF-8 corrompu (mojibake)` | Un fichier de langue ou d'interface a été ré-encodé en Latin-1/Windows-1252 (`Ã©` au lieu de `é`). | Ré-enregistrez le fichier en `UTF-8 sans BOM`, restaurez les accents français et relancez `verify_editorial_probe.js`. |
| `FAIL : Fiche metier depasse 80 lignes` | Une fiche dans `02_FICHES_METIERS_PAR_ROLE/` est trop verbeuse. | Demandez à `/agency-livrables-pro` de condenser la fiche en format strict "1 Page Recto" (`<= 80` lignes). |
| `FAIL : jwt.decode sans verification cryptographique` | Un jeton est décodé sans contrôle de signature côté serveur. | Remplacez par `jwt.verify(...)` / `jose.jwtVerify(...)` et relancez `verify_production_gate_probe.js`. |
| Erreur lors de l'utilisation de `workspace: "share"` ou `"branch"` | Le dépôt Git vient d'être créé sans premier commit ou sans rechargement de l'IDE. | Faites un premier commit (`git add` ciblé + `git commit`) puis relancez la fenêtre Antigravity (`Reload Window`). |
| Réponses plus lentes en fin de longue session | Le contexte accumulé des vagues précédentes devient volumineux. | Vérifiez que `.agents/teamwork/HANDOFF.md` est à jour, puis tapez `/compact` dans le chat. |
| Besoin d'annuler un commit problématique en urgence | Régression introduite par le dernier lot de code. | Identifiez le commit via `git log --oneline -n 5` et exécutez `git revert <hash>` (jamais `git reset --hard`). |
