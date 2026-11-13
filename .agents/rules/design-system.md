---
trigger: glob
globs: "*.tsx, *.jsx, *.html, *.css, *.scss, *tokens*.json"
description: "Standards UX/UI, respect des chartes graphiques, responsive, accessibilité WCAG et bilinguisme FR/EN."
---

# Design System, UX/UI & Accessibilité

## 1. Distinction Stricte : Charte Client vs Charte ONOGRAPH
- **Projets clients** : préserver intégralement la charte graphique validée du client (couleurs, polices, logos, `tokens.json` existant). Ne jamais écraser une identité visuelle validée sans demande explicite.
- **Supports et outils propres à l'agence ONOGRAPH** : appliquer les jetons officiels ONOGRAPH (`--yellow: #E7C02F`, `--gray: #282C35`, `--bordeaux: #5A1830`, `--bordeaux-light: #912D42`, `--bg-dark: #0a0f1d`, titres en `Roboto Condensed`, corps en `Cabin`).
- Bannir les esthétiques IA génériques non demandées (dégradés néon arbitraires, halos décoratifs sans fonction, grilles uniformes sans hiérarchie).

## 2. Ergonomie, Responsive et États d'Interface
- Concevoir chaque écran pour fonctionner proprement sur **desktop (`>= 1280px`)**, **tablette (`768px`)** et **mobile (`375px`)**, sans défilement horizontal parasite.
- Sur mobile et écrans tactiles, garantir des zones interactives d'au moins **`48x48px` (`44x44pt`)**.
- Implémenter systématiquement les 4 états de retour utilisateur sur toute vue dynamique ou formulaire : **chargement (`loading`)**, **état vide utile (`empty`)**, **erreur claire (`error`)** et **confirmation (`success`)**.
- Appliquer `font-variant-numeric: tabular-nums` sur tous les montants chiffrés, tableaux de bord, compteurs et horodatages.

## 3. Accessibilité (WCAG 2.2 AA) & Bilinguisme (`FR/EN`)
- Utiliser un balisage HTML5 sémantique (`header`, `nav`, `main`, `section`, `footer`, hiérarchie unique `h1` puis `h2/h3`), des labels explicites sur chaque champ de formulaire, la navigation clavier (`:focus-visible`) et des contrastes lisibles.
- Animer uniquement les propriétés performantes (`transform`, `opacity`) et respecter `@media (prefers-reduced-motion: reduce)`.
- Lorsqu'une interface est bilingue `FR/EN`, prévoir une élasticité de mise en page de **`+30 %`** de longueur de texte sans troncature ni chevauchement.
