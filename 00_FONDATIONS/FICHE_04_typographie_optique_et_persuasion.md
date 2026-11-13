# Fiche mémo n°4 : typographie optique et persuasion séquentielle

*Calibrer la lisibilité optique (`Seuil 20px` & courbe d'interlettrage) et structurer l'entonnoir de conversion en 7 temps pour tout `Projet [X]`, selon un principe universel décliné sur les 5 profils ONOGRAPH.*

![Typographie optique et persuasion séquentielle](./VISUEL_04_typographie_optique_et_persuasion.png)

> **Supports visuels associés dans ce dossier** : `VISUEL_04_typographie_optique_et_persuasion.png` *(affiche haute résolution)* et `VISUEL_04_typographie_optique_et_persuasion.html` *(démonstrateur interactif avec bascule Desktop/Mobile et cartes Bento dépliables)*.

---

## 1. Philosophie universelle : séparer la science optique de la charte client

Une interface à très haute conversion combine deux leviers indépendants de tout secteur d'activité :
1. **La mécanique optique de lecture** : adapter la géométrie des lettres et leur espacement (`letter-spacing`) à la taille réelle perçue par l'œil humain sur écran Desktop (`1440px`) et Mobile (`390px`).
2. **L'architecture séquentielle de décision** : lever l'objection de prix dès l'ouverture, guider simultanément le visiteur hésitant et l'acheteur pressé, et loger les preuves détaillées dans des tiroirs progressifs sans surcharger l'écran.

> [!IMPORTANT]
> **Règle d'étanchéité et de respect des chartes (`AGENTS.md` Contraintes #7 & #10)** : ce référentiel ne remplace jamais la palette ni l'identité validée d'un client. Toutes les classes (`.type-*`, `.cta-*`) se branchent sur les **design tokens sémantiques** du projet (`--color-accent`, `--bg-surface`, `--bg-card`, `--text-primary`, `--text-muted`).

---

## 2. Partie 1 : Ingénierie optique typographique & échelle à 10 niveaux

### 2.1 La loi du seuil optique de `20px` (`Display` vs `Text`)

Au-dessus de `20px`, l'œil perçoit les titres comme des formes sculpturales globales ; en dessous de `20px`, il décode des mots à haute vitesse et a besoin de contreformes plus ouvertes et d'un espacement maîtrisé :

| Rôle optique | Variable CSS universelle | Seuil d'activation | Pile recommandée (Charte client ou `0 Ko` système) | Règles techniques associées |
| :--- | :--- | :--- | :--- | :--- |
| **Grands titres & accroches** | `--font-display` | **`>= 20px`** (`h1`, `h2`, `h3`, taglines) | Police identitaire client, ou pile native `0 Ko` : `-apple-system, BlinkMacSystemFont, "Plus Jakarta Sans", "Segoe UI", sans-serif` | Interlignage compact (`1.05` à `1.19`) pour souder visuellement les lignes d'un titre. |
| **Corps, navigation, boutons & prix** | `--font-sans` | **`< 20px`** (`17px` à `11px`) | Police d'interface client, ou pile native `0 Ko` : `-apple-system, BlinkMacSystemFont, "Inter", "Roboto", sans-serif` | `-webkit-font-smoothing: antialiased` + **`font-variant-numeric: tabular-nums`** obligatoire sur tous les montants, dates et compteurs. |

### 2.2 Échelle universelle calibrée à 10 niveaux (Archétype E : *Optical Flagship*)

| Niveau hiérarchique | Desktop (`1440x900`) | Mobile (`390x844`) | Rôle & Graisse | Token couleur sémantique | Classe CSS universelle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Global Nav** (barre haute) | **`12px`** / `44px` (`-0.010em`) | **`12px`** / `48px` (`-0.010em`) | `--font-sans` - `400/500` | `--text-primary` | `.type-nav` |
| **2. Chapternav** (ruban icônes gamme) | **`12px`** / `16px` (`-0.010em`) | **`11px`** / `15px` (`-0.008em`) | `--font-sans` - `500` | `--text-primary` | `.type-chapternav` |
| **3. Eyebrow / Surtitre** (*« Nouveau »*) | **`14px`** / `18px` (`-0.014em`) | **`12px`** / `16px` (`-0.010em`) | `--font-sans` - `600` | `--color-accent` | `.type-eyebrow` |
| **4. Titre Hero Principal (`h1`)** | **`80px`** / `84px` (`-0.015em`, ratio `1.05`) | **`48px`** / `52px` (`-0.003em`, ratio `1.083`) | `--font-display` - `700` | `--text-primary` | `.type-hero` |
| **5. Titre de Section (`h2`)** | **`48px`** / `52px` (`-0.003em`, ratio `1.083`) | **`32px`** / `36px` (`+0.004em`, ratio `1.125`) | `--font-display` - `700` | `--text-primary` | `.type-h2` |
| **6. Titre Carte Bento / Offre (`h3`)** | **`24px`** / `28px` (`+0.009em`, ratio `1.166`) | **`21px`** / `25px` (`+0.011em`, ratio `1.190`) | `--font-display` - `700` | `--text-primary` | `.type-h3` |
| **7. Sous-titre / Tagline d'appui** | **`24px`** / `28px` (`+0.009em`) | **`19px`** / `23px` (`+0.012em`) | `--font-display` - `600` | `--text-primary` | `.type-tagline` |
| **8. Corps de texte éditorial** | **`17px`** / `25px` (`-0.022em`, ratio `1.470`) | **`15px`** / `22px` (`-0.016em`, ratio `1.466`) | `--font-sans` - `400` | `--text-primary` / `--text-muted` | `.type-body` |
| **9. Tandem Double CTA** (Pilule + Lien) | **`14px`** / `18px` (`-0.014em`, rayon `980px`) | **`14px`** / `18px` (`-0.014em`, rayon `980px`) | `--font-sans` - `500` | `--text-on-accent` sur `--color-accent` | `.cta-pill` & `.cta-chevron` |
| **10. Prix secondaires, badges & notes** | **`12px`** / `16px` (`-0.010em`) | **`12px`** / `16px` (`-0.008em`) | `--font-sans` - `400` | `--text-muted` (`>= 4.5:1`) | `.type-footnote` |

### 2.3 La courbe mathématique d'interlettrage (`letter-spacing`) en 3 zones

L'erreur la plus fréquente consiste à appliquer le même `letter-spacing` partout. La lisibilité optique suit trois paliers inversés :
1. **Zone Sculpturale (`>= 40px`, `--tracking-hero: -0.015em` à `-0.003em`)** : les grandes capitales et bas-de-casse créent visuellement des vides blancs excessifs ; resserrer légèrement l'approche donne un bloc d'autorité compact.
2. **Zone d'Articulation (`19px` à `32px`, `--tracking-sub: +0.004em` à `+0.012em`)** : sur les titres intermédiaires de cartes Bento et taglines en graisse `600/700`, une micro-ouverture positive aère les mots et évite l'empâtement.
3. **Zone de Lecture Fluide (`15px` à `17px`, `--tracking-body: -0.022em` à `-0.016em`)** : une légère condensation regroupe les syllabes dans la fovéa et accélère le balayage oculaire sur écran mobile.

### 2.4 Les 3 garde-fous techniques ONOGRAPH obligatoires (WCAG 2.2 AA & Terrain)

- **Garde-fou 1 - Anti-zoom iOS sur formulaires (`>= 16px`)** : même lorsque `.type-body` mobile est à `15px`, tous les contrôles interactifs de saisie (`input`, `select`, `textarea`) conservent **`font-size: 1rem` (`16px` minimum)** pour empêcher le zoom forcé automatique de Safari iOS.
- **Garde-fou 2 - Boîte tactile `48x48px`** : les éléments à petit corps typographique (`.type-chapternav`, `.cta-chevron`, bouton rond `+`) doivent posséder une zone cliquable effective d'au moins **`48x48px`** (`padding` ou `min-height/min-width`).
- **Garde-fou 3 - Contraste vérifié** : ne jamais copier un gris pâle sous-contrasté ; `--text-muted` doit respecter un ratio **`>= 4.5:1`** sur `--bg-surface` et `--bg-card` (`>= 7:1` en mode Soleil `data-theme="sun"`).

---

## 3. Partie 2 : Architecture séquentielle de persuasion en 7 temps

```mermaid
flowchart TD
    T1["1. Bandeau Levée de Friction Prix/Garantie (Désamorce l'objection financière ou délai dès 0s)"] --> T2["2. Chapternav Visuel 1 Clic (Orientation immédiate si >= 3 gammes ou métiers)"]
    T2 --> T3["3. Hero 80% Preuve Visuelle + Point Final (Choc émotionnel en 50 ms + phrase <= 12 mots)"]
    T3 --> T4["4. Comparateur de Gamme Auto-Segmentant (2 à 3 offres côte à côte + Price Framing inversé)"]
    T4 --> T5["5. Tandem Double CTA Permanent : Pilule Découverte (Simulateur) + Lien Chevron (Action directe)"]
    T5 --> T6["6. Cartes Bento Réassurance + Tiroir '+' SSR (Preuves rationnelles & BLUF GEO sans surcharger)"]
    T6 --> T7["7. Cross-Sell Complémentaire Pertinent (Options, maintenance ou consommables associés)"]
```

### Les 4 mécaniques cognitives universelles (compatibles Lois 1, 2 et 3)

1. **Le *Price Framing Inversé* (Désamorçage préventif du prix)** :
   - **Principe** : lorsqu'une offre dispose réellement d'un abonnement mensuel, d'un échéancier sans frais ou d'un coût unitaire rapporté à l'usage, afficher **l'échéance périodique avant le montant global** : *« À partir de `[Échéance]`/mois ou `[Total]` »*.
   - **Règles ONOGRAPH** : affichage en `tabular-nums` (**Loi 2**), calculs effectués exclusivement en **entiers stricts `Int`** côté code (**Loi 3**), et interdiction absolue d'inventer une facilité de paiement inexistante.
2. **La grammaire du « Point Final Catégorique » & du Rythme Ternaire** :
   - **Principe** : bannir les phrases subordonnées verbeuses au profit d'affirmations brèves closes par un point franc, en alternant **2 bénéfices ressentis + 1 preuve chiffrée vérifiable** (*Ex. : « Déployé en une matinée. Utilisable hors connexion. Zéro perte de saisie constatée. »*).
   - **Règles ONOGRAPH** : phrases d'accroche **`<= 12 mots`** et **`0` tiret cadratin `U+2014` ou demi-cadratin `U+2013`** (**Loi 1**).
3. **Le Tandem Asymétrique « Double CTA » (Respect de la Loi de Hick)** :
   - **Principe** : servir deux niveaux de maturité d'achat (échelle d'Eugene Schwartz) vers **la même conversion finale**, sans mettre deux gros boutons pleins en concurrence visuelle :
     - **Bouton Pilule plein (`.cta-pill`)** pour le visiteur de *Niveau 3/4 (Hésitant)* : ouvre un **pré-diagnostic, simulateur de devis ou aperçu interactif sans engagement**.
     - **Lien discret à chevron (`.cta-chevron`, ex. `Commander ›` / `Demander un devis ›`)** pour le visiteur de *Niveau 5 (Décidé)* : ouvre directement la prise de rendez-vous, le paiement ou WhatsApp pré-rempli.
   - **Règles ONOGRAPH** : conteneurs flexibles tolérant **`+30 %` d'expansion bilingue `FR/EN`** sans troncature sur `375px`.
