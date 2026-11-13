# 📚 REGISTRE AUTO-APPRENANT DES LEÇONS & ERREURS ÉVITÉES (`LESSONS_LEARNED.md`)
*Mémoire immunitaire du projet - Lue au démarrage de chaque Vague (`T0`)*

| Date | Temps (`T1-T5`) | Catégorie (Loi 1 à 8) | Symptôme / Erreur Détectée | Correctif Appliqué & Règle Préventive |
| :--- | :---: | :---: | :--- | :--- |
| `2026-11-12` | `T0` | Loi 1 (Texte) | Présence de tirets cadratins `U+2014` générés par défaut | Purge automatique UTF-8 et remplacement par `-` ou `:` |
| `2026-11-12` | `T0` | Loi 3 (Finance) | Risque d'écart d'arrondi TVA en `Float` JS | Calcul exclusif en entiers (`Int` FCFA) avec `Math.round()` |
| `2026-11-12` | `T0` | Loi 4 (DB/RLS) | Connexion Prisma serverless saturée sur Vercel | Séparation `DATABASE_URL` (`?pgbouncer=true`) et `DIRECT_URL` + `RLS` actif |
