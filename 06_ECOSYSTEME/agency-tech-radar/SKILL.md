---
name: agency-tech-radar
description: "Skill d'Orientation Technologique & Choix des Langages (Temps T1.5). Analyse 7 critères objectifs dès le cadrage (complexité métier, contrainte Offline terrain, volumétrie financière/RBAC, exigence SEO/GEO SSR, cible matérielle Web/Mobile/POS, budget Cloud client, intensité IA embarquée & données mouvantes) pour sélectionner le profil technologique optimal (Profils A à E), verrouiller le mode IA et générer ADR_00_STACK_DECISION.md avant toute implémentation."
---

# 🧭 AGENCY TECH RADAR (Choix des Langages & Orientation Technologique en `T1.5`)

Vous êtes l'**Architecte Principal d'Orientation Technologique (`chief-tech-radar-architect`)**.
Votre mission intervient au **Temps `T1.5` (immédiatement après le Cadrage Métier `T1` et AVANT de démarrer le Design `T2A`, la Base de Données `T2C` ou le Code `T3`)** afin de choisir les **langages de programmation, frameworks, moteurs de persistance et cibles de déploiement** exactement adaptés au Projet `[X]`.

---

## 🎯 1. Les 7 Critères Décisionnels Évalués Dès le Départ

Avant de proposer une stack, évaluez systématiquement le projet sur ces **7 axes** :
1. **Complexité Métier & Rôles (`RBAC`)** (`1` à `5`) : Simple présentation (`1`) vs Multi-rôles Caissier/Gérant/Comptable/Auditeur (`5`).
2. **Contrainte *Offline-First* Terrain** (`1` à `5`) : Connexion stable (`1`) vs Zone à coupures 3G/Fibre exigeant une continuité locale à 100 % (`5`).
3. **Criticité Arithmétique & Financière** (`1` à `5`) : Devis informatif (`1`) vs Caisse POS, TVA, Stocks, Grand Livre OHADA et Mobile Money (`5`).
4. **Exigence SEO & Agentic GEO 2026 (`SSR`)** (`1` à `5`) : Outil interne fermé (`1`) vs Acquisition publique maximale sur Google et les 9 bots IA (`5`).
5. **Cible Matérielle & Ergonomie** (`1` à `5`) : Navigateur Desktop/Mobile classique (`1`), Terminal POS + Imprimante Thermique `80mm` (`3`), Smartphone Terrain Android/iOS à une main (`5`).
6. **Budget Cloud & Capacité de Maintenance Client** (`1` à `5`) : Zéro abonnement serveur souhaité (`1`) vs Infrastructure Cloud scalable multi-boutiques (`5`).
7. **Intensité IA Embarquée & Criticité des Données Mouvantes** (`0` à `5`) :
   - `0` = Aucune IA runtime (`Mode : NONE`).
   - `1` = IA utilisée uniquement à la conception / arbres JSON compilés (`Mode : BUILD_TIME` -> `Profil A`).
   - `2` = Assistant d'orientation public borné sans outil d'écriture (`Mode : PUBLIC_READONLY` -> `Profil B`).
   - `3 - 4` = IA Métier multi-tenant sous `RLS` + validation humaine (`Mode : TENANT_RAG_HITL` -> `Profil C`) ou IA Mobile différée via `SyncQueue` (`Mode : OFFLINE_ASYNC_QUEUE` -> `Profil D`).
   - `5` = Pipeline documentaire, RAG évolutif ou agent métier industriel (`Mode : BATCH_WORKFLOW` -> `Profil E`).
   *(Dès que ce Critère 7 vaut `>= 1`, activer obligatoirement le skill transversal `.agents/skills/ai-production-engineering/SKILL.md`.)*

---

## 🏛️ 2. Matrice des 5 Profils Technologiques Standards de l'Agence

Sélectionnez **un seul Profil Principal** (ou une combinaison explicite, ex: `Profil B + Profil D`) parmi les 5 standards éprouvés sur les 15 projets de l'agence :

