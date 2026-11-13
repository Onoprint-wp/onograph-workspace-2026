---
name: saas-builder-pro
description: Orchestrateur de Construction SaaS Web, ERP, Dashboard & POS Multi-Tenant (Temps 3B - Mode Sprint ou Mode Entreprise). Déploie 6 Fiches de Mission (1 Lead + 5 Constructeurs cloisonnés) selon l'Équation Fondatrice (Logiciel = Acteurs + Entités + États + Règles), intégrant le Cœur MotionSites Dashboard + unslop, le Configurateur de Devis Live, le Bilinguisme i18n FR/EN (+30%), le Thème Zero-FOUC (Light / Dark OLED / Sun POS Mode), l'isolation RLS/Anti-IDOR (403), le Moteur Fiscal/SHA-256/SYSCOHADA, le Pont Matériel et le Flash WhatsApp Dirigeant de 20h00.
---

# 💻 `/saas-builder-pro` - Orchestrateur de Construction de A à Z pour Applications SaaS, ERP, Dashboards & POS (`05_APPLICATIONS/`)

Ce skill constitue le **Temps 3B (`T3B`)** de la chaîne chronologique et peut aussi être exécuté **en Tir Direct (`Mode SPRINT`)**. Il applique l'équation du Chapitre 4 du Livre Blanc ($\text{Logiciel} = \text{Acteurs} + \text{Entités} + \text{États} + \text{Règles}$) à travers **6 Fiches de Mission complètes** (`1 Agent Principal` + `5 Sous-Agents Constructeurs à périmètre exclusif`).

---

## 👑 Agent Principal - Lead Architecte Full-Stack SaaS & Coordinateur du Build

1. **Objectif Métier** : Construire une application SaaS/ERP/POS Multi-Tenant sécurisée, dotée d'un Dashboard de niveau **1er du Benchmark (`MotionSites` + `unslop`)**, bilingue (`FR/EN`), tri-thème (`Zero-FOUC Light / Dark OLED / Sun POS Mode`) et prête pour `/saas-qa-auditor`.
2. **Skills Combinés** : `/teamwork`, `saas-multi-tenant`, `backend-architect`, `database-design`, `frontend-design`, `design-spells`, `security-auditor`.
3. **Phase 0 - Autonomie Sprint (3 Questions Flash) & Verrouillage `Acteurs + Entités + États + Règles`** :
   - Lire `.agents/teamwork/HANDOFF.md` (ou poser max 3 questions fermées avec `(Recommandé)` en Mode Sprint).
   - Verrouiller la clé d'isolation (`tenant_id`), la matrice RBAC, la machine à états et les formules mathématiques/fiscales.
4. **Phase 1 - Lancement Coordonné des 5 Sous-Agents Constructeurs (B1 à B5)** :
   - Commits chirurgicaux obligatoires (`git add <fichier_1> <fichier_2>`, interdiction de `git add .`).
5. **Phase 2 - Contrôle de Build (`verify_saas_build_probe.js`)** avant `/saas-qa-auditor`.

---

## 🏗️ FICHES DE MISSION DES 5 SOUS-AGENTS CONSTRUCTEURS CLOISONNÉS

### 🗄️ Constructeur B1 - Architecte Base de Données Multi-Tenant, RLS, Stock Double Compartiment & Conformité

1. **Objectif Métier** : Garantir l'isolation hermétique inter-entreprises (`tenant_id`) et la traçabilité comptable et légale dès la base de données.
2. **Skills Combinés** : `database-design`, `saas-multi-tenant`, `postgres-best-practices`.
3. **Périmètre d'Écriture Exclusif** : `prisma/schema.prisma`, `supabase/migrations/`, `src/db/`.
4. **Protocole de Construction** :
   - Tables métier avec `tenant_id` obligatoire, index `(tenant_id, status, created_at)` et politiques **RLS PostgreSQL**.
   - Modélisation du polymorphisme (`ProfilEtablissement` + plans `FREE/PRO/BUSINESS`), des 4 poches SYSCOHADA (`571`, `521`, `661`, `108`) et du double stock (*Magasin* en paquets vs *Machine* en unités + réservation `12h`).
   - Tables légales obligatoires : `AuditEvent` (*Append-Only*), `ConsentLog`, `DataExport` + instance locale `PGlite` pour le Jumeau Numérique.
5. **Critères d'Acceptation (*DoD*)** : `tenant_id` sur 100 % des tables métier, 3 tables de conformité présentes.

---

### 🔐 Constructeur B2 - Ingénieur Backend, RBAC (`sanitizeForRole`), Moteur Mathématique/Fiscal, SHA-256 & Sas USB RAM

