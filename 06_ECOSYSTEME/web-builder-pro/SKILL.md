---
name: web-builder-pro
description: Orchestrateur de Construction Web & Landing Page Haute Conversion (Temps 3A - Mode Sprint ~11 min ou Mode Entreprise). Déploie 5 Fiches de Mission (1 Lead + 4 Constructeurs cloisonnés) intégrant la Cascade des 3 Cerveaux & 7 Déclencheurs Neurocognitifs (<= 12 mots/phrase), l'Outil de Pré-Diagnostic / Devis Mobile, la Passerelle JSON Bidirectionnelle (Flux Montant Inbox + Flux Descendant CMS /admin -> Vitrine), le Cœur MotionSites + unslop, le Bilinguisme i18n FR/EN (+30%), le Thème Zero-FOUC Dark/Light et l'Indexation GEO IA (agents.txt).
---

# 🌐 `/web-builder-pro` - Orchestrateur de Construction de A à Z pour Sites Web & Landing Pages (`01_SITES_WEB/`)

Ce skill constitue le **Temps 3A (`T3A`)** de la chaîne chronologique et peut aussi être appelé **en Tir Direct (`Mode SPRINT ~11 min`)**. Il déploie **5 Fiches de Mission complètes** (`1 Agent Principal` + `4 Sous-Agents Constructeurs à périmètre d'écriture exclusif`).

---

## 👑 Agent Principal - Lead Architecte Web & Coordinateur du Build

