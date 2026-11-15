---
trigger: model_decision
description: "Activer lors de toute délégation à des sous-agents (invoke_subagent) ou d'une orchestration parallèle en essaim (swarm / /teamwork)."
---

# Protocole de Délégation & Collaboration Multi-Agents

## 1. Quand Déléguer vs Exécuter Directement
- **Exécution directe par le Principal Orchestrator** : tâches ciblées touchant 1 à 3 fichiers avec contexte déjà connu.
- **Sous-agent `research` (`workspace: "inherit"`)** : exploration large de code ou de documentation en lecture seule pour préserver la fenêtre de contexte principale.
- **Sous-agent `browser` (modèle `flash` par défaut)** : validation visuelle, test de parcours interactif ou inspection d'une application locale/web dans `browser_sandbox`.
- **Sous-agent spécialisé (`define_subagent`) ou Essaim (`swarm` / `/teamwork`)** : chantiers multi-volets dont les sous-tâches sont clairement découplées (ex. Front-end + Back-end + Revue QA).

## 2. Contrat Obligatoire de Tâche Déléguée (6 Champs)
Chaque prompt envoyé via `invoke_subagent` ou `swarm(action="add")` doit spécifier explicitement :
1. **Objectif** : résultat métier ou technique précis attendu.
2. **Périmètre autorisé** : actions permises (lecture seule, édition ciblée, exécution de tests) et actions hors périmètre.
3. **Fichiers concernés** : liste exacte des fichiers/dossiers en écriture exclusive et des fichiers en lecture seule.
4. **Dépendances** : contrats de données, design tokens ou spécifications à respecter en entrée.
5. **Critères de réussite** : vérifications concrètes exigées avant de rendre la main.
6. **Livrable attendu** : chemin des fichiers produits et structure du compte rendu.

## 3. Prévention des Conflits d'Écriture
- **Interdiction absolue** de lancer deux agents simultanément en écriture sur un même fichier.
- Lorsque plusieurs agents modifient du code en parallèle dans un dépôt Git déjà ouvert, privilégier **`workspace: "share"`** (copie de travail isolée type *git worktree*) ou **`workspace: "branch"`** (clone dédié), puis consolider et vérifier avant fusion. **Attention** : si `git init` vient d'être exécuté durant la session courante, le serveur de langage Antigravity conserve `VCS type Unknown` jusqu'à la réouverture du workspace (*Reload Window* / réouvrir le dossier) ; d'ici là, utiliser `workspace: "inherit"` avec des répertoires d'écriture strictement disjoints.
- Si `workspace: "inherit"` est utilisé, cloisonner chaque agent dans un répertoire de sortie exclusif et disjoint.

## 4. Compte Rendu Structuré Exigé de Chaque Sous-Agent
Au terme de sa mission, tout agent délégué remet un rapport concis (`<= 40` lignes hors preuves d'exécution) contenant ces 6 rubriques :
- **Travail effectué**
- **Fichiers modifiés ou créés**
- **Tests et contrôles exécutés**
- **Résultats observés**
- **Problèmes rencontrés**
- **Risques résiduels**

## 5. Économie Optimiste de Contexte (*Fast-Path First*)
- **Contrat d'abord, ouverture complète sur signal (*Contract-First, Diff-Second*)** : lire par défaut les contrats courts (`ADR_00_STACK_DECISION.md`, `tokens.json`, `CONTRAT_DONNEES_FRONT_BACK.md`, `.agents/teamwork/HANDOFF.md <= 150 lignes`) et cibler le code par plages (`StartLine` / `EndLine`) ; n'ouvrir un fichier complet ou les cahiers des charges amont qu'en cas d'ambiguïté avérée ou d'erreur localisée.
- **Sondes déterministes à `0` token avant relecture LLM (*Probe-Before-Read*)** : exécuter systématiquement les sondes locales (`node ..._probe.js`) avant toute inspection globale de conformité ; tant qu'une sonde affiche `PASS`, ne consommer aucun token de relecture, et en cas de `NO-GO` ne charger que les fichiers et lignes en échec.
- **Purge proactive aux Stop Gates** : dès qu'un Stop Gate (`#1` ou `#2`) est validé et que `HANDOFF.md` est à jour sur disque, privilégier `/compact` pour libérer la fenêtre d'attention avant la vague suivante.
