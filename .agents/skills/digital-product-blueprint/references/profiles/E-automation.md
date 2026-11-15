# Profil E - Pipelines data, automatisation, agents IA et batch

**Parcours de base : 3 Critique.** Peut etre un traitement sans interface utilisateur; l'UX concerne aussi le controle humain et le suivi des exceptions.

## Diagnostic

- Quelle source declenche une execution (schedule/webhook/file/API/action humaine) ?
- Quel format d'entree valide, quelles qualites attendues, quel PII, quels secrets ?
- Quels etats (`queued`, `running`, `waiting_approval`, `failed`, `completed`, `compensated`) ?
- Quelles branches, backoffs, DLQ, limites de concurrence, idempotence ?
- Quelles decisions sont probabilistes ? Quelle preuve/exigence de precision ?
- Quels outils l'agent peut lire et **ecrire** ? Qui valide ? Quelles traces ?

## Diagramme principal

`Source -> Authenticate/Validate -> Parse/Normalize -> Check Constraints -> AI/Rules -> Confidence/Evaluation -> Human Gate if needed -> Persist/Notify -> Audit + Metrics`.

Construire un DAG de traitement et un data lineage par champ critique : source, transformation, version du modele/prompt, resultat, evaluateur et destination.

## Webhooks et batch

- HMAC : verifier signature sur **corps brut** avec secret adapte, constant-time compare si applicable, horodatage/replay selon spec fournisseur; renouveler secrets.
- Exactly-once n'est pas garanti par de simples retries : idempotency keys + journal de traitement + transaction.
- Batch : taille des lots, pagination, quotas, erreurs partielles, checkpoints, reprise apres echec, cancellation, suppression.
- Observabilite : run_id, event_id, correlation_id, cout, duree, resultats, validation et raison d'echec; jamais logs de prompts contenant secrets inutilement.

## IA agentique

Modes autorises : `BATCH_WORKFLOW`, `PUBLIC_READONLY`, `PRIVATE_RAG` avec `HITL` selon effet. Les garde-fous doivent etre techniques : ACL des outils, sandbox, allowlists, schema strict de sortie, quotas, separation lecture/ecriture, consentement, approbation humaine sur actions sensibles. La formulation du prompt seule ne constitue pas une barriere de securite.

Evaluation : jeu representatif de documents/cas, precision et rappel si extraction, taux hallucination factuelle, taux relecture humaine, fuite inter-tenant, robustesse injection et boucle infinie, cout/rate. Renvoyer `unknown` plutot que fabriquer donnees pour extraction structurée.

## Livrables

Data contract, DAG, schema de sortie, classification des donnees, registre des outils/droits, plan de prompts versionnes, protocole HITL, eval set, runbook, strategie retry/DLQ, politique de conservation et dashboard qualite.

## Gates

G6 : webhook falsifie refuse, replay n'entraine pas double effet, conflits et echec partiel recuperables, agent prive d'acces non autorise, validations sensibles opposables, metriques sur ensemble de test et audit consultable.
