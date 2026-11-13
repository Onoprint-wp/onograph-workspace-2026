# Modèle Universel de Cadrage : Projet X
*À dupliquer pour chaque nouveau projet client*

---

## 1. La Formule Fondamentale
* **Nom du Projet X** : [Nom]
* **Secteur / Métier** : [Ex: Santé, Logistique, Éducation, Restauration]
* **Proposition de Valeur** : [Ce que le projet résout en 1 phrase]

---

## 2. Décomposition en 4 Éléments Universels

### A. Les Acteurs (Qui utilise ?)
1. **Acteur 1 (Administrateur / Gérant)** : [Droits totaux, vision financière]
2. **Acteur 2 (Client / Bénéficiaire)** : [Consomme le service, paye]
3. **Acteur 3 (Opérateur / Intervenant)** : [Exécute la tâche sur le terrain]

### B. L'Entité Clé (L'objet qui circule dans le logiciel)
* **Nom de l'objet** : [Ex: Une Consultation, Une Commande, Une Course, Un Colis]
* **Données indispensables attachées à cet objet** :
  - Identifiant unique (`id`)
  - Auteur / Demandeur (`client_id`)
  - Responsable du traitement (`operateur_id`)
  - Date & Heure
  - Montant / Prix

### C. La Machine à États (Le cycle de vie de l'objet)
```
[ÉTAT 1 : Créé / En attente] ➔ [ÉTAT 2 : Confirmé / Assigné] ➔ [ÉTAT 3 : En cours d'exécution] ➔ [ÉTAT 4 : Terminé & Payé]
```

### D. Les Règles Métier & Sécurité
- *Règle 1* : [Qui a le droit de modifier quoi ?]
- *Règle 2* : [À quel moment déclenche-t-on le paiement ou la facture ?]
- *Règle 3* : [Qu'est-ce qui déclenche une notification automatique (WhatsApp / Email / SMS) ?]
