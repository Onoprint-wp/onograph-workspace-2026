# Gates G0-G7 et logique Go/No-Go

| Gate | Conditions minimales | Resultat si preuve manque |
| --- | --- | --- |
| G0 | Probleme, cibles, objectifs et indicateurs identifiables | `RECADRER` |
| G1 | Classification A-E et risque/maturite explicitement notes | `COMPLETER` |
| G2 | Acteurs, modules, ressources, droits, relations critiques et exceptions cartographies | `COMPLETER` |
| G3 | Architecture proportionnee, schema de donnees, states, auth, API selon profil; ADR si choix structurant | `NO-GO CONCEPTION` |
| G4 | Parcours prioritaires testes, hypotheses cles evaluees; accessibilite prise en compte | `ITERER` |
| G5 | Version candidate avec tests automatises couvrant chemins critiques et exceptions | `NO-GO RELEASE` |
| G6 | Zero blocage securite/metier ouvert; tests, performance et restauration justifies | `GO`, `GO CONDITIONNEL` ou `NO-GO` documente |
| G7 | Monitoring, support, rollback, responsable et plan de maintenance | `NO-GO EXPLOITATION` |

## Principes de blocage

- Bloquer release pour faille exploitable de privilege / tenant; incoherence financiere critique; perte de donnees irrecoverable; absence de base de traitement de donnees sensibles; IA autorisee a faire actions dangereuses hors controle; interruption sans recuperation requise pour mission critique.
- Un `GO CONDITIONNEL` est permis uniquement pour des defauts non bloquants, avec proprietaire, echeance et suivi. Pas pour les cas graves precedents.
- Les tests doivent montrer des resultats et dates; ne jamais ecrire «conforme» sur l'intuition.
- Sur systeme existant, recommander corrections par ordre P0 bloquant, P1 important, P2 amelioration.

## Trace des gates

`Gate ID | Statut | Hypotheses | Preuves consultees | Tests reussis/echoues | Risque residuel | Responsable | Date | Decision | Prochaine action`.

## Plan de tests minimal

- Positif : utilisateur autorise effectue l'action et obtient le bon resultat.
- Negatif : utilisateur sans autorisation, autre tenant, mauvais etat de ressource.
- Frontieres : chiffres extremes, prix 0 et negatifs interdits, dates, fuseaux, doublons, langue, mobile lent.
- Resilience : panne fournisseur, timeout, replay, double submit, coupure reseau, redemarrage app, serveur indisponible.
- Donnees : migration, sauvegarde + restauration, validite schema, corruption/dupes.
- UX : comprehension, accessibilite clavier, lecteur d'ecran si requis, prevention erreurs.
- IA : prompt injection, exfiltration, confusion source, absence de citation, outils a privilege, validation humaine.
