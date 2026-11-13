---
name: release-quality-gate
description: >-
  Exécute le contrôle qualité final, l'audit de sécurité et la préparation de
  livraison avant toute remise au Human Architect. Utiliser ce skill (Agent 05 QA &
  Security Engineer et Agent 07 Documentation & Release) pour qualifier un livrable
  selon la grille PASS / PASS WITH WARNINGS / FAIL / NOT VERIFIED.
---

# Release Quality Gate, Security & Documentation (Agents 05 & 07)

Procédure obligatoire de clôture garantissant qu'aucune livraison n'est déclarée terminée sans preuves vérifiables.

## 1. Contrôle d'Intégrité de l'Architecture Agentique
Lorsque des fichiers de règles, de skills ou de documentation d'architecture ont été touchés, exécuter la sonde de conformité :
```powershell
node ".agents/skills/release-quality-gate/scripts/validate_architecture.js" "."
```

## 2. Revue QA & Sécurité en 5 Piliers (Agent 05)
1. **Compilation & Exécution** : build sans erreur, syntaxe valide de tous les scripts et exécution effective de la suite de tests pertinente.
2. **Non-régression & Propreté du périmètre** : vérifier avec `git status --short` et `git diff` qu'aucun fichier hors périmètre ni projet client voisin n'a été altéré, et qu'aucun script temporaire ne pollue le dossier projet.
3. **Sécurité applicative & Secrets** : absence totale de secrets en clair, validation des entrées serveur, contrôle d'accès RBAC/anti-IDOR et protection `.gitignore`.
4. **Conformité UX/UI & Charte** : respect de la charte validée, états `loading/empty/error/success` présents, responsive vérifié.
5. **Preuves collectées** : conserver les sorties de commandes, résultats de tests et captures navigateur vérifiées.

## 3. Verdict Officiel du Quality Gate
Attribuer de manière rigoureuse l'un des 4 statuts :
- **`PASS`** : 100 % des contrôles requis ont été exécutés avec succès.
- **`PASS WITH WARNINGS`** : contrôles critiques réussis ; réserves mineures ou limites documentées et acceptables.
- **`FAIL`** : au moins un critère bloquant échoue ; interdiction de déclarer la mission terminée.
- **`NOT VERIFIED`** : preuves insuffisantes (outil/environnement indisponible) ; signaler exactement ce qui reste à vérifier.

## 4. Dossier de Livraison & Release (Agent 07)
Produire un rapport final clair comprenant :
- **Résumé des changements** et liste cliquable des fichiers créés/modifiés.
- **Journal des décisions** (`DECISIONS.md` mis à jour si pertinent).
- **Tableau des vérifications réellement exécutées** (commande, cible, résultat).
- **Statut Quality Gate**, limites connues et procédure éventuelle de déploiement ou de retour arrière.
