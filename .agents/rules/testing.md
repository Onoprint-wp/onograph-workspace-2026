---
trigger: model_decision
description: "Activer lors de la planification des tests, de la vérification fonctionnelle ou visuelle, et avant toute déclaration de fin de tâche (Quality Gate)."
---

# Protocole de Test, Vérification & Quality Gate

## 1. Principe de Preuve Obligatoire
- Ne jamais confondre **absence d'erreur observée** et **réussite des tests**.
- Aucune tâche ne peut être déclarée terminée sur la seule base que des fichiers ont été générés ou modifiés ; chaque livrable doit s'appuyer sur des vérifications réellement exécutées et traçables.
- **Verrou `MODEL -> REAL PRODUCT` (`SPEC_ONLY`)** : un dossier ne contenant que des cahiers des charges ou maquettes Markdown (`0` fichier exécutable) ne peut jamais recevoir le verdict `PASS` ; le classer obligatoirement en **`NOT VERIFIED` (`SPEC_ONLY`)**.
- **Clôture complète d'un `Projet [X]` (`SOP-05`)** : exiger la réussite conjointe de `verify_production_gate_probe.js` (avec `--strict-prod` pour `CU-B` à `CU-E`) et de `verify_deliverables_probe.js` sur `07_LIVRABLES_CLIENT/`.

## 2. Contrôles Minimums selon la Nature du Changement
- **Code applicatif / Scripts** : vérification syntaxique ou compilation (`tsc --noEmit`, `npm run build`, `node --check`, `python -m py_compile` ou exécution contrôlée PowerShell), exécution des tests unitaires/intégration pertinents et contrôle de non-régression.
- **Interfaces Web / UX-UI** : vérification du rendu réel sur résolutions desktop et mobile, inspection des erreurs console et des requêtes réseau en échec (via le sous-agent `browser` certifié par `BROWSER_HOST_FACTS` ou via `chrome-devtools-mcp`), et capture d'écran de preuve.
- **Configuration & Documentation** : validation syntaxique JSON/YAML, conformité des liens relatifs, respect de l'encodage UTF-8 et non-altération des fichiers hors périmètre (`git status` / `git diff`).

## 3. Classification Officielle du Quality Gate
Tout rapport de fin de tâche ou de livraison affiche explicitement l'un des 4 statuts suivants :
- **`PASS`** : tous les contrôles requis ont été exécutés et sont intégralement satisfaisants.
- **`PASS WITH WARNINGS`** : les contrôles critiques réussissent, avec des réserves mineures ou limites d'environnement documentées et acceptables.
- **`FAIL`** : au moins un critère bloquant (compilation, sécurité, régression fonctionnelle ou intégrité) échoue ; la livraison est bloquée jusqu'à correction.
- **`NOT VERIFIED`** : un contrôle requis n'a pas pu être exécuté faute d'outil, d'accès ou d'environnement ; l'absence de preuve est signalée explicitement au Human Architect.
