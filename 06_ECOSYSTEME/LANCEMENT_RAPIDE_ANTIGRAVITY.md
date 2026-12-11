# 🚀 GUIDE DE DÉMARRAGE RAPIDE : LES 18 SKILLS (`3 SKILL MASTERS A-À-Z` + `15 MODULAIRES` + `STAGE-GATE 4 SORTIES`)
*Fiche réflexe opérationnelle de conception logicielle, stratégique, éditoriale et créative - Manuel complet : `docs/agent-architecture/MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md` | Matrice d'unicité : `06_ECOSYSTEME/SKILL_ROUTING_MATRIX.json`*

---

## 👑 MODE 1 : PILOTE AUTOMATIQUE DE A À Z (`LES 3 SKILL MASTERS`)

Une seule commande par typologie de projet pour orchestrer automatiquement les 5 Vagues (`T0 -> T1 -> T1.5 -> T2A||T2B||T2C -> T3 -> T4 -> T5`) avec **3 STOP GATES humains** :

### 🌐 CAS 1 : Conception de A à Z d'un Site Vitrine / Landing Page (`01_SITES_WEB/`)
```text
/master-web-az /teamwork /plan
Exécute /master-web-az de A à Z pour :
- Projet & Client : [Nom du Projet X]
- Domaine & Zone : [Domaine cible - Zone géographique / juridique]
- Dossier cible : [chemin_du_projet_x]
```

### 💻 CAS 2 : Conception de A à Z d'un SaaS Web / ERP / POS (`05_APPLICATIONS/`)
```text
/master-saas-az /teamwork /plan
Exécute /master-saas-az de A à Z pour :
- Projet & Client : [Nom du SaaS / ERP / POS]
- Devise & Modèle : [Devise entière *_int - Multi-entités RLS / Offline]
- Dossier cible : [chemin_du_projet_x]
```

### 📱 CAS 3 : Conception de A à Z d'une Application Mobile (`Expo / React Native / PWA`)
```text
/master-mobile-az /teamwork /plan
Exécute /master-mobile-az de A à Z pour :
- Projet & Client : [Nom de l'App Mobile]
- Cible : [Expo Android/iOS + PWA Offline-First + Paiement local/carte]
- Dossier cible : [chemin_du_projet_x]
```

---

## 🧩 MODE 2 : EXÉCUTION CHIRURGICALE PAR ÉTAPE (`SOP-00 À SOP-06`)

| Procédure / Temps | Commande Skill ou Sonde | Action Exécutée (`MODEL -> REAL PRODUCT`) |
| :--- | :--- | :--- |
| **🛡️ `SOP-00 / T0` (Constitution)** | `/agency-guardrails-zero-error` | Applique les 8 Lois Anti-Erreurs, isole `_COFFRE_ACCES_HORS_GIT/` et exécute `zero_error_gate.js` |
| **⏱️ `SOP-01 / T1` (Cadrage 360°)** | `/agency-cadrage-360 /teamwork` | Recherche `NotebookLM`, 6 CDC (Grille `40/25/20/15`, Clause PI) & `.agents/teamwork/HANDOFF.md` (`<= 150` lignes) |
| **🧭 `SOP-01 / T1.5` (Stack & IA)** | `/agency-tech-radar` | Évalue les **7 critères** (dont le **Critère n°7 Mode IA**) et verrouille **Profils A à E** dans `ADR_00_STACK_DECISION.md` (**STOP GATE #1**) |
| **🎨 `SOP-02 / T2A` (Design Optique)** | `/agency-design-system /teamwork` | Génère `tokens.json` (`60-30-10`, `tabular-nums`, Bascule Optique `20px`, Archétypes `A-E`) & Print `FOGRA39` |
| **✍️ `SOP-02 / T2B` (Copy & GEO 2026)** | `/agency-copy-geo-2026 /teamwork` | Génère `00_ENTITY_TRUTH.json`, `llms.txt`, JSON-LD `@graph`, Entonnoir 7 temps & BLUF SSR dans Bento `+` |
| **🗄️ `SOP-02 / T2C` (DB & RLS)** | `/agency-data-devops /teamwork` | Déploie `CONTRAT_DONNEES (*_int) -> Prisma/SQL + RLS + AuditLog -> SyncQueue -> CI/CD` (**STOP GATE #2**) |
| **🏗️ `SOP-03 / T3` (Build Code & IA)** | `/web-builder-pro` \| `/saas-builder-pro` \| `/mobile-builder-pro` | Passe de `SPEC_ONLY` au code exécutable (`share`) + **AI Gateway**, identité hors prompt, `trace_id` & `golden_cases.json` |
| **🛡️ `SOP-04 / T4` (Recette & Evals)** | `/web-qa-auditor` \| `/saas-qa-auditor` \| `/mobile-qa-auditor` | Rendu réel `1440x900` / `390x844` (`visual-validation`), `zero_error_gate.js` & `verify_ai_engineering_probe.js --require-evals` |
| **🔒 `SOP-05 / Bloc 06` (Pré-Prod & T5)** | `verify_production_gate_probe.js --strict-prod` + `/agency-livrables-pro` | Vérifie `PRODUCTION_READINESS.md` + *Restore Drill* réel (`VALIDE`), génère `07_LIVRABLES_CLIENT/` (**STOP GATE #3**) |
| **🔄 `SOP-06` (Exploitation Continue)** | `run-periodic-audit.ps1 -Mode Hebdomadaire \| Mensuel` | Surveillance en lecture seule de l'architecture, de `llms.txt` (`<= 30 j`) et des *Restore Drills* (`<= 90 j`) |

---

## 🎯 MODE 3 : USINE STRATÉGIQUE, ÉDITORIALE & CRÉATIVE STAGE-GATE (`6 FILIÈRES / 4 SORTIES`)

Chaque livrable hors code applicatif s'appuie sur le contrôleur déterministe `06_ECOSYSTEME/_shared_stage_gates/scripts/init_and_verify_4outputs.py` (`01_SOURCES`, `02_EXPORT_PRINT`, `03_EXPORT_DIGITAL <= 500 Ko`, `04_VALIDATION_BAT_PV` + manifeste Cloudflare R2 `vault_15m`) :

| Filière Métier (`Stage-Gate`) | Skill Maître Unique | Sonde / Moteur Déterministe (`Exit 0` exigé) |
| :--- | :--- | :--- |
| **📊 Business Plan, Étude de Marché & Note Conceptuelle ONG** | `/agency-business-plan-and-studies` | `build_financial_model_xaf.py` (entiers `XAF` DGI/CEMAC & `EUR` Export UE) + `init_and_verify_4outputs.py` |
| **📘 Livre Blanc B2B, Guide HCD & Ebook (`20-100 pages`)** | `/agency-whitepaper-triz` | `verify_whitepaper_quality.py` (`BOOK_BIBLE.json`, score `>= 8/10`, `0` `U+2014`) + `init_and_verify_4outputs.py` |
| **🎨 Identité OAPI, Print `FOGRA39`, Packaging 3D & Vidéo Veo 3** | `/agency-design-system` (`SA7`) | `validate_creative_and_prepress.py` (Nano Banana 7 blocs, `300 DPI`, `Bleed 3mm`, anti-deepfake) + `init_and_verify_4outputs.py` |
| **📣 Calendrier Omnicanal Multi-Marques & Pont WhatsApp CRM** | `/agency-copy-geo-2026` (`Fiche 08`) | `omnicanal_bridge_and_utm.py` (sas *Draft-First* `APPROUVE_HUMAIN`, `<untrusted_data>`, UTM) |
