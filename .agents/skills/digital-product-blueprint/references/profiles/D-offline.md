# Profil D - Applications natives et PWA Offline-First

**Parcours de base : 3 Critique.** Expo/React Native, SQLite, SyncQueue et mode IA differe `OFFLINE_ASYNC_QUEUE` sont des options techniques encadrees par le contexte terrain.

## Diagnostic mobile / reseau

Definir platformes iOS, Android, PWA, compatibilite et permissions. Mesurer intermitence du reseau, partage d'appareil, changement d'heure/fuseau, volume de donnees, stockage disponible, batterie, background restrictions et cycle vie app.

## Taxonomie des operations

| Operation | Hors ligne | Regle |
| --- | --- | --- |
| Lecture du cache | Souvent oui | Fraicheur et date visibles |
| Saisie de notes / commande brouillon | Souvent oui | UUID operation, version, queue |
| Ecriture critique de stock | A condition | Reservation/conflit a resoudre |
| Paiement electronique confirme | Non sans preuve fournisseur | Statut `en attente de confirmation` |
| Changement d'autorisation | Non par simple cache | Revalidation serveur et expiration |

## Architecture cible

`UI -> local repository SQLite -> durable SyncQueue -> network adapter -> API -> server transaction -> ack/reject -> local reconcile -> user status`. Toute operation a id local idempotent et horodatage UTC; ne pas se fier uniquement a l'horloge du smartphone.

States suggérés : `local_saved`, `queued`, `sending`, `server_confirmed`, `conflict`, `rejected`, `retry_scheduled`, `requires_user_action`.

## Strategies de conflits

Choisir par type de donnees : derniere ecriture (uniquement si perte acceptable), revision manuelle, CRDT si besoin et maturite, fusion par champs, commande serveur autoritaire, compensation. **Ne jamais appliquer aveuglement last-write-wins** aux paiements, stocks ou autorisations.

## Securite

`expo-secure-store` : petits secrets/jetons, pas chiffrement automatique de toutes les tables. SQLite peut necessiter SQLCipher ou une solution equivalent selon le build. Eviter secrets permanents dans AsyncStorage; traiter suppression de session, compromission device, sauvegarde OS, remote wipe si justifie, timeout et chiffrement en transit. Dans une PWA, certaines fonctions background sont inegales selon navigateur; concevoir reprise au premier plan.

## Tests

Coupure durant ecriture, pendant envoi, apres commit serveur avant ACK, double transmission, reinstallation, changement d'appareil, horloge incorrecte, stockage plein, conflits concurents, jeton expire, version incompatible, refresh data et migration local DB.

## UX

Afficher nettement la difference entre `enregistre sur cet appareil` et `confirme par le serveur`; permettre correction, reessai et support. Ne jamais annoncer paiement confirme localement sans preuve serveur.

## Livrables

Capability matrix, data partition local/remote, SyncQueue contract, conflict decision table, security map, background limitations, UI states, replay tests, observability et degradation plan.
