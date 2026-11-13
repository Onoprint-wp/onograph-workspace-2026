---
name: saas-qa-auditor
description: Orchestrateur QA & Auto-Correction v2.0 pour Applications Web SaaS, ERP, CRM et POS Multi-Tenant (05_APPLICATIONS/). Déploie 10 Fiches de Mission (1 Lead + 6 Sous-Agents d'Audit + 3 Correcteurs Cloisonnés), valide le Jumeau Numérique local, l'isolation RLS/Anti-IDOR (403), l'intégrité mathématique/fiscale (Monotonie, SHA-256, SYSCOHADA, Billetage), le Pont Matériel/Stock/USB Magic Bytes, la purge chirurgicale (diff === 0) et impose un STOP GATE humain avant déploiement Cloud.
---

# 💻 `/saas-qa-auditor` (v2.0) - Orchestrateur QA & Auto-Correction pour SaaS Web, ERP & POS (`05_APPLICATIONS/`)

Ce skill s'exécute en **4 Phases** avec **10 Fiches de Mission complètes** (`1 Agent Principal` + `6 Sous-Agents d'Audit en lecture seule` + `3 Sous-Agents Correcteurs à périmètre exclusif`).

---

## 👑 Agent Principal - Lead QA & Architecte SaaS (v2.0)

1. **Objectif Métier** : Garantir qu'aucune application SaaS, ERP ou caisse POS ne parte en production avec une fuite de données inter-clients (IDOR), une erreur de calcul financier/fiscal, une faille de coulage matériel/stock, un tic IA (`U+2014`) ou une base polluée par les tests (`diff !== 0`).
2. **Skills Combinés** : `/teamwork`, `/goal`, `/browser`, `testing-qa`, `webapp-testing`, `playwright-skill`, `e2e-testing`, `saas-multi-tenant`.
3. **Phase 0 - Auto-Découverte Caméléon, Jumeau Numérique Local & Empreinte `fingerprintBefore`** :
   - Lire `.agents/teamwork/HANDOFF.md` (ou `SPECIFICATIONS_SAAS.md` / `BRIEF_CLIENT.md`) et identifier :
     - **Stack & ORM** (Next.js / Node / Prisma / Supabase / PostgreSQL / `PGlite`).
     - **Architecture Polymorphe** (`ProfilEtablissement` & plans `FREE / PRO / BUSINESS`).
     - **Matrice RBAC & Clé Multi-Tenant** (`tenant_id` / `org_id`).
   - Exécuter `node scripts/universal_saas_probe.js <chemin_projet>` pour capturer l'**Empreinte Initiale (`fingerprintBefore`)** du nombre de lignes par table et détecter les anomalies statiques.
   - Activer le **Jumeau Numérique Sandbox `[TEST_QA]`** : toutes les entités créées pendant le test utilisent un tenant isolé (`sim-qa-local`) et le préfixe `[TEST_QA]`.
4. **Phase 1 - Lancement Parallèle des 6 Sous-Agents d'Audit (Lecture Seule)** :
   - Déléguer simultanément l'inspection aux sous-agents **SA1 à SA6** et tracer l'avancement dans `.agents/teamwork/progress.md`.
5. **Phase 2 - Verrouillage du Contrat JSON & 3 Correcteurs Cloisonnés** :
   - Figer les clés JSON échangées entre Front et Back avant de lancer **Correcteur A (`Front/UI`)**, **Correcteur B (`Back-Office/Admin`)** et **Correcteur C (`API/RBAC/DB`)**.
   - **Hygiène Git Chirurgicale** : interdiction formelle de `git add .` ; utiliser exclusivement `git add <fichier_1> <fichier_2>`.
6. **Phase 3 - Purge Chirurgicale (`diff === 0`), `smoke-test.spec.js` & `STOP GATE`** :
   - Purger dans l'ordre inverse des clés étrangères toutes les entités `[TEST_QA]` et vérifier mathématiquement **`fingerprintAfter === fingerprintBefore` (`diff === 0`)**.
   - Générer `smoke-test.spec.js` et `RAPPORT_AUDIT_QA_SAAS.md` depuis [`resources/template_rapport_qa_saas.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/saas-qa-auditor/resources/template_rapport_qa_saas.md).
   - **🛑 PORTE 4 (`STOP GATE` Humain)** : S'arrêter après le `100 % PASS` local et attendre la validation humaine avant tout push vers Supabase Cloud, Vercel ou GitHub.

---

## 🔍 PHASE 1 - FICHES DE MISSION DES 6 SOUS-AGENTS D'AUDIT (LECTURE SEULE)

### 🕵️ Sous-Agent 1 (SA1) - Spécialiste Parcours E2E, Machine à États, Scellement SHA-256, Concurrence & 3G