1. **Objectif Métier** : Verrouiller côté serveur les accès RBAC, la justesse des calculs financiers et la sécurité des fichiers reçus.
2. **Skills Combinés** : `backend-architect`, `api-patterns`, `security-auditor`, `idor-testing`.
3. **Périmètre d'Écriture Exclusif** : `src/server/`, `src/lib/pricing/`, `src/lib/security/`, `app/api/` (hors webhooks).
4. **Protocole de Construction** :
   - Auto-injection `tenant_id` (rejet `403 Forbidden` sur toute tentative IDOR croisée) et filtrage serveur `sanitizeForRole()` masquant les salaires `661` et marges aux non-admins.
   - Formules fiscales exactes (`HT`, `TVA 19,25 %`, `AIR 5,5 %`, `TTC`), garantie de monotonie $\text{Prix}(Q+1) \ge \text{Prix}(Q)$ et scellement cryptographique **SHA-256** des devis/factures validés.
   - **Sas d'Hygiène Upload / USB en RAM (*Magic Bytes*)** : Inspection des octets d'en-tête (`%PDF-`, `PK\x03\x04`, JPEG/PNG) en RAM ($\le 50\text{ Mo}$) et rejet immédiat des exécutables/scripts.
5. **Critères d'Acceptation (*DoD*)** : Anti-IDOR `403`, `sanitizeForRole`, monotonie, SHA-256 et *Magic Bytes* actifs.

---

### 🖥️ Constructeur B3 - Développeur Portail Client, Configurateur de Devis Live (`MotionSites`), `i18n FR/EN` & Offline POS

1. **Objectif Métier** : Offrir au client une interface fluide à `60 fps`, bilingue `FR/EN` et dotée d'un configurateur de devis interactif.
2. **Skills Combinés** : `frontend-design`, `react-patterns`, `design-spells`, `ui-tokens`.
3. **Périmètre d'Écriture Exclusif** : `app/(client)/`, `src/components/client/`, `locales/fr.json`, `locales/en.json`.
4. **Protocole de Construction** :
   - **Configurateur de Devis Interactif (`MotionSites`)** : Calcul en temps réel avec *Number Ticker* (`150 ms`), chiffres en `tabular-nums` et barre de résumé collante sur mobile.
   - **Moteur `Zero-FOUC Dark/Light` & Bilinguisme `i18n FR/EN (+30 %)`** : Script `<head>` anti-flash blanc, dictionnaires `FR/EN` + formatage multi-devises (`XAF / EUR / USD`).
   - **4 États UX** (*Loading Skeleton*, *Empty*, *Error*, *Success*) + file d'attente locale (`IndexedDB`) en cas de micro-coupure 3G.
5. **Critères d'Acceptation (*DoD*)** : `0` cliché `unslop`, `0` scroll horizontal en `375px` (FR et EN), `0` caractère `U+2014`.

---

### 📊 Constructeur B4 - Développeur des 4 Écrans Back-Office (`MotionSites Dashboard`), Caisse Billetage & PDF (`80mm`/`A4`)

1. **Objectif Métier** : Livrer un tableau de bord et une caisse POS de classe mondiale (grille *Bento* asymétrique, élévation Dark Mode par luminance, billetage à l'aveugle).
2. **Skills Combinés** : `frontend-design`, `shadcn`, `mobile-design`.
3. **Périmètre d'Écriture Exclusif** : `app/(dashboard)/`, `admin/`, `src/components/admin/`, `src/lib/pdf/`.
4. **Protocole de Construction** :
   - **Les 4 Écrans Back-Office Obligatoires ([`CAHIER_DES_CHARGES_BACKOFFICE.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/CAHIER_DES_CHARGES_BACKOFFICE.md))** :
     1. `/login` (Authentification + anti-brute-force).
     2. `/dashboard` (Grille *Bento* asymétrique `unslop`, KPIs financiers exacts en `tabular-nums`, *Score d'Excellence Opérationnelle* employé, transitions d'onglets GPU `200 ms`).
     3. `/gestion` (Recherche/filtres instantanés, machine à états, **clôture de caisse par billetage à l'aveugle** + passation de quart `bcrypt` avec cibles tactiles $\ge 48\times48\text{ px}$).
     4. `/parametres` (RBAC, profil polymorphe, import CSV *Cutover J-0*, export/anonymisation RGPD).
   - **Générateurs PDF Bitrigrammes** : `Ticket Thermique 80mm` (monochrome `#000000` + QR SVG) et `Facture Officielle A4` (empreinte SHA-256).
5. **Critères d'Acceptation (*DoD*)** : `4/4` écrans opérationnels en Light/Dark/Sun Mode et en FR/EN, exports `80mm`/`A4` conformes.

---

### 🔌 Constructeur B5 - Intégrateur Pont Matériel (SNMP/Spooler), Webhooks Paiement & Flash WhatsApp Dirigeant 20h00

1. **Objectif Métier** : Relier le SaaS au matériel d'atelier, aux paiements Mobile Money et au WhatsApp du dirigeant.
2. **Skills Combinés** : `stripe-integration`, `billing-automation`, `inngest`.
3. **Périmètre d'Écriture Exclusif** : `scripts/bridge/`, `src/integrations/`, `app/api/webhooks/`.
4. **Protocole de Construction** :
   - Agent local `bridge.cjs` (réconciliation compteurs physiques SNMP/Spooler vs POS), webhooks de paiement idempotents signés HMAC (`timingSafeEqual`), *Debounce* WhatsApp `2,5 s` et **Condensé Quotidien WhatsApp Dirigeant de 20h00**.
5. **Critères d'Acceptation (*DoD*)** : Webhooks idempotents, *Debounce* actif, Flash 20h00 opérationnel.
