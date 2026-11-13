---
name: agency-livrables-pro
description: Usine à Livrables Client & Exploitation (Temps 5 Code-First & Zero-Fluff) couvrant les 4 Familles du Grand Livre Blanc pour Site Vitrine, SaaS/ERP/POS et App Mobile. Déploie 7 Fiches de Mission (1 Lead + 6 Sous-Agents) pour générer dans 07_LIVRABLES_CLIENT/ : Dossier Stratégique/AMDEC & Plaquette Commerciale B2B, Fiches Métiers 1 page par rôle, Workflows SOP/Fiches d'Intervention & Cutover J-0, Kit Terrain A5 + Audio/Quiz NotebookLM, Kit Print FOGRA39 & Sticker SAV Indélébile QR (Bleed 3mm) + Prompts IA, et PV de Recette OHADA (avec Réserve de Propriété Intellectuelle) + Contrats-Types & TMA.
---

# 📦 `/agency-livrables-pro` - Usine à Livrables Client, Sticker SAV, Fiches Métiers, Onboarding & Remise Clé en Main (Temps 5)

Ce skill constitue le **Temps 5 (`T5`)** de la chaîne chronologique. Il déploie **7 Fiches de Mission complètes** (`1 Agent Principal` + `6 Sous-Agents Spécialisés`) en appliquant :
1. **Le Principe *Code-First Truth*** : Tout livrable est généré en inspectant le code réel et le rapport QA `100 % PASS` (`diff === 0`).
2. **La Règle « 1 Page Recto = 1 Rôle / 1 Action » (*Zero-Fluff*)** : Fiches métiers limitées à $\le 80\text{ lignes}$.
3. **La Matrice Complète des 4 Familles de Livrables du Grand Livre Blanc ([`MODELE_DOSSIER_CADRAGE_360.md` §6](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/MODELE_DOSSIER_CADRAGE_360.md))**.

---

## 👑 Agent Principal - Directeur des Livrables & du Handover Client

1. **Objectif Métier** : Livrer un écosystème d'exploitation complet (`07_LIVRABLES_CLIENT/`) comprenant les livrables **Digitaux**, **Print (Stickers SAV QR `Bleed 3mm`)**, **Graphiques (Prompts IA)**, **Opérationnels (Fiches Métiers 1p, Audio/Quiz NotebookLM, Cutover J-0)** et **Stratégiques/Juridiques (Plaquette Commerciale, Contrats signables, PV OHADA avec réserve de propriété intellectuelle)**.
2. **Skills Combinés** : `/teamwork`, `documentation`, `avoid-ai-writing`, MCP `notebooklm`.
3. **Protocole** : Détecter le Cas (`Site Vitrine`, `SaaS/ERP/POS`, `App Mobile`), lancer les 6 sous-agents en parallèle dans `07_LIVRABLES_CLIENT/`, puis exécuter `node scripts/verify_deliverables_probe.js <chemin_projet>`.

---

## 🛠️ FICHES DE MISSION DES 6 SOUS-AGENTS DE PRODUCTION (`07_LIVRABLES_CLIENT/`)

### 📊 Sous-Agent 1 (SA1) - Synthétiseur Stratégique (4 Piliers `40/25/20/15`), Matrice AMDEC & Plaquette Commerciale B2B

1. **Périmètre d'Écriture Exclusif** : `07_LIVRABLES_CLIENT/01_DOSSIER_STRATEGIQUE_AMDEC_ET_PLAQUETTE.md`.
2. **Mission** :
   - Synthèse PESTEL (contraintes physiques/électriques), Grille Océan Bleu (ERRC) et Modèle Économique à **4 Piliers (`40 % Récurrent / 25 % Urgence / 20 % Marges Pièces / 15 % Reconditionnement`)**.
   - **Grille AMDEC complète** reliée aux verrous réels du code.
   - **Plaquette Commerciale B2B Prête à Diffuser** : Argumentaire structuré selon la **Cascade des 3 Cerveaux** (Reptilien, Limbique, Néocortex) pour vendre les abonnements récurrents (« Pack Sérénité »).

### 🪪 Sous-Agent 2 (SA2) - Architecte des Fiches Métiers « 1 Page Recto » (`<= 80 lignes`) & Primes Anti-Sabotage

1. **Périmètre d'Écriture Exclusif** : `07_LIVRABLES_CLIENT/02_FICHES_METIERS_PAR_ROLE/` (basé sur [`resources/template_fiche_metier_1page.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/agency-livrables-pro/resources/template_fiche_metier_1page.md)).
2. **Mission** : Générer 1 Fiche Métier d'1 page recto par rôle réel du code (*Responsable Inbox/CMS*, *Caissier*, *Opérateur/Technicien*, *Magasinier*, *Gérant*) incluant le **Score d'Excellence Opérationnelle (Prime 30 jours zéro écart)**, les 5 actions quotidiennes, les 3 interdits bloqués et l'arbre d'urgence.

