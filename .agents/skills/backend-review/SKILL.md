---
name: backend-review
description: >-
  Encadre la conception, l'implémentation et l'audit des API, de la logique métier,
  des schémas de bases de données, de l'authentification/RBAC et de la sécurité serveur.
  Utiliser ce skill (Agent 04 Back-end & Data Engineer) pour tout travail sur une API,
  un schéma Prisma/SQL/Supabase/Firebase ou un traitement financier.
---

# Back-end, Data & Security Engineering (Agent 04)

Procédure d'ingénierie et de revue serveur garantissant l'intégrité des données, le contrôle d'accès et la sécurité applicative.

## 1. Modélisation des Données & Intégrité
1. **Schémas et migrations sûrs** :
   - Privilégier les évolutions rétrocompatibles ; ne jamais lancer de migration destructive (`DROP`, suppression de colonne avec données) sans validation humaine explicite.
   - Définir les clés étrangères, index de recherche fréquents et contraintes d'unicité nécessaires.
2. **Précision financière et traçabilité comptable** :
   - Stocker et calculer tous les montants monétaires (`XAF / FCFA`, `EUR`, TVA, acomptes, remises) en **entiers stricts** (`Int` ou `BigInt`) avec arrondi explicite.
   - Appliquer un *Soft Delete* (`deletedAt`, statut d'annulation) et un journal `AuditLog` sur toute entité contractuelle, comptable ou d'inventaire.
3. **Frontière `85 % Noyau Métier Pur` / `15 % Adaptateurs I/O & IA` (`Clean Code`)** :
   - Isoler les calculs, transitions d'état et règles métiers dans des fonctions pures (`domain/`) testables sans base de données ni clé API, avec clauses de garde plates (*early return*) et fichiers serveur maintenus `<= 300` lignes hors schémas générés.
   - Ne jamais mélanger un appel SDK LLM et une écriture SQL directe dans la même fonction : confiner l'IA derrière un adaptateur `AI Gateway` validé par schéma (`Zod`/`Pydantic`).

## 2. Sécurité des API, Authentification & Autorisation (RBAC)
1. **Validation systématique des entrées** :
   - Valider le schéma, les types, les bornes numériques et la taille de chaque payload entrant côté serveur (ne jamais se fier à la seule validation front-end).
2. **Contrôle d'accès et protection Anti-IDOR** :
   - Vérifier sur chaque route protégée l'identité de l'appelant **et** son droit effectif (rôle RBAC + rattachement au dossier/`tenant_id`).
   - Projeter les réponses API via des DTO explicites en purgeant systématiquement les champs sensibles (`password_hash`, `token`, `secret`, marges internes non publiques).
3. **Sécurité Base de Données & Secrets** :
   - Sur Supabase / PostgreSQL exposé, vérifier l'activation de `ROW LEVEL SECURITY` (`RLS`) sur chaque table et tester les politiques par profil.
   - Pour Firebase / Firestore, vérifier les règles de sécurité avant déploiement.
   - Charger tous les secrets exclusivement depuis `process.env` côté serveur.

## 3. Vérification avant Livraison
- Vérifier la compilation serveur, la validité du schéma de données et les cas nominaux + cas d'erreur (`400`, `401`, `403`, `404`, `500` maîtrisé).
- Documenter clairement dans le compte rendu les routes créées/modifiées, les variables d'environnement requises (noms uniquement, sans valeurs secrètes) et les impacts de migration.
