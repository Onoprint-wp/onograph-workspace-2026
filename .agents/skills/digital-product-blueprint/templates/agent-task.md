# Agent Task - [PROJECT] / TASK-[NNN]

## Contexte et preuves

Relire le Product Brief, Relational Blueprint, ADR, design system et code existant avant toute modification. Ne pas inventer de relations/metiers, ne pas modifier de permissions sans accord.

## Objectif

[USER_STORY / BUSINESS_OUTCOME]

## Actor / Permission / Scope

[ACTOR] [ROLE] [RESOURCE] [TENANT] [CONDITIONS]

## Entrées/sorties

[INPUT_SCHEMA] [OUTPUT_SCHEMA] [API_CONTRACT] [DATA_MODEL]

## États et erreurs

[PRECONDITIONS] [TRANSITIONS] [FAILURE] [RETRY] [ROLLBACK]

## UI/UX

[SCREEN_ID] [DESIGN_TOKENS] [ACCESSIBILITY] [RESPONSIVE] [COPY]

## Restrictions

Ne pas exposer de secrets, ne pas alterer des tables externes au perimetre, ne pas simuler un paiement confirme, ne pas contourner le controle serveur, ne pas utiliser de donnees privees dans un contexte public.

## Critères de validation

- [ ] Cas nominal reproduit
- [ ] Unauthorized role/tenant refuse
- [ ] Doublon/replay controle si applicable
- [ ] Frontieres et erreurs testes
- [ ] Accessibilite de base verifiee
- [ ] Logs/metrics sans secrets
- [ ] Fichiers modifies listes, migrations documentees

## Rendu exigé

Résumé des changements, fichiers touchés, tests et résultats, écarts, risques résiduels, demandes d'arbitrage. Aucune affirmation de réussite sans exécution de vérification.
