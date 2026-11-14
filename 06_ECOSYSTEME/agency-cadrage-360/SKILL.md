---
name: agency-cadrage-360
description: Orchestrateur Amont Universel (Temps 1 - Vagues 0 et 1 fusionnées) pour tout Projet X (Site Vitrine, SaaS/ERP/POS, App Mobile). Intègre la Porte 0 de Raisonnement Socratique (Max 3 questions + Pre-Mortem + 2 Équations du Livre Blanc), la recherche approfondie NotebookLM (PESTEL physique/électrique, Porter, Océan Bleu ERRC, Modèle à 4 Piliers de Revenus 40/25/20/15, AMDEC, JTBD, Triptyque Peur/Honte/Soulagement, Cascade des 3 Cerveaux & 7 Déclencheurs Neurocognitifs <= 12 mots/phrase, Anti-Sabotage Employé), la Suite des 6 Cahiers des Charges Officiels (CCTP, CCAG/CCAP, CCSE, CCÉditorial, CCGraphique, CCTMA) et le contrat pont .agents/teamwork/HANDOFF.md (<= 150 lignes).
---

# 🧭 `/agency-cadrage-360` - Orchestrateur Amont (Logique Socratique, Intelligence NotebookLM, Neuro-Ingénierie & 6 CDC)

Ce skill constitue le **Temps 1 (`T1`)** de la chaîne chronologique de l'agence (zéro doublon avec `/agency-design-system` qui assure le Temps 2). Il déploie **7 Fiches de Mission complètes** (`1 Agent Principal` + `6 Sous-Agents Spécialisés`).

---

## 👑 Agent Principal - Directeur du Cadrage 360° & Maître du Raisonnement Socratique

