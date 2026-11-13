# Modèle Universel : Cahier des Charges Site Web / Landing Page
*Gabarit standard d'agence pour structurer une page qui convertit*

---

## 1. Identité du Projet
* **Nom du Site / Client** : [Nom]
* **Secteur d'Activité** : [Ex: Santé, Beauté, Restauration, Formation, BTP, Dépannage]
* **Action Clé Visée (La Conversion)** : [ ] WhatsApp immédiat  [ ] Formulaire de devis  [ ] Achat en ligne

---

## 2. Le Remplissage des 7 Blocs Anatomiques

### Bloc 1 : Hero Section (L'Accroche en 3 secondes)
* **Titre principal (H1)** : [Promesse claire + Chiffre / Bénéfice immédiat]
* **Sous-titre** : [Précision sur la cible et l'offre]
* **Texte du Bouton (CTA)** : [Ex: "Demander mon devis gratuit", "Parler à un expert sur WhatsApp"]

### Bloc 2 : Bandeau de Confiance
* **Chiffres clés / Éléments de preuve** : [Ex: "Plus de 500 clients satisfaits", "Intervention en 2h", "10 ans d'expertise"]

### Bloc 3 : Le Problème & La Frustration (Pourquoi le client souffre)
* **Le problème actuel** : [Ce qui bloque le client aujourd'hui]
* **La conséquence** : [La perte d'argent, de temps ou de confort]

### Bloc 4 : La Solution (Nos Services / Offres)
* **Offre 1** : [Nom + Description en 2 lignes + Bénéfice]
* **Offre 2** : [Nom + Description en 2 lignes + Bénéfice]
* **Offre 3** : [Nom + Description en 2 lignes + Bénéfice]

### Bloc 5 : Témoignages & Preuve Sociale
* **Témoignage 1** : [Nom, Rôle/Ville, Citation concrète sur le résultat obtenu]
* **Témoignage 2** : [Nom, Rôle/Ville, Citation concrète sur le résultat obtenu]

### Bloc 6 : Traitement des Objections (FAQ)
* **Question 1 (Prix)** : Combien ça coûte ? -> [Réponse transparente]
* **Question 2 (Délais)** : En combien de temps ? -> [Réponse précise]
* **Question 3 (Garantie)** : Et si je ne suis pas satisfait ? -> [Réassurance]

### Bloc 7 : L'Appel à l'Action Final
* **Dernière relance** : [Offre spéciale, disponibilité limitée, contact direct]
* **Coordonnées** : [Téléphone, Adresse physique, Horaires]

---

## 3. Variante Flagship Multi-Offres : Entonnoir Séquentiel en 7 Temps (Profils A & B, Vitrines SaaS)

Lorsque le projet présente plusieurs formules/gammes ou une offre à forte valeur unitaire (voir [`FICHE_04_typographie_optique_et_persuasion.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/00_FONDATIONS/FICHE_04_typographie_optique_et_persuasion.md)), structurer la page selon cette séquence optique :
1. **Bandeau Supérieur de Levée de Friction** : désamorce immédiatement l'objection prix, délai ou garantie dès `0 s` (uniquement sur facilité réelle).
2. **Chapternav Visuel 1 Clic** *(actif si `>= 3` gammes ou métiers)* : ruban d'accès direct (`12px/11px`, zone tactile `>= 48x48px`).
3. **Hero `80 %` Preuve Visuelle + Point Final Catégorique** : phrase courte (`<= 12 mots`) close par un point franc + rythme ternaire (`2 sensations + 1 preuve chiffrée`).
4. **Comparateur Auto-Segmentant Côte à Côte** : 2 à 3 offres max + *Price Framing inversé* (`À partir de [Échéance]/mois ou [Total]` en `tabular-nums` et entiers `Int`).
5. **Tandem Asymétrique « Double CTA »** : **Pilule pleine (`.cta-pill`)** vers simulateur / pré-diagnostic sans risque (visiteur hésitant) + **Lien discret à chevron (`.cta-chevron ›`)** vers réservation / devis / WhatsApp direct (visiteur décidé).
6. **Cartes Bento Réassurance à Divulgation Progressive (`+`)** : surface épurée (`--bg-card`) et bouton rond `+` (`aria-expanded`) révélant les preuves détaillées et le bloc **BLUF GEO** déjà présents dans le DOM HTML SSR.
7. **Cross-Sell Complémentaire Pertinent** : accessoires, contrat de maintenance ou consommables liés (strictement interdit à l'intérieur d'un back-office ERP/POS).