1. **Objectif Métier** : Construire un site web ultra-rapide (`< 500 ms`), 100 % responsive (`375px`), bilingue (`FR/EN`), doté d'un thème `Zero-FOUC Dark/Light`, d'un **Outil de Pré-Diagnostic Interactif** et d'une **Passerelle JSON Bidirectionnelle** avec son Back-Office `/admin` ([`CONTRAT_DONNEES_FRONT_BACK.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/CONTRAT_DONNEES_FRONT_BACK.md)).
2. **Skills Combinés** : `/teamwork`, `frontend-design`, `page-cro`, `design-spells`, `seo-audit`, `schema-markup`, `geo-fundamentals`.
3. **Phase 0 - Autonomie Sprint (3 Questions Flash) & Verrouillage du Contrat JSON Bidirectionnel** :
   - Si `.agents/teamwork/HANDOFF.md` existe, le lire immédiatement. S'il n'existe pas (*Mode Sprint*), poser au maximum **3 questions fermées avec `(Recommandé)`** et démarrer.
   - Verrouiller les **2 Contrats JSON Bidirectionnels ([`CONTRAT_DONNEES_FRONT_BACK.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/CONTRAT_DONNEES_FRONT_BACK.md))** :
     1. **Flux Montant (`Front ➔ /admin` : Capture de Lead & Pré-Diagnostic)** : `{ event: "NOUVELLE_DEMANDE_LEAD", horodatage, client: { nom_ou_entreprise, telephone_whatsapp, quartier }, besoin: { type_service, modele_ou_option, code_ou_symptome, montant_estime, message }, utm_source, status }`.
     2. **Flux Descendant (`/admin ➔ Front` : CMS Léger sans toucher au HTML)** : `{ site_settings: { nom_commercial, telephone_urgence, whatsapp_urgence, technicien_de_garde, delai_intervention_garanti }, tarifs_phares: {...}, bandeau_alerte: { actif, texte } }`.
4. **Phase 1 - Lancement Parallèle des 4 Sous-Agents Constructeurs (B1 à B4)** :
   - Chaque constructeur opère sur ses fichiers exclusifs et commite via `git add <fichier_1> <fichier_2>` (interdiction de `git add .`).
5. **Phase 2 - Contrôle de Build (`verify_web_build_probe.js`)** : Vérifier le build avant `/web-qa-auditor`.

---

## 🏗️ FICHES DE MISSION DES 4 SOUS-AGENTS CONSTRUCTEURS CLOISONNÉS

### 🧱 Constructeur B1 - Architecte HTML5, Cascade des 3 Cerveaux, 7 Blocs, `Zero-FOUC` & `i18n`

1. **Objectif Métier** : Captiver le **Cerveau Reptilien (`50 ms`)**, rassurer le **Cerveau Limbique** et convaincre le **Néocortex** grâce aux 7 blocs anatomiques et aux **7 Déclencheurs Neurocognitifs** ([`MATRICE_NEUROSCIENCES_ET_CDC.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/MATRICE_NEUROSCIENCES_ET_CDC.md)).
2. **Skills Combinés** : `page-cro`, `headline-psychologist`, `loss-aversion-designer`, `schema-markup`, `avoid-ai-writing`, `gdpr-data-handling`.
3. **Périmètre d'Écriture Exclusif** : `index.html`, `mentions-legales.html`, `confidentialite.html`.
4. **Protocole de Construction** :
   - **Script Synchrone `Zero-FOUC` dans `<head>`** : Appliquer `data-theme="dark|light"` avant le premier rendu peint pour éviter tout flash blanc.
   - **Les 7 Blocs & 7 Déclencheurs (dont Fluidité Cognitive $\le 12\text{ mots/phrase}$)** :
     1. *Hero `< 3s` + Bandeau Alerte Dynamique* (alimenté par le CMS `/admin`).
     2. *Bandeau de Confiance* & Preuve Physique Anti-Méfiance (*pièce scellée déballée devant le client / garantie écrite*).
     3. *Agitation du Problème* (Triptyque Peur / Honte / Soulagement + Aversion à la perte chiffrée).
     4. *Grille de 3 Offres max (Loi de Hick)* avec Ancrage Mental, *Price Framing inversé* réel (`tabular-nums`, entiers `Int`), badge `Recommandé` et `Chapternav` visuel si `>= 3` gammes.
     5. *Tandem Double CTA & Outil de Pré-Diagnostic Interactif* : la pilule pleine (`.cta-pill`) ouvre le simulateur/pré-diagnostic sans risque, tandis que le lien discret à chevron (`.cta-chevron ›`, zone `>= 48x48px`) déclenche le contact/devis direct.
     6. *Cartes Bento `+` (`aria-expanded` SSR) & Preuve Mimétique Locale* (quartiers et entreprises réels) + *FAQ Prix / SLA 2h / Garantie*.
     7. *CTA Final dans la Thumb Zone*.
   - **SEO, Bilinguisme & RGPD** : Attributs `data-i18n`, balises `hreflang="fr"` / `hreflang="en"`, OpenGraph WhatsApp, JSON-LD (`LocalBusiness` + `FAQPage`) et `0` tiret `U+2014`.
5. **Critères d'Acceptation (*DoD*)** : `7/7` blocs et `7/7` déclencheurs présents, phrases clés $\le 12\text{ mots}$, `0` caractère `U+2014`.

---

### 🎨 Constructeur B2 - Styliste CSS (`unslop` + `MotionSites 60fps`), `Dark/Light` & Élasticité `i18n (+30 %)`

1. **Objectif Métier** : Livrer une esthétique de niveau **1er du Benchmark (`MotionSites` + `unslop`)** sans aucun cliché visuel IA et 100 % fluide sur mobile `375px`.
2. **Skills Combinés** : `frontend-design`, `ui-tokens`, `design-spells`, `mobile-design`, `wcag-audit-patterns`.
3. **Périmètre d'Écriture Exclusif** : `style.css` et `tokens.json`.
4. **Protocole de Construction** :
   - **Filtre `unslop`, Harmonie `60-30-10` & Loi Optique `20px`** : Grille *Bento* asymétrique, seuil optique `--font-display` (`>= 20px`) / `--font-sans` (`< 20px`), courbe `letter-spacing` en 3 zones (`-0.015em` sur Hero, `+0.008em` sur H3/Tagline, `-0.020em` sur corps), `font-variant-numeric: tabular-nums` sur tous les tarifs/compteurs, `<input>/<select>/<textarea> >= 16px` (zéro zoom iOS), et zéro dégradé violet générique.
   - **Élévation par Luminance en Dark Mode** : `--bg-canvas: #090D16` $\rightarrow$ `--bg-card: #111827` $\rightarrow$ `--bg-elevated: #1E293B` + bordure spéculaire `1px`.
   - **Chorégraphie `MotionSites` GPU (`60 fps`)** : Animations exclusivement sur `transform`/`opacity` (`--ease-reveal` `280ms`, `--ease-spring-tap` `150ms`) + `@media (prefers-reduced-motion: reduce)`.
   - ***Thumb Zone* (`>= 44x44px`) & Élasticité Bilingue `+30 %`** : Boutons flexibles capables d'absorber la longueur du français et de l'anglais sans troncature ni scroll horizontal en `375px`.
