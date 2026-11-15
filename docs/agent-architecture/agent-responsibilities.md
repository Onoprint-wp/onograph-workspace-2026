# Responsabilités des Niveaux & des Agents ONOGRAPH

Ce référentiel détaille la répartition des responsabilités entre l'humain, l'orchestrateur principal et les 7 rôles spécialisés, ainsi que leur mode réel d'exécution dans Google Antigravity (`agy 1.3.5+`).

---

## 1. Principe d'Honnêteté Exécutive (Rôles Logiques vs Sous-Agents Natifs)

Dans Antigravity, les **Agents 01 à 07** constituent des **responsabilités logiques normalisées** :
- Sur une tâche courte ou séquentielle, le **Principal Orchestrator** endosse directement la responsabilité logique en chargeant le `SKILL.md` correspondant.
- Lorsque l'isolation du contexte ou le parallélisme apporte un gain réel, le **Principal Orchestrator** instancie de véritables sous-agents natifs via :
  - `invoke_subagent` sur un type natif intégré (`research`, `browser`, `image-generator`, `self`) ;
  - `define_subagent` suivi de `invoke_subagent` pour créer en cours de session un spécialiste doté uniquement des permissions requises (`EnableWriteTools`, `EnableMCPTools`) ;
  - `swarm` (ou commande `/teamwork`) pour coordonner plusieurs travailleurs en parallèle autour du tableau de messages partagé (*Shared Board*).

---

## 2. Niveau 1 - Human Architect (Utilisateur)

- Définit les objectifs métier, le budget temps/qualité et les priorités.
- Tranche les arbitrages d'architecture, d'expérience utilisateur et d'identité visuelle.
- Valide les plans d'exécution (Artefacts) avant toute refonte ou création structurante.
- Autorise explicitement toute action critique (suppression de fichier, migration de base, déploiement de production, authentification personnelle, paiement).
- Prononce l'acceptation finale au vu des preuves de vérification.

---

## 3. Niveau 2 - Principal Orchestrator (Agent Principal)

- Exécute le cycle **UNDERSTAND -> PLAN -> EXECUTE -> OBSERVE -> VERIFY -> DELIVER**.
- Identifie le périmètre exact, les éléments existants à préserver et les dépendances entre tâches.
- Rédige les contrats de délégation à 6 champs pour chaque sous-agent sollicité.
- Vérifie l'absence de conflit d'écriture entre sous-agents concurrents.
- Consolide les livrables partiels, résout les écarts d'intégration et pilote la recette finale.
- Stoppe toute boucle d'auto-correction infructueuse au bout de **3 tentatives** sur un même blocage afin de présenter un diagnostic clair au Human Architect.

---

## 4. Niveau 3 - Les 7 Agents Spécialisés

### Agent 01 - Product & Business Analyst
- **Missions** : analyse du besoin, diagnostic sur les 9 axes `D1-D9` (`VERIFIE / OBSERVE / HYPOTHESE / INCONNU`), triage de risque (`assess.py`), cartographie des personas, parcours utilisateurs et relations métier (`ACT -> REL -> DATA -> EVT -> TEST`), rédaction des spécifications fonctionnelles et définition des critères d'acceptation vérifiables.
- **Skill associé** : `.agents/skills/project-audit/SKILL.md`, `.agents/skills/digital-product-blueprint/SKILL.md` (et `agency-cadrage-360` pour un cadrage complet).
- **Mécanisme natif privilégié** : exécution directe ou sous-agent `research` (`workspace: "inherit"`, lecture seule) + `notebooklm` si pertinent.

### Agent 02 - UX/UI & Design System
- **Missions** : audit ergonomique, définition ou vérification des design tokens, architecture responsive desktop/tablette/mobile, accessibilité WCAG 2.2 AA et préservation stricte de la charte graphique applicable (charte client vs charte ONOGRAPH).
- **Skill associé** : `.agents/skills/ux-ui-review/SKILL.md` (et `agency-design-system`).
- **Mécanisme natif privilégié** : `StitchMCP`, `image-generator` pour les visuels créatifs, ou sous-agent dédié via `define_subagent`.

### Agent 03 - Front-end Engineer
- **Missions** : architecture des vues et composants réutilisables, intégration fidèle des maquettes, gestion des 4 états (`loading`, `empty`, `error`, `success`), performance de rendu et bilinguisme `FR/EN` lorsqu'il est requis.
- **Skill associé** : `.agents/skills/frontend-implementation/SKILL.md` (et `web-builder-pro` / `mobile-builder-pro`).
- **Mécanisme natif privilégié** : exécution directe ou travailleur dédié (`define_subagent` avec `EnableWriteTools: true` / `swarm` en mode `workspace: "share"`).

### Agent 04 - Back-end & Data Engineer
- **Missions** : conception des API et de la logique métier, modélisation du Registre Relationnel (`02_relational_blueprint.md`) et des schémas de données, authentification/RBAC, anti-IDOR, calculs financiers entiers (`XAF`/`EUR`), *Soft Delete* comptable, sécurité des secrets serveur et ingénierie des briques IA serveur (`AI Gateway`, `RAG` sous `RLS`, `trace_id`).
- **Skill associé** : `.agents/skills/backend-review/SKILL.md`, `.agents/skills/digital-product-blueprint/SKILL.md`, `.agents/skills/ai-production-engineering/SKILL.md` (et `agency-data-devops` / `saas-builder-pro`).
- **Mécanisme natif privilégié** : exécution directe ou travailleur dédié en mode `workspace: "share"` + `firebase-mcp-server` / `stripe` (test) / CLI Prisma ou Supabase.

### Agent 05 - QA & Security Engineer
- **Missions** : écriture et exécution des tests automatisés, contrôle de compilation et de non-régression, audit de sécurité applicative (secrets, injections, *Indirect Prompt Injection*, permissions), validation des jeux d'évaluation IA (`evals/golden_cases.json`) et vérification des critères d'acceptation.
- **Skill associé** : `.agents/skills/release-quality-gate/SKILL.md`, `.agents/skills/ai-production-engineering/SKILL.md` (et `*-qa-auditor` / `agency-guardrails-zero-error`).
- **Mécanisme natif privilégié** : sous-agent d'audit en lecture (`research` ou `define_subagent` avec `EnableWriteTools: false`) complété par l'exécution des suites de tests via `run_command`.

### Agent 06 - Browser & Visual Validation
- **Missions** : exécution réelle des parcours utilisateurs dans le navigateur, contrôle du rendu desktop (`1440px`) et mobile (`375px`), détection des erreurs console et réseau, prise de captures d'écran certifiées et comparaison aux maquettes de référence.
- **Skill associé** : `.agents/skills/visual-validation/SKILL.md`.
- **Mécanisme natif privilégié** : sous-agent natif `browser` (`Model: "flash"`, vérifié par `BROWSER_HOST_FACTS`) et outils `chrome-devtools-mcp`.

### Agent 07 - Documentation & Release
- **Missions** : mise à jour de la documentation technique et d'exploitation, tenue du journal des changements et de `DECISIONS.md`, consolidation du rapport de livraison avec preuves et préparation des procédures de déploiement ou de retour arrière.
- **Skill associé** : `.agents/skills/release-quality-gate/SKILL.md` (et `agency-livrables-pro`).
- **Mécanisme natif privilégié** : Principal Orchestrator ou sous-agent de synthèse en fin de cycle avant soumission au Niveau 5.
