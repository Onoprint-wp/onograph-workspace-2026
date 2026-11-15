# Guide Pratique d'Exploitation pour les Projets ONOGRAPH

Ce guide explique comment utiliser concrètement l'architecture agentique **ONOGRAPH v1.0** au quotidien dans Google Antigravity, comment démarrer un nouveau projet et comment revenir en arrière si nécessaire.
Pour le déroulement séquentiel complet de bout en bout (**`SOP-00` à `SOP-06`**), consultez le runbook canonique : `docs/agent-architecture/MANUEL_PROCEDURE_MODEL_TO_REAL_PRODUCT.md` ainsi que son **mode d'emploi opérateur pas-à-pas** : `docs/agent-architecture/MODE_EMPLOI_MODEL_TO_REAL_PRODUCT.md`.

---

## 1. Fonctionnement Automatique au Quotidien

Dès l'ouverture du workspace `d:\BUREAU 2026\FORMATION ANTIGRAVITY` dans Antigravity :
1. **`AGENTS.md`**, **`.agents/rules/architecture.md`** et **`.agents/rules/security.md`** sont actifs automatiquement à chaque échange.
2. Les règles **`code-quality.md`** et **`design-system.md`** s'activent automatiquement dès que l'agent lit ou modifie un fichier de code ou d'interface correspondant à leurs motifs `glob`.
3. Les règles **`collaboration.md`** et **`testing.md`** ainsi que les **28 Skills prioritaires** (les 8 skills de `.agents/skills/` + les 16 skills de `06_ECOSYSTEME/` + les 4 skills `onograph-*` via `.agents/skills.json`) sont chargés à la demande selon votre brief, sans saturer la mémoire.

---

## 2. Recettes de Lancement par Type de Mission

### Cas A - Auditer, qualifier (`D1-D9`) ou cartographier un projet existant sans rien casser
```text
/plan
Utilise les skills project-audit et digital-product-blueprint sur @[dossier-projet-x] :
1. Dresse l'état technique, fonctionnel et relationnel actuel (axes D1 à D9 : VERIFIE / OBSERVE / HYPOTHESE / INCONNU) sans modifier aucun fichier métier.
2. Qualifie le profil (A à E), le parcours de gouvernance (1 à 3 via scripts/assess.py), le Registre Relationnel (ACT -> REL -> DATA -> EVT -> TEST) et propose un plan d'évolution vérifiable.
```

### Cas B - Concevoir ou refondre une interface UX/UI
```text
/plan
En appliquant ux-ui-review et frontend-implementation sur @[dossier-projet] :
- Objectif : [décrire l'écran ou le parcours]
- Contrainte : conserver strictement la charte graphique existante du projet
- Vérification attendue : test desktop/mobile et rapport visual-validation
```

### Cas C - Développer une fonctionnalité complète Front + Back en parallèle
```text
/plan /teamwork
Développe la fonctionnalité [nom] dans @[dossier-projet] selon le protocole ONOGRAPH :
1. Fige d'abord le contrat de données et le plan soumis à validation.
2. Délègue en parallèle Front-end (Agent 03) et Back-end (Agent 04) en mode workspace "share".
3. Exécute la recette QA/Sécurité (Agent 05), la validation navigateur (Agent 06) et livre le verdict release-quality-gate.
```

### Cas D - Lancer l'usine complète A-à-Z (`06_ECOSYSTEME/`) sur un nouveau client
Vos commandes maîtres existantes restent 100 % compatibles et bénéficient désormais de la priorité workspace :
- Site web / Landing page : `/master-web-az /teamwork /plan`
- SaaS / ERP / Portail métier : `/master-saas-az /teamwork /plan`
- Application mobile Expo / PWA : `/master-mobile-az /teamwork /plan`

---

## 3. Commandes Utiles de Vérification & Maintenance

### Lancer le bilan périodique complet en 1 clic (Hebdomadaire ou Mensuel, 100 % en français)
Par défaut, ce script ignore automatiquement les exercices pédagogiques marqués `.onograph-training-sample` afin de n'auditer que vos `Projets [X]` réels :
```powershell
# Rituel hebdomadaire (architecture, zéro-erreur, propreté Git, fraîcheur llms.txt et evals)
pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Hebdomadaire

# Rituel mensuel (MODEL -> REAL PRODUCT + Pré-Production Bloc 06 + ancienneté des Restore Drills)
pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Mensuel

# Optionnel : inclure aussi les exercices pédagogiques historiques (.onograph-training-sample)
pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Mensuel -IncludeTrainingSamples
```

### Configurer les Automatisations Planifiées Antigravity (`Automations -> Create with Prompt`)
Pour éviter que l'assistant `Create with Prompt` n'inspecte d'anciens exercices de formation lors de la création de la tâche planifiée, déléguez directement l'exécution à `run-periodic-audit.ps1` sans citer aucun sous-dossier client :

- **Automatisation n°1 (Hebdomadaire - chaque lundi à 09h00)** :
  ```text
  Chaque lundi à 09h00 dans ce workspace, exécute uniquement en lecture seule la commande `pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Hebdomadaire` sans ouvrir ni lire les dossiers marqués `.onograph-training-sample` et sans modifier aucun fichier. Rédige intégralement en français un bilan synthétique de 10 lignes maximum avec le verdict officiel (`PASS`, `PASS WITH WARNINGS`, `FAIL` ou `NOT VERIFIED`).
  ```
