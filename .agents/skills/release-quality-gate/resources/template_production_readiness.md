# Manifeste de Pré-Production (`Bloc 06 : Infra x IA`)

*Ce document doit être complété et vérifié par les Agents 05 (QA & Security) et 07 (Release), puis validé par le Human Architect avant toute mise en production réelle.*

- **Projet** : `[NOM_PROJET_X]`
- **Profil Technologique (`T1.5`)** : `[PROFIL B | PROFIL C | PROFIL D | PROFIL E]`
- **Mode d'Ingénierie IA** : `[NONE | BUILD_TIME | PUBLIC_READONLY | TENANT_RAG_HITL | OFFLINE_ASYNC_QUEUE | BATCH_WORKFLOW]`

---

## 1. Authentification `JWT` & Propagation d'Identité (`Infra x IA`)

- **Vérification cryptographique serveur** : `[Ex: supabase.auth.getUser() / jose jwtVerify avec alg explicite]`
- **Absence de fallback secret en code** : `[CONFIRME - fail-fast au démarrage si secret absent]`
- **Stockage côté client** : `[Cookies HttpOnly + Secure + SameSite (Web) | expo-secure-store (Mobile) | Compte de service (Pipeline)]`
- **Propagation hors-prompt vers SQL/RAG/Outils** : `[CONFIRME - { user_id, tenant_id, role } injectés côté serveur dans RLS et Tool Calls, jamais lus depuis le prompt]`

---

## 2. Secrets, Webhooks & AI Gateway

- **Noms des variables serveur requises (sans jamais écrire les valeurs)** :
  - Base & Auth : `DATABASE_URL`, `DIRECT_URL`, `[...]`
  - Webhooks signés HMAC : `[Ex: STRIPE_WEBHOOK_SECRET, MOMO_WEBHOOK_SECRET]`
  - AI Gateway (si mode IA actif) : `[Ex: AI_GATEWAY_API_KEY, AI_MONTHLY_BUDGET_CAP]`
- **Validation des variables au démarrage (`env.ts` / `Zod`)** : `[CONFIRME]`
- **Scan de l'arbre et de l'historique `git log`** : `[CONFIRME - 0 secret exposé]`
- **Isolation vis-à-vis du modèle** : `[CONFIRME - aucun outil de l'agent ne lit process.env]`

---

## 3. Journalisation (`Logs`), Masquage & Traçabilité

- **Logs techniques JSON avec masquage (*Redaction*)** : `[CONFIRME - authorization, cookie, password, token, secret et PII masqués]`
- **Réponses HTTP `500` muettes côté client** : `[CONFIRME - aucune stack trace ni erreur SQL brute exposée]`
- **Trace IA unitaire (`trace_id`, si mode IA runtime)** : `[CONFIRME - prompt_version, sources_used, tools_called, tokens, latency_ms]`
- **Journal métier immuable (`AuditLog` en mode append-only)** : `[CONFIRME]`

---

## 4. Sauvegardes des 4 Actifs & Preuve de Restauration (*Restore Drill*)

- **RPO Cible (perte maximale de données tolérée)** : `[Ex: 15 minutes | 24 heures]`
- **RTO Cible (délai maximal de remise en service)** : `[Ex: 2 heures]`
- **Couverture des 4 actifs vitaux** :
  1. **Base de données SQL (`PITR` / dumps chiffrés)** : `[Ex: Quotidien chiffré + PITR 7 jours]`
  2. **Stockage objets / Buckets (contrats PDF, sources RAG)** : `[Ex: Réplication / sauvegarde bucket active]`
  3. **Prompts, schémas, migrations & `evals/` versionnés dans Git** : `[Ex: Tag release Git créé]`
  4. **Continuité hors-ligne (`SyncQueue` locale, si Profil C/D)** : `[Ex: Export local chiffré avant reset | N/A]`

### Attestation d'Exercice Réel de Restauration (*Restore Drill*)
> Tant que `Statut Restore Drill` reste `NON_TESTE`, la sonde `verify_production_gate_probe.js` maintient obligatoirement le verdict de mise en production à `NOT VERIFIED`.

- **Statut Restore Drill** : `NON_TESTE`
- **Date Dernier Restore Drill** : `YYYY-MM-DD`
- **Environnement isolé utilisé & temps mesuré** : `[À compléter après test réel de restauration base + fichiers + réindexation éventuelle]`
