# Matrice des Design Tokens Universels (Print + Web + Mobile)
*Système de design standard d'agence*

---

## 1. TOKENS DE COULEURS (Palette Sémantique)

```json
{
  "color": {
    "brand": {
      "primary": { "hex": "#D32F2F", "pantone": "186 C", "cmyk": "0, 100, 81, 4" },
      "primary_dark": { "hex": "#B71C1C", "cmyk": "0, 100, 81, 28" },
      "navy_depth": { "hex": "#0F172A", "cmyk": "64, 45, 0, 84" }
    },
    "status": {
      "urgent": { "hex": "#EF4444", "usage": "Panne bloquante N1" },
      "warning": { "hex": "#F59E0B", "usage": "Maintenance préventive due" },
      "operational": { "hex": "#10B981", "usage": "Copieur révisé, technicien dispo" }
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
* **Police Universelle** : `Plus Jakarta Sans` ou `Inter`
* **Échelle modulaire (Ratio 1.25 Major Third)** :
  - `text-xs` : 12px (Mentions légales, badges compacts)
  - `text-sm` : 14px (Détails techniques, listes de puces)
  - `text-base` : 16px (Corps de texte lisible sur mobile)
  - `text-lg` : 20px (Sous-titres de cartes de services)
  - `text-xl` : 24px (Titres de sections)
  - `text-2xl` : 32px à 48px (Hero Title d'accroche)

---

## 3. RÈGLES DE CONTRAINTE SÉRIGRAPHIE & PRINT
* **Débord de coupe (Bleed)** : Toujours 3 mm sur les 4 côtés pour les stickers vinyle.
* **Zone de sécurité intérieure** : Tous les textes et QR Codes doivent être à au moins 4 mm du bord de découpe.
* **Résolution minimale des assets** : 300 DPI à l'échelle 1:1.
* **Vectorisation obligatoire** : Tous les logos et textes doivent être vectorisés (Courbes / Outlines) avant envoi au traceur.
