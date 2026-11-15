# Grille universelle de diagnostic et classification

## Table des matieres
1. Contrat d'entree
2. Neuf axes D1-D9
3. Notation des risques
4. Maturite et preuves
5. Regles de decision et hard stops
6. Plan de recherche

## 1. Contrat d'entree

Identifier : nom, URL ou repository, etat (idee, prototype, production), pays/secteur, public, valeur, profil(s), canaux, donnees, operations sensibles, stack **verifiee** ou hypothetique, mode IA, dependances externes, equipe, budget et delai. S'il manque des donnees, noter `INCONNU`; ne pas deduire la stack a partir de visuels ou d'un domaine.

Pour un existant, demander ou rechercher si disponible : routes publiques, captures, sitemap, repo, ERD, RLS, API, evenements, facturation, systeme de roles, logs anonymises, analytics, retours clients, rapport de securite et plan de deploiement. Indiquer couverture de l'audit (public / authentifie / code / donnees / infra).

## 2. Axes

| Axe | Questions essentielles | Sources et tests privilegies |
| --- | --- | --- |
| D1 Strategie | A qui sert-on ? Quel probleme, quelle concurrence, quel resultat chiffrable ? | Entretiens, offre, analytics, positionnement, hypothese |
| D2 Utilisateurs | Personas reels, numeratie, appareils, langue, connexion, handicap, contraintes culturelles ? | Entretiens, tests contextuels, parcours observes |
| D3 Fonctionnel | Principales operations, regles, exceptions, ordre et dependances ? | Specification, demos, traces, diagrammes et tests |
| D4 Relationnel | Qui peut agir sur quoi, sous quelle condition, et avec quelle propagation ? | Registre de relations, workflow, event map, ERD |
| D5 UX/UI | Hierarchie, navigation, disponibilite, erreurs, accessibilite, memorisation ? | Taches testees, heuristiques, WCAG, prototypes |
| D6 Donnees | Sources de verite, cardinalites, retention, export, consentement, paiement ? | Schema, registre, data lineage, quality checks |
| D7 Securite | Menaces, moindre privilege, fraude, authentification, autorisation, audit ? | Threat model, ASVS, tests d'acces et de secrets |
| D8 Technique | Performance, idempotence, resilience, backup, compatibilite, observabilite ? | RUM, load test, DR test, architecture, CI/CD |
| D9 Exploitation | Propriete, support, alertes, SLA interne, cout, rollback, roadmap ? | Runbooks, SLO, alerte, process de changement |

Pour chaque axe produire `constats, preuve/source/date, statut, lacunes, gravite, action, responsable, test, decision`.

## 3. Modele de risque (triage interne, pas une norme)

Huit facteurs notes 0 (absent/faible) a 3 (fort), chacun sur la base du dommage **plausible** :

1. Impact de la defaillance metier.
2. Sensibilite des donnees.
3. Transactions financieres et irreversible.
4. Complexite des roles/tenants.
5. Dependances externes et webhook.
6. Disponibilite/hors ligne/synchronisation.
7. Autonomie IA/effets externes.
8. Contrainte legale/reglementaire.

Total 0-24 : 0-7 = parcours indicatif 1, 8-14 = 2, 15-24 = 3. Plancher de profil : A=1, B=2, C/D/E=3. Une condition critique => parcours 3 independamment du score. Une fonction hors ligne ou agent IA **n'implique pas automatiquement** risque eleve si inactive; classer selon le perimetre reel. Scores et seuils sont des conventions a calibrer, non des seuils ISO/NIST.

### Declencheurs de vigilance obligatoire (hard stops de validation)

- Acces horizontal ou inter-tenant non autorise.
- Paiement non rapproche ou double debit possible sans controles.
- Donnees tres sensibles sans base de traitement ni controle de destinataires.
- Action externe sensible executee par IA sans permission technique/humaine suffisante.
- Perte silencieuse de donnees offline, conflits non resolus pour les operations critiques.
- Incident sans plan de reprise, aucune sauvegarde/verif de restauration en contexte critique.
- Revendication de conformite sans tests probants.

Differencier `Risque bloquant avant publication` de `Question ouverte de cadrage`.

## 4. Maturite : ne pas additionner aux risques

0 absent, 1 declare, 2 documente, 3 teste, 4 pilote/mesure. Appliquer par D1-D9; ajouter le taux de couverture de preuve. N'attribuer une note que si les documents ou tests existent; inconnu si impossibilite de constater. Ne jamais calculer un taux de conformite comme moyenne de cases vides.

## 5. Decision

Produire `Profil(s)`, `Parcours cible`, `Raisons`, `Top 5 risques`, `Top 5 opportunites`, `P0/P1/P2`, `preuves manquantes`, `gates exigibles`. Recommander au besoin un MVP plus restreint ou une verification supplementaire; ne pas promouvoir un produit pour raison purement esthetique.

## 6. Recherche et rigueur

- L'etat actuel d'une page web n'etablit pas que les API marchent ou que les autorisations sont bonnes.
- Une affirmation commerciale («100% ATS», «LCP <500ms», «audit immuable») n'est pas une verification independante.
- Mesurer la performance selon des metriques : TTFB, LCP, INP, CLS, p75, appareils/reseau, RUM vs laboratoire.
- Le chiffre `20px` de «bascule optique» et l'«entonnoir 7 temps» sont des conventions projet; definir les regles avant de les tester.
- Cadre camerounais : analyser lois et obligations applicables au projet, notamment les donnees personnelles; toujours verifier les textes et modalites en vigueur au moment de la mission. Ne pas se substituer a un avis juridique.