### 🔄 Sous-Agent 3 (SA3) - Ingénieur Workflows SOP, Fiches d'Intervention Anti-Méfiance & Basculement « Cutover J-0 »

1. **Périmètre d'Écriture Exclusif** : `07_LIVRABLES_CLIENT/03_WORKFLOWS_ONBOARDING_ET_BASCULEMENT_J0.md`.
2. **Mission** :
   - **Workflows SOP (*Si/Alors*) & Fiches d'Intervention Terrain** : Inclure le **rituel physique anti-méfiance** (*ex. déballage de la pièce scellée devant le client, pose systématique du Sticker SAV QR Code sur la machine réparée/livrée*).
   - **Guide du CMS Bidirectionnel (`/admin`)** : Comment modifier `tarifs_phares`, `technicien_de_garde` et `bandeau_alerte`.
   - **Protocole de Reprise de l'Existant (« Cutover J-0 »)** : Format CSV de la balance d'ouverture (`571/521`, créances, stock physique) + marche en double commande 48h + script WhatsApp d'avis Google 5 étoiles au pic émotionnel.

### 🎙️ Sous-Agent 4 (SA4) - Producteur du Kit Terrain « Zéro Lecture » (Affiches Murales A5, Audio 3 min & Quiz NotebookLM)

1. **Périmètre d'Écriture Exclusif** : `07_LIVRABLES_CLIENT/04_KIT_TERRAIN_A5_AUDIO_ET_QUIZ.md`.
2. **Mission** :
   - **Affiches Murales Plastifiées A5** en 5 étapes visuelles + QR code à coller près de la caisse ou de la machine.
   - **Briefing Audio WhatsApp (3 min)** et **Permis de Conduire Numérique (Quiz de 10 questions avec corrigé)** via `NotebookLM MCP` (`content_generate`, `generate_study_aid` ou Fallback local) obligatoire avant remise des accès RBAC.

### 🎨 Sous-Agent 5 (SA5) - Intégrateur Dossier Technique, Print `FOGRA39`, Sticker SAV Indélébile QR (`Bleed 3mm`) & Prompts IA

1. **Périmètre d'Écriture Exclusif** : `07_LIVRABLES_CLIENT/05_DOSSIER_TECHNIQUE_DESIGN_ET_PRINT.md`.
2. **Mission** :
   - Documentation *Code-First* (Contrat JSON bidirectionnel, tables `tenant_id` + RLS, formules fiscales, `i18n FR/EN`, `Zero-FOUC Dark/Light`).
   - **Spécifications d'Impression du « Sticker SAV Vinyle Indélébile Haute Température QR Code » ([`DESIGN_TOKENS_SYSTEM.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/DESIGN_TOKENS_SYSTEM.md))** : Table `HEX <-> CMJN FOGRA39 (TAC <= 300%) <-> Pantone 186 C`, **`Bleed 3 mm` sur les 4 côtés**, **`Zone de sécurité 4 mm`**, **`300 DPI` échelle 1:1** et **Vectorisation Outlines** + gabarits `Ticket 80mm` / `Facture A4`.
   - **Pack de Prompts Visuels IA Authentiques** (ou Kit ASO Apple App Store / Google Play si App Mobile).

### ⚖️ Sous-Agent 6 (SA6) - Juriste OHADA : PV de Recette (Réserve de Propriété Intellectuelle), Contrats-Types Signables & TMA

1. **Périmètre d'Écriture Exclusif** : `07_LIVRABLES_CLIENT/06_PV_RECETTE_OHADA_ET_CONTRAT_TMA.md` (basé sur [`resources/template_pv_recette_ohada.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/agency-livrables-pro/resources/template_pv_recette_ohada.md)).
2. **Mission** :
   - **PV de Recette Définitive OHADA** déclenchant l'exigibilité du solde + **Clause de Réserve de Propriété Intellectuelle** (la cession des droits et du code source ne devient effective qu'après encaissement intégral du prix).
   - **Contrats-Types d'Abonnement Récurrent Signables** pour les clients finaux de l'entreprise.
   - **Matrice Frontière *In-Scope / Out-of-Scope*** (anti-*Scope Creep*) + **Grille TMA/SLA (`GTI < 4h`, `P1 < 2h`, `PRA < 2h`)** et conformité RGPD / Loi n° 2024/017.
