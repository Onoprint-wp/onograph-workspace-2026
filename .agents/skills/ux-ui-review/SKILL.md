---
name: ux-ui-review
description: >-
  Audite ou conçoit l'ergonomie UX/UI, le design system, l'accessibilité WCAG 2.2 AA
  et la cohérence responsive d'une interface web ou mobile. Utiliser ce skill (Agent 02
  UX/UI & Design System) avant ou après le développement d'écrans, de maquettes StitchMCP
  ou de fichiers de styles et design tokens.
---

# UX/UI & Design System Review (Agent 02)

Procédure de conception et d'audit ergonomique pour garantir la cohérence visuelle, l'accessibilité et la fidélité aux chartes graphiques.

## 1. Vérification Préalable de la Charte Applicable
1. Identifier si la cible est :
   - **Un projet client** : localiser la charte existante (`style.css`, `tailwind.config.*`, `tokens.json`, maquettes de référence) et **la préserver intégralement**.
   - **Un produit ou support interne ONOGRAPH** : appliquer les tokens officiels ONOGRAPH (`#E7C02F`, `#282C35`, `#5A1830`, `#912D42`, `#0a0f1d`, `Roboto Condensed`, `Cabin`).
2. Si `StitchMCP` est requis pour générer ou éditer un écran, lire d'abord le schéma de l'outil cible dans `<appDataDir>\mcp\StitchMCP\<tool>.json` avant d'appeler `call_mcp_tool`.

## 2. Grille d'Audit en 6 Points

1. **Hiérarchie visuelle & lisibilité** :
   - Un seul objectif principal par écran ; hiérarchie `h1 > h2 > h3` sans saut de niveau.
   - Alignement tabulaire (`font-variant-numeric: tabular-nums`) sur tous les montants, métriques et dates.
2. **Système de tokens & composants** :
   - Couleurs, espacements, rayons et ombres centralisés en variables CSS ou tokens, sans valeurs magiques dispersées.
3. **Responsive multi-écrans** :
   - Vérifier la tenue de la mise en page en `1440px` (desktop), `768px` (tablette) et `375px` (mobile), sans débordement horizontal.
   - Cibles tactiles d'au moins `48x48px` sur mobile.
4. **États d'interaction complets** :
   - Présence explicite des états `loading`, `empty` (avec message et action utile, jamais un écran cassé), `error` et `success`, ainsi que `:hover`, `:focus-visible` et `:disabled`.
5. **Accessibilité (WCAG 2.2 AA)** :
   - Labels associés à chaque champ, attributs `alt` pertinents sur les images porteuses de sens, navigation complète au clavier et respect de `prefers-reduced-motion`.
6. **Bilinguisme (`FR/EN`) le cas échéant** :
   - Tolérance à `+30 %` d'expansion textuelle sans troncature des boutons ni chevauchement dans la barre de navigation.

## 3. Validation
Consigner chaque écart avec sa gravité (**Bloquant**, **Majeur**, **Mineur**), le fichier/sélecteur précis concerné et le correctif exact recommandé.
