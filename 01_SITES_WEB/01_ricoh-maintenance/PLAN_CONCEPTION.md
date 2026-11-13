# Plan d'Exécution & Conception : Landing Page UlriTech Copieurs

Ce document décrit le plan stratégique et technique suivi pour la création du site.

---

## 🎯 Étape 1 : Cadrage Métier & Psychologie Cible
* **Problème client** : Une imprimante/copieur en panne dans une imprimerie ou un secrétariat = argent perdu à chaque minute.
* **Réponse d'UlriTech** : Urgence (intervention 2h), Disponibilité pièces d'origine, Fiabilité technique.
* **Action clé visée** : Prise de contact immédiate par WhatsApp ou appel téléphonique.

---

## 📐 Étape 2 : Architecture de l'Information (Structure AIDA)
1. **Bandeau supérieur d'urgence** : Alerte statut technicien de garde + lien direct appel/WhatsApp.
2. **Hero Section (Attention & Intérêt)** :
   - Titre percutant avec promesse chiffrée (*Dépannage sous 2h*).
   - Formulaire express de rappel en 15 minutes.
3. **Module Interactif (Désir & Engagement)** :
   - Pré-diagnostic des codes pannes (SC, bourrage papier, toner, tambour).
   - Permet au client de s'auto-qualifier et le rassure sur la compétence technique.
4. **Grille de Services (Solution)** :
   - Dépannage / Contrats d'entretien / Copieurs reconditionnés / Pièces détachées.
5. **Preuve Sociale & Réassurance (Action)** :
   - Avis B2B (imprimerie & secrétariat).
   - Barre fixe mobile WhatsApp pour convertir sur smartphone.

---

## 💻 Étape 3 : Spécifications Techniques
* **Zéro dépendance externe lourde** : Pas de WordPress, pas de React lourd. Chargement quasi-instantané (inférieur à 0.5s).
* **Code modulaire propre** :
  - `index.html` : Structure et accessibilité.
  - `style.css` : Charte Ricoh Red (`#D32F2F`) et Slate/Navy industriel, grille CSS moderne.
  - `script.js` : Moteur logique du sélecteur de panne et traitement de formulaire.

---

## 🚀 Étape 4 : Déploiement & Tests
* Création physique des fichiers dans le workspace.
* Ouverture automatisée du navigateur local pour validation visuelle immédiate.
