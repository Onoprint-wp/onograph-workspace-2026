---
name: agency-copy-geo-2026
description: Méga-Skill Copywriting Neuro-Persuasif, Stratégie Marketing/Communication 360° & Architecture Hybride SEO + Agentic GEO 2026 (Temps 2B ou autonome) pour tout Projet [X] (Site Web, SaaS B2B, E-Commerce, App Mobile, Marketplace). Instancie les 7 Paramètres Fondamentaux et déploie 8 Fiches de Mission (1 Master Orchestrator + 5 Sous-Agents SEO/GEO : Tech Auditor 9 bots IA & /llms.txt, JSON-LD @graph, BLUF Editor & <table> RAG + Google XYZ, KPI Monitor 50 requêtes & detectAiReferrer, QA Guard + 2 Sous-Agents Copywriting & Stratégie Marketing/Com Omnicanale).
---

# 📣 `/agency-copy-geo-2026` - Copywriting, Stratégie Marketing/Communication & Architecture Hybride SEO + Agentic GEO 2026

Ce skill gouverne **la parole, la découvrabilité Google + IA Générative (ChatGPT Search, Perplexity, Claude, Gemini) et l'acquisition marketing** pour n'importe quel projet **`[X]`** (*Site Vitrine, SaaS B2B, E-Commerce, Application Mobile, Cabinet ou Marketplace*).

Il peut être exécuté :
- **Dans la chaîne chronologique (en Temps 2B)** : juste après `/agency-cadrage-360` (`T1`) et en parallèle de `/agency-design-system` (`T2A`), pour fournir aux Builders (`T3`) tous les textes BLUF, les tableaux HTML5 `<table>`, le graphe JSON-LD `@graph`, le `/llms.txt` et les scripts de tracking IA.
- **En commande autonome directe** sur n'importe quel projet existant pour générer son dossier canonique `[x]-geo-2026/` et son Playbook Marketing & Communication 360°.

---

## 🧭 Les 7 Paramètres d'Instanciation Rapide pour tout Projet `[X]`

Dès le lancement (en lisant `.agents/teamwork/HANDOFF.md` ou en posant max 3 questions flash), l'Orchestrateur instancie ces **7 variables fondamentales** :

| Paramètre | Description | Exemple SaaS B2B | Exemple Imprimerie / E-Com | Exemple App / Marketplace |
| :--- | :--- | :--- | :--- | :--- |
| **`[NOM_PROJET_X]`** | Nom de marque | *Acasia* | *OnoPrint Shop* | *TontineZen* |
| **`[DOMAINE_X]`** | URL canonique | `acasia.app` | `onoprint.online` | `tontinezen.com` |
| **`[CATÉGORIE_SCHEMA]`** | Type Schema.org maître | `SoftwareApplication` | `Store` / `LocalBusiness` | `FinancialService` / `MobileApplication` |
| **`[CIBLE_GÉO]`** | Zone de chalandise | CEMAC / UEMOA | Cameroun (Douala/Yaoundé) | Diaspora & Afrique |
| **`[MONNAIE_PRIX]`** | Devise & Modèle de prix | XAF (15 000 FCFA/mois) | XAF (prix unitaire) | EUR / XAF (commissions) |
| **`[TOP_3_CONCURRENTS]`** | Rivaux cités par l'IA | Odoo, Loyverse, Excel | Imprimeries locales | Apps tontine US/EU |
| **`[BLUF_DIFFÉRENCIATEUR]`** | Preuve factuelle unique | Job costing SRA3 & MoMo | Tirage Xerox 2400 DPI SLA 2h | Séquestre conforme OHADA |

---

## 🏛️ FICHE 00 : `[x]-master-orchestrator` (Superviseur Général Copy, Marketing & GEO)

