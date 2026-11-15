# Exercices de classification illustratifs et sans supposition sur le code prive

| Projet Type (`Projet [X]`) | Classification initiale possible | Carte prioritaire | Preuve a recolter |
| --- | --- | --- | --- |
| `Projet [A]` (`CU-A` : Vitrine & Landing Haute Conversion) | `Profil A` (Parcours 1 Court) | Canal -> Offre -> Preuve -> CTA -> Lead -> Suite commerciale | Sitemap, contrat `/admin` JSON, taux lead, formulaire live, budget `< 500 ms` |
| `Projet [B]` (`CU-B` : Web Dynamique, E-Commerce & Reservation) | `Profil B` (Parcours 2 Standard) | Catalogue -> Selection -> Panier/Reservation -> Checkout -> Webhook HMAC -> Commande confirmee | Contrainte de prix `*_int`/TVA, etats de transaction, RLS, AI Gateway `PUBLIC_READONLY` |
| `Projet [C]` (`CU-C` : SaaS, ERP, POS & Portail Multi-Roles) | `Profil C` (+ `D`/`E` selon options, Parcours 3 Critique) | Organisation -> Boutique -> Devis -> Production -> Caisse -> AuditLog | ERD, RLS par `tenant_id`, matrice RBAC, tests de paiement/stock et `TENANT_RAG_HITL` |
| `Projet [D]` (`CU-D` : App Mobile Native & PWA Offline-First) | `Profil D` (+ `B`/`C` si financier, Parcours 3 Critique) | Saisie locale -> `SQLite` -> `SyncQueue` -> API -> Reconciliation serveur | Contrat `SyncQueue` idempotent, `expo-secure-store`, table de conflits et mode `OFFLINE_ASYNC_QUEUE` |
| `Projet [E]` (`CU-E` : Pipeline Data, Webhooks & Agent IA Batch) | `Profil E` (+ `C` si comptabilite, Parcours 3 Critique) | Source/Webhook HMAC -> Validation `Zod/Pydantic` -> Traitement IA `BATCH_WORKFLOW` -> Gate HITL -> Audit | Contrats d'entree/sortie, DLQ, `evals/golden_cases.json` (`>= 20` cas) et test de replay idempotent |

La classification se fonde sur le perimetre discute, **pas** sur un test de production. Ne pas citer ces exemples comme des audits reels.

## Exemples de requetes utilisateur que le skill doit gerer

1. « Audite cette landing et dis-moi si c'est Profil A ou B, et son parcours. » -> G0/G1 puis fiche A et diagnostic de contenu/performance, limites d'acces.
2. « Construis la cartographie relationnelle de ce SaaS multi-boutiques. » -> profils C + D si offline, acteurs, RBAC, ERD, workflows, evenements, tests.
3. « Dans cette app Expo, que se passe-t-il quand une vente est creee hors ligne ? » -> profil D + C si financier, carte SyncQueue, idempotence, conflit, preuve de confirmation.
4. « Ecris un prompt Antigravity qui respecte tout le contexte de l'application. » -> lire blueprint et produire `templates/agent-task.md` sans inventer la stack, avec tests et interdictions.
5. « Structure des agents IA pour extraire des factures. » -> profil E + C si comptabilite, contrats entree/sortie, schemas, validation humaine et audit.
