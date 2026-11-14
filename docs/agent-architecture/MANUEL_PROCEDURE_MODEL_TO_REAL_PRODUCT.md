# Manuel de Procédure Opérationnelle (SOP) : `MODEL -> REAL PRODUCT`

Ce manuel constitue la **procédure opérationnelle standard unique (Runbook)** du système universel **ONOGRAPH v1.0**. Il relie de manière chronologique :
1. **La doctrine fondamentale** (`00_FONDATIONS/FICHE_01` à `FICHE_04`),
2. **L'usine de production multi-agents `T0 -> T5`** (`06_ECOSYSTEME/`),
3. **La gouvernance et les sondes déterministes `Bloc 06`** (`AGENTS.md`, `.agents/` et `docs/agent-architecture/`).

> **Principe Directeur `MODEL -> REAL PRODUCT`** : un échange dans le chat, un prompt ou un cahier des charges Markdown (`SPEC_ONLY`) n'est **jamais** un produit. Un `Projet [X]` ne devient un **Produit Réel (`REAL PRODUCT`)** qu'après franchissement vérifié des **7 procédures séquentielles (`SOP-00` à `SOP-06`)** et signature des **3 Stop Gates Humains**.

---

## 0. Table d'Orientation Rapide : Quel Parcours pour Votre `Projet [X]` ?

Avant de démarrer, identifiez la trajectoire proportionnée au besoin réel afin d'éviter à la fois la sous-sécurisation et la sur-ingénierie :

| Parcours | Profils Cibles | Cas d'Usage Typiques (`Projet [X]`) | Étapes Obligatoires | Exigence Pré-Prod (`SOP-05`) |
| :--- | :---: | :--- | :--- | :--- |
| **1. Parcours Court** | **`Profil A`** | Site vitrine haute conversion, Landing Page, One-Page événementielle sans base SQL ni IA temps réel (`Mode IA : NONE` ou `BUILD_TIME`). | `SOP-00` -> `SOP-01` -> `SOP-02 (T2A+T2B)` -> `SOP-03` -> `SOP-04` -> `SOP-05 (Git/CDN)` -> `SOP-06` | Code exécutable présent + `zero_error_gate.js` + `verify_production_gate_probe.js => PASS` |
| **2. Parcours Standard** | **`Profil B`** | Site dynamique Next.js/Astro, E-commerce léger, Catalogue connecté ou Assistant FAQ public en lecture seule (`PUBLIC_READONLY`). | Cycle complet `SOP-00` à `SOP-06` avec **AI Gateway** si IA active. | `PRODUCTION_READINESS.md` + *Restore Drill* daté + `--strict-prod => PASS` |
| **3. Parcours Critique** | **`Profils C, D, E`** | SaaS Multi-Rôles (`RBAC`), Portail Client/Métier, ERP/POS, App Mobile Offline-First (`Expo`), Pipeline d'automatisation ou RAG privé (`TENANT_RAG_HITL`, `OFFLINE_ASYNC_QUEUE`, `BATCH_WORKFLOW`). | Cycle intégral `SOP-00` à `SOP-06` incluant `RLS`, `AuditLog` immuable, `evals/golden_cases.json` (`>= 20` cas) et validation *HITL*. | `PRODUCTION_READINESS.md` (4 actifs) + *Restore Drill* validé + `--strict-prod => PASS` |

---

## 1. Les 7 Procédures Opérationnelles Standard (`SOP-00` à `SOP-06`)

Chaque procédure applique la règle invariable des **5 éléments** : `Entrants` -> `Action / Commande` -> `Preuves sur disque` -> `Sonde déterministe` -> `Décision Humaine`.

---

### `SOP-00` : Amorçage, Coffre Hors-Git & Isolation du `Projet [X]` (`J0 - 5 min`)

1. **Entrants requis** :
   - Nom normalisé du projet (sans espaces ni accents pour le web : `mon-projet-x`) et documents bruts transmis par le client (notes, grille tarifaire, logos, accès).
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
4. **Sonde de contrôle déterministe** :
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
   - **Étape `T1.5` (Arbitrage Stack & Architecture IA)** :
     ```text
     /plan
     Exécute /agency-tech-radar sur @[chemin_du_projet_x] :
     Évalue les 7 critères décisionnels (dont le Critère n°7 d'Ingénierie IA de FICHE_03) et verrouille le Profil Technologique (A à E) ainsi que le Mode IA dans ADR_00_STACK_DECISION.md. Interdiction de tout fine-tuning prématuré.
     ```
