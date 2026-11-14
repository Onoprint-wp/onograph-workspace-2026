---
name: web-qa-auditor
description: Orchestrateur QA & Auto-Correction v2.1 pour Sites Web Vitrines, Landing Pages et Sites avec Back-Office Bidirectionnel (/admin). Déploie 10 Fiches de Mission (1 Lead + 6 Sous-Agents d'Audit + 3 Correcteurs Cloisonnés), valide la Cascade des 3 Cerveaux & les 7 Déclencheurs Neurocognitifs (<= 12 mots/phrase), la Passerelle JSON Bidirectionnelle (Pré-Diagnostic -> Inbox ET CMS /admin -> Vitrine), le filtre unslop + MotionSites 60fps, le Bilinguisme i18n FR/EN (+30%), le Thème Zero-FOUC Dark/Light, l'indexation GEO IA (agents.txt), la purge (diff === 0) et impose un STOP GATE humain.
---

# 🌐 `/web-qa-auditor` (v2.1) - Orchestrateur QA & Auto-Correction pour Sites Web & Landing Pages (`01_SITES_WEB/`)

Ce skill constitue le **Temps 4A (`T4A`)** de la chaîne chronologique et déploie **10 Fiches de Mission complètes** (`1 Agent Principal` + `6 Sous-Agents d'Audit en lecture seule` + `3 Sous-Agents Correcteurs à périmètre exclusif`).

---

## 👑 Agent Principal - Lead QA & Orchestrateur Web (v2.1)

1. **Objectif Métier** : Vérifier mathématiquement l'équation du Chapitre 4 du Livre Blanc ($\text{Conversion} = \frac{\text{Désir} + \text{Confiance}}{\text{Friction} + \text{Doute}}$) et garantir `100 % PASS` sur les 6 piliers avec une base purgée (`diff === 0`).
2. **Skills Combinés** : `/teamwork`, `/goal`, `/browser`, `testing-qa`, `webapp-testing`, `playwright-skill`.
3. **Phase 0 - Sonde Automatique (`universal_web_probe.js`) & Empreinte `fingerprintBefore`** :
   - Lire `.agents/teamwork/HANDOFF.md` et exécuter `node scripts/universal_web_probe.js <chemin_projet>`.
   - Activer le **Mode Sandbox `[TEST_QA]`**.
4. **Phase 1 - Lancement Parallèle des 6 Sous-Agents d'Audit (SA1 à SA6 - Lecture Seule)**.
5. **Phase 2 - Correction Sans Collision (3 Correcteurs Cloisonnés : `HTML`, `CSS/Tokens`, `JS/Admin`)** avec commits chirurgicaux `git add <f1> <f2>`.
6. **Phase 3 - Purge Chirurgicale (`diff === 0`), Rapport Final & `STOP GATE`**.

---

## 🔍 PHASE 1 - FICHES DE MISSION DES 6 SOUS-AGENTS D'AUDIT (LECTURE SEULE)

### 🧠 Sous-Agent 1 (SA1) - Spécialiste Cascade des 3 Cerveaux, 7 Blocs, 7 Déclencheurs (`<= 12 mots`) & Pré-Diagnostic

1. **Objectif Métier** : Maximiser le numérateur ($\text{Désir} + \text{Confiance}$) et réduire à zéro le dénominateur ($\text{Friction} + \text{Doute}$).
2. **Skills Combinés** : `page-cro`, `headline-psychologist`, `loss-aversion-designer`, `price-psychology-strategist`, `social-proof-architect`, `objection-preemptor`.
3. **Périmètre d'Inspection** : `index.html`, `locales/fr.json`, `locales/en.json` ([`MATRICE_NEUROSCIENCES_ET_CDC.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/MATRICE_NEUROSCIENCES_ET_CDC.md)).
4. **Protocole de Vérification Détaillé** :
   - **Cascade des 3 Cerveaux** : *Reptilien (`50ms` : contraste + alerte + WhatsApp)* $\rightarrow$ *Limbique (Peur/Honte/Soulagement + Preuve locale)* $\rightarrow$ *Néocortex (SLA 2h écrit + Garantie + Facture)*.
   - **Les 7 Blocs & Les 7 Déclencheurs Neurocognitifs** :
     1. Aversion à la perte chiffrée, 2. Ancrage tarifaire, 3. Loi de Hick ($\le 3$ offres avec badge `Recommandé`), 4. Balayage en F, 5. Soulagement post-formulaire + boucle d'avis Google, 6. Preuve mimétique locale + preuve physique anti-méfiance (*pièce scellée*), **7. Fluidité Cognitive (phrases d'accroche $\le 12\text{ mots}$)**.
   - **Outil de Pré-Diagnostic / Configurateur de Devis Interactif** fonctionnel.
5. **Critères d'Acceptation (*DoD*)** : `7/7` blocs, `7/7` déclencheurs, accroches $\le 12\text{ mots}$.

---

### 🔍 Sous-Agent 2 (SA2) - Spécialiste SEO, Schema.org, GEO IA (`agents.txt`), Support Phygital QR & Passerelle JSON Bidirectionnelle (`/admin`)

