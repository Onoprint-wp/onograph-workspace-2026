# Profil C - SaaS, ERP, POS et portails metiers multi-roles

**Parcours de base : 3 Critique.** Priorite a l'integrite des operations et a la protection inter-tenant.

## Diagnostic metier

Lister : organisations, etablissements, roles, affectations, separation des comptes, regles d'approbation, domaines (Quote, Core, Operations, CRM, Finance, Executive). Documenter pour chaque procedure les etats, preconditions, proprietaires, effets, exceptions et piste d'audit.

Exemples de flux : `Prospect -> Quote(version) -> Acceptance -> Order -> Production -> Quality -> Invoice -> Payment -> Reporting`; `Sales -> StockMovement -> Reconciliation`; `CashSession(open) -> Movements -> Closure -> Audit`.

## Modeles de donnees

- Entites scoping : `organization_id`, `branch_id`, `membership`, `role_assignment`, `owner_user_id` selon les besoins.
- Tenant : resolution explicite et controle serveur a chaque operation; RLS en renfort si SQL compatible; pas d'acces cross-org par simple URL.
- Argent : valeurs `*_int` dans unite monetaire specifiee, devise, taxe, taux/arrondi, remises, snapshots de vente/devis. Attention: utiliser arithmetique exacte et ne pas confondre toutes les valeurs avec entiers.
- Workflow : document versionne; acceptation et BAT lies a une version et a une personne autorisee.
- Stock : journal de mouvements, inventaire, reservations, ajustements autorises, ecriture unique par evenement.
- Compta : flux de paiement, rapprochement, remboursements et controles separes.
- AuditLog : protection contre modification et suppression, controle d'acces, integrite et conservation; une table append-only n'est pas la meme chose qu'un stockage WORM.

## Matrice de permissions

Table `Role × Action × Resource × Scope × Conditions` avec tests negatify : caissier ne lit pas autres boutiques, agent ne modifie pas rapports sensibles, manager d'une boutique ne voit pas autre organisation, utilisateur non membre refuse. Si un utilisateur travaille pour deux organisations, son contexte doit etre selectionne et verifie.

## RAG et IA interne (`TENANT_RAG_HITL`)

- `TENANT_RAG_HITL` (`PRIVATE_RAG` + `HITL`): recherche et recuperation filtrees **avant** exposition au modele selon `{ user_id, tenant_id, role }` injectes cote serveur hors du prompt.
- `HITL`: mettre en attente toute creation/modification d'objets sensibles, paiement, approbation ou communication externe sans autorisation explicite.
- L'assistant n'obtient jamais les droits de super-admin par defaut.
- Documents sources : provenance, fraicheur, versions, permissions, retention et consentements.

## Fiabilite et securite

Imposer idempotence, atomicite transactionnelle lorsque possible, gestion de concurrence, evenements outbox si necesaire, retry sans effet secondaire, journal, sauvegarde/restauration testee, migration DB et rollback. Menaces : IDOR, BOLA, fuite multi-tenant, fraude de caisse, doublons, edition de rapports historiques, compromission d'employe.

## Livrables

Org chart, domain map, RBAC/ABAC/RLS, ERD, event map, state machine, finance/stock rules, data retention, API, UI par role, test plan, audit strategy, ops runbooks, ADR.

## Gates

G3 : modele tenant et argent approuves. G6 : aucun test d'acces inter-tenant non autorise, aucun doublon financier sur replay, restauration testee, audit sur actions sensibles, calculs verifies avec cas limites.
