# Cahier des Charges Standard : Back-Office & Administration
*Gabarit d'architecture d'administration pour tout projet digital*

---

## 1. Objectifs Métiers du Back-Office
* **Qui sont les administrateurs ?** : [Ex: Le gérant seul / Le gérant + 2 secrétaires]
* **Que doivent-ils pouvoir faire sans toucher au code ?** :
  - [ ] Consulter les messages et demandes reçues depuis le site
  - [ ] Modifier les tarifs et descriptions de services/produits
  - [ ] Suivre l'avancement des dossiers / commandes / tickets
  - [ ] Exporter les données vers Excel pour la comptabilité

---

## 2. Les 4 Écrans Standards d'un Back-Office

### Écran 1 : La Page de Connexion Sécurisée (`/login`)
* Champ Email / Identifiant
* Champ Mot de Passe masqué
* Protection contre les attaques de force brute (blocage après 5 essais ratés)

### Écran 2 : Le Tableau de Bord Synthétique (`/dashboard`)
* **Widget 1 (Action immédiate)** : Demandes en attente de traitement
* **Widget 2 (Chiffre)** : Chiffre d'affaires ou volume du mois en cours
* **Widget 3 (Activité récente)** : Les 5 dernières actions enregistrées

### Écran 3 : La Table de Données Principale (`/gestion`)
* Barre de recherche instantanée (par nom de client, numéro de téléphone)
* Filtres rapides (Tous / En attente / En cours / Terminé)
* Colonnes : Date | Client | Objet | Statut | Actions (Voir / Modifier / Supprimer)

### Écran 4 : La Fiche de Détail & Traitement
* Affichage de toutes les informations saisies par le client
* Menu déroulant pour changer le statut en 1 clic
* Zone de notes internes (visibles uniquement par l'équipe)
* Bouton d'export PDF ou envoi de message direct
