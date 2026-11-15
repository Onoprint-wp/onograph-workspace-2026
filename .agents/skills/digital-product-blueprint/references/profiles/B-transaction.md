# Profil B - Plateformes dynamiques, e-commerce, reservation, catalogue

**Parcours de base : 2 Standard**, pouvant devenir 3 pour reglements critiques, informations reglementees ou multi-tenant risque.

## Cas

CMS administrable Next.js/Astro, boutique, catalogue, reservation, abonnements, espace client et FAQ IA publique. Framework indicatif; ne pas imposer une stack si site existant ou contraintes differents.

## Questions de diagnostic

- Quelles entites (Produit, Stock, Variante, Client, Booking, Basket, Order, Payment, Refund, CMS Page) ?
- Les prix sont-ils taxes comprises ? multi-devise ? comment le stock est-il reserve ?
- Quels etats autorises : `draft`, `pending`, `confirmed`, `cancelled`, `refunded` ?
- Plusieurs utilisateurs peuvent-ils acheter un dernier article ou reserver le meme creneau ?
- Quelles notifications et quels delais de consistency ? Quel provider de paiement et preuve de confirmation ?
- Quelle separation admin/client ? Quelles operations sont irremediables ?

## Carte relationnelle type

`Visitor -> Catalog -> Selection -> Cart/Booking -> Checkout -> Payment Intent -> Provider Confirmed -> Order Confirmed -> Fulfilment -> Refund/Support`.

Ajouter chemins `payment failed`, `timeout`, `webhook duplicate`, `inventory unavailable`, `cancel`, `partial refund`; audit par evenement, pas par simple changement de bouton.

## Contraintes de securite et integrite

- Pas de prix/taxe definitifs calcules uniquement par le frontend.
- Webhooks verifies par le protocole officiel; contrainte idempotence / anti-replay.
- Attribution de la commande a une identite, verification du proprio objet (BOLA/IDOR).
- Distinction `payment_intent`, `payment_transaction`, `order`, `invoice`.
- Reservation concurrente : verrous ou contraintes DB; reconciliation si provider indisponible.
- Preferer commandes expirees ou reservations a duree limitee; ne pas confirmer un paiement tant que fournisseur ne l'a pas confirme.
- `PUBLIC_READONLY` : seuls les documents publics sont accessibles a l'assistant; outils sans ecriture et controle cote API; proteger contre prompt injection, faux renvois et contenu obsolete.

## Livrables

Sitemap, user flow (client/admin), ERD, etats, evenements, API contracts, auth matrix, catalogue/cms model, purchase QA, privacy, monitoring, recovery plan, tests d'idempotence.

## Gates

G3 : facture/commande/etat/payments coherents. G6 : echec/replay test, absence double booking, controle d'acces et reconciliation verifies.