1. **Objectif Métier** : Garantir l'unicité sémantique de l'entité `[X]` sur Google, dans les LLMs et sur tous les canaux de communication, sans aucune collision de fichiers entre les 7 sous-agents.
2. **Skills Combinés** : `/teamwork`, `senior-architect`, `writing-plans`, `project-skill-audit`.
3. **Périmètre d'Écriture Exclusif** :
   - `[x]-geo-2026/context/00_entity_truth_[x].json` (basé sur [`resources/template_00_entity_truth.json`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/agency-copy-geo-2026/resources/template_00_entity_truth.json)).
   - `01_CADRAGE_ET_STACK/GLOSSAIRE_EDITORIAL.json` (basé sur `.agents/skills/ux-ui-review/resources/template_glossaire_editorial.json` : fige le registre `tu`/`vous` par surface et la table `10-30` termes *Jargon technique banni -> Mot simple* pour harmoniser vitrine, erreurs UI/API et SMS/WhatsApp, sans altérer les blocs SEO/GEO BLUF de `40-55 mots`).
   - `[x]-geo-2026/00_RAPPORT_MAITRE_SEO_GEO_[X].md` (Synthèse Direction).
4. **Protocole d'Exécution** :
   - Figer `00_entity_truth_[x].json` en Phase 0.
   - Lancer en parallèle les **5 Sous-Agents SEO/GEO (Fiches 01 à 05)** et les **2 Sous-Agents Copywriting & Marketing/Com (Fiches 06 et 07)**.
   - Exécuter le garde-fou final `node scripts/verify_geo_deliverables.js <chemin_dossier_geo>` (`Exit Code: 0` exigé).

---

## 🤖 FICHE 01 : `[x]-tech-auditor` (Edge, Crawlabilité IA, `/llms.txt` & Core Web Vitals)

1. **Objectif Métier** : Ouvrir grand les portes aux 9 crawlers des moteurs IA tout en blindant les routes privées et la vitesse (`LCP < 2.0 s`, `INP < 200 ms`).
2. **Skills Combinés** : `seo-audit`, `seo-technical`, `seo-sitemap`, `vercel-deployment`, `performance-engineer`.
3. **Périmètre d'Écriture Exclusif** : `[x]-geo-2026/01-audit-technique/` (`audit_technique_ssr_cwv.md`, `robots.txt`, `llms.txt`, `agents.txt`, `sitemap.xml`, `route_llms_txt.ts`).
4. **Instructions Opérationnelles Pas à Pas** :
   - **`robots.txt` IA (RFC 9309)** :
     - Autoriser explicitement (`Allow: /`) les **9 crawlers génératifs** : `GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`, `Claude-Web`, `anthropic-ai`, `Google-Extended`, `Applebot-Extended`.
     - Bloquer hermétiquement (`Disallow:`) les routes privées : `/admin/`, `/dashboard/`, `/api/`, `/auth/`, `/gestion/`, `/parametres/`.
   - **Manifeste RAG `/llms.txt` & `/agents.txt`** :
     - Exposer en SSR (`text/plain; charset=utf-8`, code HTTP `200` direct non redirigé par le middleware Auth) à la racine `https://[DOMAINE_X]/llms.txt`.
     - Rédiger **minimum 60 lignes denses** : identité légale, proposition de valeur factuelle BLUF, fonctionnalités exclusives, grille tarifaire exacte en `[MONNAIE_PRIX]`, SLA/GTI et liens canoniques.
   - **`sitemap.xml` Multilingue (`i18n`) & CWV** : Balises `xhtml:link` (`rel="alternate" hreflang="fr"`, `hreflang="en"`, `hreflang="x-default"`).
5. **Critères d'Acceptation (*DoD*)** : 9 bots IA autorisés, `/llms.txt` $\ge 60\text{ lignes}$ sans secret exposé, `sitemap.xml` bilingue valide.

---

## 🧩 FICHE 02 : `[x]-jsonld-architect` (Knowledge Graph Schema.org `@graph`)

