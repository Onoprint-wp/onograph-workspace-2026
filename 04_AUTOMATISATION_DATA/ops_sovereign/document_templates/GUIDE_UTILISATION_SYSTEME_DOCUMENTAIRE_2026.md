# Guide d'Utilisation : Systeme de Design Documentaire Dynamique ONOGRAPH (v2026.2 - Architecture 1:1)

Ce dossier regroupe les **5 couples de gabarits editoriaux maitres (`v2026.2`)** respectant **a 100 % l'architecture visuelle plein bord (`210 x 297 mm`, `behindDoc="1"`)** du papier a en-tete officiel de l'agence tout en corrigeant ses mentions legales DGI/OHADA 2026 et sa structure interne Word/PDF.

---

## 1. Les 5 Couples de Gabarits Prets a l'Emploi (`.docx` + `.html` A4)

| Usage | Fichier Word editable (`.docx`) | Apercu & impression PDF A4 (`.html`) | Particularite |
| :--- | :--- | :--- | :--- |
| **Papier a en-tete vierge 1:1** *(saisie libre dans Word)* | `PAPIER_ENTETE_MAITRE_ONOGRAPH_2026_VIERGE.docx` | `PAPIER_ENTETE_MAITRE_ONOGRAPH_2026_VIERGE.html` | Replique exacte 1:1 (`TITRE DU DOCUMENT` / `A l'attention de :` `#B32940` / `NOM DE L'ENTREPRISE` / vrai saut de page / `Contenu du document`). |
| **Groupe & Studio 360°** *(offres, cadrages, BP)* | `GABARIT_MAITRE_ONOGRAPH_2026_GROUPE_360.docx` | `GABARIT_MAITRE_ONOGRAPH_2026_GROUPE_360.html` | Meme architecture plein bord 1:1 + Sommaire, styles `Heading 1..3`, encadres, tableau financier `XAF` et bloc signatures. |
| **ONOGRAPH Cybersecurity** *(audits, Loi 2024/017)* | `GABARIT_MAITRE_ONOGRAPH_2026_CYBER.docx` | `GABARIT_MAITRE_ONOGRAPH_2026_CYBER.html` | Architecture plein bord 1:1 + classification `C2 - CONFIDENTIEL DIRECTION`. |
| **Division ONOPRINT** *(FOGRA39, kits HCD)* | `GABARIT_MAITRE_ONOGRAPH_2026_ONOPRINT.docx` | `GABARIT_MAITRE_ONOGRAPH_2026_ONOPRINT.html` | Architecture plein bord 1:1 + mention technique `FOGRA39 • 300 DPI • Bleed 3 mm`. |
| **Marque Blanche Client** *(sous-traitance & etudes)* | `GABARIT_MAITRE_MARQUE_BLANCHE_2026.docx` | `GABARIT_MAITRE_MARQUE_BLANCHE_2026.html` | Grille A4 neutre sans planche, sans logo et sans aucune mention ONOGRAPH. |

---

## 2. Ce qui est Verrouille Sous le Capot (Sans Modifier le Design)

1. **Architecture 2 planches plein bord intacte (`210 x 297 mm`, `0 mm` de bordure)** :
   - **Page 1 (`assets/plate_cover_onograph_2026.jpg`)** : haut gauche sans logo, vague diagonale doree/bronze, 4 medaillons en escalier, macaron central, pastilles reseaux sociaux et logo vertical `G / onograph` en bas a droite, retrait droit exact de `80 mm` (`4536 twips`) sur le bloc destinataire.
   - **Pages 2..N (`assets/plate_interior_onograph_2026.jpg`)** : en-tete haut-gauche avec filet vertical, pagination discrete `Page X / Y` en haut a droite, marge basse securisee a **`35 mm`** (au-dessus du bandeau jaune et du sommet du macaron droit a `33,9 mm`), et bandeau jaune plein bord mis a jour avec **`ONOGRAPH SARL` • `Simbock` • `+237 670 72 80 87 / 692 68 37 58` • `NIU : M052618688915Y` • `RCCM : RC/YAO/2016/A/2987`**.
2. **Vrai saut de page structurel (`<w:br w:type="page"/>`)** en remplacement des 16 retours a la ligne vides.
3. **Feuille de styles native Word** (`Heading 1` noir souligne or, `Heading 2` bordeaux `#B32940`, tableaux `tblHeader` + `cantSplit`) compatible avec le Sommaire automatique.

---

## 3. Commandes d'Assemblage et de Verification

```powershell
# Generer un document structure (Agent IA)
python "06_ECOSYSTEME/_shared_stage_gates/scripts/render_editorial_document.py" `
  --profile "04_AUTOMATISATION_DATA/ops_sovereign/document_templates/onograph_document_profiles_2026.json" `
  --variant "onograph_360" `
  --spec "<contenu_structure.json>" `
  --out-docx "<sortie.docx>" `
  --out-html "<sortie_a4.html>"

# Verifier l'ensemble des gabarits maitres
python "06_ECOSYSTEME/_shared_stage_gates/scripts/verify_document_design_system.py" `
  --templates-dir "04_AUTOMATISATION_DATA/ops_sovereign/document_templates" `
  --manifest "04_AUTOMATISATION_DATA/ops_sovereign/document_templates/verification_manifest_2026.json"
```
