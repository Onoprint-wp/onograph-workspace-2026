# Registre de Révocation & d'Assainissement des Jetons Historiques Tiers (Audit n8n - 2026-12-11)

**Statut de sécurité** : **CLÔTURÉ (`PASS`)** - Archive workspace et `5` fichiers JSON originaux du Bureau intégralement purgés (`0` secret résiduel).
**Périmètre vérifié** : `35` fichiers JSON `n8n` fournis par le Human Architect (`13` occurrences masquées sur `5` fichiers, structure JSON et nombre de noeuds `100 %` préservés).
**Règle de confidentialité** : Aucune valeur secrète n'est reproduite dans ce registre (`[REDACTED]`).

---

## 1. Bilan de l'Audit des 6 Consoles & Purge sur Place (Bureau + Workspace)

| # | Fournisseur / API | Occurrences purgées | Fichier(s) JSON du Bureau purgés | Diagnostic Console & Compte | Statut Final |
| :- | :--- | :-: | :--- | :--- | :-: |
| 1 | **OpenAI** (`api.openai.com`) | `2` | `Linkdein Post Generator.json` (`23` noeuds) ; `LinkedIn Agent - Multi-posts avec Analytics.json` (`44` noeuds) | Console vérifiée (`0` clé active dans `Default project`, aucun crédit actif) + jetons locaux purgés (`[REDACTED_OPENAI_KEY]`). | **`[x] Assaini`** |
| 2 | **GNews** (`gnews.io`) | `1` | `Daily News AI Agent.json` (`19` noeuds) | Compte `onograph2020@gmail.com` sur offre gratuite `Free` sans facturation (`0` requête sur 30 jours) + jeton local purgé (`[REDACTED_HEADER_KEY]`). | **`[x] Assaini`** |
| 3 | **NewsAPI** (`newsapi.org`) | `1` | `Daily News AI Agent.json` (`19` noeuds) | Compte `onograph2020@gmail.com` sur offre gratuite `Developer` sans facturation + jeton local purgé (`[REDACTED_HEADER_KEY]`). | **`[x] Assaini`** |
| 4 | **JSON2Video** (`api.json2video.com`) | `2` | `Youtube Video Creator.json` (`23` noeuds) | Aucun compte existant sur le profil actif + jetons locaux purgés (`[REDACTED_HEADER_KEY]`). | **`[x] Assaini`** |
| 5 | **Hugging Face** (`api-inference.huggingface.co`) | `1` | `Workflow Video Creation.json` (`38` noeuds) | Jeton issu du template externe (`hugoshfr@gmail.com`), aucun compte existant sur le profil actif + purgé (`[REDACTED_TOKEN]`). | **`[x] Assaini`** |
| 6 | **Blotato** (`backend.blotato.com`) | `6` | `Workflow Video Creation.json` (`38` noeuds) | Expressions dynamiques / placeholders de template externe uniquement (aucune clé réelle exposée) + normalisés (`[REDACTED_HEADER_KEY]`). | **`[x] Assaini`** |

*(Note complémentaire : un doublon de `Workflow Video Creation.json` issu du template externe Hugo Schaefer figure également sous `Desktop\MON WORKFLOW\PROJETS IT\N8N\fichier-de-travail-workflow-video-creation\` hors de la liste des 35 fichiers fournis.)*

---

## 2. Garde-Fou Permanent (Conforme Loi n° 2024/017)

1. L'architecture **ONOGRAPH v2.1** dans Google Antigravity utilise exclusivement les connecteurs OAuth2 natifs, les serveurs MCP déclarés et les variables d'environnement hors Git (`.env` exclu par `.gitignore`).
2. Toute nouvelle importation d'un export JSON tiers doit passer par `python 04_AUTOMATISATION_DATA/sanitize_n8n_exports.py --check-only` avant archivage.
