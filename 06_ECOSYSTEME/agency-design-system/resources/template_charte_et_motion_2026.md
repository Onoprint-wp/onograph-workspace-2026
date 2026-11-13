# 🎨 CHARTE GRAPHIQUE 360°, DESIGN TOKENS & MOTION DESIGN 2026

- **Projet** : `[NOM_DU_PROJET]`
- **Archétype Design 2026 Retenu** : `[A: Swiss Bento | B: Liquid Glass | C: Warm Organic | D: High-Contrast POS | E: Optical Flagship]`
- **Cas Cible** : `[Site Vitrine | SaaS ERP POS | App Mobile]`

---

## 1. Système Chromatique (`60-30-10`) & Correspondance Print `FOGRA39`

| Rôle (`60-30-10`) | Token CSS | HEX (Écran) | CMJN `FOGRA39` (`TAC <= 300%`) | Pantone / RAL | Usage Exclusif |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **60 % Dominant (Fond)** | `--bg-surface` | `#F8FAFC` | `C2 M1 Y0 K0` | `RAL 9016` | Fond principal apaisant (Light) |
| **60 % Dominant (Dark)** | `--bg-surface-dark` | `#0B0F19` | `C80 M70 Y50 K85` | `Pantone Black 6 C` | Fond principal OLED / Sombre |
| **30 % Structure (Texte/UI)** | `--text-primary` | `#0F172A` | `C75 M65 Y50 K80` | `Pantone 433 C` | Titres, corps de texte et structure |
| **10 % Accent (Action/CTA)** | `--color-accent` | `#2563EB` | `C88 M58 Y0 K0` | `Pantone 2728 C` | Boutons CTA, prix d'ancrage, focus |
| **Sémantique Succès** | `--color-success` | `#16A34A` | `C80 M10 Y95 K2` | `Pantone 348 C` | Validation, encaissement, écart zéro |
| **Sémantique Alerte** | `--color-warning` | `#D97706` | `C5 M55 Y100 K0` | `Pantone 138 C` | Stock bas, attente synchronisation |
| **Sémantique Danger** | `--color-danger` | `#DC2626` | `C5 M92 Y85 K0` | `Pantone 485 C` | Erreur critique, blocage RBAC/IDOR |

---

## 2. Typographie Fluide (`clamp()`), Seuil Optique (`20px`) & Alignement Financier (`tabular-nums`)

- **Police Titres (`--font-display`, `>= 20px`)** : `[Charte Client / Plus Jakarta Sans / Pile native 0 Ko -apple-system, BlinkMacSystemFont]`
- **Police Interface (`--font-sans`, `< 20px`)** : `[Charte Client / Inter / Pile native 0 Ko]` + `-webkit-font-smoothing: antialiased`
- **Police Chiffres & Codes (`--font-mono`)** : `[Ex: JetBrains Mono]` *(Obligation : `font-variant-numeric: tabular-nums` sur tous les montants, KPIs et compteurs)*
- **Courbe Optique `letter-spacing` en 3 Zones** :
  - `--tracking-hero` (`>= 40px`) : `-0.015em` à `-0.003em` (condensation sculpturale)
  - `--tracking-sub` (`19px` à `32px`) : `+0.004em` à `+0.012em` (respiration positive sur H3 Bento et taglines)
  - `--tracking-body` (`15px` à `17px`) : `-0.022em` à `-0.016em` (balayage oculaire rapide)
- **Échelle Retenue** :
  - *Mode Standard (Archétypes A-D & Apps internes)* : `H1` `clamp(2.25rem, 4vw + 1rem, 3.75rem)`, `H2` `clamp(1.75rem, 2.5vw + 0.75rem, 2.5rem)`, `Body` `1rem` (`16px`).
  - *Mode Optical Flagship 10 Niveaux (Archétype E - Vitrines publiques uniquement, interdit en `/dashboard` et `/pos`)* : `.type-hero` `80px/48px`, `.type-h2` `48px/32px`, `.type-h3` `24px/21px`, `.type-body` `17px/15px`, `.cta-pill` / `.cta-chevron` `14px` (rayon `980px`, boîte tactile `>= 48x48px`).
  - *Garde-fou Formulaire iOS* : `font-size >= 16px` (`1rem`) obligatoire sur tous les `<input>`, `<select>` et `<textarea>`.

---

## 3. Architecture Motion Design (`60 fps` GPU) & Micro-Interactions (*Design Spells*)

> **Loi GPU** : N'animer que `transform` (`translate3d`, `scale`, `rotate`) et `opacity`. Désactiver automatiquement sous `@media (prefers-reduced-motion: reduce)`.

| Token d'Animation | Courbe Physique (`cubic-bezier`) | Durée | Déclencheur & Effet Visuel (*Design Spell*) |
| :--- | :--- | :---: | :--- |
| `--ease-reveal` | `cubic-bezier(0.22, 1, 0.36, 1)` | `280ms` | **Staggered Reveal** : Apparition décalée (`+60ms`) des cartes Bento et blocs |
| `--ease-spring-tap` | `cubic-bezier(0.34, 1.56, 0.64, 1)` | `150ms` | **Tactile Feedback** : `scale(0.97)` à l'appui du pouce puis rebond doux |
| `--ease-sheet-ios` | `cubic-bezier(0.32, 0.72, 0, 1)` | `320ms` | **Bottom Sheet / Drawer** : Ouverture fluide des panneaux mobiles |
| `--spell-shimmer` | `translate3d(-100%, 0, 0) -> (100%, 0, 0)` | `1200ms` | **Skeleton 3G** : Balayage lumineux pendant le chargement réseau |

---

## 4. Ergonomie Tactile (*Thumb Zone*) & Gabarits Print (`80mm` / `A4`)

- **Cibles Tactiles Minimales** : `44x44 px` (Site Web) | `48x48 px` (App Mobile & Caisse POS, espacement `>= 8px`).
- **Ticket Thermique `80mm`** : Monochrome `#000000`, largeur utile `72mm`, QR Code SVG $\ge 22\times22\text{ mm}$.
- **Facture / Devis `A4`** : Marges de sécurité `12mm`, totaux en `tabular-nums`, empreinte SHA-256 en pied de page.
