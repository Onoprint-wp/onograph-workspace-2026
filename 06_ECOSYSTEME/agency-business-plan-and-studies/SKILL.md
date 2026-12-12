---
name: agency-business-plan-and-studies
description: Usine d'etudes de marche en marque blanche (4 phases), de Notes Conceptuelles ONG/Institutions et de Business Plans bancables en 7 etapes (6 Chapeaux de Bono + Pensee Laterale + 3 Rounds MECE/PESTELE/Porter/Ansoff) couplee a un moteur financier Python deterministe en entiers stricts (XAF CEMAC TVA 19,25% / AIR 5,50% et EUR Export B2B).
---

# `/agency-business-plan-and-studies` - Etudes de Marche, Notes Conceptuelles & Business Plans Deterministes

Ce skill pilote la **Filiere 5 (`5_CORPORATE_BP_ET_LIVRES_BLANCS`)** pour produire des etudes strategiques, notes conceptuelles et plans d'affaires livrables en **Charte Souveraine** ou en **Marque Blanche Client**, bilingues `FR / EN`.

---

## 1. Architecture Stage-Gate en 4 Phases (Zero Calcul Financier Confie au LLM)

1. **Phase 1 - Cadrage, Collecte & 6 Chapeaux (`Brief -> Structure`)** :
   - Initialiser le dossier via `python ../_shared_stage_gates/scripts/init_and_verify_4outputs.py --action init --filiere 5_CORPORATE_BP_ET_LIVRES_BLANCS`.
   - Analyser les donnees internes du `Projet [X]` (CSV/Excel) et les sources externes verifiees (`NotebookLM` + `search_web`).
   - Executer la grille **Six Thinking Hats (Blanc, Rouge, Noir, Jaune, Vert, Bleu) + Provocations de Pensee Laterale** suivie des **3 Rounds Analytiques** :
     - *Round 1* : Decomposition `MECE`, Arbres logiques et selection parmi les *55+ Business Model Patterns* ;
     - *Round 2* : `PESTELE` regional, *Scenario Planning* et *Backcasting* ;
     - *Round 3* : `5 Forces de Porter`, Chaine de valeur et Matrice d'`Ansoff`.
   - Soumettre le **Sommaire Exécutif + Hypothèses Financières Clés**.
2. **`STOP GATE 1` Bloquant** :
   - Attendre la validation humaine/client (`gate_1_structure_approved: true` dans `PROJECT_GATES.json`) avant de rediger l'integralite des 7 parties.
3. **Phase 2 - Modelisation Financiere Deterministe (`0_token` Python)** :
   - Executer **obligatoirement** `python scripts/build_financial_model_xaf.py` en entiers stricts (`XAF` ou centimes `EUR`). Le LLM a interdiction d'inventer ou d'arrondir les totaux a la main : il commente exclusivement les sorties exactes produites par le script Python (Compte de resultat 3-5 ans, Tresorerie mensuelle 12 mois, BFR, Seuil de rentabilite et 3 scenarios de sensibilite).
4. **Phase 3 - Redaction des 7 Etapes & Controle de Coherence Croisee** :
   - Rediger selon `resources/template_bp_et_note_conceptuelle.md` : *Executive Summary (max 2 pages)*, *1. Marche (TAM/SAM/SOM)*, *2. Positionnement & VPC*, *3. Offre & Pricing*, *4. Business Model Canvas (9 blocs)*, *5. Plan operationnel & Go-to-market*, *6. Projections financieres*, *7. Organisation & RH*.
   - Verifier que les volumes commerciaux du chapitre Marketing correspondent trait pour trait aux hypotheses du moteur Python.
5. **Phase 4 - Socle des 4 Remises Normalisees & Rendu Documentaire Dynamique** :
   - Assembler automatiquement les livrables jumeaux (`.docx` editable + `.html` A4 imprimable PDF) via `python ../_shared_stage_gates/scripts/render_editorial_document.py` (mode Charte Souveraine ou mode `white_label` sans aucune fuite emetteur), ainsi que le **Pitch Deck executif `16:9` (`.pptx` + `Speaker Notes` OOXML)** via `python ../_shared_stage_gates/scripts/render_presentation_deck.py` (`deck_mode: "pitch_deck"` ou `"codir_soutenance"`, chiffres financiers en `Bebas Neue` selon `../_shared_stage_gates/resources/numeric_typography_rules.json` et pictogrammes `2 px` de `../_shared_stage_gates/resources/icon_registry_lucide_2px.json`) ;
   - `01_SOURCES/` : Markdown/DOCX/Google Docs editable, Pitch Deck `.pptx` editable + classeur CSV/XLSX financier (cellules de formules maintenues en Calibri/Consolas selon `L5`) ;
   - `02_EXPORT_PRINT/` : HTML/PDF A4 haute definition imprimable ;
   - `03_EXPORT_DIGITAL/` : PDF optimise ecran (`< 2 Mo`) pret pour le Coffre-Fort `vault_15m` ;
   - `04_VALIDATION_BAT_PV/` : PV de livraison et `R2_VAULT_MANIFEST.json`.

---

## 2. Criteres d'Acceptation (*Definition of Done*)

- `python scripts/build_financial_model_xaf.py --self-test` retourne `Exit Code: 0`.
- Equilibre comptable verifie a `0` unite d'ecart, `0` tiret `U+2014` ou `U+2013`, `0` donnee fictive non declaree comme hypothese.
