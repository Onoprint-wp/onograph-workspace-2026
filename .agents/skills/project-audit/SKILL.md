---
name: project-audit
description: >-
  Exécute un audit préalable non destructif d'un projet ou d'un workspace avant
  toute modification ou cadrage fonctionnel. Utiliser ce skill au démarrage d'une
  mission (Phase UNDERSTAND / Agent 01 Product & Business Analyst) pour inventorier
  la stack, l'état Git, les dépendances, les contraintes métier et les risques.
---

# Project Audit & Cadrage Préalable (Agent 01)

Procédure opératoire non destructive à exécuter avant toute intervention sur un projet existant ou nouveau.

## 1. Règle Impérative
- **Lecture seule stricte** durant l'intégralité de l'audit : ne modifier, renommer ni supprimer aucun fichier métier.
- Pour une exploration volumineuse (> 20 fichiers), déléguer l'inventaire au sous-agent natif `research` (`workspace: "inherit"`).

## 2. Étapes d'Exécution

1. **Inspection automatisée de l'arborescence et de l'état Git** :
   Depuis le Principal Orchestrator (lorsque `run_command` est disponible), exécuter le script d'audit en lecture seule :
   ```powershell
   pwsh -NoProfile -File ".agents/skills/project-audit/scripts/audit_workspace.ps1" -TargetPath "<chemin_du_projet>"
   ```
   *(Note : un sous-agent restreint avec `EnableWriteTools: false` ou `research` ne disposant pas de `run_command`, il reçoit cette sortie du Principal Orchestrator et procède directement aux étapes 2 à 4 via `read_file`.)*
2. **Analyse de la stack et des configurations** :
   - Identifier les manifestes techniques (`package.json`, `tsconfig.json`, `prisma/schema.prisma`, `requirements.txt`, `pyproject.toml`, `app.json`, `vercel.json`).
   - Vérifier la présence et la couverture de `.gitignore` (absence de secrets suivis par Git).
   - Qualifier explicitement la fiche de cas d'usage cible (`CU-A` à `CU-E` du `MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md`), détecter la présence éventuelle du marqueur `.onograph-training-sample`, et établir le stade de maturité réel : `SPEC_ONLY` (`0` code exécutable), `PARTIAL_BUILD` ou `REAL PRODUCT`.
3. **Analyse fonctionnelle et parcours utilisateurs (Agent 01)** :
   - Recenser les personas cibles, les parcours principaux, les règles de gestion et les cas limites.
   - Identifier les éléments validés à préserver absolument (chartes, contrats d'API, données de référence).
4. **Évaluation des risques et dépendances** :
   - Distinguer ce qui est nativement vérifiable en local de ce qui dépend d'un service tiers (base distante, OAuth, passerelle de paiement).

## 3. Livrable et Critères de Validation
Produire une synthèse structurée (dans la réponse ou sous forme d'Artefact) comportant :
- **État technique observé** (stack, Git, scripts de build/test disponibles).
- **Périmètre fonctionnel & critères d'acceptation** mesurables.
- **Éléments intangibles à préserver**.
- **Risques identifiés & prérequis manquants**.
