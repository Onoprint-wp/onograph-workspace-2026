# Journal des Décisions Architecturales (ADR) - ONOGRAPH Agent Architecture

Ce registre consigne les choix structurants retenus lors de la conception et de la mise en place de l'environnement multi-agents ONOGRAPH dans Google Antigravity.

---

## ADR-001 - Priorisation Workspace via `.agents/skills.json` face à la saturation globale
- **Date** : 2026-11-13
- **Contexte** : L'audit Phase 0 a révélé la présence de `1 422` skills globaux dans `~/.gemini/config/skills/`, provoquant la troncature automatique du budget de contexte global et l'exclusion par défaut des skills `onograph-*` et `agency-*`.
- **Décision** : Placer les 6 nouveaux skills transversaux dans `.agents/skills/` (Priorité #1 native) et déclarer `06_ECOSYSTEME` ainsi que les 4 skills `onograph-*` (via filtre `include_only`) dans `.agents/skills.json` (Priorité #2 native), sans aucune duplication de fichiers ni altération de la configuration globale de l'utilisateur.
- **Conséquence** : Les 26 skills stratégiques d'ONOGRAPH sont systématiquement découverts en priorité maximale à l'ouverture du workspace.

---

## ADR-002 - Répartition hybride des modes d'activation dans `.agents/rules/`
- **Date** : 2026-11-13
- **Contexte** : Antigravity impose un plafond de `24 Ko` par fichier de règle et un budget cumulé de `20 000` jetons pour l'ensemble des règles permanentes (`always_on` et `AGENTS.md`).
- **Décision** : Limiter le mode permanent à `AGENTS.md` (`< 5 Ko`), `architecture.md` (`always_on`) et `security.md` (`always_on`). Configurer `code-quality.md` et `design-system.md` en `trigger: glob`, et `collaboration.md` ainsi que `testing.md` en `trigger: model_decision`.
- **Conséquence** : Consommation permanente réduite à moins de `3 000` jetons (~15 % du quota autorisé) tout en garantissant l'application automatique des règles pertinentes selon l'action en cours.

---

## ADR-003 - Initialisation Git racine en deux commits séparés (Baseline puis Architecture)
- **Date** : 2026-11-13
- **Contexte** : Les modes parallèles isolés natifs d'Antigravity (`workspace: "share"` et `workspace: "branch"` dans `invoke_subagent` et `swarm`) exigent un dépôt Git initialisé dont `HEAD` référence les fichiers du workspace.
- **Décision** : Initialiser Git (`main`) avec un `.gitignore` durci, enregistrer d'abord un commit de référence intact des 83 fichiers préexistants (`chore: baseline workspace snapshot`), puis enregistrer toute l'architecture agentique dans un second commit dédié.
- **Conséquence** : Activation complète du parallélisme natif `share`/`branch`, preuve mathématique `git diff` de non-altération des projets existants et retour arrière atomique en une commande.

---

## ADR-004 - Implémentation honnête des 7 Agents Spécialisés (Rôles logiques + Délégation native)
- **Date** : 2026-11-13
- **Contexte** : Antigravity `1.3.5` propose nativement les sous-agents intégrés (`research`, `browser`, `image-generator`, `self`), la création dynamique de session (`define_subagent`) et l'essaim (`swarm`), mais ne charge pas de fichiers statiques `.agents/subagents/` hors plugins compilés.
- **Décision** : Modéliser les Agents 01 à 07 comme responsabilités logiques adossées aux 6 `SKILL.md` de `.agents/skills/`, et les instancier en sous-agents réels via `invoke_subagent`, `define_subagent` ou `swarm` selon le besoin réel d'isolation ou de parallélisme.
- **Conséquence** : Zéro commande fictive, compatibilité 100 % native et souplesse d'exécution entre tâches légères et chantiers parallèles.

---

## ADR-005 - Finitions d'Exploitation : Parité Worktrees `.gitkeep`, Hook `PreToolUse` opt-in et Déploiement Multi-Workspaces
- **Date** : 2026-11-13
- **Contexte** : Trois besoins complémentaires ont été identifiés et validés : (1) Git ignore par défaut les dossiers vides lors de la création de copies de travail `workspace: "share"` / `"branch"`, (2) un garde-fou déterministe `PreToolUse` renforce la sécurité terminal sans gêner l'usage courant, et (3) l'architecture doit pouvoir être répliquée en une commande sur d'autres projets ONOGRAPH.
- **Décision** :
  1. Ajouter un marqueur `.gitkeep` dans les 8 répertoires initialement vides (`_RESSOURCES`, `02_SEO_ANALYTICS`, `03_DESIGN_CONTENUS/*`, `04_AUTOMATISATION_DATA/*`).
  2. Livrer `.agents/hooks.json` (`"enabled": false` par défaut, activable à la demande) couplé à `.agents/scripts/pre_tool_guard.js` (`force_ask` sur suppressions récursives, `DROP/TRUNCATE`, `git reset --hard` et déploiements prod).
  3. Fournir `docs/agent-architecture/install-onograph-architecture.ps1` (`-DryRun` par défaut) ainsi que le référentiel visuel aux couleurs souveraines ONOGRAPH (`visuel-onograph-architecture-v1.png` et `.html`).
- **Conséquence** : Arborescence 100 % identique dans les worktrees isolés `share`/`branch`, protection terminal activable sans friction et portabilité immédiate vers tous les futurs projets clients.

---

## ADR-006 - Détection VCS à l'ouverture par le Language Server Antigravity (`share` / `branch`)
- **Date** : 2026-11-13
- **Contexte** : Lors du test réel d'invocation `invoke_subagent(..., Workspace="share")` et `Workspace="branch"` au sein même de la session ayant initialisé `git init`, le moteur Antigravity a renvoyé `share workspace not supported for VCS type Unknown` et `it is in a Git repository ... that the language server did not detect when the workspace was opened; reopen the workspace to branch it with its VCS`, tandis que `git worktree add` natif fonctionne immédiatement avec les chemins comportant des espaces et les fichiers `.gitkeep`.
- **Décision** : Documenter explicitement dans `.agents/rules/collaboration.md`, `delegation-protocol.md` et `install-onograph-architecture.ps1` l'obligation de réouvrir le workspace dans Antigravity après un `git init` initial avant d'utiliser `share` ou `branch` (et d'utiliser `inherit` à périmètres disjoints durant la session d'initialisation).
- **Conséquence** : Élimination de toute erreur surprise lors de l'amorçage d'un nouveau projet client non encore versionné.

---

## ADR-007 - Doctrine Universelle d'Ingénierie IA en Production (`MODEL -> REAL PRODUCT`) et Critère n°7 du Tech Radar
- **Date** : 2026-11-13
- **Contexte** : L'encadrement des agents de développement (blocs `01-02`) devait être complété par un cadre universel et agnostique couvrant l'IA embarquée dans les produits livrés (blocs `03` Données mouvantes/RAG, `04` Refus du fine-tuning prématuré, `05` AI Gateway/Coûts/Cache, `06` Evals, `trace_id` et anti-Prompt Injection), adaptable à chaque typologie de projet sans sur-ingénierie.
- **Décision** :
  1. Formaliser la doctrine universelle dans `00_FONDATIONS/FICHE_03_du_modele_au_produit_ia.md` (+ `VISUEL_03_du_modele_au_produit_ia.png` et `.html`).
  2. Ajouter le skill transversal `.agents/skills/ai-production-engineering/` (chargé à la demande = `0` jeton permanent), accompagné du gabarit `resources/template_golden_evals.json` et de la sonde `scripts/verify_ai_engineering_probe.js`.
  3. Étendre `06_ECOSYSTEME/agency-tech-radar/SKILL.md` et `ADR_00_STACK_DECISION.md` avec un **7e critère décisionnel** (`0/5` à `5/5`) verrouillant l'un des 6 modes standards (`NONE`, `BUILD_TIME`, `PUBLIC_READONLY`, `TENANT_RAG_HITL`, `OFFLINE_ASYNC_QUEUE`, `BATCH_WORKFLOW`).
- **Conséquence** : Couverture bout-en-bout des 6 piliers d'ingénierie IA pour tout `Projet [X]`, propagée automatiquement vers les autres workspaces via `install-onograph-architecture.ps1`.

---

## ADR-008 - Verrou Pré-Production `Bloc 06 : Infra x IA` (`JWT`, `Secrets`, `Logs`, `Sauvegardes`)
- **Date** : 2026-11-13
- **Contexte** : Le passage d'un pilote fonctionnel à un produit réel en production exige de contrôler conjointement la sécurité d'infrastructure et les risques propres aux systèmes IA (mandataire abusé *Confused Deputy* sur les `JWT`, clés LLM/webhooks et fuites dans `git log`, exposition de données dans les `Logs` vs `trace_id`, et sauvegarde cohérente des 4 actifs Base SQL + Buckets RAG + Prompts/Evals Git + `SyncQueue`), tout en proportionnant l'exigence aux `Profils A à E`.
- **Décision** : Intégrer cette grille graduée dans `.agents/skills/release-quality-gate/SKILL.md`, fournir le manifeste universel `resources/template_production_readiness.md` et créer la sonde exécutable `scripts/verify_production_gate_probe.js` (avec mode `--strict-prod` bloquant tant que `Statut Restore Drill` n'est pas `VALIDE` et daté).
- **Conséquence** : Impossibilité de déclarer un faux `PASS` de mise en production sans vérification cryptographique des sessions, propreté de l'historique Git, masquage des journaux et preuve réelle de restauration des sauvegardes.

## ADR-009 : Intégration Universelle de la Typographie Optique (`Seuil 20px`) et de la Persuasion Séquentielle en 7 Temps (`FICHE_04` & Archétype E)
- **Date** : 2026-11-13
- **Contexte** : L'analyse optique et éditoriale des interfaces vitrines de référence met en évidence deux leviers universels de conversion : **1)** la bascule optique à `20px` (`Display >= 20px` vs `Text < 20px`) couplée à une courbe d'interlettrage en 3 zones (`-0.015em` au-dessus de `40px`, `+0.004em..+0.012em` entre `19-32px`, `-0.022em..-0.016em` entre `15-17px`) ; **2)** l'entonnoir en 7 temps (*Price Framing inversé*, *Point final catégorique `<= 12 mots`*, *Tandem Double CTA Pilule/Chevron*, *Cartes Bento `+` à divulgation progressive*). Leur adoption directe comportait toutefois des risques d'écrasement de chartes clients, de contamination inter-projets, de sous-contraste WCAG (`#86868b`), de zoom forcé iOS (`< 16px` sur `<input>`) et de pollution marketing dans les interfaces ERP/POS internes.
- **Décision** : Dé-spécifier 100 % des sélecteurs et exemples vers des tokens sémantiques universels (`.type-*`, `.cta-*`), formaliser `00_FONDATIONS/FICHE_04_typographie_optique_et_persuasion.md` (+ `VISUEL_04`), ajouter l'**Archétype E (*Optical Flagship & Progressive Bento*)** dans `/agency-design-system` (`T2A`), enrichir `/agency-copy-geo-2026` (`T2B` Fiches 03 & 06 : BLUF logé en SSR dans les tiroirs Bento `+`) et `/web-builder-pro` (`T3A`), tout en imposant 3 garde-fous techniques (`<input >= 16px>`, cibles `>= 48x48px`, `--text-muted >= 4.5:1`) et une scission stricte par profil (`Profil C` : interdit d'injecter un Hero `80px` ou du *Cross-sell* dans `/dashboard` et `/pos`).
- **Conséquence** : Capitalisation durable d'une ingénierie optique et persuasive de haut niveau en *Lazy Loading* (`0` jeton permanent supplémentaire), 100 % respectueuse des chartes clients, du référencement GEO IA et de l'ergonomie métier.

