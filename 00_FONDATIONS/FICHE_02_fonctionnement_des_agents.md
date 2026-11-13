# Fiche mémo n°2 : le fonctionnement des agents sur Antigravity

*Comprendre l'architecture « Agent-First », les sous-agents, la mémoire, les outils et la sécurité pour passer de simple utilisateur à véritable chef d'orchestre.*

![Plan de fonctionnement des agents sur Antigravity](./VISUEL_02_plan_fonctionnement_agents.png)

> **Supports visuels associés dans ce dossier** : `VISUEL_02_plan_fonctionnement_agents.png` *(affiche haute résolution)* et `VISUEL_02_plan_fonctionnement_agents.html` *(plan interactif cliquable à ouvrir dans un navigateur)*.

---

## 1. Chatbot classique vs Agent Antigravity

Contrairement à une IA conversationnelle classique qui se contente de générer du texte, un agent Antigravity fonctionne selon une **boucle d'exécution autonome** directement reliée à votre environnement :

> **Réflexion → Action (Outils) → Observation du résultat → Auto-vérification → Livraison**

| Critère | Chatbot IA classique | Agent Antigravity |
|---|---|---|
| **Mode d'action** | Répond uniquement par du texte à copier-coller | Lit/crée vos fichiers, lance le terminal, navigue sur le web et corrige ses erreurs |
| **Gestion des gros projets** | Une seule discussion linéaire qui finit par saturer | Délégation à des **sous-agents** et **essaims (*Swarms*)** spécialisés |
| **Validation humaine** | Lecture de longs blocs de texte brut | **Artefacts** structurés (plans, rapports, captures) annotables + bouton **Proceed** |
| **Supervision** | Une fenêtre de chat à la fois | **Agent Manager** permettant de suivre plusieurs agents en parallèle sur divers projets |

### Les deux dispositions d'interface (*Interface Layouts*)
Selon votre métier, Antigravity s'adapte :
- **Vue Ingénierie logicielle (*Software Engineering*)** : centrée sur le code, les terminaux, les *diffs* et les branches Git.
- **Vue Métiers du savoir (*Knowledge Work*)** : centrée sur les conversations, les dossiers, les documents et les livrables clients.

---

## 2. Les 3 niveaux d'agents (Du solo à l'équipe)

```mermaid
flowchart TD
    User["👤 VOUS (Architecte & Arbitre)"] -->|"Brief, @mentions, Commandes /"| Lead["🤖 AGENT PRINCIPAL (Coordinateur)"]
    Lead -->|"Artefacts & Questions QCM"| User

    subgraph Subagents["Niveau 2 : Sous-Agents Asynchrones (Tâches ciblées)"]
        Lead --> R["🔍 research<br/>(Lecture seule & synthèse)"]
        Lead --> B["🌐 browser<br/>(Navigation & tests UI réels)"]
        Lead --> I["🎨 image-generator<br/>(Création & retouche visuelle)"]
        Lead --> C["🛠️ Sous-agent sur mesure<br/>(Rôle & permissions dédiés)"]
    end

    subgraph Swarm["Niveau 3 : Essaim / Swarm (/teamwork)"]
        Lead --> Board["📋 Tableau Partagé (Shared Board)"]
        Board <--> W1["👷 Worker Front"]
        Board <--> W2["👷 Worker Back / Data"]
        Board <--> W3["🕵️ Worker QA / Sécurité"]
    end
```

### Détail des 3 niveaux
1. **L'Agent Principal (Coordinateur)** : votre interlocuteur direct dans le chat. Il analyse le besoin, planifie, agit sur les tâches simples et orchestre les autres agents dès que le projet grandit.
2. **Les Sous-Agents (`Subagents`)** : lancés en arrière-plan pour accomplir une mission précise **sans encombrer la mémoire** de l'agent principal :
   - **`research`** : fouille des dizaines de fichiers ou documentations en **lecture seule**, puis ne renvoie qu'un résumé propre.
   - **`browser`** : pilote un vrai navigateur intégré (clics, formulaires, captures d'écran, test d'un serveur local `localhost`).
   - **`image-generator`** : génère ou édite des images à partir d'un brief visuel.
   - **`self` & agents sur mesure** : l'agent principal peut définir à la volée un profil expert (ex. *Auditeur RGPD*, *Architecte SQL*) avec ses propres consignes et droits d'accès.
