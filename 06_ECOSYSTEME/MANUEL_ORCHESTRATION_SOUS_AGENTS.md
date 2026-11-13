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