- **Automatisation n°2 (Mensuelle - le 1er de chaque mois à 09h00)** :
  ```text
  Le 1er de chaque mois à 09h00 dans ce workspace, exécute uniquement en lecture seule la commande `pwsh -NoProfile -File "docs/agent-architecture/run-periodic-audit.ps1" -Mode Mensuel` sans ouvrir ni lire les dossiers marqués `.onograph-training-sample` et sans modifier aucun fichier. Rédige intégralement en français un bilan synthétique de pré-production (`MODEL -> REAL PRODUCT` et `Bloc 06`) avec le verdict officiel par projet actif (`PASS`, `PASS WITH WARNINGS`, `FAIL` ou `NOT VERIFIED`).
  ```

### Vérifier la santé de l'architecture agentique à tout moment
```powershell
node ".agents/skills/release-quality-gate/scripts/validate_architecture.js" "."
```

### Auditer rapidement un sous-dossier projet en lecture seule
```powershell
pwsh -NoProfile -File ".agents/skills/project-audit/scripts/audit_workspace.ps1" -TargetPath "<chemin_du_projet_x>"
```

### Exécuter l'outillage `digital-product-blueprint` (`UDPF` : Triage `A-E`, Scaffold & Contrôle de Complétude)
```powershell
# 1. Initialiser le dossier UDPF dans un projet SOP-00 :
python ".agents/skills/digital-product-blueprint/scripts/scaffold.py" "Projet [X]" --profiles B,C --output "<chemin_du_projet_x>/01_CADRAGE_ET_STACK/udpf"

# 2. Calculer le triage de risque (0-24) et le parcours recommandé (1 Court, 2 Standard, 3 Critique) :
python ".agents/skills/digital-product-blueprint/scripts/assess.py" "<chemin_du_projet_x>/01_CADRAGE_ET_STACK/udpf/project_assessment.json"

# 3. Vérifier la complétude structurelle et les placeholders restants :
python ".agents/skills/digital-product-blueprint/scripts/check_blueprint.py" "<chemin_du_projet_x>"
```

### Vérifier la conformité typographique T0 (`zero_error_gate.js`)
```powershell
node "06_ECOSYSTEME/agency-guardrails-zero-error/scripts/zero_error_gate.js" "."
```

### Auditer un projet avant mise en production (`JWT`, `Secrets`, `Logs`, `Sauvegardes`)
```powershell
# Audit standard (signale les failles code en FAIL et le Restore Drill manquant en NOT VERIFIED)
node ".agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js" "<chemin_du_projet>"

# Coupe-circuit strict avant déploiement réel en production (exige Restore Drill = VALIDE)
node ".agents/skills/release-quality-gate/scripts/verify_production_gate_probe.js" "<chemin_du_projet>" --strict-prod
```

### Déployer cette architecture en 1 commande vers un autre projet ONOGRAPH
Le script réutilisable `install-onograph-architecture.ps1` copie `AGENTS.md`, `.agents/` (`rules`, `skills`, `hooks.json`, `skills.json`), `docs/agent-architecture/` et durcit `.gitignore` sans jamais écraser un fichier métier existant :
```powershell
# 1. Simulation sans écriture (-DryRun par défaut)
pwsh -NoProfile -File "docs/agent-architecture/install-onograph-architecture.ps1" -TargetWorkspace "D:\MES_WORKSPACES\MON_PROJET_X" -DryRun

# 2. Déploiement réel (+ initialisation Git optionnelle si absent)
pwsh -NoProfile -File "docs/agent-architecture/install-onograph-architecture.ps1" -TargetWorkspace "D:\MES_WORKSPACES\MON_PROJET_X" -Apply -InitGitIfMissing
```

### Activer le verrou déterministe `PreToolUse` (`.agents/hooks.json`)
Par défaut, `.agents/hooks.json` est livré avec `"enabled": false` pour ne pas modifier vos habitudes tant que vous ne le décidez pas. Pour activer l'interception automatique (`force_ask`) des commandes sensibles (`Remove-Item -Recurse`, `rm -rf`, `DROP TABLE`, `git reset --hard`, déploiements prod), passez `"enabled": true` dans `.agents/hooks.json`.

---

## 4. Procédure de Retour Arrière (Rollback de la Configuration)

Si vous souhaitez désinstaller ou réinitialiser uniquement la couche de configuration **ONOGRAPH Agent Architecture v1.0** sans toucher à aucun projet métier :

1. **Simulation à blanc (par défaut, ne supprime rien)** :
   ```powershell
   pwsh -NoProfile -File "docs/agent-architecture/rollback-architecture.ps1" -DryRun
   ```
2. **Exécution effective après vérification de la liste affichée** :
   ```powershell
   pwsh -NoProfile -File "docs/agent-architecture/rollback-architecture.ps1" -ConfirmRollback
   ```
3. **Alternative Git atomique** : l'installation étant isolée dans un commit dédié après le snapshot initial, vous pouvez également inspecter ou annuler ce commit avec `git log --oneline -n 5` puis `git revert <hash_commit_architecture>`.
