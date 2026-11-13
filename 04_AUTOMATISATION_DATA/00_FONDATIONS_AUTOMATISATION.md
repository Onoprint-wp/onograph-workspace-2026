# Guide Fondateur : Les Principes de l'Automatisation
*De la tâche manuelle au système autonome*

---

## 1. La Loi de l'Automatisation (Règle des 3 fois)
* Si vous devez faire une tâche **une fois** : faites-la manuellement.
* Si vous devez la faire **deux fois** : commencez à noter les étapes répétitives.
* Si vous devez la faire **trois fois** : **automatisez-la**.

---

## 2. Anatomie d'un Script d'Automatisation

Tout script d'automatisation bien conçu respecte 4 étapes de sécurité :
1. **Inspection** : Lire l'état initial sans rien toucher (lister les fichiers, vérifier qu'ils existent).
2. **Validation / Sécurité** : S'assurer qu'aucun fichier ne sera écrasé ou corrompu.
3. **Exécution chirurgicale** : Appliquer la transformation (déplacer, renommer, calculer).
4. **Journalisation (Logging)** : Écrire un fichier récapitulatif pour que l'humain puisse vérifier ce qui a été fait.

---

## 3. Lexique des Déclencheurs (Triggers)
* **CRON / Schedule** : Déclencheur basé sur le temps (ex: "Tous les soirs à 23h59").
* **File Watcher** : Déclencheur qui surveille un dossier et réagit dès qu'un nouveau fichier y est déposé.
* **Webhook** : Signal envoyé par un site web lorsqu'un événement survient (ex: "Quelqu'un a cliqué sur le bouton de réservation").
* **API Polling** : Le robot interroge un service toutes les 5 minutes pour voir s'il y a du nouveau.