---

## ADR-010 - Cohérence Universelle `Projet [X]` : Dé-spécification de `06_ECOSYSTEME/`, Détection `SPEC_ONLY` (`MODEL -> REAL PRODUCT`) et Isolation `.onograph-training-sample`
- **Date** : 2026-11-14
- **Contexte** : Lors de l'utilisation de l'assistant `Automations -> Create with Prompt`, la mention des conteneurs projets a conduit Antigravity à inspecter deux exercices historiques du cours (`01_SITES_WEB/` et `05_APPLICATIONS/`), révélant trois écarts de cohérence vis-à-vis du principe universel `MODEL -> REAL PRODUCT` : (1) plusieurs gabarits et skills de `06_ECOSYSTEME/` conservaient des exemples métier sectoriels issus d'un cas d'école bureautique, (2) un sous-dossier `05_APPLICATIONS/` ne contenant qu'un fichier `.md` de spécifications (`0` code exécutable) retombait par défaut en `PROFIL A` et recevait un faux `PASS` dans `verify_production_gate_probe.js`, et (3) rien ne distinguait un exercice pédagogique historique d'un véritable projet client actif.
- **Décision** :
  1. Purger 100 % des références sectorielles ou clients codées en dur dans `06_ECOSYSTEME/` et `operations-guide.md` au profit de marqueurs génériques `Projet [X]`, du champ universel `disponibilite_active` et de supports phygitaux QR agnostiques (`?utm_source=phygital_qr`), avec contrôle automatique permanent dans `validate_architecture.js`.
  2. Durcir `verify_production_gate_probe.js` (Pilier 0 `MODEL -> REAL PRODUCT`) : inférer au minimum `PROFIL C` pour tout dossier sous `05_APPLICATIONS/` ou mentionnant `SaaS / RBAC / Multi-Rôles / ERP / POS`, et classer obligatoirement en `NOT VERIFIED` (`Stade SPECIFICATION uniquement`) tout dossier dépourvu de fichiers applicatifs exécutables.
  3. Poser un marqueur non destructif `.onograph-training-sample` dans les deux dossiers d'exercices historiques (sans modifier ni supprimer aucun de leurs fichiers conformément à la Contrainte n°1 d'`AGENTS.md`) et les ignorer par défaut dans `run-periodic-audit.ps1` (activables sur demande via `-IncludeTrainingSamples`).
