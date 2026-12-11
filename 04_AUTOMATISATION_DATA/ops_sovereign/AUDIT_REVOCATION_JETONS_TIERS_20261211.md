# Registre de Révocation des Jetons Historiques Tiers (Audit n8n - 2026-12-11)

**Statut de sécurité** : Archive locale assainie (`0` secret résiduel dans `04_AUTOMATISATION_DATA/_ARCHIVE_DEBUG/n8n_frozen_readonly_2026/`).
**Périmètre** : `13` occurrences de clés API codées en dur détectées dans `5` fichiers JSON d'origine conservés intacts sur le Bureau (`c:\Users\PcGamerCm\Desktop\MON WORKFLOW\...`).
**Règle de confidentialité** : Aucune valeur secrète n'est reproduite dans ce registre (`[REDACTED]`).

---

## 1. Inventaire Exact des 6 Consoles Tiers à Révoquer

| # | Fournisseur / API | Occurrences | Fichier(s) JSON d'origine (Bureau) | Noeuds n8n concernés | Console officielle de révocation | Statut Humain |
| :- | :--- | :-: | :--- | :--- | :--- | :-: |
| 1 | **Blotato** (`backend.blotato.com`) | `6` | `Workflow Video Creation.json` | `Upload to Blotato`, `[Instagram] Publish via Blotato`, `[Tiktok] Publish via Blotato`, `[Youtube] Publish via Blotato`, `Create Video`, `Get Video` | https://my.blotato.com/settings | `[ ] À révoquer` |
| 2 | **Hugging Face** (`api-inference.huggingface.co`) | `1` | `Workflow Video Creation.json` | `Hugging Face Analysis` | https://huggingface.co/settings/tokens | `[ ] À révoquer` |
| 3 | **OpenAI** (`api.openai.com`) | `2` | `Linkdein Post Generator.json` ; `LinkedIn Agent - Multi-posts avec Analytics.json` | `Generate Image` (x2) | https://platform.openai.com/api-keys | `[ ] À révoquer` |
| 4 | **GNews** (`gnews.io`) | `1` | `Daily News AI Agent.json` | `Get GNews articles` | https://gnews.io/dashboard | `[ ] À révoquer` |
| 5 | **NewsAPI** (`newsapi.org`) | `1` | `Daily News AI Agent.json` | `Get NewsAPI articles` | https://newsapi.org/account | `[ ] À révoquer` |
| 6 | **JSON2Video** (`api.json2video.com`) | `2` | `Youtube Video Creator.json` | `HTTP Request`, `HTTP Request1` | https://json2video.com/dashboard/api-keys/ | `[ ] À révoquer` |

**Total vérifié** : **`13` occurrences** sur **`5` fichiers** (`30` autres fichiers JSON n8n exempts de clés en clair).

---

## 2. Protocole Post-Révocation (Conforme Loi n° 2024/017)

1. Ouvrir chacune des 6 URL ci-dessus et supprimer ou régénérer le jeton historique correspondant.
2. Ne plus jamais stocker de jeton API directement dans un noeud `HTTP Request` d'un export JSON : l'architecture **ONOGRAPH v2.1** dans Google Antigravity utilise exclusivement les connecteurs OAuth2 natifs, les serveurs MCP déclarés et les variables d'environnement hors Git (`.env` exclu par `.gitignore`).
3. Une fois les 6 révocations effectuées, cocher la colonne `Statut Humain` ou archiver les exports bruts du Bureau dans un conteneur chiffré hors-ligne.
