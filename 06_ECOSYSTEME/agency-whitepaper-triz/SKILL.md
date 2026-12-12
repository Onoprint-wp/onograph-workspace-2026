---
name: agency-whitepaper-triz
description: Usine d'edition longue (20 a 100 pages : Livres Blancs B2B, Guides HCD ONG, Ebooks et Lead Magnets sectoriels) orchestrant 5 roles sequentiels (Architect, Librarian, Storyteller, Sculptor, Guardian >= 8/10) autour d'une memoire factuelle persistante BOOK_BIBLE.json garantissant zero contradiction inter-chapitres.
---

# `/agency-whitepaper-triz` - Livres Blancs B2B, Guides HCD & Lead Magnets a Memoire Persistante

Ce skill pilote la production de documents d'autorite longs au sein de la **Filiere 5 (`5_CORPORATE_BP_ET_LIVRES_BLANCS`)**, utilisables comme livrables clients ou aimants a prospects (*Lead Magnets*) sur les canaux B2B.

---

## 1. Pipeline Industriel a 5 Roles et Memoire `BOOK_BIBLE.json`

1. **Role 1 - `THE ARCHITECT` (Structure & These)** :
   - Initialise le dossier via `init_and_verify_4outputs.py` et cree `01_SOURCES/BOOK_BIBLE.json` (glossaire, chiffres canoniques, promesse, public cible, plan detaille chapitre par chapitre).
   - **`STOP GATE 1` Bloquant** : soumet le plan au Human Architect / Client (`gate_1_structure_approved: true` requis avant d'ecrire les chapitres).
2. **Role 2 - `THE LIBRARIAN` (Recherche Factuelle par Chapitre)** :
   - Pour chaque chapitre `N`, identifie 3 a 5 faits, lois ou donnees verifiees (`NotebookLM` / recherche web sourcée) sans inventer de statistiques.
3. **Role 3 - `THE STORYTELLER` (Redaction Ancre)** :
   - Redige le chapitre `N` en recevant : les objectifs du chapitre, les preuves du `Librarian`, le resume de 300 mots du chapitre `N-1` et les faits verrouilles de `BOOK_BIBLE.json`.
4. **Role 4 - `THE SCULPTOR` (Edition Anti-IA & Mise a Jour de la Bible)** :
   - Polit la syntaxe (phrases nettes, tableaux `<table>` comparatifs, suppression de tout cliche LLM et de tout tiret `U+2014`/`U+2013`), genere le resume de 300 mots pour le chapitre `N+1` et enregistre tout nouveau chiffre ou acronyme dans `BOOK_BIBLE.json`.
5. **Role 5 - `THE GUARDIAN` (Audit Global & Seuil Bloquant `>= 8.0 / 10`)** :
   - Execute `python scripts/verify_whitepaper_quality.py` sur le manuscrit assemble.
   - Tout chapitre contradictoire avec `BOOK_BIBLE.json` ou obtenant un score `< 8.0 / 10` retourne en correction bornee (maximum 3 tentatives, puis escalade humaine).

---

## 2. Socle des 4 Sorties Normalisees & Assemblage Editorial Dynamique

- Une fois le verdict `Guardian >= 8.0 / 10` valide, generer le couple `.docx` editable et `.html` A4 imprimable PDF via `python ../_shared_stage_gates/scripts/render_editorial_document.py` (styles `Heading 1..3` avec `outlineLvl`, vrai saut de page apres couverture et numerotation dynamique `Page X sur Y`), et sur demande le **Deck executif de restitution `16:9` (`.pptx` + `Speaker Notes`)** via `python ../_shared_stage_gates/scripts/render_presentation_deck.py` (qualifie par `verify_presentation_design_system.py`, `Exit Code: 0`) ;
- `01_SOURCES/` : chapitres Markdown, `BOOK_BIBLE.json`, `ASSET_LICENSES.json` et fichier `DOCX` / `Google Docs` editable ;
- `02_EXPORT_PRINT/` : HTML/PDF A4 maquette haute definition (`300 DPI`) ;
- `03_EXPORT_DIGITAL/` : PDF compresse web / `EPUB` + visuel de couverture 3D (`< 500 Ko`) pour landing page ou carrousel ;
- `04_VALIDATION_BAT_PV/` : rapport de certification `Guardian` (`>= 8.0/10`) et `R2_VAULT_MANIFEST.json`.