3. **Preuves physiques produites sur disque** :
   - `01_CADRAGE_ET_STACK/` complet, `.agents/teamwork/HANDOFF.md` (`<= 150` lignes) et `ADR_00_STACK_DECISION.md` mentionnant explicitement :
     - `PROFIL A`, `PROFIL B`, `PROFIL C`, `PROFIL D` ou `PROFIL E`,
     - `Mode IA` : `NONE` (`0/5`), `BUILD_TIME` (`1/5`), `PUBLIC_READONLY` (`2/5`), `TENANT_RAG_HITL` (`3/5`), `OFFLINE_ASYNC_QUEUE` (`4/5`) ou `BATCH_WORKFLOW` (`5/5`).
4. **Sonde de contrôle déterministe** :
   ```powershell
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
   - **Volet `T2B` - Copywriting Persuasif en 7 Temps & Référencement IA (`GEO 2026`)** :
     ```text
     Exécute /agency-copy-geo-2026 sur @[chemin_du_projet_x] :
     Produis 00_ENTITY_TRUTH.json, public/llms.txt, le balisage JSON-LD @graph et la copie structurée selon l'entonnoir en 7 temps (cadrage prix inversé, accroche <= 12 mots ponctuée d'un point, tandem Double CTA Pilule + Chevron, preuves BLUF logées en SSR dans les tiroirs Bento '+').
     ```
   - **Volet `T2C` - Schéma de Données, `RLS` & Contrat Front/Back** *(obligatoire pour `Profils B, C, D, E`)* :
     ```text
     Exécute /agency-data-devops sur @[chemin_du_projet_x] :
     Fige CONTRAT_DONNEES_FRONT_BACK.md (montants en entiers *_int, zéro flottant financier), le schéma SQL/Prisma avec Row Level Security (RLS) actif par tenant_id et la table immuable AuditLog.
     ```
3. **Preuves physiques produites sur disque** :
   - `tokens.json`, fichiers de copie et `public/llms.txt`, `CONTRAT_DONNEES_FRONT_BACK.md`, `prisma/schema.prisma` ou migrations SQL `RLS` (selon profil).
4. **Sonde de contrôle déterministe** :
   ```powershell
   node "06_ECOSYSTEME/agency-guardrails-zero-error/scripts/zero_error_gate.js" "<chemin_du_projet_x>"
   ```
5. **STOP GATE HUMAIN #2 (Validation Créative & Contrat de Données)** :
   - **Le *Human Architect* valide** : le respect de l'identité visuelle client, l'exactitude des tarifs/promesses dans `00_ENTITY_TRUTH.json` et le contrat JSON Front/Back avant le lancement du chantier de code.

---

### `SOP-03` : Construction du Produit Exécutable & Ingénierie IA (`T3 : SPEC -> REAL PRODUCT`)

> C'est ici que le projet quitte le stade **`SPEC_ONLY`** (`NOT VERIFIED`) pour devenir un **logiciel exécutable réel**.

1. **Entrants requis** :
   - Livrables `T2A`, `T2B` et `T2C` validés au **Stop Gate #2**.
2. **Actions & Prompts exacts** :
   - Choisir le constructeur correspondant au profil verrouillé :
     - `Profil A / B` : `/web-builder-pro` (+ `frontend-implementation`)
     - `Profil C` : `/saas-builder-pro` (+ `frontend-implementation` & `backend-review` en mode `workspace: "share"` sur périmètres disjoints)
     - `Profil D` : `/mobile-builder-pro`
   - **Exigences obligatoires de construction** :
     - **Garde-fous UX/UI** : `<input>` / `<select>` / `<textarea>` à **`>= 16px`** sur mobile (zéro zoom forcé iOS), cibles tactiles **`>= 48x48px`**, séparation stricte Vitrine Marketing vs Interfaces Métier `/dashboard` ou `/pos` (pas de Hero `80px` ni de *Cross-sell* dans un outil de gestion).
     - **Garde-fous IA en Production (`ai-production-engineering`, si `Critère n°7 >= 1`)** :
       1. Passer 100 % des appels modèles par une **AI Gateway serveur** (timeout, budget mensuel dur, cache, *fallback* modèle secondaire).
       2. Injecter `{ user_id, tenant_id, role }` **côté serveur hors du prompt** dans les filtres `SQL/pgvector` et les outils (anti-*Confused Deputy*).
       3. Encadrer les documents externes contre la *Prompt Injection*, valider les sorties JSON par schéma strict (`Zod`/`Pydantic`) et imposer une confirmation humaine (*HITL*) avant toute écriture ou transaction critique.
       4. Journaliser chaque exécution IA avec un `trace_id` masqué (*redacted*) et créer `evals/golden_cases.json` (`>= 20` cas représentatifs, pièges métier et attaques).
   - **Coupe-circuit d'auto-correction (`AGENTS.md` §2)** : après **3 tentatives infructueuses** sur un même blocage technique, arrêter immédiatement les essais, exposer un diagnostic factuel et demander l'arbitrage du *Human Architect*.
3. **Preuves physiques produites sur disque** :
   - Code source applicatif complet et compilable (`src/`, `app/`, `index.html`, routes serveur, tests, et `evals/golden_cases.json` si IA active).
4. **Sonde de contrôle déterministe** :
   ```powershell
   # Vérification syntaxique / compilation selon la stack du projet :
   npm run build   # (ou tsc --noEmit / node --check pour Profil A)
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
     # 1. Hygiène constitutionnelle (0 tiret U+2014, 0 Lorem Ipsum, 0 fuite NEXT_PUBLIC_*SERVICE_ROLE)
     node "06_ECOSYSTEME/agency-guardrails-zero-error/scripts/zero_error_gate.js" "<chemin_du_projet_x>"

     # 2. Sonde d'ingénierie IA (obligatoire avec --require-evals dès que Critère n°7 >= 1)
     node ".agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js" "<chemin_du_projet_x>" --require-evals
     ```
3. **Preuves physiques produites sur disque** :
   - Captures d'écran Desktop & Mobile vérifiées, suites de tests unitaires/E2E et rapport d'évaluation IA au vert.
4. **Sonde de contrôle déterministe** :
   - Code retour `0` sur le build, les tests et les deux sondes ci-dessus.
5. **Décision de passage** : zéro anomalie bloquante (`FAIL`) -> ouverture du verrou de pré-production `SOP-05`.

---

### `SOP-05` : Verrou Pré-Production `Bloc 06`, *Restore Drill* & Livraison (`T5`)

1. **Entrants requis** :
   - Produit validé en `SOP-04` et environnement cible préparé.
2. **Actions & Commandes exactes** :
   - **Pour les `Profils B, C, D, E`** :
     1. Copier le gabarit `.agents/skills/release-quality-gate/resources/template_production_readiness.md` vers `<chemin_du_projet_x>/PRODUCTION_READINESS.md`.
     2. Définir `RPO` et `RTO`, documenter la sauvegarde des **4 actifs vitaux** (`1. Base SQL`, `2. Buckets fichiers sources RAG`, `3. Prompts/Schémas/Evals Git`, `4. Export local SyncQueue Offline`).
     3. **Exécuter un véritable test de restauration (*Restore Drill*)** sur une instance isolée et renseigner la date réelle (`YYYY-MM-DD`) ainsi que `Statut Restore Drill : VALIDE` dans `PRODUCTION_READINESS.md`.
   - **Lancer le coupe-circuit strict de Pré-Production (`Bloc 06`)** :
     ```powershell
     node ".agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js" "<chemin_du_projet_x>" --strict-prod
     ```
     *Contrôle simultanément : Pilier 0 (existence d'un vrai produit exécutable), Pilier A (JWT vérifiés cryptographiquement, zéro stockage clair), Pilier B (zéro secret dans le code ni dans les 30 derniers commits `git log`), Pilier C (zéro fuite dans `console.*` ou `error.stack`, présence `AuditLog`) et Pilier D (`Restore Drill = VALIDE`).*
   - **Générer le dossier de remise client (`T5`)** :
     ```text
     Exécute /agency-livrables-pro sur @[chemin_du_projet_x] :
     Génère 07_LIVRABLES_CLIENT/ (fiches pratiques 1 page par rôle, supports phygitaux QR ?utm_source=phygital_qr en FOGRA39 si applicable, guide d'exploitation et PV de Recette).
     ```
3. **Preuves physiques produites sur disque** :
   - `PRODUCTION_READINESS.md` complété et daté, `07_LIVRABLES_CLIENT/` complet et arbre Git propre (`git status --short` vide après commit ciblé fichier par fichier).
4. **Sonde de contrôle déterministe** :
   - `verify_production_gate_probe.js "<chemin_du_projet_x>" --strict-prod` doit afficher **`VERDICT PRE-PROD : PASS`** (`code 0`).
5. **STOP GATE HUMAIN #3 (Autorisation Finale de Mise en Production)** :
   - **Seul le *Human Architect* autorise la mise en ligne effective** au vu du rapport `release-quality-gate` complet. Tant qu'un *Restore Drill* réel n'a pas été exécuté sur un `Profil B à E`, le statut demeure obligatoirement `NOT VERIFIED` (jamais `PASS`).

---

### `SOP-06` : Exploitation Continue & Surveillance Anti-Dérive (`Post-Livraison`)

Une fois le produit en service, la fiabilité dans le temps repose sur **2 rituels automatisés en lecture seule** (`0` fichier modifié) :

| Fréquence | Commande Exécutable (ou Automatisation Antigravity) | Ce qui est contrôlé automatiquement |
| :--- | :--- | :--- |
| **Chaque Semaine** *(Lundi 09h00)* | `pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Hebdomadaire` | Intégrité `.agents/`, zéro violation `zero_error_gate.js`, propreté Git, fraîcheur de `/llms.txt` (`<= 30 j`) et validité JSON de `evals/golden_cases.json`. |
| **Chaque Mois** *(1er du mois 09h00)* | `pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Mensuel` | Audit complet `MODEL -> REAL PRODUCT` et `Bloc 06` sur chaque projet actif + contrôle d'expiration du dernier *Restore Drill* (`<= 90 j`). |
| **À chaque cas limite en production** | Ajout d'une entrée dans `<projet>/evals/golden_cases.json` puis `verify_ai_engineering_probe.js --require-evals` | Empêche toute régression future lors d'un changement de prompt ou de version de modèle LLM. |

---

## 2. Grille de Décision Officielle & Gestion des Incidents

| Statut Officiel | Signification Opérationnelle | Action Requise |
| :---: | :--- | :--- |
| **`PASS`** | 100 % des preuves techniques, visuelles, sécurité et *Restore Drill* sont vérifiées. | Prêt pour signature du *Human Architect* et mise en production. |
| **`PASS WITH WARNINGS`** | Contrôles critiques validés ; réserves mineures non bloquantes (ex. `llms.txt > 30 j` ou fichiers Git en attente). | Livraison possible après revue explicite des avertissements. |
| **`NOT VERIFIED`** | Produit encore au stade `SPEC_ONLY` (`0` code exécutable) **ou** preuve d'exploitation manquante (`Restore Drill` non testé/expiré, navigateur non vérifié). | **Mise en production interdite** : compléter la construction ou exécuter la preuve manquante. |
| **`FAIL`** | Au moins une faille bloquante détectée (erreur de build, secret exposé, `jwt.decode` sans `verify`, `U+2014`, régression fonctionnelle). | **Arrêt immédiat** : corriger l'anomalie et ré-exécuter les sondes `SOP-04` et `SOP-05`. |

### Procédure d'Urgence en Cas d'Incident ou Besoin de Retour Arrière
- **Code applicatif** : identifier le dernier commit sain via `git log --oneline -n 10` et effectuer un `git revert <hash>` ciblé (jamais de `git reset --hard` destructif).
- **Données & Actifs IA (`Profils B à E`)** : suivre la séquence documentée dans le `PRODUCTION_READINESS.md` du projet (restauration point-in-time SQL alignée sur l'instantané des buckets RAG et le tag Git des prompts).
- **Couche de gouvernance agentique seule** : `pwsh -NoProfile -File "docs/agent-architecture/rollback-architecture.ps1" -DryRun` (simulation sans suppression).