4. **La Divulgation Progressive par Cartes Bento `+` (Alliance UX Humaine + SEO/GEO IA)** :
   - **Principe** : présenter chaque argument fort dans une carte épurée (`--bg-card` sur `--bg-surface`) munie d'un bouton rond `+` (`48x48px`, `aria-expanded="false|true"`) qui révèle le détail technique à la demande.
   - **Astuce d'architecture GEO (`Fiche 03`)** : le contenu détaillé du tiroir `+` (incluant le bloc **BLUF de 40 à 55 mots** et les chiffres Google XYZ) est rendu dans le **DOM HTML initial côté serveur (SSR)** et masqué par CSS/attribut accessible ; ainsi, l'humain profite d'un écran épuré tandis que `GPTBot`, `PerplexityBot` et Google indexent 100 % de la preuve factuelle.

---

## 4. Partie 3 : Matrice d'application aux cas spécifiques (`Profils A à E`)

On n'applique jamais aveuglément un Hero de `80px` ni un bandeau de *Cross-sell* dans un logiciel de caisse ou un pipeline de données. L'activation suit le profil déterminé au **Temps `T1.5` (`/agency-tech-radar`)** :

| Profil de Projet (`T1.5`) | Application du Volet Optique (`T2A`) | Application de l'Entonnoir 7 Temps (`T2B` / `T3A`) | Interdictions Spécifiques |
| :--- | :--- | :--- | :--- |
| **Profil A - Vitrine / Landing Flash** | Échelle 10 niveaux complète (`.type-hero` `80px/48px`), courbe 3 zones, pile `0 Ko` ou police marque. | Bandeau friction, Hero 80% preuve + point final, Double CTA (*Pré-diagnostic* + *Contact direct `›`*), Bento `+`. | Pas de `Chapternav` inutile si l'offre compte moins de 3 services distincts. |
| **Profil B - Corporate / Catalogue Gamme & GEO** | Échelle 10 niveaux complète + **`Chapternav` visuel** actif dès `>= 3` gammes, produits ou pôles métiers. | **7/7 temps complets** : auto-segmentation côte à côte, *Price Framing inversé* (si échéancier réel), Bento `+` SSR pour les 9 bots IA et *Cross-sell*. | Ne jamais masquer les tableaux comparatifs `<table>` natifs hors du DOM SSR. |
| **Profil C - SaaS / ERP / POS Dual-DB** | **Scission stricte Public vs Métier** : Échelle Flagship sur les pages publiques marketing ; dans `/dashboard` et `/pos`, usage exclusif du palier **`< 20px`** (`12px-16px`), `tabular-nums`, cibles `48px` et `Sun Mode`. | Sur la vitrine SaaS publique uniquement (*Essai interactif* + *Démo directe `›`*, tarif mensuel vs annuel). **Désactivé dans l'ERP/POS interne.** | **Zéro Hero `80px`, zéro bannière promo et zéro Cross-sell dans une interface de caisse ou de gestion.** |
| **Profil D - Mobile Terrain Offline-First** | **Pile système native `0 Ko` prioritaire** (`SF Pro` iOS / `Roboto` Android sans requête police sur 3G), seuil `20px`, `<input >= 16px>`, cibles `>= 48dp`. | `Chapternav` horizontal scrollable au pouce + cartes Bento `+` pour condenser les fiches missions sur petit écran. | Zéro téléchargement de polices web lourdes bloquant le premier rendu hors-ligne. |
| **Profil E - Data / IA / Automatisation** | Hiérarchie optique documentaire, micro-condensation du corps et `tabular-nums` sur toutes les séries chiffrées. | Tunnel commercial **N/A** ; usage de la divulgation progressive `+` pour les rapports exécutifs (*Synthèse BLUF* visible, traces détaillées au clic). | Zéro artifice publicitaire dans un rapport d'audit ou d'observabilité. |
