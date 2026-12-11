# Business Plan Bancable & Étude Stratégique 3 Ans : Déploiement B2B Acasia SaaS en Zone CEMAC

- **Référence dossier** : `ONO-BP-ACASIA-2026`
- **Porteur commercial & intégrateur** : `ONOGRAPH SARL` (*« L'Architecte Invisible de l'Influence Visible »*), `RF8G+86X, Simbock, Yaoundé` (`RCCM : RC/YAO/2016/A/2987` • `NIU : M052618688915Y`)
- **Produit pilote prioritaire** : **Acasia SaaS** (`https://acasia.app` • Devis intégration : `https://www.onograph.online/quote?saas=acasia`)
- **Statut des chiffres** : projections de planification en **entiers stricts `XAF`** générées et vérifiées par `build_financial_model_xaf.py` (`0` calcul flottant manuel).

---

## Résumé Exécutif (Executive Summary)

**Acasia SaaS** est un progiciel de gestion intégré (ERP) et Point de Vente (POS) à continuité hors-ligne (*Offline-First*) regroupant **7 modules** (devis/facturation, caisse rapide, gestion des stocks, suivi d'atelier Kanban, trésorerie/Mobile Money, gestion multi-rôles et reporting dirigeant), conçu pour quatre segments à forte récurrence en zone CEMAC : **imprimeries et ateliers graphiques, secrétariats bureautiques, commerces de détail multi-caisses et espaces de coworking**.

Conformément à l'architecture commerciale officielle d'**ONOGRAPH**, la licence logicielle en libre-service sur `acasia.app` est strictement distincte des prestations d'accompagnement et de déploiement sur site (**Solutions intégrées Niveaux 01 à 04**). Sur la base d'un revenu annuel moyen pondéré prudent de **360 000 XAF HT** par compte PME équipé (soit **30 000 XAF HT / mois** équivalent) et d'une dotation initiale de **10 000 000 XAF** (dont **5 400 000 XAF** d'investissements matériels de démonstration et kits HCD), le projet franchit son point mort annuel (**98 comptes** / **35 250 000 XAF HT**) dès la première année dans les trois scénarios :
- **Année 1 (Scénario Réaliste - 150 comptes)** : Chiffre d'affaires HT de **54 000 000 XAF**, EBITDA de **16 800 000 XAF**, Résultat net après IS (`33 %`) de **10 050 000 XAF**, trésorerie minimale positive à **2 320 000 XAF** au Mois 3 et trésorerie de clôture Mois 12 à **21 400 000 XAF**.
- **Année 3 (Scénario Réaliste - 294 comptes)** : Chiffre d'affaires HT de **105 840 000 XAF**, EBITDA de **58 272 000 XAF** et Résultat net de **37 836 240 XAF**.

---

## Phase Amont : Analyse Stratégique 6 Chapeaux de De Bono (CEMAC) & 3 Rounds

