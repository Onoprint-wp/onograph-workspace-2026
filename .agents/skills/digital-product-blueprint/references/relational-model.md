# Langage de cartographie relationnelle

## Table des matieres
1. Semantique des objets
2. Registre de relations
3. Vues recommandees
4. Notation et diagrammes
5. Regles de qualite et exemples

## 1. Ontologie minimale

`Actor` humain, organisation ou service; `Role` capacite contextuelle; `Goal` objectif; `Capability` fonction; `Resource` objet donnees/document; `Event` fait immutable observable; `Action/Command` intention de changer l'etat; `Policy` condition d'autorisation; `State` statut d'un objet; `ExternalSystem` dependance; `Evidence` preuve de fonctionnement. Ne jamais confondre une commande avec un evenement (ex. `ConfirmPayment` vs `PaymentConfirmed`).

Relations types : `owns`, `belongs_to`, `can_read`, `can_write`, `creates`, `approves`, `emits`, `consumes`, `depends_on`, `transforms`, `syncs_with`, `contradicts`, `triggers`, `informs`. Etiqueter toutes les aretes avec un verbe; cardinalite 1:1, 1:N, N:N; propagation synchrone ou asynchrone; directions explicites.

## 2. Registre de relations - structure obligatoire

| Champ | Exemple / consigne |
| --- | --- |
| id | REL-001 stable |
| from / to | ACT-003 / DATA-012 |
| type | `approves`, `can_write`, etc. |
| event | EVT-007: quotation.approved |
| condition | devis brouillon, role autorise, tenant egal |
| effect | Etat -> approuve; publier event; verrouiller version |
| cardinality | 1:N ou N:N |
| consistency | forte/eventuelle; latence toleree |
| failure | double clic, timeout, refus, conflit |
| owner | equipe metier/technique |
| evidence | test id, capture, doc, resultat |
| status | VERIFIE / OBSERVE / HYPOTHESE / INCONNU |
| sensitivity | public/interne/confidentiel/sensible |

Tracer les references croisees `ACT->FNC->SCR->API->DATA->EVT->TEST`. Eviter les identifiants bases sur le nom visible de l'objet.

## 3. Vues a construire selon besoin

- **Actor/Ecosystem Map** : qui apporte valeur, quel role, quels transferts (pas de liens inventes).
- **Domain Map** : sous-domaines et responsabilites de chaque module; distinguer domaine logique et deployable.
- **Sitemap** : navigation, pages, routage et besoins des utilisateurs par role.
- **User Flow et Wireflow** : chemin, decisions, etats vides et erreurs; jamais seulement chemin heureux.
- **Service Blueprint** : actions visibles, personnel/automations visibles, back-office, ressources et points de rupture.
- **ERD** : entites, clefs, cardinalites, contraintes, localisation tenant; expliciter N:N via jonctions.
- **RBAC/ABAC/RLS** : acteur/role/organisation/action/objet/condition; matrice deny by default.
- **State Chart** : etats et transitions autorisees, guards, side effects, idempotence et rollback.
- **Event & API map** : producteurs, consommateurs, schema, version, ordre, retry, erreurs.
- **C4** : contexte, conteneurs, composants; n'afficher le niveau de code que si necessaire.
- **Offline topology** : stockage local, queue, reconciliation, conflits, statut utilisateur.
- **Agent & Data lineage map** : source -> parsing -> traitement -> humain -> action; droits et preuve pour chaque passage.

## 4. Convention visuelle

- Diagramme fonctionnel : plein = lien confirme, pointille = lien propose, couleurs par domaine et **legende**.
- Diagrammes techniques : documenter la direction, type (sync/async), trust boundary, donnees personnelles et operations financieres.
- Ne pas placer 70 noeuds dans une seule vue; decomposer par contexte et niveau.
- Ne pas ajouter de metriques quantitatives a une arete sans methode de calcul et source.

### Exemple Mermaid (compact)

```mermaid
flowchart LR
    U[Client] -->|demande| C[Reservation]
    C -->|bloque un creneau| A[Agenda]
    C -->|requiert une confirmation| P[Service de paiement]
    P -->|callback verifie| E[Evenement de paiement]
    E -->|confirme| C
```

## 5. Regles de validation

1. Chaque composant a un proprietaire.
2. Chaque transaction a un etat d'echec et une politique de reprise.
3. Chaque ecriture a un controle d'autorisation et un perimetre de donnees.
4. Chaque donnee personnelle a finalite, destinataires, conservation, droits et securisation.
5. Chaque IA possedant un outil decriture a un perimetre d'action, une validation et une trace.
6. Chaque arc essentiel est couvert par au moins un critere d'acceptation/test.
7. Chaque carte porte sa version, sa date, son perimetre et sa source.
