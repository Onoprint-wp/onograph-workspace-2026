# Matrice des Design Tokens Universels (Print + Web + Mobile)
*Système de design standard d'agence*

---

## 1. TOKENS DE COULEURS (Palette Sémantique Universelle `Projet [X]`)

```json
{
  "color": {
    "brand": {
      "primary": { "hex": "[HEX_PRIMAIRE_CLIENT]", "pantone": "[REF_PANTONE_CLIENT]", "cmyk": "[C, M, Y, K_FOGRA39]" },
      "primary_dark": { "hex": "[HEX_PRIMAIRE_FONCE]", "cmyk": "[C, M, Y, K_FOGRA39]" },
      "structure_depth": { "hex": "#0F172A", "cmyk": "64, 45, 0, 84" }
    },
    "status": {
      "urgent": { "hex": "#DC2626", "usage": "Alerte critique ou action bloquante" },
      "warning": { "hex": "#D97706", "usage": "Échéance proche ou synchronisation en attente" },
      "operational": { "hex": "#10B981", "usage": "Service opérationnel, créneau disponible" }
    },
    "surface": {
      "light": "#F8FAFC",
      "white": "#FFFFFF",
      "dark_card": "#1E293B"
    }
  }
}
```

---

## 2. TOKENS TYPOGRAPHIQUES & HIÉRARCHIE

### 2.1 Échelle Modulaire Standard (Ratio 1.25 Major Third - Interfaces & SaaS)
* **Police Universelle** : Charte client validée, `Plus Jakarta Sans` / `Inter`, ou pile système native `0 Ko` (`-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`)
* **Échelle modulaire** :
  - `text-xs` : 12px (Mentions légales, badges compacts)
  - `text-sm` : 14px (Détails techniques, listes de puces)
  - `text-base` : 16px (Corps de texte et champs `<input>` lisibles sans zoom iOS)
  - `text-lg` : 20px (Seuil de bascule optique `Text -> Display`, sous-titres de cartes)
  - `text-xl` : 24px (Titres de sections métiers)
  - `text-2xl` : 32px à 48px (Hero Title d'accroche standard)

### 2.2 Calibration Optique à 10 Niveaux & Courbe `letter-spacing` (Archétype E - Pages Publiques)
* **Seuil Optique de `20px`** : `--font-display` pour tout texte `>= 20px` (interlignage compact `1.05` à `1.19`) et `--font-sans` sous `20px` (`-webkit-font-smoothing: antialiased` + `font-variant-numeric: tabular-nums` sur tous les montants).
* **Courbe d'interlettrage en 3 zones** :
  - `--tracking-hero` (`>= 40px`) : `-0.015em` à `-0.003em` (condensation sculpturale des grands titres `.type-hero` `80px/48px` et `.type-h2` `48px/32px`)
  - `--tracking-sub` (`19px` à `32px`) : `+0.004em` à `+0.012em` (micro-respiration positive sur `.type-h3` `24px/21px` et `.type-tagline` `24px/19px`)
  - `--tracking-body` (`15px` à `17px`) : `-0.022em` à `-0.016em` (balayage oculaire rapide sur `.type-body` `17px/15px`)
* **Classes universelles & 3 Garde-Fous obligatoires** :
  - Classes sémantiques : `.type-nav` (`12px`), `.type-chapternav` (`12px/11px`), `.type-eyebrow` (`14px/12px`), `.type-hero`, `.type-h2`, `.type-h3`, `.type-tagline`, `.type-body`, `.cta-pill` & `.cta-chevron` (`14px`, rayon `980px`), `.type-footnote` (`12px`).
  - Garde-fous : **1)** tout `<input>`, `<select>`, `<textarea>` reste `>= 16px` ; **2)** boîte tactile `>= 48x48px` sur `.type-chapternav`, `.cta-chevron` et bouton Bento `+` ; **3)** contraste `--text-muted >= 4.5:1` (`>= 7:1` en `Sun Mode`). Interdit dans `/dashboard` et `/pos` internes.

---

## 3. RÈGLES DE CONTRAINTE SÉRIGRAPHIE & PRINT
* **Débord de coupe (Bleed)** : Toujours 3 mm sur les 4 côtés pour tous les supports imprimés et étiquettes phygitales QR.
* **Zone de sécurité intérieure** : Tous les textes et QR Codes doivent être à au moins 4 mm du bord de découpe.
* **Résolution minimale des assets** : 300 DPI à l'échelle 1:1.
* **Vectorisation obligatoire** : Tous les logos et textes doivent être vectorisés (Courbes / Outlines) avant envoi au traceur.