### 1. Grille des 6 Chapeaux de De Bono
- **Chapeau Blanc (Faits vérifiables)** : le tissu économique urbain camerounais (Yaoundé, Douala, Bafoussam, Garoua) et sous-régional concentre des milliers d'unités d'impression, de papeteries-secrétariats et de commerces spécialisés opérant encore sur cahiers ou tableurs isolés, exposés aux écarts de caisse et aux coupures Internet quotidiennes.
- **Chapeau Rouge (Frictions d'adoption terrain)** : crainte d'un outil complexe pour les caissiers, méfiance envers un abonnement bloqué en cas de panne fibre/4G, et besoin du dirigeant de contrôler sa caisse à distance sans jargon informatique.
- **Chapeau Noir (Risques réglementaires & opérationnels)** : conformité comptable OHADA (interdiction de suppression physique d'une facture validée), fiscalité DGI (**TVA 19,25 %**, retenue à la source **AIR 5,50 %** sur les prestations B2B), protection des données clients (**Loi n° 2024/017**) et tentatives de fraude sur captures SMS Mobile Money.
- **Chapeau Jaune (Leviers de rentabilité)** : coût marginal cloud très maîtrisé (`20 %` de coûts variables), preuve vivante par l'exploitation quotidienne en conditions réelles au sein de l'atelier industriel **ONOPRINT**, et vente croisée naturelle avec les kits physiques HCD et le pôle **ONOGRAPH Cybersecurity**.
- **Chapeau Vert (Différenciation & Pensée Latérale)** : transformer les livraisons physiques d'imprimerie et les factures tickets `80 mm` en canal d'acquisition B2B phygital (`QR UTM`), et dissocier l'accès autonome `acasia.app` de l'accompagnement clé en main sur site.
- **Chapeau Bleu (Gouvernance Go/No-Go)** : déploiement par paliers autofinancés ; passage en phase d'expansion régionale uniquement après validation du seuil des `98` comptes actifs rentables.

### 2. Synthèse des 3 Rounds Analytiques (`MECE`, `PESTELE CEMAC`, `Porter & Ansoff`)
- **Round 1 (`MECE` & Modèle économique)** : séparation étanche des revenus entre *Récurrence logicielle SaaS* et *Services d'intégration ponctuels* (paramétrage multi-rôles, reprise de catalogue, formation sur site, PV de recette).
- **Round 2 (`PESTELE` Cameroun / CEMAC)** : alignement natif sur les encaissements **MTN MoMo / Orange Money** avec sas de rapprochement comptable humain, conformité **Loi n° 2024/017** (`Row-Level Security` multi-tenant) et résilience énergétique/réseau via base locale synchronisée.
- **Round 3 (`Porter` & `Ansoff`)** : avantage décisif face aux ERP importés (trop lourds et dépendants d'Internet permanent) et aux caisses gratuites (sans suivi d'atelier Kanban ni gouvernance OHADA). Trajectoire d'Ansoff : *Pénétration* Yaoundé/Douala (Année 1) -> *Extension segments retail/coworking* (Année 2) -> *Expansion CEMAC & Export francophone* (Année 3).

---

## Développement du Business Plan en 7 Étapes

### Étape 1 : Marché Cible (`TAM / SAM / SOM`)
- **TAM (Zone CEMAC)** : PME formelles des services graphiques, bureautiques, distribution spécialisée et espaces partagés équipées d'au moins un poste ou terminal Android/PC.
- **SAM (Cameroun : Yaoundé, Douala & pôles régionaux)** : structures multi-opérateurs nécessitant à la fois facturation normalisée, suivi des travaux/stocks et contrôle des encaissements espèces + Mobile Money.
- **SOM (Cible opérationnelle à 3 ans)** : **150 comptes actifs en Année 1**, **210 en Année 2** et **294 en Année 3** dans le scénario réaliste (soit une pénétration très prudente et immédiatement absorbable par l'équipe d'intégration).

### Étape 2 : Positionnement & Proposition de Valeur
*« Encaissez, produisez et contrôlez vos marges même lorsque le réseau tombe. »* Contrairement aux solutions purement cloud, **Acasia SaaS** combine rapidité de caisse locale, suivi d'ordres de fabrication d'atelier, traçabilité anti-fraude par rôle et consolidation cloud automatique.

### Étape 3 : Architecture de l'Offre & Tarification
1. **Trois modes d'engagement clairs (`/solutions-integrees`)** :
   - **Autonome (SaaS)** : souscription directe sur `acasia.app` sans frais d'intégration imposés.
   - **Accompagné** : configuration des rôles, import des articles/clients, formation des équipes et PV de recette.
   - **Clé en main** : orchestration complète par **ONOGRAPH** incluant logiciel, kits réflexes plastifiés **ONOPRINT** et durcissement **ONOGRAPH Cybersecurity**.
2. **Quatre niveaux de déploiement sur devis B2B (`XAF` ou `EUR`)** : `Niveau 01 Essentiel` (1 site, 1 profil), `Niveau 02 Business` (1 a 2 sites, multi-rôles, migration validée), `Niveau 03 Solution intégrée` (multi-divisions), `Niveau 04 Enterprise` (multi-sites, institutions, SLA dédié).
3. **Panier annuel moyen modélisé** : **360 000 XAF HT** par compte actif annuel équivalent.

### Étape 4 : Business Model Canvas (9 Blocs)
- **Segments** : Imprimeries/arts graphiques, secrétariats/bureautique, commerces POS, coworking.
- **Canaux** : Vitrine `www.onograph.online` & `acasia.app`, LinkedIn B2B (`11136889`, quota `20 %` ingénierie), démonstrations YouTube (`@onograph`), qualification WhatsApp Business (`+237 692 68 37 58`) et réseau clients **ONOPRINT**.
- **Ressources clés** : Code souverain Dual-DB, infrastructure Supabase/Cloudflare R2, atelier pilote de référence à Simbock.
- **Structure de coûts** : `20 %` de coûts variables directs et **2 200 000 XAF / mois** de charges fixes d'exploitation (**26 400 000 XAF / an**).

### Étape 5 : Plan Opérationnel & Go-to-Market
- **Trimestre 1** : conversion prioritaire du portefeuille B2B existant à Yaoundé (4 à 6 nouveaux comptes/mois), mise en place des études de cas vidéo sur la playlist dédiée YouTube `@onograph`.
- **Trimestres 2 à 4** : accélération Douala/Yaoundé (8 à 22 comptes/mois), partenariats fournisseurs de matériel POS/imprimantes thermiques et déploiements `Niveau 02 Business`.
- **Années 2 et 3** : croissance annuelle maîtrisée de `+40 %` portée par le renouvellement des comptes installés et l'extension sous-régionale CEMAC.

### Étape 6 : Projections Financières Déterministes sur 3 Ans (`Entiers XAF`)

#### A. Compte de Résultat Pluriannuel - Scénario Réaliste (`100 %`)
| Poste Comptable (`XAF` entiers) | Année 1 (`150` comptes) | Année 2 (`210` comptes) | Année 3 (`294` comptes) |
| :--- | ---: | ---: | ---: |
| **Chiffre d'affaires HT** | **54 000 000** | **75 600 000** | **105 840 000** |
| Coûts variables directs (`20 %`) | 10 800 000 | 15 120 000 | 21 168 000 |
| **Marge brute** | **43 200 000** | **60 480 000** | **84 672 000** |
| Charges fixes annuelles | 26 400 000 | 26 400 000 | 26 400 000 |
| **EBITDA (EBE)** | **16 800 000** | **34 080 000** | **58 272 000** |
| Dotations aux amortissements | 1 800 000 | 1 800 000 | 1 800 000 |
| **Résultat d'exploitation (EBIT)** | **15 000 000** | **32 280 000** | **56 472 000** |
| Impôt sur les sociétés (`33,0 %`) | 4 950 000 | 10 652 400 | 18 635 760 |
| **Résultat net comptable** | **10 050 000** | **21 627 600** | **37 836 240** |

#### B. Incidence Fiscale de Facturation CEMAC (Référence Année 1 : `54 000 000 XAF HT`)
- **TVA collectée (`19,25 %`)** : `10 395 000 XAF` (Montant TTC facturé : **64 395 000 XAF**).
- **Précompte AIR (`5,50 %` retenu à la source sur contrats B2B assujettis, imputable sur l'IS)** : `2 970 000 XAF` (Net hors TVA encaissé après retenue AIR : **51 030 000 XAF**).
- *Note Export B2B hors CEMAC (Zone Euro SEPA)* : facturation en centimes `EUR` sous régime d'autoliquidation de la TVA (`0 %`), conformément au moteur `EU_REVERSE_CHARGE_EUR`.

#### C. Trésorerie Année 1, BFR & Analyse de Sensibilité (3 Scénarios)
- **Dotation initiale** : `10 000 000 XAF` • **CAPEX initial** : `5 400 000 XAF` (solde d'ouverture après investissement : `4 600 000 XAF`).
- **Seuil de rentabilité annuel (*Break-Even*)** : **98 comptes** soit **35 250 000 XAF HT**.

| Scénario de Sensibilité | Comptes An 1 | CA HT An 1 (`XAF`) | Point Bas Trésorerie An 1 (`XAF`) | Trésorerie Fin M12 (`XAF`) | Résultat Net An 1 (`XAF`) | Résultat Net An 3 (`XAF`) |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: |
| **Pessimiste (`80 %`)** | 120 | 43 200 000 | **+984 000** (M4) | 12 760 000 | **4 261 200** | **26 451 600** |
| **Réaliste (`100 %`)** | 150 | 54 000 000 | **+2 320 000** (M3) | 21 400 000 | **10 050 000** | **37 836 240** |
| **Optimiste (`125 %`)** | 190 | 68 400 000 | **+3 368 000** (M2) | 32 920 000 | **17 768 400** | **52 887 120** |

### Étape 7 : Organisation, Gouvernance & Ressources Humaines
L'exploitation s'appuie sur la synergie existante du groupe **ONOGRAPH SARL** à Simbock (Yaoundé) : Direction Générale & Architecture Produit, 1 Responsable Déploiement & Support B2B, 1 Ingénieur QA/DevSecOps et l'appui transversal du studio **ONOGRAPH 360** (acquisition omnicanale) et d'**ONOPRINT** (kits de démarrage HCD). Tous les encaissements Mobile Money et bancaires passent par le rapprochement déterministe `reconcile_payments_momo_bank.py` validé par le rôle `comptable`.
