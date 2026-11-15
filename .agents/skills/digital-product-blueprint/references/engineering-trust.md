# Architecture, securite, donnees et exploitation

## Principles transversaux

- Separation claire des interfaces publiques, interfaces authentifiees et services internes.
- Identifiants stables et contraintes en base; les validations frontales ne remplacent pas les controles serveur.
- Refus par defaut, moindre privilege, RBAC/ABAC contextualises, RLS en renfort SQL (pas substitut universel aux controles API).
- Donnees et secrets : classification, chiffrement adapte, stockage sur appareil, rotation, sauvegarde, politique d'effacement et de retention.
- Operations : etats, idempotence, verrous/contraintes de concurrence, compensations si transaction distribuee, gestion des retrys et dead-letter queues.
- Journal d'audit : champs acteur, horodatage, resource, operation, contexte, avant/apres autorise, origine et resultat; limiter PII et acces; append-only applicatif != immutabilite forte. Verification d'integrite, export externe/WORM selon risque.
- Paiement : confirmation uniquement apres preuve prestataire; statut demande / initie / confirme / echoue / annule / rembourse; ne pas deduire «paye» d'un callback non verifie.
- Observabilite : traces/logs/metriques, alertes utiles, SLIs/SLOs adaptes, triage d'incident et runbook; tests de restauration, pas seulement sauvegardes.
- En cas de derogation securite : expliquer le risque residuel et exiger decision responsable; ne pas donner un feu vert automatique.

## Socle de menaces a examiner

IDOR/BOLA, auth faible, CSRF selon architecture, XSS, injection SQL/NoSQL, secrets exposes, SSRF, webhook forge, fuite inter-tenant, elevage privilege, replay, supply chain, dependencies, echec de paiement, perte offline, injection de prompt/RAG et exces de capacite agentique. La presence d'un risque n'implique pas qu'il a ete observe; qualifier le statut.

## Standards et documentation vivante

- OWASP ASVS : https://owasp.org/www-project-application-security-verification-standard/
- OWASP API Security : https://owasp.org/API-Security/
- NIST SSDF : https://csrc.nist.gov/projects/ssdf
- NIST AI RMF : https://www.nist.gov/itl/ai-risk-management-framework
- C4 : https://c4model.com/
- Supabase RLS : https://supabase.com/docs/guides/database/postgres/row-level-security
- Expo SecureStore : https://docs.expo.dev/versions/latest/sdk/securestore/
- Expo SQLite : https://docs.expo.dev/versions/latest/sdk/sqlite/

Verifier version, date, applicability et contraintes du produit avant tout conseil normatif. La loi applicable depend des lieux, donnees et finalites; contacter un professionnel competent pour les exigences juridiques definitives.
