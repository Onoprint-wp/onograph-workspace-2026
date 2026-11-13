# 🪪 FICHE MÉTIER OPÉRATIONNELLE (1 PAGE RECTO - <= 80 LIGNES)

- **Poste / Rôle RBAC dans le Système** : `[NOM_DU_ROLE]`
- **Application / Écran Attitré** : `[ROUTE_OU_ECRAN_EXACT]`
- **Objectif Métier Principal** : `[Ce que ce poste protège : rapidité d'encaissement, zéro gâche, satisfaction client]`
- **🏆 Indicateur d'Excellence & Prime Associée** : `[Ex: Prime mensuelle débloquée si 100 % des clôtures de caisse sont à écart 0 sur 30 jours]`

---

## 1. Vos 5 Actions Quotidiennes Obligatoires (Dans l'Ordre)

| # | Moment | Action à Réaliser dans l'Application | Bouton / Écran Exact | Résultat Attendu |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Prise de poste** | Ouvrir votre session personnelle et vérifier le solde/stock initial | `[/login -> Ouvrir Session]` | Session active horodatée à votre nom |
| **2** | **À chaque client** | Saisir l'opération en temps réel avant toute remise de produit/prestation | `[Bouton Nouveau / Encaisser]` | Devis/Ticket scellé généré |
| **3** | **Encaissement** | Vérifier le mode de paiement (Espèces `571` vs Mobile Money `521`) | `[Valider Paiement]` | Reçu 80mm / WhatsApp envoyé |
| **4** | **Fin de service** | Compter physiquement les espèces/stocks et saisir le billetage à l'aveugle | `[Clôture de Quart]` | Passation validée par mot de passe |
| **5** | **Avant départ** | Vérifier qu'aucun dossier urgent ne reste en statut `EN_ATTENTE` | `[Onglet Gestion]` | File du jour traitée à 100 % |

---

## 2. Les 3 Interdits Absolus (Bloqués et Tracés par le Système)

1. **⛔ Interdit n°1 - Opération hors système** : Toute production, impression ou remise de marchandise sans ticket validé dans l'application génère automatiquement une alerte d'écart physique/logique sur le téléphone de la Direction à 20h00.
2. **⛔ Interdit n°2 - Prêt de mot de passe ou de session** : Chaque action est enregistrée à la seconde près dans le journal inaltérable (`AuditEvent`). Vous êtes personnellement responsable des opérations réalisées sous votre identifiant.
3. **⛔ Interdit n°3 - Modification après validation** : Une fois un ticket ou devis scellé, seul un responsable habilité peut enregistrer un avoir motivé.

---

## 3. Arbre de Réflexe en Cas d'Imprévu (*Si / Alors*)

- **⚡ Si la connexion Internet (3G/Fibre) coupe** $\rightarrow$ Continuez à saisir normalement dans l'application : le **Mode Hors-Ligne** enregistre tout sur votre appareil et synchronise automatiquement dès le retour du réseau (ne repassez jamais sur cahier papier).
- **🖨️ Si un client présente une clé USB** $\rightarrow$ Glissez uniquement le fichier dans le **Sas Sécurisé de l'Application** (n'ouvrez jamais un fichier `.exe` ou raccourci hors de l'application).
- **⚠️ Si vous commettez une erreur de saisie** $\rightarrow$ Ne tentez pas de la masquer : cliquez immédiatement sur **`[Signaler une Erreur de Saisie]`** dans les 5 minutes pour correction sans pénalité sur votre Score d'Excellence.

---

**Signature de l'Collaborateur (après réussite 10/10 au Quiz d'Habilitation)** : ______________________ **Date** : ___/___/2026
