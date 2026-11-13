---
trigger: glob
globs: "*.ts, *.tsx, *.js, *.jsx, *.mjs, *.cjs, *.py, *.ps1, *.html, *.css, *.json"
description: "Standards d'ingénierie logicielle, qualité de code, précision financière et fiabilité Windows/PowerShell."
---

# Qualité de Code & Ingénierie Logicielle

## 1. Architecture Modulaire et Sobriété Technique
- Respecter la stack, le gestionnaire de paquets et les conventions de nommage déjà présents dans le projet ciblé.
- Réutiliser les composants, utilitaires et types existants avant d'en créer de nouveaux.
- N'introduire aucune dépendance externe superflue lorsqu'une API standard du langage ou du framework couvre le besoin.
- Interdire les éléments inachevés dans un livrable déclaré prêt : aucun lien mort (`href="#"`), gestionnaire vide, donnée factice (`Lorem Ipsum`, `John Doe`, `example.com`) ni marqueur `TODO` oublié sur un flux critique.

## 2. Robustesse, Typage et Précision Financière
- Gérer explicitement les cas d'erreur (réseau, entrées absentes, exceptions I/O) avec des messages exploitables sans fuite de pile technique sensible vers l'utilisateur final.
- **Calculs monétaires (`XAF / FCFA`, `EUR`, taxes TVA `19,25 %`, acompte `5,50 %`)** : ne jamais effectuer d'arithmétique monétaire en virgule flottante binaire brute ; calculer en **entiers stricts** (`Int` FCFA ou centimes avec `Math.round()`) pour éliminer toute dérive d'arrondi.

## 3. Hygiène Typographique et Encodage Windows 11
- Enregistrer tous les fichiers sources et Markdown en **UTF-8 sans BOM** afin de préserver les caractères accentués français sur tous les environnements.
- Dans tous les contenus textuels, interfaces et documentations (`.md`, `.html`, `.ts`, `.tsx`, `.js`, `.json`), ne pas utiliser le tiret cadratin (`U+2014`) ni le demi-cadratin (`U+2013`) ; utiliser `-`, `:` ou des parenthèses.
- Dans les scripts et commandes PowerShell (`pwsh`) ou Node.js sous Windows, toujours entourer les chemins contenant des espaces de guillemets doubles (ex. `"d:\BUREAU 2026\FORMATION ANTIGRAVITY\..."`) et utiliser `-LiteralPath` lorsque des caractères spéciaux peuvent apparaître.
