# [PROJECT] - Product Relational Blueprint v[VERSION]

## 0. Provenance

Sources, date, état de l'existant, limites d'accès, validateur : [SOURCE / DATE / OWNER]

## 1. Périmètre

Profils, objectifs et contraintes du domaine : [PROFILS] [OBJECTIFS] [CONTRAINTES]

## 2. Actors, rôles et périmètres

| Actor ID | Rôle | Organisation | Actions | Données visibles | Exceptions |
| --- | --- | --- | --- | --- | --- |
| ACT-001 | [ROLE] | [SCOPE] | [ACTIONS] | [DATA] | [EXCEPTIONS] |

## 3. Ecosystem Map

```mermaid
flowchart LR
    ACT[ACT-001 : Acteur] -->|declenche| MOD[MOD-001 : Module]
    MOD -->|lit/ecrit| DATA[DATA-001 : Donnees]
```

## 4. Registre relationnel

| ID | From | Relation | To | Condition | Effet | Echec | Statut | Test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REL-001 | ACT-001 | can_create | DATA-001 | [AUTH] | [ETAT] | [ERREUR] | HYPOTHESE | TEST-001 |

## 5. Sitemap et parcours par rôle

[NAVIGATION] [USER FLOWS] [ERREURS] [ETATS VIDES]

## 6. Domaine & données

[DOMAIN_MAP] [ERD] [MULTI_TENANCY] [RETENTION] [FINANCIAL_RULES]

## 7. Interfaces & contrats

[SCREENS] [ENDPOINTS] [EVENTS] [WEBHOOKS] [STATE_MACHINE]

## 8. Sécurité & politique

[RBAC] [RLS] [THREAT_MODEL] [AUDIT] [PRIVACY] [AGENT_RIGHTS]

## 9. Contraintes opérationnelles

[PERFORMANCE] [OFFLINE] [RESILIENCE] [BACKUP] [LOGGING] [SUPPORT]

## 10. Couverture par tests

| Exigence | Relation | Scénario | Preuve | État |
| --- | --- | --- | --- | --- |
| REQ-001 | REL-001 | TEST-001 | [PREUVE] | [STATE] |

## 11. Décisions

[ADR_LINKS] [INCONNUS] [ACTION_PRIORISEES]
