---
name: digital-product-blueprint
description: "Diagnostiquer, classer, cartographier, architecturer et valider des produits numeriques web, mobile, SaaS/ERP/POS, e-commerce, automatisation et agents IA. Utiliser pour les briefs, audits de sites ou applications, PRD, architecture relationnelle, UX/UI, donnees, RBAC/RLS, offline-first, RAG, plans de tests, gouvernance ou instructions de developpement (Google Antigravity compris). Couvre les profils A a E et les parcours 1 Court, 2 Standard, 3 Critique; produit un diagnostic fonde sur des preuves, un Product Relational Blueprint et des gates Go/No-Go."
---

# Digital Product Blueprint - UDPF

## Mission

Conduire un processus repetable de diagnostic, strategie, architecture relationnelle, conception et verification, **proportionnel aux risques**. Ne pas confondre la famille du produit avec son niveau de criticite. Respecter les sources reelles, distinguer observe/verifie/hypothese/inconnu, et ne jamais affirmer qu'une fonctionnalite existe sans preuve.

## Demarrage et choix de la voie

1. Identifier l'intention de l'utilisateur : cadrage initial, audit d'existant, cartographie, architecture, UX/UI, revue de securite, plan d'execution, production d'un document, ou instructions pour un agent de developpement.
2. Identifier les entrees disponibles : brief, URL, captures, code, schemas SQL, flux, specification, documentation, logs et contraintes du client. Inspecter les sources disponibles; distinguer une page marketing d'un comportement implemente. Si l'utilisateur demande un audit actuel, verifier le site quand l'acces aux outils existe; signaler les pages privees non inspectees.
3. Determiner les profils combinables : **A** vitrine/landing; **B** web dynamique/e-commerce; **C** SaaS/ERP/POS multi-roles; **D** mobile/PWA offline-first; **E** automatisation/data/agents IA. Consulter uniquement les fiches utiles dans `references/profiles/`.
4. Determiner la criticite independamment du profil. Consulter `references/diagnostic.md`, puis, si des donnees structurees sont presentes, executer `scripts/assess.py`. Les profils A/B commencent aux parcours 1/2; les profils C/D/E au parcours 3. Toujours renforcer en presence d'un risque bloquant. Ne pas faire passer un score pour une certification.
5. Adapter le niveau de detail a la demande. Si l'utilisateur demande un diagnostic, ne pas inventer une implementation; s'il demande un blueprint, fournir les relations et decisions; s'il demande du code, appliquer les exigences et tests.
6. En l'absence de details essentiels mais sans blocage pour avancer, produire une **hypothese explicite** et un plan de verification. Ne pas imposer des outils ou frameworks sans raison.

## Processus universel - 8 gates

| Gate | Phase | Objet | Preuve requise |
| --- | --- | --- | --- |
| G0 | Comprendre | Problemes, publics, contexte, objectifs | Product brief et indicateurs |
| G1 | Diagnostiquer | Profil(s), risques, maturite, contraintes | Rapport de diagnostic, inconnues |
| G2 | Cartographier | Acteurs, objets, actions, liens, dependances | Cartes + registre de relations |
| G3 | Architecturer | Parcours, donnees, permissions, technique | Blueprint, ADR et criteres d'acceptation |
| G4 | Prototyper | UX, accessibilite, comprehension | Prototype et resultat de tests |
| G5 | Construire | Implementation incrémentale | Code, migrations, tests automatises |
| G6 | Verifier | Securite, fiabilite, conformite, metriques | Gate report Go/No-Go |
| G7 | Exploiter | Observabilite, support, maintenance | Monitoring, runbooks et retrospectives |

Lire `references/gates.md` pour conditions de passage, blocages et preuves. Une maquette reussie n'est pas une preuve de securite; une politique RBAC ecrite n'est pas une preuve de son enforcement.

## Diagnostic - 9 axes obligatoires

