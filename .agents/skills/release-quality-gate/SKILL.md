---
name: release-quality-gate
description: >-
  Exécute le contrôle qualité final, l'audit de pré-production Bloc 06 (JWT,
  Secrets & Historique Git, Logs & Redaction, Sauvegardes & Restore Drill) et la
  préparation de livraison (Agents 05 QA & Security et 07 Documentation & Release)
  selon la grille PASS / PASS WITH WARNINGS / FAIL / NOT VERIFIED.
---

# Release Quality Gate, Pre-Production Security & Delivery (Agents 05 & 07)

Procédure obligatoire de clôture garantissant qu'aucune livraison ni mise en production n'est déclarée prête sans preuves vérifiables, en parfait alignement avec la doctrine **`MODEL -> REAL PRODUCT` (`Bloc 06`)**.

---

## 1. Sondes Automatisées à Exécuter

1. **Si des fichiers d'architecture agentique ont été touchés** :
   ```powershell
   node ".agents/skills/release-quality-gate/scripts/validate_architecture.js" "."
   ```
2. **Sur tout `Projet [X]` applicatif ou web avant livraison / mise en production** :
   ```powershell
   # Mode audit courant (signale les failles code en FAIL et les preuves d'exploitation manquantes en NOT VERIFIED)
   node ".agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js" "<chemin_du_projet>"

   # Mode coupe-circuit avant mise en production réelle (exige aussi Restore Drill = VALIDE)
   node ".agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js" "<chemin_du_projet>" --strict-prod
   ```
3. **Si le projet embarque un composant IA (`Critère n°7 >= 1`)** :
   ```powershell
   node ".agents/skills/ai-production-engineering/scripts/verify_ai_engineering_probe.js" "<chemin_du_projet>" --require-evals --strict-tokens
   ```
4. **Sur tout `Projet [X]` doté d'interfaces utilisateur, de dictionnaires `i18n` ou de notifications clients (`Profils A à D`)** :
   ```powershell
   node ".agents/skills/release-quality-gate/scripts/verify_editorial_probe.js" "<chemin_du_projet>"
   ```
5. **Pipeline `Zero-Trust CI` automatique (`GitOps`)** :
   - S'assurer que `.github/workflows/onograph-quality-gate.yml` (issu de `resources/template_github_ci_quality_gate.yml`) est présent afin d'exécuter automatiquement ces sondes à `0` token LLM à chaque `push` ou `Pull Request`.

---

## 2. Grille Pré-Production `Bloc 06 : Infra x IA` (Pilier 0 + 4 Piliers Obligatoires)

### Pilier 0 - Maturité `MODEL -> REAL PRODUCT`, Profil Réel (`A` à `E`) & Frontière `85/15`
- **Une spécification n'est jamais un produit livré** : tout dossier ne contenant que des fichiers `.md` de cadrage (`0` fichier applicatif exécutable `.html`, `.js/.ts/.tsx`, `.py`, `.sql`, `.prisma`) retourne obligatoirement **`NOT VERIFIED` (`Stade SPECIFICATION uniquement`)** et ne peut jamais recevoir un faux `PASS`.
- **Hygiène `Clean Code 85/15`** : les fichiers applicatifs respectent la séparation entre `Noyau Métier Pur` (`domain/`) et `Adaptateurs I/O & IA` (`<= 300` lignes cible ; alerte au-delà de `400` lignes ou en cas de couplage direct SDK LLM + mutation SQL brute, bloquante sous `--strict-clean`).
- Tout dossier situé sous `05_APPLICATIONS/` ou mentionnant `SaaS / RBAC / Multi-Rôles / ERP / POS` est évalué au minimum en **`Profil C`** (jamais rétrogradé par défaut en `Profil A` faute de `package.json`).

### Pilier A - `JWT` & Propagation d'Identité
- Zéro `jwt.decode()` sans vérification cryptographique `jwt.verify()` / `jwtVerify()` ; zéro `auth.getSession()` serveur seul sans `auth.getUser()`.
- Zéro fallback secret codé en dur (`process.env.JWT_SECRET || "..."` interdit : échec immédiat *fail-fast* au démarrage si absent).
- Stockage sécurisé : cookies `HttpOnly; Secure; SameSite` sur Web (`Profils B/C`) et `expo-secure-store` sur Mobile (`Profil D`). Jamais de jeton dans `localStorage` ou `AsyncStorage` clair.
- **Alignement IA** : propager `{ user_id, tenant_id, role }` **hors du prompt** dans le contexte serveur déterministe des requêtes `SQL/pgvector` (`RLS`) et des appels d'outils (anti-*Confused Deputy*).

### Pilier B - `Secrets`, Webhooks & Historique Git
- Zéro secret dans le bundle client (`NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_`) **ni dans l'historique `git log`**.
- Validation stricte des variables d'environnement au démarrage serveur et vérification HMAC sur 100 % des webhooks entrants (Stripe, Mobile Money, messagerie).
- **Alignement IA** : `process.env` inaccessible aux outils de l'agent ; clés LLM isolées derrière l'**AI Gateway** avec plafond financier dur.

### Pilier C - `Logs`, Masquage (*Redaction*) & Traçabilité
- Zéro `console.log` exposant `req.headers`, `authorization`, `password`, `token`, `secret` ou PII ; zéro `error.stack` renvoyé dans une réponse HTTP `500`.
- **Alignement IA (3 flux séparés)** :
  1. Logs techniques JSON masqués (*redacted*) avec `request_id`,
  2. Trace IA unitaire (`trace_id` : `prompt_version`, IDs sources RAG, outils appelés, jetons, `latency_ms`),
  3. Table métier `AuditLog` immuable (*append-only*) sur les opérations sensibles.

### Pilier D - `Sauvegardes` des 4 Actifs & *Restore Drill*
- Proportionner selon le profil `T1.5` :
  - **`Profil A` (`BUILD_TIME` statique)** : dépôt Git taggé + export JSON versionné.
  - **`Profils B, C, D, E`** : instancier `PRODUCTION_READINESS.md` à partir de `resources/template_production_readiness.md`, définir `RPO` et `RTO`, et couvrir les **4 actifs vitaux** : `1. Base SQL` + `2. Buckets fichiers sources RAG` + `3. Prompts/Schémas/Evals Git` + `4. Export local SyncQueue Offline` (si applicable).
- **Règle d'honnêteté absolue** : tant qu'un **test réel de restauration (*Restore Drill*)** sur environnement isolé n'a pas été exécuté et daté (`Statut Restore Drill : VALIDE`), le verdict de mise en production reste obligatoirement **`NOT VERIFIED`** (jamais `PASS`).

---

## 3. Verdict Officiel & Dossier de Livraison (Agent 07)

Attribuer l'un des 4 statuts (`PASS`, `PASS WITH WARNINGS`, `FAIL`, `NOT VERIFIED`) et remettre un rapport concis comprenant :
- **Résumé des changements** et liens cliquables des fichiers modifiés,
- **Tableau des sondes et tests réellement exécutés** (commandes + sorties),
- **État explicite du manifeste `PRODUCTION_READINESS.md`** (pour toute mise en production `Profils B à E`),
- **Limites résiduelles et procédure de retour arrière (Rollback)**.
