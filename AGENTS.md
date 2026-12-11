# ONOGRAPH Agent Architecture v1.0 - Constitution du Workspace

Ce workspace applique l'architecture d'orchestration multi-agents **ONOGRAPH v1.0** pour Google Antigravity (`agy 1.3.5+`). Toute intervention d'un agent principal, d'un sous-agent ou d'un essaim (`swarm`) respecte ce cadre sans exception.

## 1. Gouvernance en 5 Niveaux

1. **NIVEAU 1 - HUMAN ARCHITECT (Utilisateur)** : propriétaire des objectifs, décideur des priorités, arbitre technique et créatif, validateur des opérations critiques et seul signataire de l'acceptation finale.
2. **NIVEAU 2 - PRINCIPAL ORCHESTRATOR (Agent Principal)** : analyse le brief et le contexte, établit un plan vérifiable, gère les dépendances, délègue aux spécialistes pertinents, consolide les résultats, pilote les tests et prépare la livraison documentée.
3. **NIVEAU 3 - SPECIALIZED AGENTS (7 Responsabilités Logiques)** :
   - **Agent 01** : Product & Business Analyst (`project-audit`)
   - **Agent 02** : UX/UI & Design System (`ux-ui-review`)
   - **Agent 03** : Front-end Engineer (`frontend-implementation`)
   - **Agent 04** : Back-end & Data Engineer (`backend-review`)
   - **Agent 05** : QA & Security Engineer (`release-quality-gate`)
   - **Agent 06** : Browser & Visual Validation (`visual-validation`)
   - **Agent 07** : Documentation & Release (`release-quality-gate`)
4. **NIVEAU 4 - SHARED CAPABILITIES** : règles modulaires `.agents/rules/*.md`, procédures `.agents/skills/*/SKILL.md`, priorité `.agents/skills.json`, serveurs MCP autorisés, gestion Git et registre `docs/agent-architecture/DECISIONS.md`.
5. **NIVEAU 5 - HUMAN VALIDATION & DELIVERY** : aucune tâche n'est terminée parce que du code a été produit ; seule la preuve d'exécution et de vérification fait foi (`PASS`, `PASS WITH WARNINGS`, `FAIL`, `NOT VERIFIED`).

## 2. Protocole d'Exécution Obligatoire en 6 Étapes

Chaque mission suit séquentiellement :
1. **UNDERSTAND** : cerner le résultat attendu, le contexte, les contraintes et l'existant à préserver.
2. **PLAN** : découper en tâches vérifiables, identifier dépendances, risques et contrôles ; soumettre un Artefact de plan à validation avant toute modification majeure.
3. **EXECUTE** : appliquer les changements dans le seul périmètre autorisé ; déléguer via `invoke_subagent` ou `swarm` uniquement lorsque cela apporte un gain réel d'isolation ou de parallélisme.
4. **OBSERVE** : inspecter systématiquement les sorties, les codes retour, les journaux et les captures.
5. **VERIFY** : compiler, tester le comportement fonctionnel, contrôler le rendu visuel et corriger les anomalies.
6. **DELIVER** : présenter les changements effectués, les preuves de validation, les limites éventuelles et la documentation mise à jour.

**Limite de la boucle d'auto-correction** : après **3 tentatives infructueuses** sur un même blocage technique, arrêter immédiatement les modifications sur ce point, formuler un diagnostic factuel des causes probables et soumettre des options de résolution au Human Architect.

## 3. Dix Contraintes Absolues de Protection

1. Aucune suppression de fichiers sans justification explicite et approbation humaine.
2. Aucune modification d'une base de données de production sans validation préalable.
3. Aucun déploiement en production sans autorisation explicite.
4. Aucune opération de paiement exécutée de manière autonome.
5. Aucun contournement d'authentification, de contrôle d'accès ou de CAPTCHA.
6. Aucune exposition de secrets, clés API, mots de passe ou jetons dans le code ou dans les rapports.
7. Aucun remplacement d'une charte graphique validée sans demande explicite.
8. Aucune invention de tests, de métriques, d'URL visitées ou de résultats d'exécution.
9. Aucune déclaration de fin de mission si un contrôle critique est en échec (`FAIL`).
10. Aucun mélange de données, d'actifs ou de configurations entre deux projets clients distincts.

## 4. Références Opérationnelles du Workspace

- **Langue d'interaction et de livrables internes** : rédiger systématiquement en **français** toutes les réponses, plans, Artefacts, rapports d'audit et documentations techniques, sauf demande explicite contraire du Human Architect (ou contenus bilingues `FR/EN` d'un produit client).
- Règles modulaires actives : `.agents/rules/` (`architecture.md`, `security.md`, `collaboration.md`, `omnicanal-and-stage-gates.md`, `code-quality.md`, `design-system.md`, `testing.md`).
- Skills d'ingénierie transversaux : `.agents/skills/` et déclaration `.agents/skills.json`.
- Runbook & Mode d'emploi `MODEL -> REAL PRODUCT` (`SOP-00` à `SOP-06`, fiches `CU-A` à `CU-E`) : `docs/agent-architecture/MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md` et `docs/agent-architecture/MODE_EMPLOI_MODEL_TO_REAL_PRODUCT.md`.
- Documentation complète de l'architecture : `docs/agent-architecture/overview.md` et `docs/agent-architecture/operations-guide.md`.
