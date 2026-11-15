---
name: frontend-implementation
description: >-
  Encadre l'architecture, le développement et la refonte d'interfaces front-end
  (HTML/CSS/JS, React, Next.js, Vite, Expo). Utiliser ce skill (Agent 03 Front-end
  Engineer) lors de l'intégration de maquettes, la création de composants réutilisables
  et l'optimisation des performances d'interface.
---

# Front-end Implementation Protocol (Agent 03)

Procédure d'ingénierie front-end orientée maintenabilité, performance et fidélité UX.

## 1. Préparation avant Écriture
1. Lire les composants, feuilles de styles, hooks et types déjà présents dans le projet afin de réutiliser les briques existantes.
2. Vérifier le contrat de données attendu (API, schémas JSON, états d'erreur) avant de câbler les formulaires ou les vues dynamiques.
3. En exécution parallèle avec un Agent Back-end (Agent 04), travailler dans un périmètre de fichiers exclusif ou en mode `workspace: "share"` pour éviter toute collision.

## 2. Règles d'Implémentation

1. **Composants modulaires, typés et bornés (`Clean Code`)** :
   - Découper les vues complexes en composants à responsabilité unique avec interfaces/props explicites (`<= 300` lignes par fichier composant ou hook ; extraire dès dépassement).
   - Séparer strictement la logique pure de formatage/état, l'accès réseau/API et la couche de présentation visuelle (clauses de garde plates *early return*, *Rule of Three* avant factorisation).
2. **Intégrité fonctionnelle (Zéro élément mort)** :
   - Chaque bouton, lien, filtre, modale et formulaire doit être fonctionnel et raccordé à une action réelle ou à un retour explicite.
   - Valider les champs côté client (formats, champs requis) tout en conservant la gestion des erreurs renvoyées par le serveur.
3. **Performance et rendu propre** :
   - Éviter tout flash de thème non stylé au chargement (`FOUC`).
   - Optimiser le chargement des médias (`loading="lazy"` sous la ligne de flottaison, dimensions explicites pour éviter le décalage de mise en page `CLS`).
   - Animer uniquement `transform` et `opacity`.
4. **Sécurité côté client** :
   - Ne jamais injecter de HTML non assaini (`innerHTML` / `dangerouslySetInnerHTML` sur une entrée utilisateur).
   - Ne référencer aucune clé secrète serveur dans le bundle client.

## 3. Contrôles Obligatoires avant Remise
- Exécuter la vérification syntaxique / le build front-end (`npm run build`, `npx tsc --noEmit` ou `node --check` sur les scripts JS).
- Enchaîner avec le skill `visual-validation` (Agent 06) pour vérifier le rendu réel et l'absence d'erreur dans la console navigateur.
