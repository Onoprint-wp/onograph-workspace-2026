# 📋 CONTRAT PONT INTER-AGENTS (`HANDOFF.md` <= 150 lignes)

> **Règle d'Or** : Source de vérité unique transmise à `/agency-design-system` (`T2`), aux Builders (`T3`), aux Auditeurs QA (`T4`) et à `/agency-livrables-pro` (`T5`). Maximum **150 lignes** et **`0` tiret `U+2014`**.

## 1. Identité, Équation Fondatrice & Calibrage
- **Nom du Projet & Client** : `[NOM_PROJET]`
- **Cas & Équation Directrice** :
  - `[CAS_1_SITE_WEB]` : $\text{Conversion} = (\text{Désir} + \text{Confiance}) / (\text{Friction} + \text{Doute})$
  - `[CAS_2_SAAS_POS | CAS_3_APP_MOBILE]` : $\text{Logiciel} = \text{Acteurs} + \text{Entités} + \text{États} + \text{Règles}$
- **Taille & Mode** : `[S | M | L]` - `[Mode SPRINT ~11 min | Mode ENTREPRISE 360°]`
- **Langues (`i18n`) & Thèmes** : `FR + EN (Élasticité +30%)` | `Zero-FOUC Light + Dark OLED + Sun Mode`

## 2. PESTEL Physique/Électrique, Océan Bleu & 7 Verbatims (Triptyque Émotionnel)
- **Contraintes Terrain (Climat/Tension/3G) -> Parades** : `[Ex: Humidité/Baisse tension -> Upsell onduleur + Mode Offline]`
- **Grille Océan Bleu (ERRC)** : *Éliminer* `[...]` | *Réduire* `[...]` | *Renforcer* `[...]` | *Créer* `[...]`
- **Triptyque Émotionnel & Preuve Physique Anti-Méfiance** :
  - *Peur* : `[...]` | *Honte* : `[...]` | *Soulagement* : `[...]`
  - *Preuve Physique Terrain* : `[Ex: Démonstration vérifiable, livrable scellé ou support Phygital QR adapté au métier]`

## 3. Cascade des 3 Cerveaux, 7 Déclencheurs (`<= 12 mots`) & Anti-Sabotage Employé
- **1. Reptilien (`50ms`)** : `[Contraste + Bandeau Alerte + WhatsApp Thumb Zone]`
- **2. Limbique** : `[Aversion à la perte chiffrée + Preuve mimétique locale]`
- **3. Néocortex** : `[SLA/GTI écrit + Garantie + Facture officielle]`
- **Fluidité Cognitive** : Phrases d'accroche $\le 12\text{ mots}$.
- **Anti-Sabotage Employé & Prime** : `[Verrou technique + Prime 30 jours zéro écart]`

## 4. Ingénierie Financière (4 Piliers `40/25/20/15`) & Règles Fiscales
- **4 Flux de Revenus** : `40% Récurrent (Abonnements)` | `25% Urgence` | `20% Marges Pièces/Options` | `15% Reconditionnement/Upsell`
- **Formules & Monotonie** : `HT`, `TVA 19,25%`, `AIR 5,5%`, `TTC` | $\text{Prix}(Q+1) \ge \text{Prix}(Q)$ | `tabular-nums`
- **Poches SYSCOHADA** : `571 (Caisse)`, `521 (Banque/MoMo)`, `661 (Salaires masqués)`, `108 (Exploitant)`

## 5. Architecture, Passerelle JSON Bidirectionnelle, RBAC & Machine à États
- **Si Site Web (`CONTRAT_DONNEES_FRONT_BACK.md`)** :
  - *Flux Montant* : Outil de Pré-Diagnostic / Devis $\rightarrow$ `NOUVELLE_DEMANDE_LEAD` $\rightarrow$ Inbox `/admin`
  - *Flux Descendant (CMS Léger)* : `/admin` édite `site_settings`, `tarifs_phares`, `disponibilite_active`, `bandeau_alerte` $\rightarrow$ Vitrine
- **Si SaaS / Mobile** : Clé `tenant_id` + RLS | `sanitizeForRole()` | Scellement `SHA-256` | File `Outbox` SQLite/IndexedDB

## 6. Top 5 Verrous AMDEC, Design (`MotionSites + unslop`) & Print (`Bleed 3mm`)
1. **Design & Motion** : Archétype `[A|B|C|D|E]`, `0` cliché `unslop`, *Sticky Bottom Live Quote* (`Number Ticker` `150ms`).
2. **Print & Point Phygital QR** : `CMJN FOGRA39 (TAC <= 300%)`, `Bleed 3mm`, `Safe Zone 4mm`, `300 DPI`, Vectorisation Outlines.
3. **Hors-Périmètre Explicite (*Out-of-Scope Phase 1*)** : `[Évolutions réservées à la Phase 2 sur devis]`.
