# Protocole de Délégation & Collaboration Multi-Agents

Ce guide définit les règles opérationnelles permettant de faire collaborer plusieurs agents dans Antigravity sans perte de contexte ni collision de fichiers.

---

## 1. Critères de Décision : Solo, Sous-Agent ou Swarm ?

| Situation | Mode recommandé | Outil Antigravity | Mode `Workspace` |
|---|---|---|---|
| Modification localisée (1 à 3 fichiers connus) | Exécution directe par l'Orchestrator | Outils natifs directs | N/A |
| Recherche large dans le code ou la documentation | Sous-agent de recherche isolé | `invoke_subagent(TypeName="research")` | `inherit` (lecture seule) |
| Test d'interface, parcours web ou rendu `localhost` | Sous-agent navigateur dédié | `invoke_subagent(TypeName="browser", Model="flash")` | `browser_sandbox` |
| Deux chantiers indépendants modifiant du code en parallèle | Sous-agents spécialisés ou Essaim | `define_subagent` + `invoke_subagent` ou `swarm(action="add")` | `share` (ou `branch`) |
| Revue sécurité/QA indépendante après développement | Sous-agent auditeur impartial | `define_subagent(EnableWriteTools=false)` + `invoke_subagent` | `inherit` |

> **Prérequis technique vérifié (`agy 1.3.5`)** : les modes `workspace: "share"` et `workspace: "branch"` s'appuient sur la détection Git effectuée par le serveur de langage Antigravity **à l'ouverture du workspace**. Si un dépôt `.git` vient d'être initialisé en cours de session (`git init`), Antigravity retourne `VCS type Unknown` jusqu'à ce que vous réouvriez le dossier (*Reload Window* / *Reopen Workspace*). Dès la réouverture suivante, `.git` et les marqueurs `.gitkeep` étant présents, `share` et `branch` sont pleinement actifs ; avant réouverture, utilisez `workspace: "inherit"` sur des dossiers disjoints.

---

## 2. Gabarit Obligatoire d'Ordre de Mission (6 Champs)

Tout appel à `invoke_subagent` ou `swarm(action="add")` utilise la structure suivante :

```markdown
### Mission : [Titre court et rôle, ex: Agent 03 - Intégration Formulaire Devis]
1. **Objectif** : [Résultat fonctionnel et technique précis]
2. **Périmètre autorisé** : [Lecture / écriture / commandes autorisées ; actions interdites]
3. **Fichiers concernés** :
   - Écriture exclusive : [Liste exacte des chemins]
   - Lecture seule : [Liste des contrats, tokens ou specs de référence]
4. **Dépendances** : [Schéma API, tokens CSS ou livrable amont requis]
5. **Critères de réussite** : [Build OK, 0 erreur console, responsive 1440px/375px, etc.]
6. **Livrable attendu** : [Fichiers produits + compte rendu structuré en 6 points]
```

---

## 3. Règles de Travail Parallèle et Prévention des Conflits

1. **Verrouillage logique par fichier** : deux agents actifs en parallèle ne reçoivent jamais le même fichier dans leur liste d'écriture exclusive, même en mode `share`, afin d'éviter tout conflit lors de la fusion.
2. **Ordre des dépendances** :
   - **Vague Amont (Séquentielle)** : Cadrage (Agent 01) et Contrats de données / Tokens UI (Agent 02 / Orchestrator) sont figés **avant** de lancer les développements parallèles.
   - **Vague de Production (Parallèle)** : Front-end (Agent 03) et Back-end (Agent 04) travaillent simultanément sur la base du contrat figé.
   - **Vague de Vérification (Aval)** : QA/Sécurité (Agent 05) et Validation Navigateur (Agent 06) auditent le résultat consolidé, suivis de la Documentation/Release (Agent 07).
3. **Communication réactive** : après lancement d'un sous-agent ou d'un travailleur `swarm`, ne jamais exécuter de boucle d'attente active (*sleep/polling*) ; Antigravity réveille automatiquement l'orchestrateur à réception du message.

---

## 4. Format Standard de Compte Rendu d'Agent Délégué

Chaque sous-agent ou membre de `swarm` conclut obligatoirement son intervention par :

```markdown
## Compte Rendu - [Nom du Rôle]
- **Travail effectué** : [Actions concrètes réalisées]
- **Fichiers modifiés / créés** : [Chemins exacts]
- **Tests exécutés** : [Commandes ou parcours réellement lancés]
- **Résultats** : [Sorties factuelles, codes retour, captures]
- **Problèmes rencontrés** : [Blocages éventuels et résolutions]
- **Risques résiduels** : [Points à surveiller à l'intégration ou non couverts]
```

---

## 5. Consolidation et Intégration Finale

Avant de présenter le travail au Human Architect, le **Principal Orchestrator** :
1. Relit tous les comptes rendus et inspecte les différences (`git status --short`, `git diff`).
2. Intègre les branches ou espaces `share` éventuels dans l'espace principal.
3. Exécute un contrôle global de bout en bout (compilation + test d'intégration + validation visuelle si UI touchée) pour détecter toute incompatibilité entre briques.
4. Consigne toute décision architecturale notable dans `docs/agent-architecture/DECISIONS.md`.