3. **L'Essaim d'agents (`Swarm` / `/teamwork`)** : plusieurs agents travaillent en équipe autour d'un **tableau de messages public (*Shared Board*)** :
   - États des membres : `working` (en action), `waiting` (en veille sur le tableau, **coût zéro jeton** tant que personne ne le sollicite), `stopped` (en pause).
   - **Mémoire vierge ou clonée (`fork`)** : par défaut, un nouvel équipier démarre avec un contexte neuf (économique et rapide) ; si nécessaire, le coordinateur peut le **cloner (`fork`)** pour lui transmettre tout l'historique de la conversation.

> **Réveil événementiel (zéro blocage)** : quand un sous-agent ou un serveur tourne en tâche de fond, l'agent principal ne tourne pas dans le vide ; le système le réveille automatiquement dès qu'une notification ou un résultat arrive.

---

## 3. L'isolation des fichiers (`Workspace`) : éviter les collisions

Lorsque plusieurs agents travaillent en même temps, Antigravity protège vos fichiers grâce à **3 modes d'espace de travail** :

| Mode | Fonctionnement | Quand l'utiliser ? |
|---|---|---|
| **`inherit`** *(par défaut)* | Tous les agents travaillent directement dans votre dossier actuel | Recherche, audit en lecture seule, ou écriture dans des **fichiers strictement séparés** |
| **`share`** | Crée une copie de travail dédiée liée au même dépôt (type *git worktree*) | Développement en parallèle (ex. Front + Back en simultané) sans écrasement de fichiers |
| **`branch`** | Crée un clone totalement isolé du projet | Expérimentations risquées ou refontes à valider avant fusion |

---

## 4. Cerveau, Mémoire et Équipement de l'agent

### A. Modèles dynamiques (Puissance vs Vitesse)
Tous les agents n'ont pas besoin du même « moteur » :
- **Modèle de raisonnement lourd** : utilisé par l'agent principal pour l'architecture, le cadrage complexe, le débogage pointu et la revue de sécurité.
- **Modèles rapides (`flash` / `flash_lite`)** : alloués aux sous-agents d'exécution rapide (comme `browser` ou le traitement répétitif en lot) pour gagner en vitesse et réduire la consommation.

### B. Le dossier mémoire hors-projet (`brain/<id>/`)
Pour **ne jamais polluer votre dossier client**, chaque conversation possède un espace interne séparé dans les données d'application d'Antigravity contenant :
- Vos **Artefacts** (plans d'exécution, rapports d'audit, diagrammes, carrousels visuels).
- Un sous-dossier **`scratch/`** pour les scripts d'analyse temporaires et fichiers intermédiaires.
- Le journal complet de la session (**`transcript.jsonl`**), qui permet de retracer chaque étape ou de retrouver le travail d'un sous-agent.

### C. Le chargement paresseux (*Lazy Loading*) des Skills et MCP
Même avec des centaines de *Skills* et de nombreux serveurs MCP installés, l'agent garde l'esprit clair :
1. Au départ, il ne charge qu'un **catalogue léger** (nom des outils MCP + résumé d'une ligne par *Skill*).
2. Il ne lit le fichier `SKILL.md` complet ou le schéma technique d'un outil MCP **qu'à la seconde où votre tâche en a besoin**.

### D. L'écosystème d'outils connectés
- **Skills (`SKILL.md`)** : méthodes métier réutilisables accompagnées de modèles (`resources/`) et de scripts de vérification (`scripts/`).
- **Serveurs MCP & Marketplace** : connecteurs vers vos outils externes (`StitchMCP`, `firebase-mcp-server`, `chrome-devtools-mcp`, `notebooklm`, `stripe`, Figma, Google Drive…). Si un connecteur manque, l'agent peut le chercher dans le **Marketplace** et vous proposer sa carte d'installation.
- **Multi-comptes sécurisés (`AGY_ACCOUNT`)** : bascule propre entre plusieurs comptes connectés (ex. profil *« pro »* vs *« perso »*) sans jamais écrire de mot de passe ou de clé secrète en clair dans vos fichiers.
- **Sidecars interactifs** : panneaux visuels interactifs ouverts à côté du chat (aperçus dynamiques, visualiseurs 3D) mis à jour en direct par l'agent.
- **Règles permanentes (`AGENTS.md`)** : consignes prioritaires que tous les agents respectent systématiquement sans avoir besoin de les répéter à chaque brief.

---

## 5. Piloter et recadrer l'agent en cours de route

