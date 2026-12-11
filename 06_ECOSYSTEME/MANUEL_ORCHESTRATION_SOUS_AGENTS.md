# Manuel Opérationnel d'Orchestration des Sous-Agents
*Gabarit d'exécution pour lancer l'essaim d'agents sur tout projet client*

---

## 🚀 Le Déclenchement en 4 Vagues Chronologiques

```
VAGUE 1 (Intelligence & Cadrage)
  ├── 👥 Sous-Agent 1 : Business Analyst & PESTEL ➔ '00_STRATEGIE_ET_SOCIAL_LISTENING.md'
  ├── 👥 Sous-Agent 2 : Neuro-Psychologue & Copywriter ➔ '01_NEURO_COPYWRITING_AIDA.md'
  └── 👥 Sous-Agent 3 : Architecte Juridique & CDC ➔ '02_SUITE_CONTRACTUELLE_6_CDC.md'

             ↓ (Validation par le Lead Orchestrator)

VAGUE 2 (Design & Directives Print)
  └── 👥 Sous-Agent 4 : Directeur Artistique ➔ 'tokens.json' + '03_DIRECTIVES_PRINT_ET_IMAGES.md'

             ↓ (Distribution des Tokens et Textes)

VAGUE 3 (Ingénierie Parallèle)
  ├── 👥 Sous-Agent 5 : Frontend Engineer ➔ 'public/index.html', 'public/style.css'
  └── 👥 Sous-Agent 6 : Backend & Back-Office ➔ 'admin/dashboard.html', 'api/config.json'

             ↓ (Recette Finale)

VAGUE 4 (Contrôle Qualité & Recette)
  └── 👥 Sous-Agent 7 : Auditeur QA, SEO & Sécurité ➔ '04_RAPPORT_RECETTE_ET_QUALITE_FINALE.md'
```

---

## 🔒 Règles de Non-Collision des Fichiers

| Sous-Agent | Dossier / Fichier Exclusif | Fichiers en Lecture Seule |
|---|---|---|
| **Sous-Agent 1** | `00_STRATEGIE_ET_SOCIAL_LISTENING.md` | `BRIEF_CLIENT.md` |
| **Sous-Agent 2** | `01_NEURO_COPYWRITING_AIDA.md` | `00_STRATEGIE_ET_SOCIAL_LISTENING.md` |
| **Sous-Agent 3** | `02_SUITE_CONTRACTUELLE_6_CDC.md` | `00_STRATEGIE_ET_SOCIAL_LISTENING.md` |
| **Sous-Agent 4** | `tokens.json`, `03_DIRECTIVES_PRINT...` | `01_NEURO_...`, `02_SUITE_...` |
| **Sous-Agent 5** | Dossier `public/` (Vitrine Web) | `tokens.json`, `01_NEURO_...` |
| **Sous-Agent 6** | Dossier `admin/` (Back-Office) | `tokens.json`, `02_SUITE_...` |
| **Sous-Agent 7** | `04_RAPPORT_RECETTE...` | Tout le projet en audit |

---

## 🎯 Gouvernance Stage-Gate des 6 Filières Métier & Socle des 4 Sorties (`18 Skills v2.1`)

Sur toute mission stratégique, éditoriale ou créative d'un `Projet [X]` (routée sans doublon via `06_ECOSYSTEME/SKILL_ROUTING_MATRIX.json`), l'orchestrateur principal impose **2 verrous bloquants** via `06_ECOSYSTEME/_shared_stage_gates/scripts/init_and_verify_4outputs.py` :

1. **Initialisation normalisée (`--action init`)** : crée `PROJECT_GATES.json`, `01_SOURCES/ASSET_LICENSES.json` (conformité vectorielle OAPI, licences polices/audio, décharges droit à l'image ONG) et les 4 répertoires obligatoires (`01_SOURCES`, `02_EXPORT_PRINT`, `03_EXPORT_DIGITAL`, `04_VALIDATION_BAT_PV`).
2. **Stop Gate 1 amont (`--action check-gate1`)** : bloque toute rédaction longue (`/agency-business-plan-and-studies`, `/agency-whitepaper-triz`) ou tout rendu haute définition (`/agency-design-system` SA7) tant que `gate_1_structure_approved` n'est pas validé par le Human Architect.
3. **Stop Gate 2 de clôture (`--action verify-close`)** : vérifie le plafond des tours d'affinage, le poids des images digitales (`<= 500 Ko`), les droits PI/OAPI et génère `04_VALIDATION_BAT_PV/R2_VAULT_MANIFEST.json` (`TTL = 900s`).