- **Conséquence** : Séparation étanche entre exercices d'apprentissage et `Projets [X]` réels, élimination définitive des faux `PASS` sur cahiers des charges sans code, et universalité garantie à 100 % sur l'ensemble de l'écosystème ONOGRAPH.

---

## ADR-011 - Manuel de Procédure Opérationnelle (`SOP-00` à `SOP-06`) `MODEL -> REAL PRODUCT`
- **Date** : 2026-11-14
- **Contexte** : Les briques du système universel ONOGRAPH étaient réparties sur 3 répertoires (`00_FONDATIONS/` pour la doctrine, `06_ECOSYSTEME/` pour les vagues `T0 -> T5`, et `.agents/` + `docs/agent-architecture/` pour la gouvernance et les sondes `Bloc 06`). Il manquait un point d'entrée procédural unique guidant l'opérateur minute par minute depuis la réception d'un brief brut jusqu'à l'exploitation continue en production.
- **Décision** : Créer le runbook canonique `docs/agent-architecture/MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md` et sa planche visuelle compagnon (`visuel-sop-model-to-real-product.png` + `.html`), structurés en **3 parcours proportionnés** (`Profil A`, `Profil B`, `Profils C/D/E`) et **7 procédures séquentielles (`SOP-00` à `SOP-06`)** appliquant la règle invariable des 5 éléments (`Entrant -> Commande -> Preuve disque -> Sonde déterministe -> Décision Humaine`), aligner `06_ECOSYSTEME/LANCEMENT_RAPIDE_ANTIGRAVITY.md` sur les **7 critères** du Tech Radar, et embarquer automatiquement le manuel dans `install-onograph-architecture.ps1` et `validate_architecture.js`.
- **Conséquence** : Point d'entrée opérationnel unique de bout en bout, propagé vers tout nouveau workspace en 1 commande et chargé à la demande (`0` jeton permanent supplémentaire).

---