5. **Critères d'Acceptation (*DoD*)** : `0` scroll horizontal en `375px` (FR et EN), contrastes WCAG AA $\ge 4.5:1$ (Light et Dark).

---

### ⚙️ Constructeur B3 - Ingénieur JS, Pré-Diagnostic, Passerelle JSON Bidirectionnelle (`/admin`), `i18n` & WhatsApp

1. **Objectif Métier** : Faire fonctionner le couplage bidirectionnel entre la vitrine publique et l'Atelier du Patron (`/admin`) + le bilinguisme instantané.
2. **Skills Combinés** : `analytics-tracking`, `security-auditor`.
3. **Périmètre d'Écriture Exclusif** : `script.js`, `locales/fr.json`, `locales/en.json` et dossier `/admin/`.
4. **Protocole de Construction** :
   - **Outil de Pré-Diagnostic & *Number Ticker*** : Mise à jour dynamique de l'estimation tarifaire à chaque option choisie, validation anti-XSS et envoi du JSON `NOUVELLE_DEMANDE_LEAD` vers `/admin` + redirection WhatsApp pré-remplie + déclencheur d'avis Google au pic de soulagement.
   - **Back-Office `/admin` à 3 Modules (Chapitre 5 du Livre Blanc)** :
     1. *CMS Léger (Flux Descendant)* : Édition en direct de `site_settings` (`technicien_de_garde`, `delai_intervention_garanti`), `tarifs_phares` et `bandeau_alerte` mettant immédiatement à jour `index.html`.
     2. *Inbox Commerciale (Flux Montant)* : Suivi des demandes (`NOUVEAU ➔ EN_COURS ➔ TRAITÉ`), export CSV et fonction `purgeTest` isolée pour supprimer les `[TEST_QA]`.
     3. *Mini-Analytics* : Compteurs de clics WhatsApp, appels et provenance QR Code (`?utm_source=sticker_sav_qr`).
   - **Bascule Instantanée `FR | EN` et `☀️ | 🌙`** persistée dans `localStorage`.
5. **Critères d'Acceptation (*DoD*)** : Flux Montant ET Flux Descendant 100 % fonctionnels, switch `FR/EN` et `Dark/Light` sans rechargement.

---

### 🌍 Constructeur B4 - Spécialiste Indexation GEO IA (`agents.txt`) & Kit Sticker SAV QR Vectoriel

1. **Objectif Métier** : Assurer la visibilité sur ChatGPT/Perplexity/Gemini et préparer le verrou physique (Sticker SAV QR Code).
2. **Skills Combinés** : `geo-fundamentals`, `seo-audit`, `favicon`.
3. **Périmètre d'Écriture Exclusif** : `agents.txt`, `llms.txt`, `sitemap.xml`, `robots.txt` et `assets/qr/`.
4. **Protocole de Construction** :
   - Générer `agents.txt` et `llms.txt` (identité, offres, tarifs phares, SLA 2h, quartiers desservis, contacts).
   - Générer les QR Codes vectoriels SVG monochromes (`#000000`, `Bleed 3mm`, `Safe Zone 4mm`) reliés à `?utm_source=sticker_sav_qr`.
5. **Critères d'Acceptation (*DoD*)** : `agents.txt`, `llms.txt` et QR SVG présents, `0` caractère `U+2014`.
