# ⚖️ PROCÈS-VERBAL DE RECETTE DÉFINITIVE, RÉSERVE DE PROPRIÉTÉ & CADRE TMA (DROIT OHADA)

- **Projet** : `[NOM_DU_PROJET]`
- **Client (Maître d'Ouvrage)** : `[RAISON_SOCIALE_CLIENT]`
- **Prestataire (Maître d'Œuvre)** : `[NOM_AGENCE]`
- **Date de Livraison & Recette** : `[DATE_DU_JOUR]`
- **Référence du Rapport QA Automatisé** : `RAPPORT_AUDIT_QA_[WEB|SAAS|MOBILE].md` - **Verdict : `100 % PASS` (`diff === 0`)**

---

## 1. Constat Contradictoire de Conformité et d'Exploitation

Les parties soussignées constatent qu'à la date de signature du présent Procès-Verbal :
1. **Conformité aux 6 Cahiers des Charges (`CCTP`, `CCAG`, `CCSE`, `CCÉditorial`, `CCGraphique`, `CCTMA`)** : L'ensemble des fonctionnalités, écrans (`Light/Dark`, `FR/EN`) et maquettes de référence (`.stitch/designs/`) ont été livrés et validés.
2. **Intégrité Technique & Sécurité** : Les contrôles d'isolation des données, de calculs financiers/fiscaux, de sécurité RBAC et de purge de la base de données de test (`diff === 0`) ont obtenu le score de **100 % PASS**.
3. **Remise des 4 Familles de Livrables (`07_LIVRABLES_CLIENT/`)** : Le Client reconnaît avoir reçu les livrables Digitaux, Stratégiques (AMDEC, Plaquette commerciale, Contrats-types), Opérationnels (Fiches Métiers 1 page, Fiches d'intervention, Cutover J-0, Affiches A5, Audio/Quiz) et Print (Stickers SAV QR Code `Bleed 3mm` / `FOGRA39`).

> **Effet Libératoire & Clause de Réserve de Propriété Intellectuelle (CCAG / Droit OHADA)** :  
> La signature du présent Procès-Verbal vaut **Réception Définitive sans réserve** et **rend immédiatement exigible le paiement du solde de la prestation**. Conformément au `CCAG`, **le transfert de propriété intellectuelle des codes sources, bases de données, tokens graphiques et livrables demeure expressément suspendu jusqu'à l'encaissement effectif et intégral du prix convenu**.

---

## 2. Frontière Stricte du Périmètre (*In-Scope Livré vs Out-of-Scope Phase 2*)

- **Inclus dans la présente livraison (*In-Scope*)** : `[Liste exacte des modules livrés et audités dans le code actuel]`.
- **Exclus du périmètre initial (*Out-of-Scope* - Faisant l'objet d'un devis complémentaire Phase 2)** :
  1. `[Évolution 1 non prévue au contrat initial]`
  2. `[Évolution 2 / Intégration tierce additionnelle]`
  3. `[Nouvelles demandes d'écrans ou changements de règles métiers postérieurs à la signature]`

---

## 3. Grille de Garantie & Tierce Maintenance Applicative (`CCTMA` : `GTI < 4h`, `PRA < 2h`)

| Niveau de Priorité | Définition Technique | Garantie Temps d'Intervention (GTI) | Délai de Résolution / PRA | Conditions Financières |
| :---: | :--- | :---: | :---: | :--- |
| **🔴 P1 - Critique** | Blocage total de l'encaissement, du formulaire ou indisponibilité serveur | `< 2 heures` | `PRA < 2h` / `GTR < 6h` | Couvert par la garantie / contrat TMA |
| **🟠 P2 - Majeur** | Anomalie fonctionnelle sur un écran secondaire avec contournement | `< 4 heures` | `< 24 heures` | Couvert par la garantie / contrat TMA |
| **🔵 P3 - Évolution / Usage** | Demande de nouvelle fonctionnalité, modification de design ou erreur de saisie employé | `< 24 heures` | Sur planning | **Facturable sur bon de commande / devis** |

---

**Pour le Client (Cachet, Nom & Mention « Bon pour réception définitive sans réserve »)** :  
Date et Signature : _________________________________________________

**Pour l'Agence Prestataire** :  
Date et Signature : _________________________________________________