## ADR-012 - Gouvernance Éditoriale & Parité `i18n` Durable (`Mode BUILD_TIME` + `verify_editorial_probe.js`)
- **Date** : 2026-11-14
- **Contexte** : Si `/agency-copy-geo-2026` gouverne la copie marketing et le référencement GEO, les surfaces applicatives hors vitrine (dictionnaires `i18n`, messages d'erreur `4xx/5xx`, états vides, SMS/WhatsApp transactionnels et refontes de produits déjà codés) restaient exposées aux dérives de variables dynamiques (`{var}` omis entre langues), au mojibake UTF-8 et au jargon serveur brut. L'application globale d'un linter anti-jargon ou d'un plafond rigide de longueur de phrase sur tout un dépôt aurait toutefois créé des faux positifs bloquants sur la documentation technique (`ADR`, `CONTRAT_DONNEES`, `PRODUCTION_READINESS`), les clauses juridiques OHADA et les blocs SEO BLUF (`40-55 mots`).
- **Décision** :
  1. Harmoniser le blocage de `U+2014` **et** `U+2013` dans `zero_error_gate.js` et `verify_deliverables_probe.js` sur le modèle de `validate_architecture.js`.
  2. Fournir `.agents/skills/ux-ui-review/resources/template_glossaire_editorial.json` (`GLOSSAIRE_EDITORIAL.json` validé au Stop Gate #2) et la sonde `.agents/skills/release-quality-gate/scripts/verify_editorial_probe.js` ciblant **exclusivement** les surfaces utilisateur, avec graduation en 3 paliers : `FAIL` immédiat sur les règles `100 %` déterministes (mojibake UTF-8, parité des placeholders `i18n`, `U+2014/U+2013`, clichés IA purs), contrôle contextuel du glossaire projet post-Stop Gate #2 (`--strict-glossary`), et `WARN` ergonomique sans blocage aveugle sur la longueur des phrases/boutons.
  3. Intégrer la recette opérateur en 6 phases (`§2.7` de `MODE_EMPLOI_MODEL_TO_REAL_PRODUCT.md`) pour assainir sans régression les applications existantes en 4 lots atomiques, et embarquer les nouveaux actifs dans `install-onograph-architecture.ps1`, `validate_architecture.js` et `run-periodic-audit.ps1 -Mode Mensuel`.
- **Conséquence** : Zéro jeton permanent ajouté (`~2 192` tokens inchangés), zéro faux positif sur l'ingénierie et le SEO/GEO, et protection déterministe continue de la clarté utilisateur et de l'intégrité `i18n` de `SOP-02` à `SOP-06`.

---

## ADR-013 - Absorption Souveraine de la Finition Anti-Slop (`unslop` 10/10, Passe `Distill -> Clarify -> Polish -> Harden` & Sonde `--strict-polish`)
- **Date** : 2026-11-15
- **Contexte** : L'évaluation comparative du skill open-source `Impeccable` (`impeccable.style`, Apache 2.0) a mis en évidence la valeur de ses détecteurs fins d'artefacts visuels IA et de ses verbes de retouche itérative, mais aussi trois incompatibilités structurelles avec une installation brute dans un workspace ONOGRAPH : (1) duplication des sources de vérité (`PRODUCT.md`, `DESIGN.md`, `.impeccable/design.json`) face à `HANDOFF.md`, `.stitch/DESIGN.md` et `tokens.json`, (2) bruit de 24 sous-commandes supplémentaires face au filtrage volontaire `.agents/skills.json`, et (3) conflit de certaines interdictions dogmatiques (*eyebrow pills*, *side-tab borders*) avec la Contrainte #7 d'`AGENTS.md` (préservation des chartes validées et de la charte souveraine ONOGRAPH). Par ailleurs, la liste `unslop` de `06_ECOSYSTEME/agency-design-system/SKILL.md` annonçait 10 clichés mais n'en définissait que 5.
- **Décision** :
  1. Ne pas installer le package externe `impeccable` dans les dépôts gouvernés par ONOGRAPH, et compléter directement les points `6` à `10` de la liste noire `unslop` dans `06_ECOSYSTEME/agency-design-system/SKILL.md` (*AI beige + italic serif*, *nested cards*, *thin-border + wide-shadow*, *pulsing dots* décoratifs, mots orphelins via `text-wrap: balance/pretty`), explicitement subordonnés aux chartes validées.
  2. Intégrer dans `.agents/skills/ux-ui-review/SKILL.md` (§3) et en sortie de `SOP-03` la passe de finition en 4 temps **`Distill -> Clarify -> Polish -> Harden`** branchée uniquement sur `tokens.json` et `GLOSSAIRE_EDITORIAL.json`.
  3. Renforcer `06_ECOSYSTEME/agency-design-system/scripts/verify_design_system_probe.js` (blocage `U+2014` + `U+2013`, et audit déterministe des feuilles CSS/UI pour `tabular-nums`, `text-wrap: balance`, `prefers-reduced-motion`, cartes imbriquées `.card .card` et transitions CPU, gradué en `PASS WITH WARNINGS` par défaut et `FAIL` sous `--strict-polish`).
- **Conséquence** : Zéro dépendance externe, zéro jeton `always_on` supplémentaire, zéro collision documentaire ou graphique, et contrôle déterministe de la finition UI de `SOP-02` à `SOP-04`.

---

## ADR-014 - Politique Optimiste de Gestion des Tokens (*Fast-Path First, Escalate on Signal*)
- **Date** : 2026-11-15
- **Contexte** : Une gestion pessimiste des tokens (préchargement intégral des spécifications, relecture complète des dépôts par LLM, `Top-K` massif en RAG, recours systématique au modèle lourd et verrous SQL synchrones avant chaque appel) entraîne une dérive quadratique des coûts par tour et dégrade la précision d'attention (*Lost in the Middle*). Par ailleurs, le seuil d'alerte `always_on` de `validate_architecture.js` (`18 000` tokens) était trop permissif pour protéger durablement la sobriété actuelle (`~2 454` tokens).
- **Décision** :
  1. **Plan Conception Antigravity (`SOP-00` -> `SOP-06`)** : abaisser le plafond souverain d'alerte `always_on` de `18 000` à **`4 000` tokens** et plafonner l'alerte individuelle de chaque `.agents/skills/*/SKILL.md` à **`3 500` tokens** dans `validate_architecture.js` ; inscrire dans `.agents/rules/collaboration.md` (§4-§5) la règle *Contract-First / Probe-Before-Read* (sondes Node à `0` token exécutées avant toute relecture LLM, `HANDOFF.md <= 150` lignes, rapports de sous-agents `<= 40` lignes et `/compact` aux Stop Gates `#1` et `#2`).
  2. **Plan Production IA (`AI Gateway` des `Projet [X]`)** : formaliser dans `.agents/skills/ai-production-engineering/SKILL.md` (§2) et `.agents/skills/ai-production-engineering/resources/template_token_policy.json` la cascade optimiste **`Tier 0` (`0` token : garde `Zod`, SQL exact, `BUILD_TIME`, cache) -> `Tier 1` (`flash` + `Prompt caching` + `Top-K <= 5` + `max_output_tokens` borné) -> `Tier 2` (`pro` sur signal d'échec objectif, `max_retries = 1`)**, couplée à une réservation optimiste non bloquante en mémoire/Redis réconciliée via `trace_id` et une dégradation gracieuse par `tenant_id` (`< 80 %` nominal, `80-99 %` repli `Tier 0 + Tier 1`, `>= 100 %` repli déterministe `Tier 0` ou `OFFLINE_ASYNC_QUEUE`).
  3. **Garde-fou déterministe** : enrichir `verify_ai_engineering_probe.js` (validation structurelle de `evals/token_policy.json`, détection des `top_k >= 20` pessimistes et option bloquante `--strict-tokens`), propager le gabarit dans `install-onograph-architecture.ps1` et documenter le réflexe opérateur dans `MODE_EMPLOI_MODEL_TO_REAL_PRODUCT.md` (§0.3, §5.2, §6).
- **Conséquence** : Zéro jeton `always_on` ajouté (`~2 454` tokens inchangés, `collaboration.md` étant en `model_decision`), protection automatique contre l'inflation documentaire des skills et maîtrise déterministe de la latence et des coûts LLM en production.

---

## ADR-015 - Politique de Cloisonnement `85/15`, Tranches Verticales Proportionnées & `Zero-Trust CI` (`MODEL -> REAL PRODUCT`)
- **Date** : 2026-11-15
- **Contexte** : Le passage d'un prototype IA (`MODEL` : `15 %` probabiliste) à un produit industriel (`REAL PRODUCT` : `85 %` d'ingénierie autour du modèle) échoue sur trois lignes de fracture si elles ne sont pas verrouillées ensemble : (1) la dérive de contexte en `SOP-03` sur les projets complexes (`Profils C/D/E`) si toute l'application est codée d'un seul tenant, (2) la génération de fichiers monolithiques couplant directement appels LLM, UI et requêtes SQL brutes, et (3) l'absence d'exécution automatique des sondes sur serveur `CI` lors d'un `git push` ou d'une `Pull Request`.
- **Décision** :
  1. **Cadence proportionnée en `SOP-03` (Volet *BMAD sans bureaucratie*)** : conserver une exécution directe en **1 passe** sur les `Profils A & B`, et imposer un découpage en **3 à 5 Tranches Verticales (*Vertical Slices*)** sur les `Profils C, D & E` (`Auth/RLS/RBAC` -> `Référentiels` -> `Flux *_int & AuditLog/SyncQueue` -> `AI Gateway + evals/`), chaque tranche compilant, validant ses tests unitaires et faisant l'objet d'un commit propre avant `/compact` (`MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md` & `MODE_EMPLOI_MODEL_TO_REAL_PRODUCT.md`).
  2. **Frontière de code `85 % Noyau Pur / 15 % Adaptateurs` (Volet *Clean Code*)** : inscrire dans `.agents/rules/code-quality.md`, `frontend-implementation/SKILL.md` et `backend-review/SKILL.md` l'isolation physique du noyau métier déterministe (`domain/`) face aux adaptateurs I/O et `AI Gateway` (`adapters/`), les clauses de garde plates (*early return*), la *Rule of Three* et la cible `<= 300` lignes par fichier applicatif ; enrichir `verify_production_gate_probe.js` pour signaler tout monolithe `> 400` lignes ou tout couplage direct `SDK LLM + mutation SQL brute` (`PASS WITH WARNINGS` par défaut, `FAIL` sous `--strict-clean`).
  3. **Pipeline `Zero-Trust CI` à `0` token LLM (Volet *DevSecOps & LLMOps*)** : activer `.github/workflows/onograph-quality-gate.yml` (et son gabarit `.agents/skills/release-quality-gate/resources/template_github_ci_quality_gate.yml` propagé par `install-onograph-architecture.ps1`), compatible avec les runners éphémères Linux (`GITHUB_ACTIONS=true`), pour exécuter automatiquement les sondes déterministes et le build à chaque `push` / `Pull Request`.
- **Conséquence** : Zéro jeton `always_on` supplémentaire (`~2 454` tokens inchangés), modèles LLM rendus interchangeables sans impact sur le cœur métier, et barrière `CI` automatique sur l'ensemble des dépôts gouvernés par ONOGRAPH v1.0.

---

## ADR-016 - Intégration et Alignement Universel du Skill `digital-product-blueprint` (`UDPF` : Diagnostic `D1-D9`, Triage `assess.py` & Cartographie Relationnelle `G0-G7`)
- **Date** : 2026-11-16
- **Contexte** : Le skill `digital-product-blueprint` (`Universal Digital Product Framework`) apporte trois briques complémentaires majeures au pipeline `SOP-00 -> SOP-06` : (1) une hygiène épistémique stricte (`VERIFIE`, `OBSERVE`, `HYPOTHESE`, `INCONNU`) séparant le score de risque (`0-24` sur 8 facteurs + *hard stops* via `scripts/assess.py`) de la maturité `D1-D9` (`0-4`), (2) un langage formel de Cartographie Relationnelle (`ACTEUR -> ACTION/EVENT -> RESSOURCE -> ETAT` avec distinction *Command* $\neq$ *Event* et identifiants `ACT-`, `REL-`, `DATA-`, `API-`, `EVT-`, `TEST-`), et (3) des fiches spécialisées couvrant les `Profils A à E` (`Parcours 1 Court, 2 Standard, 3 Critique`). Son intégration brute comportait toutefois 16 violations typographiques `U+2014/U+2013`, des noms de projets codés en dur dans les exemples et une collision d'arborescence dans `scaffold.py` sur les dossiers `SOP-00`.
- **Décision** :
  1. Installer le skill dans `.agents/skills/digital-product-blueprint/` (Priorité Workspace #1, chargé à la demande = `0` jeton permanent supplémentaire), purger 100 % des caractères `U+2014/U+2013` dans les Markdown, templates et scripts Python, et neutraliser tous les exemples vers les archétypes universels `Projet [X]` (`Cas CU-A à CU-E`).
  2. Adapter `scripts/scaffold.py` et `scripts/check_blueprint.py` pour supporter nativement le sous-dossier `<projet>/01_CADRAGE_ET_STACK/udpf/` (et l'option `--allow-existing`) au sein d'un projet initialisé par `SOP-00`, avec test unitaire dédié (`6/6 OK`).
  3. Aligner `MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md` (`SOP-01` triage `assess.py`, `SOP-02 T2C` Registre Relationnel `02_relational_blueprint.md`, `SOP-03` fiches `agent-task.md`, fiches `CU-A` à `CU-E`), `MODE_EMPLOI_MODEL_TO_REAL_PRODUCT.md`, `operations-guide.md`, `overview.md`, `agent-responsibilities.md`, `validate_architecture.js`, `install-onograph-architecture.ps1` et `rollback-architecture.ps1`.
- **Conséquence** : Enrichissement méthodologique et relationnel complet des `Profils A à E` (`Parcours 1 à 3`) avec `0` jeton `always_on` ajouté et conformité déterministe à `100 %` sur `validate_architecture.js`, `zero_error_gate.js` et `unittest`.

---

## ADR-017 - Unification Souveraine 360 v2.1 : Consolidation des 35 Workflows `n8n`, Moteur Stage-Gate 6 Filieres / 4 Sorties, Routage Omnicanal Multi-Marques & Suite de Simulations Deterministes
- **Date** : 2026-12-11
- **Contexte** : L'audit croise de la methode externe d'orchestration par `SKILL.md`, des 35 workflows historiques `n8n` (contenant des redondances, des boucles LLM couteuses et 3 cles API codees en dur hors depot), des methodologies metiers (Business Plan 7 etapes, 6 Chapeaux de De Bono CEMAC, Nano Banana 7 blocs, Flow/Veo 3, Ebook TRIZ), du standard creatif Stage-Gate a 6 filieres / 4 sorties et de l'infrastructure deja en production (`www.onograph.online`, `cyber.onograph.online`, `/portal`, `onograph-crm`, Supabase, Cloudflare R2, 4 reseaux sociaux officiels) imposait d'unifier l'ensemble nativement dans Google Antigravity sans abonnement SaaS tiers, sans dupliquer les 16 skills existants de `06_ECOSYSTEME/`, et sans violer l'universalite `Projet [X]` controlee par `validate_architecture.js`.
- **Décision** :
  1. **Gouvernance & Garde-fous (Lot 0)** : activer `.agents/hooks.json` sur `.agents/scripts/pre_tool_guard.js` (interception `force_ask` sur `git add .`, suppressions recursives, deploiements prod, `_LEGACY_READONLY` et projets tiers isoles), ajouter `.agents/rules/omnicanal-and-stage-gates.md` en `trigger: model_decision` (`0` jeton `always_on` ajoute), etablir la matrice d'unicite des **18 skills** (`06_ECOSYSTEME/SKILL_ROUTING_MATRIX.json`), la politique Legacy a 5 statuts (`LEGACY_MIGRATION_MAP.md`), l'assainisseur `sanitize_n8n_exports.py` et l'outil `DryRun` `manage_skills_quota.ps1`.
  2. **Stage-Gate Universel & Enrichissement Sans Doublon de `06_ECOSYSTEME/` (Lots 1 a 5)** : deployer le controleur deterministe `06_ECOSYSTEME/_shared_stage_gates/` (`PROJECT_GATES.json`, `ASSET_LICENSES.json`, Stop Gate 1 bloquant, plafond `<= 500 Ko`, conformite OAPI / droit a l'image ONG et manifeste Cloudflare R2 `vault_15m`), enrichir `agency-copy-geo-2026` (Fiche 08 : routage omnicanal *Draft-First*, anti-injection `<untrusted_data>`, pont WhatsApp CRM, glossaire bilingue `FR/EN`) et `agency-design-system` (SA7 : Nano Banana 7 blocs, Packaging 3D, Flow/Veo 3 anti-deepfake, Remotion), et creer uniquement les 2 skills manquants `agency-business-plan-and-studies` (moteur financier entier `XAF` DGI/CEMAC et `EUR` Autoliquidation UE, `0` float) et `agency-whitepaper-triz` (`BOOK_BIBLE.json`, coupe-circuit 3 essais/chapitre).
  3. **Exploitation Souveraine & Recette Zero-Mutation (Lot 6)** : isoler la configuration multi-marques concrete du groupe dans `04_AUTOMATISATION_DATA/ops_sovereign/onograph_social_routing_config.json` (protegeant le LinkedIn B2B `11136889` de toute pollution B2C tout en mutualisant YouTube `@onograph` par playlists), fournir le rapprochement hors-ligne `reconcile_payments_momo_bank.py` (verrou humain `comptable`), les scripts `bootstrap_workstation.ps1` et `backup_sovereign_321.ps1`, la sonde de production 100 % `GET` `verify_production_360_readonly.mjs` et la suite de simulations hors-ligne `run_simulations_suite.py` (`SIM-01` a `SIM-09`).
  4. **Parite Manuels 18 Skills, Installateur Multi-Projets & Zero-Trust CI (Lot 7)** : aligner `AGENTS.md`, les 3 manuels de `06_ECOSYSTEME/` (`LIVRE_MAITRE`, `LANCEMENT_RAPIDE`, `MANUEL_ORCHESTRATION`) sur les `18` skills et le Mode 3 Stage-Gate, etendre `validate_architecture.js` (controle de `omnicanal-and-stage-gates.md`, `LEGACY_MIGRATION_MAP.md`, `SKILL_ROUTING_MATRIX.json` `18/18`, `_shared_stage_gates` et scan `.py`/`.csv` dans `06_ECOSYSTEME/`), synchroniser `install-onograph-architecture.ps1` / `rollback-architecture.ps1` et executer automatiquement `run_simulations_suite.py` dans `.github/workflows/onograph-quality-gate.yml`.
- **Conséquence** : Consolidation souveraine a cout SaaS additionnel nul, `0` jeton permanent supplementaire, `0` fuite client dans `06_ECOSYSTEME/`, `0` mutation de la base de production lors des audits et validation deterministe automatisee de bout en bout (locale et CI).

---

## ADR-018 - Systeme de Design Documentaire Dynamique (`v2026.2`) : Fidelite 1:1 a l'Architecture Plein Bord du Papier a En-Tete, Mise en Conformite Juridique 2026 & Moteur OOXML `.docx` + `HTML/PDF A4`
- **Date** : 2026-12-11
- **Contexte** : L'audit du modele Word historique de papier a en-tete (deux planches graphiques plein format A4 ancrees dans `header2.xml` pour la couverture et `header1.xml` pour les pages courantes) a montre la necessite imperieuse de preserver **a 100 % son architecture visuelle et spatiale** (couverture a vague diagonale sans logo en haut et retrait droit `4536 twips` / `80 mm`, pages interieures a filet vertical haut et bandeau jaune plein bord scinde en deux), tout en corrigeant ses mentions fiscales/adresse obsoletes, son faux saut de page de 16 lignes vides, sa marge basse de `25 mm` exposant les tableaux au chevauchement du macaron droit (`33,9 mm`), l'absence de pagination dynamique `Page X / Y` et l'absence de mode Marque Blanche pour le `Projet [X]`.
- **Décision** :
  1. **Moteur universel bi-mode `Projet [X]` (`06_ECOSYSTEME/_shared_stage_gates/`)** : deployer `scripts/render_editorial_document.py` (`v2026.2`) supportant d'une part le mode **`full_bleed_plates`** (`<wp:anchor behindDoc="1" relativeFrom="page">` `210 x 297 mm`, typographie couverture `#B32940` + retrait droit exact `4536 twips`, vrai saut `<w:br w:type="page"/>`, marge basse securisee a `35 mm`, pagination haute `PAGE` / `NUMPAGES`, styles `Heading 1..3` avec `outlineLvl`, tableaux `tblHeader` + `cantSplit` et option `--blank-letterhead`), et d'autre part le mode **`clean_vector`** (`is_white_label: true`, zero planche ni mention emetteur).
  2. **Planches Mises a Jour & 5 Couples de Gabarits (`04_AUTOMATISATION_DATA/ops_sovereign/document_templates/`)** : conserver intactes la couverture et l'architecture graphique du bandeau jaune tout en mettant a jour le bloc legal 2026, et fournir le papier a en-tete vierge 1:1 ainsi que les 4 gabarits structures (`.docx` + `.html` A4).
  3. **Sonde Deterministe & Raccordement Skills** : qualifier les 5 couples via `scripts/verify_document_design_system.py` et raccorder `agency-business-plan-and-studies` et `agency-whitepaper-triz`.
- **Conséquence** : Respect integral de l'identite visuelle du template papier a en-tete de l'agence, conformite juridique DGI/OHADA alignee avec la facturation CRM, et stabilite de mise en page garantie de 2 a 100 pages.

---

## ADR-019 - Unification Cloud 24/7 & Studio Local autour du Papier a En-Tete 1:1 (Sans VPS ni `n8n`) : Pre-Audit Passif Anti-SSRF, Diagnostic Flash 360 A4 1:1, Radar Veille CEMAC & Passerelle Brief JSON
- **Date** : 2026-12-11
- **Contexte** : Suite au scellement du Systeme Documentaire Dynamique 1:1 (`ADR-018`) dans le workspace local, deux ecarts subsistaient avec l'etage Cloud 24/7 (API Serverless + CRM) : (1) l'absence de pre-audit passif automatique a `0` jeton IA lors des soumissions entrantes et l'absence d'un bouton CRM generant la Note de Cadrage A4 sur le meme papier a en-tete plein bord 1:1, et (2) le besoin d'une veille quotidienne d'opportunites B2B/B2G et d'une passerelle sans ressaisie entre le CRM et Google Antigravity, tout en ecartant definitivement l'ajout d'un VPS tiers ou d'un serveur `n8n`.
- **Décision** :
  1. **Lot A (Pre-Audit Passif `0` Token & Diagnostic Flash 360 sur Papier a En-Tete 1:1)** : integrer un module passif non intrusif protege Anti-SSRF (`HTTPS/Headers + SEO/GEO + DNS MX/SPF/DMARC`, timeout `3,5 s`, exclusion des webmails grand public, controle de chaque saut de redirection HTTP), un moteur de rendu A4 2 pages utilisant les 2 planches plein bord 1:1 (`plate_cover` et `plate_interior` servies en CDN statique a `0 Ko` de surcharge bundle Serverless), et la route interne `/api/v1/diagnostics/flash-360` (`crm_internal_8`, rejet `403 ZERO_CROSS_TOKEN_VIOLATION`, fourchette Proforma en entiers stricts, enrichissement LLM optionnel avec repli deterministe 100 % autonome, et `Stop Gate` humain `BROUILLON_A_VALIDER -> APPROUVE_HUMAIN` deverrouillant dans le CRM l'impression PDF A4 et les brouillons Email/WhatsApp).
  2. **Lot B (Radar Souverain de Veille CEMAC en 2 Niveaux)** : deployer la route interne `/api/v1/radar/tenders` (lecture seule de flux publics stables `< 3 s` depuis le Cron quotidien + dedoublonnage deterministe `SHA-256` `radar_source_hash` vers une file `Opportunite` `VEILLE_A_QUALIFIER`, zero demarchage sortant automatique) completee par le script local `radar_veille_approfondie_cemac.py` pour les portails institutionnels dynamiques.
  3. **Lot C (Passerelle `CRM <-> Antigravity` & Kit UTM Omnicanal sous `Stop Gate`)** : ajouter l'export `Brief Antigravity (.json)` sur les fiches CRM relie au convertisseur local `pull_crm_to_letterhead_docx.py` (generation directe d'offres longues `.docx` sur le papier a en-tete 1:1), ainsi que le verrou editorial `APPROUVE_DIRECTION` deverrouillant les 4 liens UTM canoniques dans le module Campagnes.
- **Conséquence** : Architecture 100 % native en 2 etages (`0 FCFA` de serveur additionnel, `0` doublon de logique metier), identite documentaire 1:1 unique entre le CRM Cloud et le Studio local Antigravity, et couverture de non-regression certifiee par une suite isolee dediee (`33/33 PASS`).

---

## ADR-020 - Design System Omnicanal `v2026.3` : Presentations PowerPoint `16:9` Style Maison (`M01..M12`), Echelle Modulaire `~1,22`, Registre Vectoriel `60` Pictogrammes `2 px` (`L1..L7`), Charte Chiffree `Bebas Neue Bold` & Redaction Bi-Couche (`Speaker Notes` OOXML)
- **Date** : 2026-12-12
- **Contexte** : Pour prolonger le Systeme Documentaire Word/HTML 1:1 (`ADR-018`) et la passerelle Cloud 24/7 (`ADR-019`) vers les soutenances PowerPoint / Google Slides et l'ensemble des livrables (`L1..L7`), l'audit du style de presentation historique a revele une identite visuelle distinctive a preserver (parenthese Solaire `#FCC802`, sculpture filaire 3D du monogramme, bandeau chapitre degrade `01..09`, vague basse concave a pastille ronde, schemas radiaux et cloture Mascotte), mais egalement des defauts structurels a corriger (collisions et debordements de titres surdimensionnes, textes jaunes illisibles sur fond blanc, anciens intitules de services non alignes sur les 4 poles 2026 Modele A, absence de variantes Cyber/ONOPRINT/Marque Blanche, absence de regles d'iconographie par famille de livrable et absence d'une charte dediee aux contenus chiffres en `Bebas Neue Bold`).
- **Décision** :
  1. **Socle Universel `Projet [X]` (`06_ECOSYSTEME/_shared_stage_gates/`)** : etablir le contrat executable `resources/numeric_typography_rules.json` (echelle modulaire `ratio ~1,22` : `54 / 36 / 44 / 24 / 20 / 18 / 15,5 / 12 pt`, **7 regles d'or et 7 interdits `Bebas Neue`** à chasse tabulaire native `40/100 em` sans Faux Bold `b="0"` ni Italique `i="0"`, approche `+0,038 em` `spc="38"` des 5 chiffres, maintien de `Consolas` / `JetBrains Mono` sur les empreintes `SHA-256` et formules Excel `L5`, et **4 modes editoriaux** `speech_deck` `<= 40` mots, `pitch_deck` `<= 60` mots, `codir_soutenance` `<= 82` mots, `audit_restitution` `<= 88` mots), le registre vectoriel souverain `resources/icon_registry_lucide_2px.json` (`60` pictogrammes `Lucide 2 px` + matrice `L1..L7` interdisant tout ornement sur `L4` actes juridiques/factures et `L5` cellules Excel), le generateur `scripts/render_presentation_deck.py` (`12` layouts `M01..M12` + `Speaker Notes` OOXML natives) et la sonde spatiale z-order `scripts/verify_presentation_design_system.py` (dotee de `6` auto-tests negatifs `--run-negative-tests`).
  2. **Coffre Souverain `5` Masques `.pptx` & Passerelle CRM (`04_AUTOMATISATION_DATA/ops_sovereign/`)** : assembler dans `presentation_templates/` les actifs RGBA haute resolution et la police libre SIL OFL `BebasNeue-Bold.otf`, generer et qualifier (`60/60 PASS`) les **5 masques maitres `.pptx` `16:9`** (`GROUPE_360`, `CYBER_KEYNOTE` Option A `100 %` sombre, `CYBER_CODIR` Option B mixte imprimable, `ONOPRINT_HCD`, `MARQUE_BLANCHE` `0 %` trace emetteur) ainsi que le candidat `DECK_VITRINE_2026_V3.pptx` (sans ecraser le PDF public du site), et deployer `pull_crm_to_presentation_pptx.py` en symetrie de `pull_crm_to_letterhead_docx.py`.
  3. **Continuité `Bebas Neue Bold` Cloud 24/7 a `0 Ko` Serverless** : auto-heberger `bebas-neue-700.otf` en statique CDN (`font-src 'self'` + `Access-Control-Allow-Origin: *` sur `/assets/fonts/`) pour styler les scores et fourchettes budgetaires de la Note A4 Diagnostic Flash 360 (`font-synthesis: none`, maintien strict de `JetBrains Mono` sur les hash `SHA-256` des PV de recette) et exposer dans le CRM l'export en 1 clic du brief `Deck Soutenance .pptx`.
- **Conséquence** : Identite visuelle et chiffree unifiee entre Word A4, PowerPoint `16:9`, Note Flash 360 Cloud et CRM, `0 Ko` ajoute au bundle Serverless, `0` jeton `always_on` supplementaire, et verification deterministe complete (`Exit Code 0`) sur les 3 depots principaux.