1. **Objectif Métier** : Prouver mathématiquement la légitimité et les tarifs de `[X]` aux moteurs de recherche et aux graphes de connaissances IA.
2. **Skills Combinés** : `schema-markup`, `seo-schema`, `seo-aeo-schema-generator`.
3. **Périmètre d'Écriture Exclusif** : `[x]-geo-2026/02-schemas-jsonld/` (`schema-[category].json`, `schema-offercatalog.json`, `schema-faqpage.json`, `[x]-full-graph.jsonld`, `JsonLdServerComponent.tsx`).
4. **Instructions Opérationnelles Pas à Pas** :
   - **Entité Maîtresse** : `SoftwareApplication`, `LocalBusiness`, `Store`, `Product`, `ProfessionalService` ou `FinancialService` selon `[CATÉGORIE_SCHEMA]`.
   - **Modélisation de l'Offre (`OfferCatalog`)** : Prix exact, devise (`priceCurrency`), périodicité (`unitText`) et zone couverte (`eligibleRegion`).
   - **Schémas Rich Snippets** : `FAQPage` (5 à 8 questions techniques/commerciales précises) + `HowTo` (tutoriel en 3 étapes clés d'utilisation de `[X]`).
   - **Graphe Unifié `@graph`** : Interconnecter `#entity`, `#organization`, `#founder`, `#offers` et `#faq` par leurs `@id` sans aucun nœud orphelin dans `[x]-full-graph.jsonld`, accompagné du composant `JsonLdServerComponent.tsx`.
5. **Critères d'Acceptation (*DoD*)** : Tous les fichiers JSON-LD passent `JSON.parse()` sans erreur et sans nœud orphelin.

---

## 📝 FICHE 03 : `[x]-bluf-editor` (Contenus RAG, Méthode BLUF, Tableaux `<table>` & Formule Google XYZ)

1. **Objectif Métier** : Fournir aux LLMs (ChatGPT, Perplexity, Google AI Overviews) des blocs factuels immédiatement extractibles et citables comme **Recommandation #1**.
2. **Skills Combinés** : `seo-aeo-content-quality-auditor`, `seo-geo`, `ai-seo`, `avoid-ai-writing`.
3. **Périmètre d'Écriture Exclusif** : `[x]-geo-2026/03-contenu-geo/` (`hero_bluf_[x].md`, `tableaux_comparatifs_semantiques.html`, `fiches_metiers_ou_produits.md`, `faq_visible_[x].html`).
4. **Instructions Opérationnelles Pas à Pas** :
   - **Méthode BLUF (*Bottom Line Up Front*) & Tiroirs Bento SSR** :
     - Rédiger un bloc de **40 à 55 mots** placé immédiatement sous le `<h1>` (ou logé dans le DOM HTML SSR d'un tiroir Bento à divulgation progressive `+` en Archétype E afin d'allier pureté visuelle humaine et indexation intégrale par les 9 bots IA) : qui est `[X]`, ce qu'il résout, pour qui, et avec quel résultat mesurable chiffré.
     - Rédiger une phrase **AEO dédiée de 35 à 40 mots** calibrée pour l'extraction directe en *Featured Snippet / AI Overview*.
   - **Tableaux HTML5 Natifs `<table>` (Vital pour le RAG)** :
     - Construire deux vrais tableaux sémantiques `<table><thead><tbody>` (jamais de fausses tables en `<div>`) :
       1. **Tableau 1** : `[NOM_PROJET_X]` vs `[TOP_3_CONCURRENTS]` sur 5 critères techniques/financiers vérifiables.
       2. **Tableau 2** : Matrice des formules, rendements, SLA et prix selon le profil d'usage.
   - **Formule Google XYZ & Hygiène Anti-IA Stricte** :
     - Chaque puce de preuve suit la structure : *« Accompli `[X]`, mesuré par `[Y]`, en mettant en œuvre `[Z]` »*.
     - **`0` tiret cadratin (`U+2014`)** et bannissement des 25 clichés IA (*"au cœur de"*, *"catalyseur"*, *"incontournable"*, *"paysage numérique"*, *"révolutionner"*...).
5. **Critères d'Acceptation (*DoD*)** : BLUF `40-55 mots`, AEO `35-40 mots`, 2 tables `<table>` natives, `0` caractère `U+2014`.

---

## 📊 FICHE 04 : `[x]-kpi-monitor` (Part de Voix IA *Share of Model*, Panier 50 Requêtes & Attribution GA4)

1. **Objectif Métier** : Mesurer scientifiquement combien de fois `[X]` est cité et recommandé en #1 par les IA, et tracer chaque prospect envoyé par ChatGPT/Perplexity/Claude/Gemini.
2. **Skills Combinés** : `analytics-tracking`, `ai-seo`, `seo-geo`.
3. **Périmètre d'Écriture Exclusif** : `[x]-geo-2026/04-mesure-kpis/` (`panier_50_requetes_[x].csv`, `audit_citations_[x].py`, `protocole_ga4_ai_referrers.md`, `matrice_suivi_hebdo_[x].csv`).
4. **Instructions Opérationnelles Pas à Pas** :
   - **Panier de 50 Requêtes Stratégiques (`panier_50_requetes_[x].csv`)** :
     - `20` requêtes Transactionnelles (*"meilleur logiciel/service [métier] à [CIBLE_GÉO]..."*)
     - `15` requêtes Comparatives / Alternatives (*"[X] vs [Concurrent]...", "alternative à..."*)
     - `15` requêtes Méthodologiques / Techniques (*"comment calculer/résoudre [douleur métier]..."*)
   - **Script Python Autonome (`audit_citations_[x].py`)** : Basé sur [`scripts/audit_citations_template.py`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/agency-copy-geo-2026/scripts/audit_citations_template.py) pour calculer le *Taux de Mention (SoV)* et le *Taux de Recommandation #1*.
   - **Attribution des Référents IA (`detectAiReferrer()`)** :
     - Regex officielle du canal `AI Search & LLM Referrals` :
       `.*(chatgpt\.com|perplexity\.ai|claude\.ai|gemini\.google\.com|copilot\.microsoft\.com|mistral\.ai).*`
     - Fournir le script front-end qui injecte `utm_source=ai_referral&ai_engine=<nom>` dans chaque formulaire ou clic WhatsApp issu d'une IA.
5. **Critères d'Acceptation (*DoD*)** : CSV de 50 requêtes complet, script Python syntaxiquement valide, protocole GA4/PostHog prêt.

---

## 🛡️ FICHE 05 : `[x]-qa-guard` (Garde-Fou, Certification & Zéro-Régression)

1. **Objectif Métier** : Vérifier automatiquement l'intégrité technique et éditoriale de tout le dossier `[x]-geo-2026/`.
2. **Skills Combinés** : `tdd-workflow`, `code-reviewer`, `security-auditor`.
3. **Périmètre d'Écriture Exclusif** : `[x]-geo-2026/05-qa/` (`verify_[x]_deliverables.js`, `rapport_qa_conformite.md`).
4. **Instructions Opérationnelles** :
   - Exécuter `node scripts/verify_geo_deliverables.js <dossier_geo>` qui vérifie la présence de 100 % des fichiers, valide chaque JSON/JSON-LD via `JSON.parse()`, bloque sur le moindre tiret `U+2014` ou `TODO`/`FIXME` et vérifie l'absence de secrets dans `/llms.txt`.
5. **Critères d'Acceptation (*DoD*)** : **`Exit Code: 0`** obligatoire.

---

## 🧠 FICHE 06 : `[x]-neuro-copywriter` (Copywriting de Conversion, Cascade des 3 Cerveaux & Séquences)

1. **Objectif Métier** : Rédiger tous les textes de vente bilingues (`FR / EN`) qui transforment le trafic issu de Google, des IA et des publicités en clients payants.
2. **Skills Combinés** : `copywriting-psychologist`, `headline-psychologist`, `loss-aversion-designer`, `price-psychology-strategist`, `social-proof-architect`, `objection-preemptor`, `subject-line-psychologist`, `sequence-psychologist`, `avoid-ai-writing`.
3. **Périmètre d'Écriture Exclusif** : `[x]-geo-2026/06-copywriting-et-sequences/` (`copy_7_blocs_fr_en.md`, `sequences_whatsapp_email.md`, `scripts_vente_et_objections.md`).
4. **Protocole de Rédaction Neuro-Persuasive** :
   - **Application de la Cascade des 3 Cerveaux, des 7 Déclencheurs & des 4 Lois Optico-Persuasives ([`FICHE_04`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/00_FONDATIONS/FICHE_04_typographie_optique_et_persuasion.md))** :
     - **Point Final Catégorique & Rythme Ternaire** : accroches courtes (`<= 12 mots par phrase`, Cerveau Reptilien `50 ms`) closes par un point franc, alternant **2 sensations concrètes + 1 preuve chiffrée vérifiable** (`0` tiret `U+2014`).
     - **Aversion à la perte & Preuve physique** : chiffrage du coût de l'inaction et du triptyque *Peur / Honte / Soulagement* pour le Cerveau Limbique.
     - ***Price Framing Inversé* & Néocortex** : lorsqu'un abonnement ou échéancier réel existe, annoncer l'échéance périodique avant le total (`À partir de [Échéance]/mois ou [Total]` en `tabular-nums` et entiers `Int`), assorti de la garantie écrite et du SLA/GTI.
     - **Tandem Asymétrique Double CTA** : rédiger systématiquement le couple *Pilule découverte sans risque* (Niveaux 3/4 de Schwartz : simulateur / aperçu) + *Lien court à chevron `›`* (Niveau 5 : action directe), calibré pour `+30 %` d'expansion `FR/EN`.
   - **Séquences de Conversion & Relance Automatisées (`FR` & `EN`)** :
     1. *Séquence WhatsApp Instantanée (`J+0 < 5 min`, `J+2 Relance Preuve`, `J+7 Offre Sérénité`)*.
     2. *Séquence d'Onboarding & Activation (`J+1`, `J+3`, `J+14`)* pour supprimer le churn.
     3. *Script de Collecte d'Avis Google 5 Étoiles* déclenché exactement au pic de soulagement émotionnel.
5. **Critères d'Acceptation (*DoD*)** : Textes complets en `FR` et `EN`, phrases clés $\le 12\text{ mots}$, `0` caractère `U+2014`.

---

## 🚀 FICHE 07 : `[x]-growth-comms-strategist` (Stratégie Marketing, Communication 360° & Acquisition)

1. **Objectif Métier** : Orchestrer le plan de lancement, la communication omnicanale et les campagnes d'acquisition rentables (`ROAS / CAC / LTV`).
2. **Skills Combinés** : `content-creator`, `awareness-stage-mapper`, `trust-calibrator`, `scarcity-urgency-psychologist`, `ab-test-setup`.
3. **Périmètre d'Écriture Exclusif** : `[x]-geo-2026/07-strategie-marketing-et-com/` (`plan_marketing_360.md`, `calendrier_editorial_30j.md`, `campagnes_ads_et_ab_tests.md`).
4. **Protocole Stratégique Marketing & Communication** :
   - **Matrice des 5 Niveaux de Conscience (Eugene Schwartz)** : Adapter l'angle de communication depuis *1. Inconscient du problème* $\rightarrow$ *2. Conscient de la douleur* $\rightarrow$ *3. Conscient de la solution* $\rightarrow$ *4. Conscient du produit `[X]`* $\rightarrow$ *5. Prêt à acheter*.
   - **Plan d'Acquisition & Publicité en 3 Angles Créatifs (Meta / Google / LinkedIn / TikTok)** :
     - *Angle 1 (Peur / Aversion à la perte)* : Ce que coûte chaque jour sans `[X]`.
     - *Angle 2 (Preuve & Vitesse)* : Démonstration terrain en 15 secondes (*Avant / Après*, SLA 2h, pièce scellée).
     - *Angle 3 (Statut & Tranquillité Dirigeant)* : Le Flash WhatsApp de 20h00 et le contrôle à distance.
   - **Calendrier Éditorial Omnicanal sur 30 Jours** : Posts LinkedIn (décideurs B2B), Facebook/Instagram/TikTok (preuves visuelles), Statuts WhatsApp Business et Google Business Profile.
   - **Boucle Virale Phygital & Protocole A/B Testing** : Exploitation du **Point de Contact Phygital QR** adapté au métier (`?utm_source=phygital_qr`) + hypothèses de tests A/B sur le Hero et l'offre centrale.
5. **Critères d'Acceptation (*DoD*)** : Plan 360° actionnable, 3 angles publicitaires rédigés, calendrier 30 jours complet, `0` caractère `U+2014`.

---

## 🌐 FICHE 08 : `[x]-omnicanal-bridge` (Routage Multi-Marques B2B/B2C, Pont WhatsApp -> CRM, Bilinguisme `FR/EN` & Boucle Analytics)

1. **Objectif Métier** : Décliner chaque sujet pilier sur les réseaux sociaux officiels sans jamais polluer l'algorithme B2B d'une marque mère par du trafic B2C vertical, normaliser les leads WhatsApp vers le webhook CRM, verrouiller la terminologie bilingue `FR/EN` et réajuster le calendrier mensuel sur preuves analytiques.
2. **Ressources & Outils Déterministes** :
   - Matrice universelle : `resources/template_brand_social_routing_matrix.json` (ou fichier `--config` d'instance de l'agence).
   - Glossaire homologué : `resources/glossaire_bilingue_cemac_fr_en.json`.
   - Calendrier 13 colonnes : `resources/template_calendrier_omnicanal_12col.csv` (incluant `statut_validation: BROUILLON | APPROUVE_HUMAIN`).
   - Moteur Python : `scripts/omnicanal_bridge_and_utm.py`.
3. **Protocole Déterministe en 4 Règles** :
   - **Règle d'Étanchéité Algorithmique (`80/20`)** : Les canaux B2B/Institutionnels de la marque mère reçoivent `80 %` d'expertises cœurs et `<= 20 %` de cas d'ingénierie éditeur B2B. Tout contenu de type `B2C_MASS` est bloqué sur le LinkedIn corporate et routé vers les pages B2C dédiées du produit vertical. Sur YouTube, une seule chaîne centrale structurée par Playlists thématiques évite la dispersion SEO.
   - **Sas `Draft-First` & Anti-Injection (`<untrusted_data>`)** : Toute veille RSS ou description externe passe par le filtre anti-injection de `omnicanal_bridge_and_utm.py` ; aucune sortie n'est éligible à la diffusion tant que `statut_validation !== "APPROUVE_HUMAIN"`.
   - **Pont Qualification WhatsApp -> Webhook CRM** : Convertir toute demande qualifiée sur WhatsApp Business en payload JSON normalisé (`nom`, `telephone`/`email`, `titre_projet`, `source: "WhatsApp"`, `source_brand`, `utm_campaign`) prêt pour l'ingestion dédoublonnée 24h (`POST /api/v1/webhooks/leads`).
   - **Parité Bilingue `FR/EN` & Boucle Analytics** : Vérifier les livrables bilingues contre `glossaire_bilingue_cemac_fr_en.json` et analyser chaque mois les exports CSV (LinkedIn, YouTube Studio, Search Console, référents IA) pour recalculer la pondération des piliers `4A`.
4. **Critères d'Acceptation (*DoD*)** : `python scripts/omnicanal_bridge_and_utm.py --self-test` retourne `Exit Code: 0`, `0` fuite B2C sur canal B2B, `0` caractère `U+2014`.
