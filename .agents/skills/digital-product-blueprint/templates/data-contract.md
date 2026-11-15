# Data Contract - [SOURCE] -> [DESTINATION]

## Contrat

contract_id: [DATA-CTR-NNN]
owner: [OWNER]
version: [VERSION]
source: [SYSTEM]
destination: [SYSTEM]
trigger: [EVENT/SCHEDULE/COMMAND]
authentication: [METHOD]
authorization: [SCOPE]

## Schéma et qualité

| Champ | Type | Obligatoire | Sensibilité | Contraintes | Transformation | Provenance |
| --- | --- | --- | --- | --- | --- | --- |
| id | string | Oui | interne | UUID | aucune | système source |

## Livraison et reprise

Idempotency key: [KEY]
Delivery guarantee: [AT_LEAST_ONCE/OTHER]
Timeout/retry/backoff: [POLICY]
Duplicate/replay: [POLICY]
DLQ/reconciliation: [POLICY]
Schema compatibility: [POLICY]

## IA, si applicable

Model/prompt version: [VERSION]
Decision authority: [READ_ONLY/HUMAN_APPROVAL/RESTRICTED_WRITE]
Input trust level: [TRUST]
Evaluation and fallbacks: [EVAL]

## Vie privée et audit

Data retention/deletion: [POLICY]
Encryption and secrets: [POLICY]
Audit event: [EVT_ID]
Test cases: [TEST_IDS]
