# Guide Operationnel : Systeme de Design Presentations PowerPoint 16:9 (`v2026.3`)

Ce repertoire abrite le coffre souverain des gabarits PowerPoint `16:9` natifs (`13,333 x 7,5 pouces` / `1920 x 1080 px`) d'**ONOGRAPH SARL**, aligne sur le Systeme Documentaire Word/HTML 1:1 (`ADR-018`) et sur l'identite **Design System 3.0 Obsidian / Parenthese Solaire** (`ADR-020`).

---

## 1. Catalogue des 5 Masques Maitres `.pptx` + Candidat Vitrine

| Fichier `.pptx` | Variante (`variant`) | Polarite & Cloture | Usage metier |
| :--- | :--- | :--- | :--- |
| `MASQUE_MAITRE_ONOGRAPH_2026_GROUPE_360.pptx` | `onograph_360` | Parenthese Solaire `#FCC802` + slides blanches + cloture `Mascotte Girafe` | Propositions commerciales 360°, soutenances TDR, presentations agence |
| `MASQUE_MAITRE_ONOGRAPH_2026_CYBER_KEYNOTE.pptx` | `onograph_cyber_keynote` | Option A : `100 %` Obsidian `#030A13` + cloture `CODIR` | Conferences RSSI, demonstrations Cyber Clarity, comites techniques |
| `MASQUE_MAITRE_ONOGRAPH_2026_CYBER_CODIR.pptx` | `onograph_cyber_codir` | Option B : Couverture Obsidian `#030A13` + contenu clair imprimable | Restitutions d'audit Loi `2024/017` / ISO 27001, dossiers CODIR imprimables |
| `MASQUE_MAITRE_ONOGRAPH_2026_ONOPRINT_HCD.pptx` | `onograph_onoprint` | Parenthese Solaire `#FCC802` + badge ONOPRINT + cloture `CODIR` | Dossiers techniques BAT (`FOGRA39`, `300 DPI`), kits HCD ONG & signaletique |
| `MASQUE_MAITRE_MARQUE_BLANCHE_2026.pptx` | `white_label` | Neutre institutionnel `#0F172A` (`0 %` trace ONOGRAPH certifie) | Etudes de marche en sous-traitance, Business Plans clients en marque blanche |
| `DECK_VITRINE_ONOGRAPH_2026_V3.pptx` | `onograph_360` (`pitch_deck`) | Parenthese Solaire `#FCC802` (`10` slides epurees `<= 60` mots/slide) | Plaquette institutionnelle candidate 2026 (sans ecraser le PDF public du site) |

---

## 2. Echelle Typographique Modulaire (`ratio ~1,22`) & Charte Chiffree `Bebas Neue Bold`

- **Titres & Corps** :
  - `54 pt` : Cloture `"Merci !"` (plafond strict `<= 56 pt`, zero troncature) ;
  - `44 pt` : Chiffre vedette KPI en `Bebas Neue` ;
  - `36 pt` : Titre Couverture `M01`, Sommaire `M02` et Intercalaire `M03` ;
  - `24 pt` : *Action Title* des slides de contenu (formule comme une conclusion) ;
  - `20 pt` : Bandeau chapitre haut + pave `01..09` en `Bebas Neue` (`21 pt`) ;
  - `18 pt` : En-tete de carte / colonne ;
  - `15,5 pt` : Corps de texte principal (plancher absolu du corps `>= 14,0 pt`) ;
  - `12 pt` : Les **4 poles officiels 2026 Modele A** dans la vague concave basse.
- **7 Regles d'Or & 7 Interdits `Bebas Neue Bold` (`assets/BebasNeue-Bold.otf`)** :
  1. Appliquer `Bebas Neue` exclusivement aux contenus chiffres structurants (KPI, scores, paves `01..09`, pagination, jalons `J1..J90`, montants budgetaires `XAF`/`EUR` et pourcentages) ;
  2. **Zero Faux Bold (`b="0"`) ni Italique (`i="0"`)** : le fichier `BebasNeue-Bold.otf` porte deja sa graisse native ;
  3. **Approche `+0,038 em` (`spc="38"`)** des `5` chiffres et **espace insecable** de milliers (`10 076 625 XAF`, jamais `10,076,625.00 XAF`) ;
  4. **Maintien strict de `Consolas` / `JetBrains Mono`** sur les empreintes `SHA-256`, extraits de code, URLs et cellules de formules Excel (`L5`) ;
  5. **Contraste Contrainte `#7`** : zero texte blanc/clair sur jaune (`#FCC802` / `#E7C02F` / `#F4CE46`) et zero texte jaune sur fond blanc (`#FFFFFF`).

---

## 3. Methode de Redaction Bi-Couche (`4 Modes Editoriaux` + `Speaker Notes`)

Chaque slide separe le **support visuel projete** de la **couche orale complete** injectee dans les `Speaker Notes` PowerPoint (`[MODE]`, `[TIMING]`, `[MESSAGE ORAL]`, `[OBJECTION ANTICIPEE & REPONSE]`, `[TRANSITION]`) :
- `speech_deck` (`<= 40` mots/slide) : Keynote, conference, bootcamp ;
- `pitch_deck` (`<= 60` mots/slide) : Avant-vente rapide, investisseurs (`10/20/30`) ;
- `codir_soutenance` (`<= 82` mots/slide) : Soutenance TDR / Appel d'offres (Pyramide de Minto `SCQA`) ;
- `audit_restitution` (`<= 88` mots/slide) : Restitution d'audit Cyber / GRC (`Constat -> Impact -> Remediation -> Stop Gate`).

---

## 4. Commandes Rapides (Generation, Pont CRM & Qualification QA)

```powershell
# 1. Generer un deck depuis une fiche exportee d'onograph-crm (DemandeProjet ou Opportunite)
python "04_AUTOMATISATION_DATA/ops_sovereign/pull_crm_to_presentation_pptx.py" `
  --brief-json "chemin/vers/brief_antigravity_DEM-2026.json" `
  --out-dir "chemin/dossier_projet/01_SOURCES"

# 2. Executer la sonde QA deterministe (incluant les 6 auto-tests negatifs)
python "06_ECOSYSTEME/_shared_stage_gates/scripts/verify_presentation_design_system.py" `
  --templates-dir "04_AUTOMATISATION_DATA/ops_sovereign/presentation_templates" `
  --run-negative-tests
```

Pour une diffusion externe ou un depot dans le Portail Client (`/portal`), placer systematiquement le fichier `.pptx` editable dans `01_SOURCES/` et exporter une copie `.pdf` figee dans `03_EXPORT_DIGITAL/` (compatible Microsoft PowerPoint et import Google Slides via `gslides`).