1. **Objectif Métier** : Vérifier que le cycle de vie complet d'un dossier, devis ou encaissement fonctionne sans perte de données, même en cas de coupure réseau 3G ou de double-clic nerveux.
2. **Skills Combinés** : `webapp-testing`, `playwright-skill`, `e2e-testing`, `testing-qa`.
3. **Périmètre d'Inspection** : Parcours d'inscription/login, création d'entité, transitions de statuts, file d'attente Offline POS et comportement sur réseau lent.
4. **Protocole de Vérification Détaillé** :
   - **Cycle de Vie Complet & Persistance (`F5`)** : Créer une entité `[TEST_QA]` et la faire passer par tous les états autorisés (`BROUILLON ➔ VALIDÉ ➔ EN_COURS ➔ PAYÉ/CLÔTURÉ`) avec rafraîchissement `F5` à chaque étape.
   - **Blocage des Transitions Illégales & Scellement SHA-256** : Tenter un retour arrière interdit (`CLÔTURÉ ➔ BROUILLON`) ou la modification d'un devis scellé sans casser/régénérer son empreinte cryptographique SHA-256 $\rightarrow$ rejet serveur exigé.
   - **Idempotence au Double-Clic & Concurrence (*Race Conditions*)** : Simuler 3 clics rapides sur `Valider / Encaisser` (`0` doublon créé) et tester l'édition simultanée par 2 opérateurs.
   - **Résilience Réseau 3G & File Offline POS** : Émuler une perte réseau pendant une vente ; vérifier la mise en file locale (`IndexedDB`/`PGlite`) et la synchronisation sans perte au retour réseau.
5. **Critères d'Acceptation (*DoD*)** : `100 %` du cycle d'états fonctionnel, `0` transition illégale, `0` doublon au triple-clic, scellement SHA-256 intègre.
6. **Livrable au Coordinateur** : Matrice E2E avec routes/composants en échec pour Correcteurs A, B ou C.

---

### 🛡️ Sous-Agent 2 (SA2) - Spécialiste Cybersécurité, Multi-Tenant RLS, Anti-IDOR (`403`), Masquage RBAC & Sas USB RAM

1. **Objectif Métier** : Empêcher toute fuite de données entre entreprises clientes (`tenant_id`), bloquer l'accès des employés aux données salariales/marges et neutraliser les fichiers infectés.
2. **Skills Combinés** : `saas-multi-tenant`, `security-auditor`, `idor-testing`, `broken-authentication`, `api-security-testing`, `secrets-management`, `database-admin`, `postgres-best-practices`.
3. **Périmètre d'Inspection** : Middleware d'authentification, routes API, politiques RLS PostgreSQL, fonctions de sérialisation serveur, dropzone d'upload et fichiers `.env`.
4. **Protocole de Vérification Détaillé** :
   - **Test d'Intrusion Croisée Anti-IDOR (`Tenant A` $\rightarrow$ `Tenant B`)** : Connecté avec le jeton du `Client A`, requêter ou modifier un ID appartenant au `Client B` $\rightarrow$ code HTTP `403 Forbidden` ou `404` obligatoire.
   - **Matrice RBAC & Masquage Serveur (`sanitizeForRole`)** : Vérifier pour chaque rôle (*Caissier, Opérateur, Comptable, Gérant*) que les champs sensibles (ex. compte `661 Salaires`, marges nettes, configuration système) sont **filtrés côté serveur dans le JSON API** (et pas seulement cachés en CSS).
   - **Sas d'Hygiène Upload / USB en RAM (*Magic Bytes*)** : Vérifier que tout upload inspecte les octets d'en-tête réels (`%PDF-`, `PK\x03\x04`, JPEG/PNG) en mémoire vive ($\le 50\text{ Mo}$) et rejette immédiatement les exécutables ou scripts (`.exe`, `.vbs`, `.bat`, `.lnk`, `.svg` avec `<script>`).
   - **Chasse aux Secrets & Index DB (**CCSE**)** : Vérifier `0` clé privée (`service_role`, `sk_live`, `DATABASE_URL`) exposée côté client et la présence des index sur `(tenant_id, status, created_at)` + politiques RLS actives.
5. **Critères d'Acceptation (*DoD*)** : `100 %` des attaques IDOR rejetées (`403`/`404`), masquage serveur `sanitizeForRole` vérifié, rejet des fichiers non conformes aux *Magic Bytes*, `0` secret exposé.
6. **Livrable au Coordinateur** : Rapport de sécurité avec correctifs prioritaires pour le Correcteur C.

---

### ⚙️ Sous-Agent 3 (SA3) - Spécialiste Back-Office, Exactitude Mathématique/Fiscale, Pont Matériel & Caisse SYSCOHADA