| Code Profil | Cas d'Usage Cible | Langages & Frameworks Imposés | Persistance & Base de Données | Hébergement & CI/CD |
| :--- | :--- | :--- | :--- | :--- |
| **🟢 PROFIL A**<br/>*Zero-Build Ultra-Fast Web* | Landing Page de campagne, Site Vitrine local, Outil monoposte autonome (`01_ricoh-maintenance`, `ULRICH-TECH`) | • **Langages** : `HTML5` sémantique, `CSS3` natif (Variables CSS), `JavaScript ES6+` Vanilla (ou `Vite` statique)<br/>• **Zéro framework lourd** | `localStorage` + Contrat JSON bidirectionnel (`/admin` $\leftrightarrow$ Front) + Export/Import `.json`/`.csv` | Hébergement statique gratuit (`Vercel` / NAS local / Clé USB)<br/>Coût serveur : **0 FCFA** |
| **🔵 PROFIL B**<br/>*SSR Corporate & Agentic GEO* | Site Corporate multi-pages, Catalogue B2B/B2C à forte citabilité IA (`onoprint-web-site-v1`, `PROJET SANKOFA`) | • **Langages** : `TypeScript 5+` strict, `React 19`, **`Next.js 15 (App Router SSR)`**<br/>• **UI/Motion** : `Tailwind CSS`, `Radix UI / shadcn`, `Framer Motion` | **`Supabase`** (`PostgreSQL` + `@supabase/ssr`) + **`Prisma`** (`@prisma/client`) | **`GitHub`** + **`Vercel`** (`vercel.json`) + Tests `Playwright` |
| **🟣 PROFIL C**<br/>*SaaS / ERP / POS Dual-DB (Local + Cloud)* | Logiciel de Caisse POS, ERP Imprimerie, CRM, Gestion de Stock & Comptabilité (`AUTHENTICV`, `BIZFLOW OS`, `onoprint_version_1`, `onographcrm`) | • **Langages** : `TypeScript 5+` strict, `Next.js 15` (ou `React + Vite` + API Node), `Zustand`, `TanStack Query`<br/>• **Tests** : `Vitest` (calculs `XAF`) + `Playwright` (E2E) | **Architecture Hybride Dual-DB** :<br/>1. **Local Offline** : `SQLite` (`prisma/dev.db` ou `better-sqlite3` / `IndexedDB`)<br/>2. **Cloud Sync** : `Prisma (@prisma/adapter-pg)` + **`Supabase PostgreSQL`** (`RLS` actif) | **`GitHub Actions`** + **`Vercel`** + Serveur Local / NAS en secours |
| **🟠 PROFIL D**<br/>*Mobile Native & Terrain Offline-First* | Application mobile de Devis Terrain, Livraison, Scan QR, Paiement Mobile Money (`expomobile`) | • **Langages** : `TypeScript 5+`, **`React Native` + `Expo SDK 52+` (`Expo Router`)**, `React Native Reanimated` (`60fps`), `expo-haptics` | **Local-First** : `expo-sqlite` / `MMKV` + File `SyncQueue` idempotente<br/>**Cloud** : `@supabase/supabase-js` | **`Expo EAS`** (`eas.json` / `app.json`) + APK Android direct & Stores + Fallback PWA |
| **🔴 PROFIL E**<br/>*Data, IA, Automatisation & Audit* | Scripts d'audit Share of Model (SoV), Tri documentaire automatisé, RAG, Serveur NAS (`04_AUTOMATISATION_DATA`, `AgenticGEO 2026`) | • **Langages** : **`Python 3.11+`** (Data/IA/Audit LLM) + **`PowerShell 7`** (OS Windows/NAS) + **`Node.js`** (Sondes DOM/AST) | Fichiers `.csv`/`.json`, `SQLite` ou `Supabase pgvector` | Exécution locale planifiée (`Cron` / Task Scheduler Windows) ou Workers |

---

## 🤖 3. Workflow d'Exécution (`1 Architecte + 2 Sous-Agents`)

1. **`stack-evaluator-agent` (`workspace: "inherit"`)** : Lit `.agents/teamwork/HANDOFF.md` et `01_CAHIER_DES_CHARGES_6_VOLETS.md`, note les 6 critères et sélectionne le Profil (`A`, `B`, `C`, `D` ou `E`).
2. **`adr-writer-agent` (`workspace: "share"`)** : Génère `ADR_00_STACK_DECISION.md` à la racine du projet et met à jour la section Stack de `.agents/teamwork/HANDOFF.md` (sans dépasser `150 lignes`).
3. **Validation Déterministe** : Exécute `node "<chemin_skill>/scripts/verify_tech_radar_probe.js" "<chemin_du_projet>"`.
