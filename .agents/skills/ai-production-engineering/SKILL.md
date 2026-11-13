---
name: ai-production-engineering
description: >-
  Ingénierie de production pour tout Projet [X] intégrant de l'IA (du modèle brut
  au produit réel : données mouvantes/RAG, refus du fine-tuning prématuré, AI
  Gateway/coûts/cache, traçabilité trace_id, défense anti-Prompt Injection et
  suite d'évaluation reproductible evals/), déclinée selon les Profils A à E.
---

# Skill : AI Production Engineering (`MODEL -> REAL PRODUCT`)

## Quand utiliser ce Skill
Activer ce skill dès qu'un `Projet [X]` évalue un score **Critère n°7 `>= 1/5`** dans `/agency-tech-radar` (ou dès qu'une fonctionnalité d'assistant, de classification, d'extraction OCR/PDF, de recherche sémantique `RAG` ou d'agent métier est envisagée).

---

## 1. Les 6 Invariants Universels (Obligatoires quel que soit le secteur)

1. **Frontière Déterministe / Probabiliste (`Blocs 01-02`)** :
   - Le modèle interprète, classe, extrait ou rédige ; **jamais** il ne calcule un total financier ni ne décide seul d'un droit d'accès.
   - Tous les montants (`XAF`, `EUR`, etc.) restent calculés en **entiers (`Int`)** par du code serveur déterministe, et tout appel d'outil passe par une validation de schéma (`Zod` / `JSON Schema`) + contrôle `RBAC`.
2. **Vérité, Fraîcheur & Abstention (`Bloc 03`)** :
   - Arbitrer avant tout code : `< 30` pages stables = injection + `Prompt caching` ; données exactes temps réel (prix, stock, solde, statut) = requête `SQL`/API déterministe ; `> 50` documents évolutifs = RAG hybride (`BM25` + vecteurs).
   - Chaque fragment documentaire porte obligatoirement `tenant_id`, `source_uri`, `version` et `updated_at` / `valid_until`, avec invalidation dès modification de la source.
   - Exiger l'**abstention explicite** (*"Information non confirmée dans les sources valides"*) lorsque le seuil de pertinence n'est pas atteint.
3. **Doctrine `Zero Premature Fine-Tuning` (`Bloc 04`)** :
   - Refuser tout `LoRA` / *fine-tuning* initial. Appliquer dans l'ordre : Prompt système borné -> Données/RAG propres + Outils déterministes -> Exemples *few-shot* -> Distillation uniquement au-delà de `100 000` appels/mois stabilisés.
4. **AI Gateway, Routage & Coûts (`Bloc 05`)** :
   - Zéro clé API de modèle côté client (`NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_` interdits).
   - Passerelle serveur unique gérant : `timeout` explicite, repli (*fallback*), routage modèle léger (`flash`) vs modèle de raisonnement (`pro`), `Prompt caching` sur les préfixes stables et plafond budgétaire par `tenant_id`.
5. **Bouclier Anti-Injection Indirecte (`Blocs 02 & 06`)** :
   - Encapsuler toute entrée externe (texte libre, PDF, image OCR, email, webhook message, page web) dans un bloc de données non fiables (`<untrusted_data>...</untrusted_data>`) strictement séparé des instructions système.
   - Un contenu externe ne peut jamais déclencher seul une écriture critique ni contourner le `tenant_id` authentifié.
6. **Traçabilité Unitaire & Suite `Evals` (`Bloc 06`)** :
   - Journaliser pour chaque requête IA un objet structuré contenant : `trace_id`, `tenant_id`, `model_id`, `prompt_version`, `sources_used`, `tools_called`, `tokens_in`, `tokens_cached`, `tokens_out`, `latency_ms`, `status`.
   - Maintenir un fichier `evals/golden_cases.json` (`>= 10` cas couvrant nominal, abstention sur donnée absente/périmée, isolation inter-clients, injection indirecte et frontière arithmétique) à partir de `resources/template_golden_evals.json`.

---

## 2. Déclinaison par Cas Spécifiques (`Profils A à E`)

Verrouiller dans `ADR_00_STACK_DECISION.md` l'un des **6 modes standards** suivants :

- **`NONE`** *(Critère 7 = `0/5`)* : aucune brique IA requise.
- **`BUILD_TIME`** *(Cas 1 - `Profil A`, score `1/5`)* : l'IA n'est utilisée qu'à la conception (copywriting, `llms.txt`, arbres de décision JSON compilés). Zéro appel LLM ni clé API en production.
- **`PUBLIC_READONLY`** *(Cas 2 - `Profil B`, score `2/5`)* : route serveur `SSR`/API protégée par *rate-limiting* IP/session, plafond journalier, `Prompt caching` sur `00_ENTITY_TRUTH.json`, lecture seule sur corpus public et **aucun outil d'écriture**.
- **`TENANT_RAG_HITL`** *(Cas 3 - `Profil C`, score `3-4/5`)* : filtrage `ROW LEVEL SECURITY` (`tenant_id`) exécuté en base **avant** toute recherche vectorielle/SQL, quotas par organisation, `AuditLog` + `trace_id`, et confirmation humaine (*Human-in-the-Loop*) avant toute écriture comptable, financière ou contractuelle.
- **`OFFLINE_ASYNC_QUEUE`** *(Cas 4 - `Profil D`, score `3-4/5`)* : exécution locale immédiate hors-ligne (`SQLite`/`MMKV`), enregistrement dans `SyncQueue` idempotente, puis traitement IA/OCR serveur asynchrone à la reconnexion sans bloquer l'écran terrain.
- **`BATCH_WORKFLOW`** *(Cas 5 - `Profil E`, score `5/5`)* : sorties structurées typées, idempotence par clé de lot, score de confiance routant les cas sous seuil vers une file de revue humaine, et validation bloquante `evals/golden_cases.json`.

---

## 3. Contrôle Qualité Déterministe (Quality Gate)

Avant toute déclaration de fin de mission sur un projet utilisant un mode IA :
```powershell
node ".agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js" "<chemin_du_projet>"
```
Pour un projet en mode runtime (`PUBLIC_READONLY`, `TENANT_RAG_HITL`, `OFFLINE_ASYNC_QUEUE`, `BATCH_WORKFLOW`), ajouter `--require-evals` afin d'exiger la présence et la conformité de `evals/golden_cases.json`.