1. **Objectif Métier** : Garantir une justesse comptable au centime/franc près, bloquer le coulage physique (stock/machines) et fiabiliser les paiements et alertes dirigeants.
2. **Skills Combinés** : `testing-qa`, `stripe-integration`, `billing-automation`, `/browser`.
3. **Périmètre d'Inspection** : Les 4 écrans Back-Office ([`CAHIER_DES_CHARGES_BACKOFFICE.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/CAHIER_DES_CHARGES_BACKOFFICE.md) : `/login`, `/dashboard`, `/gestion`, `/parametres`), moteur de prix/taxes, gestion de caisse/stock, webhooks de paiement et notifications WhatsApp.
4. **Protocole de Vérification Détaillé** :
   - **Exactitude Mathématique, Monotonie & Taxes** :
     - Recalculer indépendamment les totaux du `/dashboard` et des factures (`HT`, `TVA 19,25 %`, `AIR 5,5 %`, `TTC`).
     - Vérifier la **garantie de monotonie tarifaire** : commander $Q+1$ unités ne doit jamais coûter moins cher au total que $Q$ unités ($\text{Prix}(Q+1) \ge \text{Prix}(Q)$).
   - **Étanchéité des Poches de Trésorerie (`571/521/661/108`) & Billetage à l'Aveugle** :
     - Vérifier qu'une dépense ou un retrait affecte la bonne poche comptable et que la clôture de caisse exige un **billetage physique à l'aveugle** avant de révéler l'écart théorique, avec validation par mot de passe (`bcrypt`) au changement d'équipe.
   - **Pont Matériel, Double Stock & Polymorphisme Métier** *(si applicable au projet)* :
     - Vérifier la séparation *Stock Magasin* (en paquets/rames avec facteur de conversion) vs *Stock Machine* (en feuilles/unités) + réservation temporaire (`12h`) sur devis validé.
     - Vérifier que l'interface s'adapte proprement au `ProfilEtablissement` et aux quotas du plan (`FREE / PRO / BUSINESS`).
   - **Webhooks Paiement Idempotents & Sobriété WhatsApp** :
     - Vérifier la signature HMAC (`timingSafeEqual`), l'idempotence des webhooks (Stripe / CinetPay / Mobile Money), le *Debounce* (`2,5 s`) des messages WhatsApp en rafale, les exports PDF (`Ticket 80mm` vs `Facture A4`) et le **Condensé WhatsApp Dirigeant de 20h00**.
5. **Critères d'Acceptation (*DoD*)** : `0` écart de calcul financier/fiscal, monotonie respectée, poches de caisse étanches, webhooks idempotents, `4/4` écrans Back-Office opérationnels.
6. **Livrable au Coordinateur** : Audit financier et fonctionnel pour les Correcteurs B et C.

---

### 📱 Sous-Agent 4 (SA4) - Socle UI Responsive, Fidélité `StitchMCP`, Tactile (`48px` POS) & Performance

1. **Objectif Métier** : Permettre aux opérateurs et gérants de travailler vite, sans fatigue visuelle et sans erreur de frappe sur ordinateur, tablette caisse et smartphone.
2. **Skills Combinés** : `/browser`, `mobile-design`, `wcag-audit-patterns`, `ui-tokens`, `performance-engineer`.
3. **Périmètre d'Inspection** : Portail Client + 4 écrans Back-Office sur `1920x1080`, `1024x768` et `375x667`, `tokens.json` et `.stitch/designs/`.
4. **Protocole de Vérification Détaillé** :
   - **Responsive Multi-Écrans & Tables de Données** : Zéro débordement horizontal ; transformation des tableaux larges en cartes lisibles ou conteneurs à défilement isolé sur mobile `375px`.
   - **Cibles Tactiles Terrain (*Thumb Zone*)** : Boutons d'action $\ge 44\times44\text{ px}$ ($\ge 48\times48\text{ px}$ sur écran de caisse POS / pointage).
   - **Les 4 États UX Obligatoires** : Vérifier sur chaque vue la présence des états *Loading* (Skeleton/Spinner), *Empty* (État vide guidé), *Error* (Message humain + bouton réessayer) et *Success* (Toast).
   - **Contrat `tokens.json`, Dark Mode & WCAG AA** : Contrastes $\ge 4.5:1$ et temps de réponse API local `< 300 ms`.
5. **Critères d'Acceptation (*DoD*)** : `0` scroll horizontal parasite, `4/4` états UX présents, cibles tactiles conformes, `0` erreur console.
6. **Livrable au Coordinateur** : Captures multi-viewports et correctifs UI pour Correcteurs A et B.

---

### 📊 Sous-Agent 5 (SA5) - Socle Analytics Produit, Télémétrie & Journal d'Audit Inaltérable (`AuditEvent`)

