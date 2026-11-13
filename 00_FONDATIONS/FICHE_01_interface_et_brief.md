# Fiche mémo n°1 : l'interface et l'art du brief

## 1. Les zones de l'interface Antigravity

| Zone | À quoi elle sert |
|---|---|
| **Le chat** (panneau de conversation) | Vous écrivez vos demandes ; l'agent répond, pose des questions, rend compte |
| **L'explorateur de fichiers** (colonne de gauche) | Vous voyez en temps réel les dossiers et fichiers créés par l'agent |
| **L'éditeur** (zone centrale) | Vous ouvrez un fichier pour le lire ou le modifier vous-même |
| **Le terminal** | L'agent y lance des commandes ; vous pouvez observer ce qu'il fait |
| **Les artefacts** | Plans et rapports que l'agent vous soumet ; le bouton **Proceed** vaut validation |

## 2. Ce que l'agent peut faire

- ✅ Créer, lire, modifier, organiser des fichiers dans votre workspace
- ✅ Lancer des programmes (terminal)
- ✅ Chercher sur le web, ouvrir un navigateur, tester un site
- ✅ Utiliser des **skills** (savoir-faire experts) et des **MCP** (connecteurs : Stitch, Firebase, Chrome…)
- ⚠️ Il ne peut pas se connecter à **vos** comptes (Google, banque…) à votre place sans votre intervention

## 3. Les 7 éléments d'un bon brief

**O**bjectif · **C**ible · **C**ontexte · **C**ontenu · **S**tyle · **C**ontraintes · **L**ivrable

Le modèle complet se trouve dans `06_ECOSYSTEME/MODELE_BRIEF.md`.

## 4. Bonnes pratiques de dialogue avec l'agent

1. **Une demande principale à la fois**, surtout au début
2. **Réagissez précisément** : « le titre est trop long », plutôt que « je n'aime pas »
3. **Demandez des explications** : « pourquoi as-tu fait ça ? » ou « explique-moi simplement »
4. **Demandez un plan pour les grosses tâches** avec `/plan`
5. **Validez avant d'avancer** : relisez les artefacts, ouvrez les fichiers produits

## 5. Commandes slash à connaître dès maintenant

| Commande | Usage |
|---|---|
| `/plan` | Faire planifier une tâche complexe avant de l'exécuter |
| `/browser` | Faire naviguer l'agent sur le web |
| `/compact` | Résumer une conversation devenue trop longue |
| `/learn` | Faire retenir à l'agent une préférence ou une méthode |