1. **Objectif Métier** : Valider l'indexation Google/IA et le couplage bidirectionnel entre la vitrine et l'Atelier du Patron (`/admin`).
2. **Skills Combinés** : `/browser`, `seo-audit`, `schema-markup`, `geo-fundamentals`, `playwright-skill`.
3. **Périmètre d'Inspection** : `<head>`, `agents.txt`, `llms.txt`, `assets/qr/`, `script.js` et `/admin` ([`CONTRAT_DONNEES_FRONT_BACK.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/CONTRAT_DONNEES_FRONT_BACK.md)).
4. **Protocole de Vérification Détaillé** :
   - **SEO, `hreflang` & GEO IA** : Unicité `<h1>`, `<title>`, `<meta description>`, `hreflang="fr"` / `"en"`, OpenGraph WhatsApp, JSON-LD (`LocalBusiness` / `Organization` + `FAQPage`) et présence de **`agents.txt`** / **`llms.txt`**.
   - **Test E2E de la Passerelle JSON Bidirectionnelle** :
     1. *Flux Montant* : Soumettre un pré-diagnostic `[TEST_QA]` $\rightarrow$ vérifier sa réception dans l'Inbox `/admin`.
     2. *Flux Descendant (CMS Léger)* : Modifier `tarifs_phares`, `disponibilite_active` ou `bandeau_alerte` dans `/admin` $\rightarrow$ vérifier la mise à jour immédiate sur la vitrine publique sans toucher au HTML.
   - **Point de Contact Phygital QR** : Vérifier la présence des QR SVG monochromes (`?utm_source=phygital_qr`) lorsque prévus au cahier des charges.
5. **Critères d'Acceptation (*DoD*)** : Flux Montant + Flux Descendant validés, `agents.txt` présent.

---

### 📱 Sous-Agent 3 (SA3) - Socle UI (`unslop` + `MotionSites 60fps`), `Zero-FOUC Dark/Light`, Tactile (`44px`) & Élasticité `i18n (+30 %)`

1. **Objectif Métier** : Garantir un design sans cliché IA, fluide à `60 fps`, bilingue `FR/EN` sans débordement et doté d'un Dark/Light Mode sans flash blanc.
2. **Skills Combinés** : `/browser`, `mobile-design`, `wcag-audit-patterns`, `ui-tokens`, `design-spells`.
3. **Périmètre d'Inspection** : `style.css`, `tokens.json`, `.stitch/designs/` sur `1920x1080`, `768x1024` et `375x667`.
4. **Protocole de Vérification Détaillé** :
   - **Filtre `unslop` & Chorégraphie `MotionSites`** : Grille *Bento*, chiffres en `tabular-nums`, animations GPU (`transform`/`opacity`) et support `prefers-reduced-motion`.
   - **Test `Zero-FOUC Dark / Light Mode`** : Vérifier le script synchrone dans `<head>`, l'élévation par luminance en mode sombre et les contrastes WCAG AA $\ge 4.5:1$ dans les deux thèmes.
   - **Test Bilingue `FR / EN (+30 %)` sur Mobile `375px`** : Basculer entre `FR` et `EN` $\rightarrow$ vérifier `0` scroll horizontal, `0` troncature et cibles dans la *Thumb Zone* $\ge 44\times44\text{ px}$.
5. **Critères d'Acceptation (*DoD*)** : `0` scroll horizontal en `375px` (FR/EN & Light/Dark), cibles $\ge 44\times44\text{ px}$.

---

### ⚡ Sous-Agent 4 (SA4) - Socle Vitesse (`< 500 ms`), Santé Technique & Anti-XSS
- Chargement `< 500 ms`, `0` erreur console JS, `0` ressource `404`, neutralisation XSS sur le pré-diagnostic et `0` secret exposé.

### 📊 Sous-Agent 5 (SA5) - Socle Analytics, Plan de Marquage & Attribution Phygital QR
- Événements `click_whatsapp`, `click_call`, `submit_diagnostic` sans doublon + conservation de `?utm_source=phygital_qr`.

### ⚖️ Sous-Agent 6 (SA6) - Socle Conformité 6 CDC (`CCTP`, `CCAG`, `CCSE`, `CCÉditorial`, `CCGraphique`, `CCTMA`) & `0` Tiret IA (`U+2014`)
- Vérification de `0` caractère `U+2014`, `0` mot banni, affichage du SLA/GTI (`< 2h / < 4h`), Mentions Légales, Politique de Confidentialité et consentement RGPD / Loi 2024/017.

---

## 🛠️ PHASE 2 - LES 3 SOUS-AGENTS CORRECTEURS CLOISONNÉS (`git add <f1> <f2>`)
- **✍️ Correcteur A (`HTML / agents.txt`)** : `index.html`, pages légales, `agents.txt`, `llms.txt`, `sitemap.xml`.
- **🎨 Correcteur B (`CSS / Tokens`)** : `style.css`, `tokens.json` (`unslop`, `MotionSites`, `Dark/Light`, `375px`).
- **⚙️ Correcteur C (`JS / i18n / Admin`)** : `script.js`, `locales/fr.json`, `locales/en.json` et `/admin` (Flux Montant + Flux Descendant CMS + `purgeTest`).
