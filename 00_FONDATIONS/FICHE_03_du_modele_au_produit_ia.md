# Fiche mémo n°3 : du modèle brut au produit IA réel en production

*Comprendre les 85 % d'ingénierie construits autour d'un modèle (`MODEL -> REAL PRODUCT`), selon un principe universel décliné sur les 5 profils de projets ONOGRAPH.*

![Du modèle brut au produit IA réel en production](./VISUEL_03_du_modele_au_produit_ia.png)

> **Supports visuels associés dans ce dossier** : `VISUEL_03_du_modele_au_produit_ia.png` *(affiche haute résolution)* et `VISUEL_03_du_modele_au_produit_ia.html` *(plan interactif cliquable à ouvrir dans un navigateur)*.

---

## 1. La loi du `15 % / 85 %` : pourquoi un pilote s'arrête souvent avant la production

Un grand modèle de langage (*LLM*) seul n'est qu'un **moteur probabiliste brut (15 % de la valeur)**. Une démonstration impressionnante construite en branchant directement une boîte de dialogue sur une API échoue presque toujours au passage à l'échelle (*Stalling after the pilot*) pour quatre raisons :
1. Les données de l'entreprise changent pendant que les réponses de l'IA restent figées ou approximatives.
2. Les coûts d'API et la latence explosent dès que de vrais utilisateurs arrivent.
3. Les mises à jour du modèle ou d'un prompt créent des régressions invisibles d'un mois sur l'autre.
4. Les contenus externes lus par l'agent (PDF, formulaires, messages, pages web) ouvrent une surface d'attaque (*Indirect Prompt Injection*).

Un **vrai produit IA (`REAL PRODUCT`)** repose donc sur une architecture à **deux étages** :
- **Étage 1 (Universel)** : 6 briques d'encadrement invariantes pour tout `Projet [X]`.
- **Étage 2 (Spécifique)** : une adaptation proportionnée au profil réel du projet (`Profils A à E` définis au Temps `T1.5`).

---

## 2. Étage 1 : Les 6 Invariants Universels autour du Modèle

### Bloc 01 - Agents, Planification & Mémoire
- **Frontière Déterministe / Probabiliste** : le modèle comprend l'intention, extrait des entités, résume ou rédige ; seul le **code déterministe** effectue les calculs arithmétiques (montants en entiers `Int`), applique les règles métier et vérifie les droits (`RBAC`).
- **Lutte contre le phénomène *Lost in the middle*** : un modèle perd en précision lorsque ses instructions clés sont noyées au milieu d'un contexte géant. On garde un socle permanent court, on charge les procédures à la demande (*Lazy Loading*) et on isole l'exploration lourde dans des sous-agents dédiés.

### Bloc 02 - Le Monde Extérieur (`Tool Calling`, `MCP`, `Skills`, `AI Gateways`)
- **Validation stricte des appels d'outils** : le modèle propose un appel d'outil structuré, mais le serveur valide systématiquement ses paramètres (`JSON Schema` / `Zod`) et l'identité de l'appelant avant exécution.
- **Zéro action critique autonome** : toute écriture destructive, transaction financière ou expédition externe irréversible requiert un verrou déterministe ou une confirmation humaine (*Human-in-the-Loop*).

### Bloc 03 - Les Données Métier (`RAG`, Fraîcheur, Vérité & Abstention)
- **Arbitrage préalable (ne pas mettre du RAG partout)** :

| Nature de la donnée métier | Mécanisme recommandé | Pourquoi |
|---|---|---|
| **Corpus stable `< 30` pages** (charte, règles fixes, catalogue court) | Injection structurée + `Prompt Caching` | Zéro infrastructure vectorielle inutile, précision maximale, coût réduit. |
| **Données exactes temps réel** (prix, stock, solde, statut de dossier) | Outil `SQL` / API déterministe | Un RAG vectoriel est approximatif par nature ; un prix ou un solde se lit en base exacte. |
| **Base documentaire évolutive (`> 50` documents)** | RAG Hybride (`BM25` lexical + Vecteurs + métadonnées) | Combine recherche de codes exacts et compréhension sémantique. |