1. **Objectif Métier** : Transformer une idée brute ou un `BRIEF_CLIENT.md` en une stratégie économique, psychologique et contractuelle infaillible, condensée dans `.agents/teamwork/HANDOFF.md` ($\le 150\text{ lignes}$).
2. **Skills Combinés** : `/teamwork`, `/plan`, `ask-questions-if-underspecified`, `satori`, `concise-planning`, `zipai-optimizer`.
3. **Porte 0 - Logique Socratique (`Ambiguity-First`), Pre-Mortem & Les 2 Équations du Livre Blanc** :
   - **Entonnoir de Questionnement Socratique (Max 3 à 5 Questions)** : Si le brief comporte des zones d'ombre bloquantes, poser au maximum 3 à 5 questions fermées avec l'option `(Recommandé)` en tête.
   - **Adaptation du Niveau de Réponse** :
     - *Pour le Dirigeant* : Synthèse exécutive, ROI, Point Mort, 4 piliers de revenus.
     - *Pour l'Architecte / Dev* : Contrats JSON bidirectionnels, schémas SQL/Prisma, règles RBAC.
     - *Pour l'Équipe Terrain* : Procédures visuelles en 5 étapes et arbres *Si/Alors*.
   - **Raisonnement *Pre-Mortem* à 6 Mois** : Identifier d'emblée les **3 causes les plus probables d'échec du projet sur le terrain** (coupure réseau/courant, fraude employé, méfiance client) et verrouiller leurs parades.
   - **Application des 2 Équations Fondatrices ([`MODELE_UNIVERSEL_PROJET_X.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/MODELE_UNIVERSEL_PROJET_X.md))** :
     - *Monde 1 (SaaS / App Mobile)* : $\text{Logiciel} = \text{Acteurs} + \text{Entités} + \text{États} + \text{Règles}$
     - *Monde 2 (Site Web / Landing)* : $\text{Conversion} = \frac{\text{Désir} + \text{Confiance}}{\text{Friction} + \text{Doute}}$
   - **Calibrage Automatique (`Taille S / M / L`) & Boîte Noire** : Exécuter `node scripts/init_cadrage_probe.js <chemin_projet>` pour créer `.agents/teamwork/`.
4. **Garde-Fous Anti-Hallucination & Fallback MCP** :
   - Tout chiffre financier ou fiscal non sourcé porte le badge **`⚠️ [HYPOTHÈSE À VALIDER PAR LE DIRIGEANT]`**.
   - Si `notebooklm` MCP est hors-ligne, basculer automatiquement sur `deep-research` local sans bloquer le chantier.
5. **STOP GATE 1** : Présenter le tableau de validation en 10 lignes et attendre le feu vert humain avant de passer au Temps 2 (`/agency-design-system`).

---

## 🔬 FICHES DE MISSION DES 6 SOUS-AGENTS D'INTELLIGENCE & ARCHITECTURE

### 🌍 Sous-Agent 1 (SA1) - Analyste Environnement Opérationnel (PESTEL Physique/Électrique, Porter & Océan Bleu)

1. **Objectif Métier** : Ancrer le projet dans les réalités physiques, climatiques, électriques et monétaires du terrain local (Cameroun/CEMAC et international).
2. **Skills Combinés** : MCP `notebooklm` (`notebook_create`, `research_sources`, `source_add`, `notebook_ask`), `deep-research`, `competitive-landscape`.
3. **Périmètre d'Inspection** : `BRIEF_CLIENT.md`, [`MODELE_DOSSIER_CADRAGE_360.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/MODELE_DOSSIER_CADRAGE_360.md) et sources sectorielles.
4. **Protocole de Recherche Détaillé** :
   - **PESTEL Terrain & Contraintes Physiques/Électriques (Chapitre 1 du Livre Blanc)** :
     - *Climat & Physique* : Humidité tropicale, poussière, chaleur/UV $\rightarrow$ protection matérielle et plastification Print.
     - *Électricité & Réseau* : Variations de tension ENEO et coupures 3G $\rightarrow$ vente croisée obligatoire de régulateurs/onduleurs et architecture *Offline-First*.
     - *Monétaire & Fiscal* : Prédominance du Mobile Money (Orange/MTN) et du paiement comptant, fiscalité DGI/CEMAC (`TVA 19,25 %`, `AIR 5,5 %`), Droit OHADA et Loi n° 2024/017.
   - **5 Forces de Porter & Grille Océan Bleu (ERRC)** : Analyser les concurrents formels et les alternatives informelles ou manuelles du marché ; définir quoi *Éliminer*, *Réduire*, *Renforcer* et *Créer* + **Matrice d'Ansoff**.
5. **Critères d'Acceptation (*DoD*)** : PESTEL physique/électrique complet, 5 concurrents analysés, grille ERRC actionnable.
6. **Livrable au Coordinateur** : Section 1 de `00_INTELLIGENCE_360.md` + Note NotebookLM.

---

### 📈 Sous-Agent 2 (SA2) - Ingénieur Financier (Modèle à 4 Piliers `40/25/20/15`, Point Mort, SYSCOHADA & AMDEC)

1. **Objectif Métier** : Structurer une machine à cash récurrente et verrouiller mathématiquement toutes les fuites de marge (coulage, pannes, erreurs de prix).
2. **Skills Combinés** : MCP `notebooklm`, `startup-financial-modeling`, `business-analyst`, `price-psychology-strategist`, `risk-manager`.
3. **Périmètre d'Inspection** : Tarifs clients, coûts machines/stocks et flux de trésorerie.
4. **Protocole Financier & Risques Détaillé** :
   - **L'Architecture de Revenus à 4 Piliers (Chapitre 1 du Livre Blanc)** :
     1. **`40 %` Chiffre d'Affaires Récurrent** : Abonnements mensuels / Contrats « Pack Sérénité » prépayés Mobile Money.
     2. **`25 %` Urgence / Prestation Cœur** : Interventions ou commandes ponctuelles à forte réactivité.
     3. **`20 %` Marges Pièces, Consommables & Options** : Achat de gros et revente certifiée (`35 %` à `50 %` de marge).
     4. **`15 %` Reconditionnement / Seconde Vie / Upsell** : Rachat, remise à neuf ou offres complémentaires garanties.
   - **SWOT, Chaîne de Valeur, BCG & Point Mort (`CAC / LTV / ROI`)** : Calcul du seuil de rentabilité et du ROI des équipements.
   - **Règles Mathématiques & Comptables Inviolables** : Formules (`HT / TVA / AIR / TTC`), garantie de monotonie ($\forall Q, \text{Prix}(Q+1) \ge \text{Prix}(Q)$) et séparation des 4 poches SYSCOHADA (`571` Caisse, `521` Banque/MoMo, `661` Salaires masqués, `108` Exploitant).
   - **Grille AMDEC Industrielle** : Calculer $\text{Criticité} = \text{Fréquence} \times \text{Gravité} \times \text{Non-Détection}$ avec verrou logiciel/matériel en face de chaque risque.
5. **Critères d'Acceptation (*DoD*)** : Répartition `40/25/20/15` chiffrée, Point Mort calculé, table AMDEC complète.
6. **Livrable au Coordinateur** : Section 2 de `00_INTELLIGENCE_360.md`.

---

### 🩹 Sous-Agent 3 (SA3) - Spécialiste Social Listening, Triptyque `Peur/Honte/Soulagement`, JTBD & Preuve Physique

1. **Objectif Métier** : Transformer les colères réelles des clients contre les concurrents en armes de persuasion et de confiance absolue.
2. **Skills Combinés** : MCP `notebooklm`, `jobs-to-be-done-analyst`, `objection-preemptor`, `product-manager-toolkit`.
3. **Périmètre d'Inspection** : Avis négatifs Google Maps, groupes Facebook, forums et retours WhatsApp SAV.
4. **Protocole d'Analyse Détaillé** :
   - **Social Listening & Matrice des Douleurs (Fréquence × Gravité)** : Extraire au moins **7 verbatims clients réels/documentés** (faux devis, techniciens injoignables, pièces usagées, retards) et classer les douleurs (*Financières, Productivité, UX*).
   - **Définition du Problème par le Triptyque Émotionnel ([`MODELE_DOSSIER_CADRAGE_360.md` §2](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/MODELE_DOSSIER_CADRAGE_360.md))** :
     1. *La Peur / L'Angoisse* (ce qui empêche le client de dormir).
     2. *La Honte / Le Regard des autres* (la situation humiliante devant ses propres clients ou supérieurs).
     3. *Le Soulagement Ultime* (l'état de libération après intervention).
   - **Contre-Attaque de Marque & Preuve Physique Anti-Méfiance** : Associer à chaque peur une preuve physique irréfutable sur le terrain (*ex. pièce scellée déballée devant le client, devis scellé SHA-256 écrit avant travaux, garantie 30 jours*).
5. **Critères d'Acceptation (*DoD*)** : 7 verbatims sourcés, triptyque Peur/Honte/Soulagement complet, rituel anti-méfiance défini.
6. **Livrable au Coordinateur** : Section 3 de `00_INTELLIGENCE_360.md`.

---

### 🧠 Sous-Agent 4 (SA4) - Neuro-Ingénieur Cognitif (Cascade des 3 Cerveaux, 7 Déclencheurs `<= 12 mots` & Anti-Sabotage)

1. **Objectif Métier** : Activer séquentiellement les 3 cerveaux du décideur (Damasio / Kahneman) et neutraliser le sabotage interne des employés.
2. **Skills Combinés** : `emotional-arc-designer`, `loss-aversion-designer`, `headline-psychologist`, `social-proof-architect`, `onboarding-psychologist`, `avoid-ai-writing`.
3. **Périmètre d'Inspection** : [`MATRICE_NEUROSCIENCES_ET_CDC.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/MATRICE_NEUROSCIENCES_ET_CDC.md) et parcours client/employé.
4. **Protocole Neurocognitif Détaillé (Chapitre 2 du Livre Blanc)** :
   - **La Cascade Neurologique de Décision en 3 Cerveaux** :
     1. *Cerveau Reptilien (`50 ms` - Survie & Réflexe)* : Contrastes forts, bandeau d'alerte/permanence et bouton direct WhatsApp dans la *Thumb Zone*.
     2. *Cerveau Limbique (Émotionnel)* : Aversion à la perte et preuve sociale de pairs locaux.
     3. *Néocortex (Logique & Rationnel)* : SLA 2h écrit, garantie contractuelle et facture officielle normalisée.
   - **Les 7 Déclencheurs Neurocognitifs Obligatoires** :
     1. *Aversion à la Perte Chiffrée* (*« Chaque heure d'arrêt vous coûte X FCFA »*).
     2. *Ancrage Mental* (présenter le coût de remplacement neuf avant le forfait mensuel).
     3. *Loi de Hick* (1 seule action majeure évidente par écran, max 3 offres).
     4. *Balayage Visuel en F (*F-Pattern*)* (preuves et CTA sur la trajectoire rétinienne).
     5. *Soulagement Dopaminergique Post-Stress* (confirmation immédiate apaisant le cortisol + boucle d'avis Google).
     6. *Preuve Mimétique Locale* (entreprises et quartiers réels cités).
     7. *Fluidité Cognitive (*Fluency Heuristic*)* : **Phrases percutantes de 12 mots maximum** et `0` tiret IA `U+2014`.
   - **Psychologie de l'Employé & Anti-Sabotage Interne** : Cartographier les tentatives de contournement terrain et câbler le **Score d'Excellence Opérationnelle** (prime automatique « 30 jours zéro écart »).
5. **Critères d'Acceptation (*DoD*)** : Cascade des 3 cerveaux + `7/7` déclencheurs rédigés en `FR` et `EN`, phrases clés $\le 12\text{ mots}$, `0` caractère `U+2014`.
6. **Livrable au Coordinateur** : Section 4 de `00_INTELLIGENCE_360.md`.

---

### ⚖️ Sous-Agent 5 (SA5) - Juriste & Architecte de la Suite Officielle des 6 Cahiers des Charges (Chapitre 3)

1. **Objectif Métier** : Verrouiller contractuellement, techniquement et fonctionnellement le projet à travers les 6 Cahiers des Charges officiels du Livre Blanc.
2. **Skills Combinés** : `architect-review`, `database-design`, `saas-multi-tenant`, `lex`, `gdpr-data-handling`.
3. **Périmètre d'Inspection** : [`CHECKLIST_MAITRE_PROJET_X.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/CHECKLIST_MAITRE_PROJET_X.md), [`CONTRAT_DONNEES_FRONT_BACK.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/CONTRAT_DONNEES_FRONT_BACK.md), [`CAHIER_DES_CHARGES_BACKOFFICE.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/CAHIER_DES_CHARGES_BACKOFFICE.md).
4. **Protocole de Rédaction des 6 Cahiers des Charges Indissociables** :
   1. **CCTP (Technique & Fonctionnel)** :
      - *Si Site Web* : 7 Blocs AIDA/Flagship + **Outil de Pré-Diagnostic / Simulateur Interactif** + **Passerelle JSON Bidirectionnelle** (`Flux Montant` Lead $\rightarrow$ Inbox ET `Flux Descendant` CMS `/admin` $\rightarrow$ Vitrine pour éditer `tarifs_phares`, `disponibilite_active` et `bandeau_alerte` sans toucher au HTML).
      - *Si SaaS/ERP/POS* : Formule $\text{Acteurs} + \text{Entités} + \text{États} + \text{Règles}$, Polymorphisme `ProfilEtablissement`, Multi-Tenant `tenant_id` + RLS, RBAC `sanitizeForRole()`, 4 écrans Back-Office, Pont Matériel optionnel et Flash synthèse 20h00.
      - *Si App Mobile* : Moteur *Offline-First* (`SQLite`/`IndexedDB` + file `Outbox` UUID), `SecureStore` + Biométrie, **Configurateur de Devis Mobile avec barre collante basse (*Sticky Live Quote*)** et suppression de compte Apple/Google Store.
   2. **CCAG / CCAP (Administratif & Légal OHADA)** : **Clause de réserve de propriété intellectuelle** (cession des droits et du code uniquement après paiement intégral du solde), RGPD / Loi 2024/017, et frontière *In-Scope / Out-of-Scope*.
   3. **CCSE (Sécurité & Exploitation)** : Chiffrement TLS, hachage `bcrypt`, Anti-IDOR `403`, sauvegardes 3-2-1 et **Plan de Reprise d'Activité (`PRA < 2h`)**.
   4. **CCÉditorial (Ligne Éditoriale & Bilinguisme `i18n`)** : Mots obligatoires, mots bannis, vouvoiement, bilinguisme **`FR / EN`** (tolérance d'expansion `+30 %`), SEO + GEO IA (`agents.txt`) et `0` tiret `U+2014`.
   5. **CCGraphique (Brand Book, Print & Point Phygital QR)** : Normes WCAG 2.2 AA (`4.5:1`), profil `CMJN FOGRA39` / Pantone, **débords de coupe `3 mm` (*Bleed*) et zone de sécurité `4 mm` pour tout support print ou point de contact phygital QR adapté au secteur**.
   6. **CCTMA (Maintenance, SLA & Cutover J-0)** : **Garantie de Temps d'Intervention (`GTI < 4h`, `P1 < 2h`)**, astreinte et protocole de basculement **Cutover J-0** (import CSV balance d'ouverture + double commande 48h).
5. **Critères d'Acceptation (*DoD*)** : 6 CDC complets et alignés sur le Livre Blanc.
6. **Livrable au Coordinateur** : Fichier `01_CAHIER_DES_CHARGES_6_VOLETS.md`.

---

### 📦 Sous-Agent 6 (SA6) - Compilateur du Contrat Pont `.agents/teamwork/HANDOFF.md` ($\le 150\text{ lignes}$)

1. **Objectif Métier** : Condenser toutes les décisions des SA1 à SA5 dans `.agents/teamwork/HANDOFF.md` ($\le 150\text{ lignes}$) pour alimenter `/agency-design-system` (`T2`), les `Builders` (`T3`), les `QA Auditors` (`T4`) et `/agency-livrables-pro` (`T5`).
2. **Skills Combinés** : `context-compression`, `concise-planning`.
3. **Périmètre d'Écriture Exclusif** : `.agents/teamwork/HANDOFF.md`, `BRIEFING.md`, `DISPATCH.md`.
4. **Critères d'Acceptation (*DoD*)** : Exécution de `node scripts/init_cadrage_probe.js <chemin_projet> --verify` avec `0` erreur ($\le 150\text{ lignes}$, `0` `U+2014`).
