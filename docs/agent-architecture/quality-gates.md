# Protocole de Vérification, Sécurité & Quality Gates

Ce document codifie les contrôles obligatoires exigés avant toute clôture de tâche ou livraison client au sein de l'écosystème **ONOGRAPH**.

---

## 1. Les 4 Domaines de Contrôle Obligatoires

### 1.1 Design & UX
- Respect intégral du design system et de la charte graphique validée (charte propre du client sur un projet client ; charte officielle ONOGRAPH `#E7C02F` / `#5A1830` / `#282C35` / `#0a0f1d` sur les produits internes de l'agence).
- Rendu responsive vérifié sur desktop (`>= 1280px`), tablette (`768px`) et mobile (`375px`), sans débordement horizontal.
- Hiérarchie typographique claire, alignement `tabular-nums` sur les données numériques et financières.
- Conformité accessibilité WCAG 2.2 AA (labels de formulaires, navigation clavier, contrastes, `alt` pertinents, `prefers-reduced-motion`).
- Présence effective des états `loading`, `empty`, `error` et `success`.
- Élasticité bilingue `FR/EN` (`+30 %`) lorsque le projet est multilingue.

### 1.2 Ingénierie Logicielle
- Respect de la stack existante ; aucune réécriture générale ni dépendance superflue non justifiée.
- Réutilisation des composants, types et services déjà en place.
- Gestion explicite des erreurs et cas limites ; zéro bouton mort, lien inactif ou donnée fictive.
- Précision financière stricte en entiers (`XAF / FCFA`, `EUR`) sans arithmétique flottante binaire sur les montants.
- Encodage `UTF-8 sans BOM` et guillemets systématiques sur les chemins Windows contenant des espaces.

### 1.3 Sécurité, Exploitation & Pré-Production (`Bloc 06 : Infra x IA`)
- **JWT & Propagation d'identité** : zéro `jwt.decode()` sans vérification cryptographique, zéro `getSession()` serveur seul, zéro fallback secret codé en dur, stockage `HttpOnly/Secure` (Web) ou `expo-secure-store` (Mobile), et propagation de `{ user_id, tenant_id, role }` hors du prompt jusqu'au `RLS` et aux outils.
- **Secrets & Historique Git** : absence totale de clés, mots de passe ou jetons exposés dans le code courant, dans `git log` ou dans les rapports (`[REDACTED]` obligatoire), vérification HMAC sur tous les webhooks et `process.env` inaccessible aux outils de l'agent.
- **Logs & Traçabilité** : séparation entre logs techniques JSON masqués (*redaction* des en-têtes/tokens/PII + erreurs `500` muettes), trace IA (`trace_id`) et table métier `AuditLog` immuable.
- **Sauvegardes des 4 actifs & *Restore Drill*** (proportionné aux `Profils B à E`) : couverture Base SQL + Buckets fichiers sources + Prompts/Evals Git + `SyncQueue` Offline, consignée dans `PRODUCTION_READINESS.md`. Tant qu'un test réel de restauration (*Restore Drill*) n'est pas exécuté et daté, le verdict de mise en production reste `NOT VERIFIED`.
- Respect absolu des **10 contraintes de protection** définies dans `AGENTS.md` (aucune suppression non approuvée, aucune action autonome sur base de prod, déploiement prod, paiement, login sensible ou CAPTCHA, étanchéité stricte entre clients).

### 1.4 Assurance Qualité (QA)
- Compilation ou vérification syntaxique réussie.
- Exécution effective des tests unitaires, d'intégration et de non-régression pertinents.
- Contrôle navigateur réel (sous-agent `browser` certifié par `BROWSER_HOST_FACTS` ou `chrome-devtools-mcp`) dès qu'une interface utilisateur est créée ou modifiée.

---

## 2. Grille de Décision du Quality Gate

> **Règle d'or** : ne jamais confondre *absence d'erreur observée* et *réussite prouvée des tests*.

| Statut officiel | Conditions d'attribution | Décision de livraison |
|---|---|---|
| **`PASS`** | Tous les contrôles applicables ont été réellement exécutés et réussissent sans réserve bloquante ni majeure. | Livraison autorisée et soumise à acceptation humaine. |
| **`PASS WITH WARNINGS`** | Tous les contrôles critiques réussissent, mais des limites mineures ou réserves non bloquantes subsistent et sont explicitement documentées. | Livraison soumise à arbitrage du Human Architect avec liste claire des réserves. |
| **`FAIL`** | Au moins un contrôle critique (build, sécurité, intégrité des données, régression ou charte) échoue. | **Livraison bloquée** ; correction obligatoire avant nouvelle passe de vérification. |
| **`NOT VERIFIED`** | Un contrôle requis n'a pas pu être exécuté (environnement distant absent, service tiers hors ligne, accès non fourni). | **Validation partielle** ; signalement transparent des preuves manquantes et de la marche à suivre. |

---

## 3. Limite de la Boucle d'Auto-Correction

Lorsqu'un test ou un contrôle échoue :
1. Analyser la cause racine réelle (message d'erreur complet, pile d'exécution, fichier et ligne).
2. Appliquer un correctif ciblé et relancer le contrôle.
3. **Seuil d'arrêt obligatoire (3 essais maximum)** : si le même blocage persiste après 3 tentatives distinctes, **stopper immédiatement les éditions** sur ce point, documenter l'état propre du dépôt, exposer le diagnostic précis et proposer des options au Human Architect.
