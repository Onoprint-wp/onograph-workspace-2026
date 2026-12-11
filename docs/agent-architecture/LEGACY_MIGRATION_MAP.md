# Politique de Gestion du Legacy et Table de Migration des 35 Workflows n8n

Ce document gouverne la transition entre les anciens graphes `n8n` / templates bureautiques et l'architecture unifiee Google Antigravity du workspace.

---

## 1. Les 5 Statuts de Cycle de Vie du Legacy

1. **`CANONICAL`** : code actif des applications en production, base PostgreSQL/Supabase, `AGENTS.md`, `.agents/` et les 18 skills de `06_ECOSYSTEME/`. Seule source autorisee en ecriture gouvernee.
2. **`HARVEST & FREEZE`** : anciens workflows `n8n` et supports PDF/DOCX/Mind Maps. Apres assainissement via `04_AUTOMATISATION_DATA/sanitize_n8n_exports.py`, ils sont places dans une archive froide `_LEGACY_READONLY/` hors workspace actif.
3. **`RESERVE QUOTA`** : skills communautaires tiers hors perimetre metier dans `~/.gemini/config/skills/`, deplacables de maniere reversible vers `~/.gemini/skills_reserve_offline/` via `04_AUTOMATISATION_DATA/manage_skills_quota.ps1` pour supprimer toute troncature de contexte.
4. **`TENANT ISOLATED`** : prototypes ou bots propres a un client tiers externe, isoles dans leur dossier client dedie sans partage de donnees avec le socle transversal `Projet [X]`.
5. **`RETENTION 10 ANS (OHADA)`** : factures, transactions et `AuditLog` SHA-256 conserves de maniere immuable pendant 10 ans (AUDCIF Art. 82, *Soft Delete* strict).

---

## 2. Table de Migration des 35 Exports JSON n8n

| Famille Legacy | Fichiers n8n sources (35) | Statut | Cible canonique dans l'ecosysteme unifie |
| :--- | :--- | :---: | :--- |
| **Etudes, Notes conceptuelles & Business Plans** (7) | `Générateur Business Plan - Multi-Agents (COMPLET & CORRIGÉ).json`, `Business Plan Multi-Agents avec PDF.json`, `Business Plan PDF Generator.json`, `Agent Market Analyst.json`, `Business Agent.json`, `Note_Conceptuel.json`, `My Sub-workflow.json` | `HARVEST & FREEZE` | **`06_ECOSYSTEME/agency-business-plan-and-studies/`** (6 Chapeaux + BP 7 etapes + `build_financial_model_xaf.py`). |
| **Omnicanal, Reseaux Sociaux & Veille** (9) | `Calendrier Editorial - Système Multi-Agents.json`, `LinkedIn Agent -Ono.json`, `LinkedIn Agent - Multi-posts avec Analytics.json` (*cle a revoquer*), `Linkdein Post Generator.json` (*cle a revoquer*), `Isntagram Generator.json`, `Daily News AI Agent.json`, `My workflow 3.json`, `My workflow 4.json`, `My workflow 5.json` | `HARVEST & FREEZE` | **`06_ECOSYSTEME/agency-copy-geo-2026/`** (Fiche 08 + `omnicanal_bridge_and_utm.py` + `brand_social_routing_matrix.json`). |
| **Studio Visuel Nano Banana & Video** (2) | `Workflow Video Creation.json` (*cle a revoquer*), `Youtube Video Creator.json` (+ PDF Nano Banana & Mind Map Veo 3) | `HARVEST & FREEZE` | **`06_ECOSYSTEME/agency-design-system/`** (`nano_banana_veo3_presets.json` + `validate_creative_and_prepress.py` + `Remotion`). |
| **Livres Blancs, Guides & Lead Magnets** (7) | `AI Book.json`, `AI Book Generator (TRIZ)-V2.json`, `AI Book Generator (TRIZ).json`, `Create Structured Ebooks.json`, `Ebook Agent Creator.json`, `book generator.json`, `ebook2.json` | `HARVEST & FREEZE` | **`06_ECOSYSTEME/agency-whitepaper-triz/`** (`whitepaper_triz_workflow.py` + `BOOK_BIBLE.json` + `Guardian >= 8/10`). |
| **Formatage Docs / Markdown / PDF** (3) | `Format Doc.json`, `Converter Markdown.json`, `tuto_pdf.json` | `HARVEST & FREEZE` | **`06_ECOSYSTEME/_shared_stage_gates/`** (`init_and_verify_4outputs.py` + connecteurs natifs `gdocs` / `pdf-official`). |
| **Operations RH Presences** (3) | `Création Fiche de Présence Hebdomadaire2.json`, `Création Fiche de Présence Hebdomadaire.json`, `Signature Présence - Application Mobile.json` | `HARVEST & FREEZE` | **`04_AUTOMATISATION_DATA/ops_sovereign/RUNBOOK_CLOUDFLARE_EMAIL_R2_ET_RH.md`** (routine `/schedule` lundi `gsheets` + `gmail` et pont API RH). |
| **Prototype Client Externe** (1) | `chatSolidarite.json` | `TENANT ISOLATED` | Dossier archive client dedie hors socle transversal. |
| **Bacs a sable d'apprentissage** (3) | `AI agent chat.json`, `My workflow.json`, `My workflow 2.json` | `FREEZE` | Archive froide uniquement. |

---

## 3. Action de Securite Obligatoire

- Executer `python 04_AUTOMATISATION_DATA/sanitize_n8n_exports.py` avant toute copie d'archivage des exports `n8n`.
- Regenerer manuellement chez leurs fournisseurs les 3 anciens jetons API detectes dans `Workflow Video Creation.json`, `Linkdein Post Generator.json` et `LinkedIn Agent - Multi-posts avec Analytics.json`.