- **Gouvernance de fraîcheur (*When data keeps changing*)** : chaque fragment indexé porte un `tenant_id`, une `source_uri`, une `version` et un champ `valid_until` / `updated_at`. La modification ou l'archivage d'un document déclenche la réindexation ou l'invalidation immédiate de ses vecteurs.
- **Droit à l'abstention (*Self-correcting retrieval*)** : si le score de pertinence est insuffisant ou si aucune source valide ne répond, le système doit déclarer explicitement que l'information n'est pas confirmée plutôt qu'inventer.

### Bloc 04 - Comportement du Modèle (`Zero Premature Fine-Tuning`)
- **Règle des 95 %** : on ne commence **jamais** un projet métier par du *fine-tuning* (`LoRA`, `RL`). Le *fine-tuning* fige des connaissances périssables, coûte cher à maintenir et doit être refait à chaque saut de génération de modèle.
- **Séquence d'optimisation obligatoire** :
  1. Instructions système claires et contraintes négatives explicites,
  2. Contexte structuré / RAG propre + outils déterministes,
  3. Exemples canoniques ciblés (*Few-shot prompting*),
  4. **Distillation** vers un modèle rapide uniquement lorsqu'une tâche répétitive à très haut volume (`> 100 000` appels/mois) dispose déjà d'un jeu d'évaluation stable.

### Bloc 05 - Matériel, Coûts & Latence (`AI Gateway`, Routage & Cache)
- **AI Gateway côté serveur** : aucune clé API de modèle n'est jamais exposée dans un navigateur ou un binaire mobile (`NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_` proscrits). Tous les appels passent par une passerelle serveur centralisée.
- **Routage par complexité** :
  - Modèle rapide/économique (`flash` / léger) pour la classification, l'extraction typée, le routage et le résumé court.
  - Modèle de raisonnement (`pro` / lourd) réservé à l'arbitrage complexe, au diagnostic multi-contraintes ou à la synthèse critique.