1. **Annoter les Artefacts (façon Google Docs)** : avant de cliquer sur **Proceed**, surlignez n'importe quelle ligne d'un plan ou zone d'une capture pour déposer un commentaire précis ; l'agent ajustera uniquement ce point.
2. **Cibler avec `@`** : tapez `@nom_du_fichier`, `@dossier` ou citez un bloc précis (`@[Quote]`) pour ancrer la demande sur le bon élément sans ambiguïté.
3. **Envoyer un message en file d'attente (*Queued message*)** : si l'agent est déjà en train de travailler, écrivez-lui quand même votre précision ; votre message sera lu automatiquement dès la fin de son action en cours.
4. **Répondre aux QCM interactifs (`ask_question`)** : lorsqu'un choix comporte plusieurs options valables, l'agent met sa tâche en pause et affiche une carte à choix multiples avec une recommandation claire.
5. **Serveurs continus (`IsDaemon`) & Planification (`schedule`)** : l'agent peut maintenir un serveur local allumé en continu pendant qu'il travaille à côté, ou programmer des vérifications périodiques (minuteur / tâche récurrente *cron*).

---

## 6. Sécurité, Bacs à sable (*Sandboxes*) et Relais humain

Antigravity intègre des verrous stricts pour travailler en toute confiance :
- **Politiques du Terminal (*Allowlist / Denylist*)** : vous définissez quelles commandes s'exécutent seules et lesquelles exigent votre accord préalable.
- **Cloisonnement strict du sous-agent `browser`** :
  - **Aucun accès direct à votre disque dur** : il ne voit qu'un sas temporaire (`uploads/` pour téléverser un fichier précis, `references/` pour comparer une maquette).
  - **Preuve système anti-hallucination** : le système hôte certifie à l'agent principal les URL réellement visitées et les captures prises (un sous-agent ne peut pas inventer un test).
  - **Arrêt obligatoire devant les actions critiques** : face à un **CAPTCHA**, une **connexion de compte personnel** ou une **page de paiement**, l'agent s'arrête immédiatement, vous laisse valider dans le volet navigateur, puis reprend sa mission dans le même onglet ouvert.

---

## 7. Récapitulatif complet des commandes `/`

| Commande | Effet sur l'agent | Quand l'utiliser ? |
|---|---|---|
| **`/plan`** | Génère un plan étape par étape (artefact) avant d'agir | Toute tâche à plusieurs fichiers ou à enjeu élevé |
| **`/grill-me`** | L'agent vous interviewe pour verrouiller tous les choix | Quand votre idée est encore floue avant de rédiger un plan |
| **`/teamwork`** | Déploie une équipe d'agents autonomes en parallèle (*Swarm*) | Projets complets (Site multi-pages, SaaS, App mobile) |
| **`/boost`** | Active une réflexion approfondie multi-perspectives + double vérification | Architecture complexe, bug tenace ou audit critique |
| **`/browser`** | Délègue la tâche au sous-agent navigateur intégré | Tester un site, remplir une interface web ou vérifier un rendu |
| **`/goal`** | Mode persévérance longue durée jusqu'à atteinte complète du but | Grosses missions autonomes (ex. refonte ou batterie de tests) |
| **`/schedule`** | Programme un minuteur ou une exécution récurrente | Surveillance régulière, relance ou rapport périodique |
| **`/learn`** | Enregistre une correction ou une méthode pour le futur | Après avoir calé un process ou une règle métier à retenir |
| **`/compact`** | Résume et nettoie l'historique de la conversation | Quand l'échange devient très long afin de libérer la mémoire |

> **Au-delà de l'application bureau** : les agents Antigravity peuvent aussi être pilotés en ligne de commande (**CLI `agy`**) ou programmés sur mesure en Python grâce au **Google Antigravity SDK**.

---

## 8. Suite du parcours dans votre Workspace

Cette fiche fait le pont entre la prise en main de base et vos méthodes d'agence avancées :
1. **Précédent** : `00_FONDATIONS/FICHE_01_interface_et_brief.md` *(zones de l'écran et structure d'un bon brief OCCSCCL)*.
2. **Application multi-agents** : `06_ECOSYSTEME/METHODE_UNIVERSELLE_MULTI_AGENTS.md` *(votre agence virtuelle en 5 rôles)*.
3. **Règles d'orchestration** : `06_ECOSYSTEME/MANUEL_ORCHESTRATION_SOUS_AGENTS.md` *(exécution en 4 vagues et non-collision des fichiers)*.
4. **Commandes prêtes à l'emploi** : `06_ECOSYSTEME/LANCEMENT_RAPIDE_ANTIGRAVITY.md` *(vos 16 skills `T0 ➔ T5`)*.