D1 strategie; D2 utilisateurs/contexte; D3 fonctionnel; D4 relationnel; D5 experience/UI/accessibilite; D6 donnees/vie privee; D7 securite/autorisations; D8 architecture/performance/resilience; D9 exploitation/gouvernance. Pour chacun : **faits, lacunes, risques, recommandations, test, responsable**. Lire `references/diagnostic.md`.

## Cartographie relationnelle - langage commun

Modeliser chaque relation : `ACTEUR -> ACTION/EVENT -> RESSOURCE -> ETAT`, sous `POLITIQUE/PERMISSION`, avec `PREUVE/TRACE`. Pour chaque lien : cardinalite, proprietaire, source, niveau de certitude, erreurs, droits, declencheur et consequence. Conserver des identifiants stables (`ACT-`, `REL-`, `MOD-`, `DATA-`, `SCR-`, `API-`, `EVT-`, `TEST-`). Utiliser plusieurs vues plutot qu'un graphique illisible. Voir `references/relational-model.md`.

Cartes frequentes : ecosysteme, roles/permissions, domaines/modules, sitemap/IA, user flows/wireflows, service blueprint, ERD, machines a etats, evenements/API, C4, synchronisation, agents/HITL, data lineage, erreurs et observabilite. Toujours une legende et la distinction **existant** / **cible**.

## Principes de conception non negociables

- **Decision par preuves :** baliser chaque affirmation `VERIFIE`, `OBSERVE`, `HYPOTHESE`, `INCONNU`. Les comparaisons, chiffres et evolutions temporelles se sourcent.
- **Securite et confidentialite :** moindre privilege, controle cote serveur, refus par defaut, isolation tenant, consentement et retention adaptes; ne pas exposer de secrets dans les livrables. Voir `references/engineering-trust.md`.
- **Accessibilite :** navigation clavier, focus, libelles, erreurs, contraste, tailles et cibles tactiles; WCAG 2.2 AA comme cible de conception sauf specification differente, ne pas promettre une conformite sans audit. Voir `references/experience.md`.
- **Design graphique :** hierarchie, typographie, structure, distinctivite et coherence; ne pas universaliser les emotions des couleurs. Tester les decisions avec des utilisateurs.
- **Operations critiques :** definir etat, reversibilite, idempotence, concurrence, piste d'audit, recouvrement et tests d'echec. Ne jamais confondre statut local d'une vente et confirmation de paiement externe.
- **IA :** distinguer `NONE`, `BUILD_TIME`, `PUBLIC_READONLY`, `TENANT_RAG_HITL` (ou `PRIVATE_RAG` + `HITL`), `OFFLINE_ASYNC_QUEUE`, `BATCH_WORKFLOW`; controler outils, contexte et permissions cote systeme, ne pas croire qu'un prompt suffit. Journaliser les decisions sensibles.
- **Limites du diagnostic :** l'absence de preuve ne signifie ni que le produit est conforme ni qu'il est defectueux; signaler les limites et proposer la verification.

## Regles de routage par profil (`Profils A a E` / `CU-A a CU-E`)

