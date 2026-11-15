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

1. **Hiérarchie visuelle, loi optique `20px` & lisibilité** :
   - Un seul objectif principal par écran (un Tandem Asymétrique *Pilule pleine découverte* + *Lien discret chevron `›`* vers la même conversion est autorisé sans deux boutons pleins concurrents) ; hiérarchie `h1 > h2 > h3` sans saut de niveau.
   - Respect du seuil optique `20px` (`--font-display` `>= 20px` / `--font-sans` `< 20px`), de la courbe `letter-spacing` en 3 zones (`-0.015em` sur grands titres `>= 40px`, `+0.004em..+0.012em` sur `19-32px`, `-0.022em..-0.016em` sur corps `15-17px`) et interdiction d'injecter un Hero `80px` dans un `/dashboard` ou `/pos` métier.
   - Alignement tabulaire (`font-variant-numeric: tabular-nums`) sur tous les montants, métriques et dates.
2. **Système de tokens & composants** :
   - Couleurs, espacements, rayons et ombres centralisés en variables CSS ou tokens (`.type-*`, `.cta-*`), sans valeurs magiques ni sélecteurs de marque tiers dispersés.
3. **Responsive multi-écrans & anti-zoom iOS** :
   - Vérifier la tenue de la mise en page en `1440px` (desktop), `768px` (tablette) et `375px` (mobile), sans débordement horizontal.
   - Cibles tactiles d'au moins `48x48px` sur mobile (y compris sur `Chapternav`, liens `.cta-chevron` et boutons ronds Bento `+`), et taille `>= 16px` obligatoire sur tous les `<input>`, `<select>` et `<textarea>`.
4. **États d'interaction complets** :
   - Présence explicite des états `loading`, `empty` (avec message et action utile, jamais un écran cassé), `error` et `success`, ainsi que `:hover`, `:focus-visible` et `:disabled`.
5. **Accessibilité (WCAG 2.2 AA)** :
   - Contraste `--text-muted >= 4.5:1` (`>= 7:1` en `Sun Mode`), attributs `aria-expanded` sur les cartes Bento à divulgation progressive (`+`), labels associés à chaque champ, attributs `alt` pertinents, navigation clavier et respect de `prefers-reduced-motion`.
6. **Bilinguisme (`FR/EN`) & Clarté Éditoriale (`GLOSSAIRE_EDITORIAL.json`)** :
   - Tolérance à `+30 %` d'expansion textuelle sans troncature des boutons ni chevauchement dans la barre de navigation ; parité exacte des variables dynamiques (`{var}`, `{{var}}`, `%s`) entre toutes les langues.
   - Respect du gabarit `resources/template_glossaire_editorial.json` sur toute la micro-copie applicative (messages d'erreur `4xx/5xx`, états vides, toasts, SMS `<= 160 car.`, boutons courts `<= 15 car.`) : zéro jargon serveur brut exposé à l'utilisateur, maintien cohérent du pronom (`tu` ou `vous`) par surface et zéro tiret `U+2014` / `U+2013`.

## 3. Passe de Finition Incrémentale en 4 Temps (`Distill -> Clarify -> Polish -> Harden`, sortie `SOP-03`)

Avant de passer à la recette `SOP-04`, appliquer séquentiellement sur le code d'interface compilé (en restant branché exclusivement sur `tokens.json` et la charte validée) :
1. **`Distill` (Épuration structurelle)** : retirer les conteneurs superflus, les filets décoratifs sans fonction et toute imbrication de cartes dans des cartes (*nested cards* `.card .card`) qui étouffent le mobile `375px`.
2. **`Clarify` (Hiérarchie par surface)** : vérifier l'adéquation stricte à la surface (*Persuade* en vitrine `CU-A/B` avec un seul objectif ou Tandem Double CTA ; *Operate* en HUD métier `/dashboard` et `/pos` `CU-C` sans Hero `80px` ni *Cross-sell*).
3. **`Polish` (Finition optique & anti-slop `1..10`)** : contrôler le seuil optique `20px`, `tabular-nums`, l'équilibre des retours à la ligne (`text-wrap: balance` sur `h1/h2/h3`, `text-wrap: pretty` sur `p`), les transitions GPU (`transform`, `opacity`) et l'absence des 10 clichés `unslop` (hors marqueurs volontaires d'une charte validée).
4. **`Harden` (Résilience aux cas limites)** : tester l'élasticité `+30 %` `FR/EN`, les textes longs ou vides, les 4 états (`loading`, `empty`, `error`, `success`), le viewport `375px` et les champs `<input >= 16px>`.

## 4. Validation
Consigner chaque écart avec sa gravité (**Bloquant**, **Majeur**, **Mineur**), le fichier/sélecteur précis concerné et le correctif exact recommandé.
