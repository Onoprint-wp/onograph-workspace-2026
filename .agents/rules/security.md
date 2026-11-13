---
trigger: always_on
description: "Règles impératives de sécurité applicative, protection des secrets, permissions d'exécution et garde-fous de production."
---

# Sécurité Applicative & Protection des Environnements

## 1. Gestion des Secrets et Identifiants
- Ne jamais écrire en clair de clés API, jetons OAuth, mots de passe ou chaînes de connexion dans le code source, les fichiers Markdown, les Artefacts ou les comptes rendus. Masquer toute valeur sensible détectée lors d'un audit par `[REDACTED]`.
- Vérifier que `.gitignore` exclut `.env`, `.env.*` (hors `.env.example`), `*.pem`, `*.key`, `*.db` et tout dossier `_COFFRE_ACCES_HORS_GIT/` avant le moindre commit.
- Côté front-end (`Next.js`, `Vite`, `Expo`), ne jamais exposer de clé d'administration serveur (telle qu'une clé `SERVICE_ROLE` ou secrète Stripe) dans une variable publique accessible au navigateur.

## 2. Contrôle d'Accès, Validation et Base de Données
- Valider et typer systématiquement toutes les entrées externes côté serveur (paramètres d'URL, corps JSON, formulaires, téléversements) et échapper les sorties dynamiques contre les injections XSS et SQL.
- Protéger tout endpoint métier contre les accès directs non autorisés (anti-IDOR : vérifier systématiquement l'appartenance de la ressource à l'utilisateur ou au `tenant_id` authentifié).
- Sur toute base PostgreSQL / Supabase, activer `ROW LEVEL SECURITY` (`RLS`) avec des politiques explicites avant exposition.
- Sur les données financières et comptables (factures, écritures, commandes), proscrire la suppression physique au profit d'une annulation tracée (*Soft Delete* / écriture d'avoir + journal d'audit).

## 3. Opérations Interdites sans Validation Humaine Directe
- **Production & Données** : aucune migration destructive (`DROP`, `TRUNCATE`, suppression de colonne) ni déploiement vers un environnement de production sans accord explicite.
- **Navigation & Flux Sensibles** : arrêt immédiat devant tout CAPTCHA, défi anti-robot, écran d'authentification personnelle ou tunnel de paiement réel ; demander le relais manuel du Human Architect.
- **Système Hôte** : ne jamais tenter de contourner une restriction de permission terminal, un pare-feu ou un bac à sable (`browser_sandbox`).