| Profil | Famille de Produit Final | Cas d'Usage Concrets (`Projet [X]`) | Parcours & Fiche a charger |
| :---: | --- | --- | --- |
| `Profil A` (`CU-A`) | Sites Vitrines & Landing Pages Haute Conversion | Landing page d'acquisition, site institutionnel, page d'offre evenementielle ultra-rapide (`< 500 ms`, bascule optique `20px`, entonnoir 7 temps, `Mode IA : NONE` ou `BUILD_TIME`). | Parcours 1 (Court) - `references/profiles/A-vitrine.md` |
| `Profil B` (`CU-B`) | Plateformes Web Dynamiques & E-Commerce | Site Next.js/Astro administrable, boutique en ligne, reservation, catalogue connecte ou assistant FAQ public encadre par AI Gateway (`PUBLIC_READONLY`). | Parcours 2 (Standard) - `references/profiles/B-transaction.md` |
| `Profil C` (`CU-C`) | Logiciels Metiers SaaS, ERP, POS & Portails Multi-Roles | Portail client/prestataire `RBAC`, caisse/stock multi-boutiques, CRM/facturation entiere `*_int`, base SQL `RLS`, `AuditLog` immuable et RAG prive (`TENANT_RAG_HITL` / HITL). | Parcours 3 (Critique) - `references/profiles/C-saas.md` |
| `Profil D` (`CU-D`) | Applications Mobiles Natives & PWA Offline-First | App iOS / Android (`Expo / React Native`) operant meme sans reseau (`SQLite local` + `SyncQueue`), stockage chiffre `expo-secure-store` et paiement mobile/carte (`OFFLINE_ASYNC_QUEUE`). | Parcours 3 (Critique) - `references/profiles/D-offline.md` |
| `Profil E` (`CU-E`) | Pipelines d'Automatisation, Data & Agents IA Batch | Extraction documentaire structuree, connecteurs API/webhooks verifies HMAC, traitements batch (`BATCH_WORKFLOW`) et tableaux de bord decisionnels. | Parcours 3 (Critique) - `references/profiles/E-automation.md` |

Pour les combinaisons, charger toutes les fiches impliquees, fusionner les exigences, appliquer **le gate le plus strict**, puis eviter les doublons documentaires.

## Sorties standards

Adapter les livrables a la demande; par defaut produire :
1. **Executive diagnostic** : contexte, profil(s), parcours, risques majeurs, inconnues, recommendation priorisee.
2. **Matrice D1-D9** : constats/justificatifs/gaps/decision/severite/test.
3. **Architecture relationnelle** : schema(s) + registre des liens + RBAC/ERD/flows selon les besoins.
4. **Product & Experience Blueprint** : domaines, sitemap, navigation par role, composants, donnees, API/evenements, erreurs, etats.
5. **Implementation plan** : lots, dependances, ADR, budget de performance, tests, responsables, gates.
6. **Go / No-Go** : preuves, blocages, risques residuels, prochaines actions.

Utiliser les modeles dans `templates/`: `brief.md`, `diagnostic.md`, `relational-blueprint.md`, `adr.md`, `agent-task.md`, `gate-report.md`, `data-contract.md`. Pour demarrer un dossier executable, lancer `scripts/scaffold.py`. Pour verifier sa completude, lancer `scripts/check_blueprint.py`.

## Format de rendu

Rediger en **francais professionnel**, distinguant faits, hypotheses, interpretation strategique, exigences normatives et choix de conception. Expliquer **pourquoi**, **impact concret**, **risque**, **validation**. Conserver les noms techniques dans leur langue d'origine (RBAC, RLS, DAG, Web Vitals, HITL). Mettre une synthese decisionnelle en tete, puis annexes detaillees selon la complexite. Ne pas remplir artificiellement les inconnues. Les guides internes ne sont pas une certification juridique, securitaire ou scientifique.

## Cas de test de reference

Voir `references/examples.md` pour la difference entre : `Projet [A]` (Vitrine/Acquisition `CU-A`), `Projet [B]` (E-commerce/Reservation `CU-B`), `Projet [C]` (SaaS/ERP/POS `CU-C` et hybride `C+D+E`), `Projet [D]` (App mobile terrain offline `CU-D`), `Projet [E]` (Pipeline data et extraction IA batch `CU-E`). Exemples illustratifs; ne pas en deduire des fonctions deployees sans audit.

## Execution des outils

- Recherche externe : seulement si approprie et disponible; citer les preuves avec dates; consulter documentation officielle pour exigences evolutives.
- Fichiers : inspecter les sources du projet avant de conclure. Aucun lien externe ne permet de deduire l'etat d'un backend prive.
- Design et code : generer seulement les artefacts demandes; valider et tester les scripts; distinguer les recommandations de leur implementation.
- Ne jamais manipuler un systeme de production ou une configuration sensible sans autorisation explicite et solution de retour arriere.