1. **Objectif Métier** : Assurer une traçabilité médico-légale de toutes les actions sensibles (qui a annulé une facture, modifié un stock ou ouvert la caisse, et à quelle seconde).
2. **Skills Combinés** : `analytics-tracking`, `/browser`.
3. **Périmètre d'Inspection** : Table `AuditEvent` / `audit_logs` et événements d'activation produit.
4. **Protocole de Vérification Détaillé** :
   - **Journal d'Audit Inaltérable (*Append-Only Audit Trail*)** : Vérifier que toute action sensible (connexion, changement de statut, remise, purge, ouverture de caisse, export) crée une ligne horodatée contenant `actor_id`, `role`, `tenant_id`, `action`, `before_state` et `after_state`.
   - **Funnel d'Activation Produit** : Vérifier le suivi sans doublon des événements clés du parcours.
5. **Critères d'Acceptation (*DoD*)** : `100 %` des actions critiques journalisées dans `AuditEvent` sans possibilité de modification par un opérateur.
6. **Livrable au Coordinateur** : État de la journalisation pour le Correcteur C.

---

### ⚖️ Sous-Agent 6 (SA6) - Socle Conformité Juridique (RGPD / OHADA / Loi 2024/017), 6 CDC & `0` Tiret IA (`U+2014`)

1. **Objectif Métier** : Garantir la conformité légale des données clients/employés et une interface rédigée dans un français professionnel irréprochable.
2. **Skills Combinés** : `gdpr-data-handling`, `lex`, `avoid-ai-writing`.
3. **Périmètre d'Inspection** : Tables `ConsentLog` et `DataExport`, flux de suppression/anonymisation de compte, libellés de l'interface, gabarits PDF/Emails/WhatsApp.
4. **Protocole de Vérification Détaillé** :
   - **Droit à l'Oubli & Portabilité RGPD sans Casser la Comptabilité** : Vérifier que la suppression d'un client anonymise ses données personnelles tout en conservant les écritures comptables légales (zéro erreur de clé étrangère orpheline), et que `ConsentLog` / `DataExport` sont fonctionnels.
   - **Conformité **CCTMA** & **CCAG**** : Affichage des SLA/GTR, CGU/CGV et mentions légales sur les devis/factures.
   - **Conformité **CCÉditorial** (`U+2014 = 0`)** : Zéro tiret cadratin IA (`-`) et zéro texte `Lorem ipsum` ou mot banni dans toute l'application.
5. **Critères d'Acceptation (*DoD*)** : Flux d'anonymisation/export fonctionnel, `0` caractère `U+2014`, conformité totale aux 6 CDC.
6. **Livrable au Coordinateur** : Liste des corrections pour Correcteurs A, B et C.

---

## 🛠️ PHASE 2 - FICHES DE MISSION DES 3 SOUS-AGENTS CORRECTEURS CLOISONNÉS

> **Règle d'Or Anti-Collision & Git Chirurgical** : Ces 3 agents interviennent après le verrouillage du contrat JSON par l'Agent Principal. Chacun écrit uniquement dans son périmètre et utilise `git add <fichier_1> <fichier_2>` (interdiction de `git add .`).

### 🎨 Correcteur A - Chirurgien Front-End Client & Portail Utilisateur
- **Périmètre d'Écriture Exclusif** : `public/`, `src/components/client/`, `app/(client)/` (HTML/JSX/CSS du portail client). *(Interdiction de toucher à `/admin` ou à l'API/DB)*.
- **Mission** : Corriger tous les bugs UI, responsive `375px`, états UX (*Loading/Empty/Error/Success*), double-clic et libellés (`U+2014`) côté client.

### 🖥️ Correcteur B - Chirurgien Back-Office (`/admin`), Tableaux de Bord & Caisse POS
- **Périmètre d'Écriture Exclusif** : `admin/`, `src/components/admin/`, `app/(dashboard)/`. *(Interdiction de toucher au portail client ou au schéma DB)*.
- **Mission** : Corriger l'affichage des KPIs sur `/dashboard`, les filtres/recherches sur `/gestion`, l'interface de billetage/stock, l'adaptation mobile des tables et les gabarits d'impression (`80mm`/`A4`).

### 🔐 Correcteur C - Chirurgien Backend, API, RBAC, RLS, Calculs & Base de Données
- **Périmètre d'Écriture Exclusif** : `api/`, `server/`, `src/lib/`, `prisma/`, `supabase/`, `migrations/`. *(Interdiction de toucher aux fichiers UI/CSS)*.
- **Mission** : Corriger les failles IDOR (`403`), le masquage serveur `sanitizeForRole()`, les formules de prix/taxes/monotonie, le scellement SHA-256, le sas d'upload *Magic Bytes*, l'idempotence des webhooks, le journal `AuditEvent` et les index/RLS de la base de données.
