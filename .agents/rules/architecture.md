---
trigger: always_on
description: "Gouvernance architecturale ONOGRAPH : séparation des projets, préservation de l'existant, discipline Git et traçabilité des décisions."
---

# Architecture & Gouvernance des Projets ONOGRAPH

## 1. Étanchéité et Préservation des Projets
- Chaque sous-dossier de projet client (dans `01_SITES_WEB/`, `02_SEO_ANALYTICS/`, `03_DESIGN_CONTENUS/`, `04_AUTOMATISATION_DATA/`, `05_APPLICATIONS/`) constitue un périmètre isolé.
- Ne jamais importer, copier ou mélanger les coordonnées, tarifs, identifiants ou actifs d'un client vers un autre projet.
- **Universalité des socles transversaux** : dans `00_FONDATIONS/`, `06_ECOSYSTEME/`, `.agents/` et `docs/agent-architecture/`, proscrire tout nom de client, marque ou code métier sectoriel codé en dur ; employer uniquement des gabarits neutres `Projet [X]`.
- **Isolation des cas d'école (`.onograph-training-sample`)** : tout dossier contenant un fichier `.onograph-training-sample` est un exercice pédagogique ; l'exclure par défaut des audits périodiques de production et des prompts d'automatisation planifiée.
- Préserver systématiquement l'architecture, la stack et les conventions d'un projet existant : interdiction d'effectuer une réécriture globale ou un changement de framework sans justification documentée et accord du Human Architect.

## 2. Séparation des Rôles de Configuration
- **Règles (`.agents/rules/` et `AGENTS.md`)** : contraintes permanentes, garde-fous de sécurité et standards de qualité.
- **Skills (`.agents/skills/` et `06_ECOSYSTEME/`)** : procédures opérationnelles multi-étapes chargées à la demande (*Lazy Loading*).
- **Serveurs MCP** : connecteurs d'exécution externe (`StitchMCP`, `chrome-devtools-mcp`, `firebase-mcp-server`, `notebooklm`, `stripe`). Ne jamais simuler le retour d'un outil MCP inactif ou non authentifié.

## 3. Discipline Git et Traçabilité
- Avant toute refonte structurelle, vérifier l'état du dépôt avec `git status --short`.
- Effectuer des ajouts ciblés fichier par fichier (`git add "chemin/fichier1" "chemin/fichier2"`) afin d'éviter d'embarquer des fichiers temporaires ou sensibles.
- Utiliser le dossier mémoire de session (`brain/<conversation-id>/scratch/`) pour tous les scripts d'analyse jetables afin de laisser l'arborescence projet intacte.
- Toute décision structurante (choix de stack, compromis technique, ajout de dépendance majeure, contournement validé) doit être consignée de manière concise dans `docs/agent-architecture/DECISIONS.md` (ou dans le dossier d'architecture du sous-projet concerné).