- **`Prompt Caching` et plafonds budgétaires** : mise en cache systématique des préfixes stables (instructions système, schémas d'outils, référentiels fixes) et application de quotas par client (`tenant_id`) avec coupe-circuit budgétaire mensuel.

### Bloc 06 - Production (`Evals`, Traçabilité, Anti-Injection & Plateforme Interne)
- **Suite d'évaluation reproductible (`evals/`)** : pour répondre à la question *"Est-ce que cela fonctionne encore le mois prochain ?"*, chaque fonctionnalité IA embarque un jeu minimal de cas de référence (`golden_cases.json`) testant :
  1. Les cas nominaux attendus,
  2. L'abstention propre face à une donnée absente ou obsolète,
  3. L'étanchéité inter-clients (`tenant_id`),
  4. La résistance aux tentatives d'injection de prompt.
- **Traçabilité unitaire (`Tracing a single request`)** : chaque exécution journalise un `trace_id` reliant `prompt_version`, `model_id`, identifiants des sources consultées, outils invoqués, nombre de jetons (entrée/cache/sortie), latence en `ms` et statut final.
- **Défense contre l'injection indirecte (`Testing for attacks`)** : tout contenu provenant de l'extérieur est encapsulé comme donnée non fiable (jamais concaténé aveuglément aux consignes système) et ne peut jamais élargir les permissions de l'utilisateur courant.
- **Verrou de Pré-Production `Infra x IA` (4 piliers obligatoires avant mise en ligne)** :
  1. **`JWT` & Identité hors-prompt** : vérification cryptographique serveur (`jwt.verify` / `getUser`, zéro fallback secret), stockage `HttpOnly/Secure` ou `expo-secure-store`, et propagation immuable de `{ user_id, tenant_id, role }` jusqu'au `RLS` et aux outils (anti-*Confused Deputy*).
  2. **`Secrets`, Webhooks & `git log`** : zéro secret exposé côté client ni dans l'historique Git, vérification HMAC des webhooks, `process.env` hors portée des outils LLM et plafond financier sur l'AI Gateway.
  3. **`Logs` en 3 flux séparés** : logs techniques JSON masqués (*redaction* des tokens/mots de passe/PII + erreurs `500` muettes), trace IA (`trace_id`) et table `AuditLog` immuable.
  4. **`Sauvegardes` des 4 actifs & *Restore Drill*** : Base SQL + Buckets fichiers sources RAG + Prompts/Schémas/Evals Git + Export `SyncQueue` Offline. Sans exercice réel de restauration daté (*Restore Drill*), la mise en production demeure `NOT VERIFIED`.

---

## 3. Étage 2 : Déclinaison par Cas Spécifiques (`Profils A à E` au Temps `T1.5`)

Grâce au **Critère n°7** de `/agency-tech-radar` (*Intensité IA Embarquée & Criticité des Données Mouvantes*, noté de `0/5` à `5/5`), l'architecture s'adapte sans jamais sur-dimensionner un petit projet ni sous-protéger un système critique :

```mermaid
flowchart TD
    Q["Cadrage T1.5 : Projet [X]<br/>Notation du Critere n°7 (Intensite IA : 0 a 5)"]
    Q -->|"Score 0 - 1"| P1["Cas 1 (Profil A) : BUILD_TIME<br/>IA a la conception uniquement · 0 cle API · 0 cout runtime"]
    Q -->|"Score 2"| P2["Cas 2 (Profil B) : PUBLIC_READONLY<br/>Endpoint SSR rate-limite · Cache verite · 0 outil d'ecriture"]
    Q -->|"Score 3 - 4 (Web/ERP)"| P3["Cas 3 (Profil C) : TENANT_RAG_HITL<br/>SQL + pgvector sous RLS · Quotas · Validation humaine HITL"]
    Q -->|"Score 3 - 4 (Terrain)"| P4["Cas 4 (Profil D) : OFFLINE_ASYNC_QUEUE<br/>Regles locales hors-ligne · SyncQueue · IA au retour reseau"]
    Q -->|"Score 5"| P5["Cas 5 (Profil E) : BATCH_WORKFLOW<br/>Pipelines types idempotents · Seuil confiance · Suite evals/ CI"]
```

| Cas spécifique | Mode IA verrouillé dans `ADR_00` | Architecture appliquée |
|---|---|---|
| **Cas 1 - `Profil A`** *(Site vitrine léger, outil monoposte)* | `NONE` ou `BUILD_TIME` | Aucune API LLM appelée en production. L'IA assiste uniquement l'ingénieur pendant la conception pour produire les textes, le balisage GEO (`llms.txt`, JSON-LD) et des arbres de décision JSON déterministes. |
| **Cas 2 - `Profil B`** *(Site corporate SSR, orientation publique)* | `PUBLIC_READONLY` | Route serveur protégée par limitation de débit (*rate-limiting* IP/session), plafond budgétaire quotidien, `Prompt caching` sur `00_ENTITY_TRUTH.json` et interdiction totale d'outils d'écriture interne. |
| **Cas 3 - `Profil C`** *(SaaS B2B, ERP, CRM multi-tenant)* | `TENANT_RAG_HITL` | Filtrage `ROW LEVEL SECURITY` (`tenant_id`) exécuté en base **avant** toute recherche vectorielle ou SQL, quotas de jetons par organisation, `AuditLog` + `trace_id`, et validation humaine avant toute action comptable ou contractuelle. |
| **Cas 4 - `Profil D`** *(Application mobile terrain Offline-First)* | `OFFLINE_ASYNC_QUEUE` | L'application ne dépend jamais d'une réponse LLM synchrone pour fonctionner sur le terrain : saisie validée localement (`SQLite`/`MMKV`), mise en file dans `SyncQueue`, puis enrichissement IA/OCR asynchrone dès reconnexion. |
| **Cas 5 - `Profil E`** *(Pipelines Data, tri documentaire, agents métier)* | `BATCH_WORKFLOW` | Extraction structurée typée, exécution idempotente, score de confiance explicite routant automatiquement les cas ambigus vers une file de revue humaine, et validation bloquante par `evals/golden_cases.json`. |

---

## 4. Références opérationnelles dans ce workspace

- Skill d'ingénierie associé : `.agents/skills/ai-production-engineering/SKILL.md`
- Sonde de contrôle automatique : `.agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js`
- Gabarit universel de cas d'évaluation : `.agents/skills/ai-production-engineering/resources/template_golden_evals.json`
- Sonde & manifeste de pré-production (`Bloc 06`) : `.agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js` et `resources/template_production_readiness.md`
- Routeur technologique `T1.5` : `06_ECOSYSTEME/agency-tech-radar/SKILL.md`
