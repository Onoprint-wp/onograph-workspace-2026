---
name: visual-validation
description: >-
  Exécute la validation navigateur et le contrôle visuel d'une interface web ou
  applicative sur desktop et mobile. Utiliser ce skill (Agent 06 Browser & Visual
  Validation) pour tester les parcours utilisateurs, relever les erreurs console/réseau,
  capturer des preuves visuelles et comparer au design attendu.
---

# Browser & Visual Validation Protocol (Agent 06)

Procédure de vérification réelle dans le navigateur afin d'attester du bon fonctionnement visuel et interactif d'une interface.

## 1. Choix de l'Outil Natif Disponible
1. **Sous-agent natif `browser` (`invoke_subagent` avec `TypeName: "browser"`, `Model: "flash"`)** :
   - Canal privilégié pour naviguer sur une application locale (`http://localhost:<port>`) ou une page web, cliquer, remplir des formulaires, tester le responsive et produire des captures vérifiées par `BROWSER_HOST_FACTS`.
   - Si une maquette locale sert de référence visuelle, la copier d'abord dans `<Artifact Directory Path>/browser_sandbox/references/<fichier>` et transmettre ce chemin complet au sous-agent.
   - Si un fichier doit être téléversé dans un champ `<input type="file">`, le copier dans `<Artifact Directory Path>/browser_sandbox/uploads/<fichier>` et transmettre uniquement `<fichier>`.
2. **Serveur MCP `chrome-devtools-mcp`** (complément d'inspection technique) :
   - Utilisable via `call_mcp_tool` (après lecture du schéma JSON dans `<appDataDir>\mcp\chrome-devtools-mcp\`) pour inspecter finement `list_console_messages`, `list_network_requests`, `get_css_styles` ou lancer `lighthouse_audit`.
3. **En cas d'indisponibilité ou de blocage d'origine** :
   - Ne jamais simuler une visite ni deviner le rendu ; classer explicitement le point en `NOT VERIFIED` et signaler le blocage exact au Human Architect.

## 2. Séquence de Contrôle Obligatoire

1. **Démarrage serveur éventuel** : si l'application nécessite un serveur local, le démarrer depuis le Principal Orchestrator (`run_command` avec `IsDaemon: true`), puis déléguer immédiatement l'ouverture de l'URL `localhost` au sous-agent `browser`.
2. **Test multi-résolutions** :
   - Contrôler le rendu **Desktop (`1440x900`)** et **Mobile (`375x812`)** : absence de texte tronqué, de superposition ou de barre de défilement horizontale imprévue.
3. **Parcours interactif réel** :
   - Tester la navigation principale, l'ouverture/fermeture des menus ou modales et la soumission des formulaires clés (cas valide + message d'erreur sur champ invalide).
   - **Arrêt immédiat** devant tout CAPTCHA, connexion de compte personnel ou paiement réel (relais manuel à l'utilisateur).
4. **Santé technique navigateur** :
   - Relever toute erreur JavaScript non gérée en console et toute ressource locale/API en échec (`4xx` / `5xx`).
5. **Preuves vérifiées** :
   - Croiser systématiquement le compte rendu du sous-agent `browser` avec le message système `BROWSER_HOST_FACTS` (origines visitées et chemin de capture certifiés par l'hôte).
6. **Planches et posters statiques générés hors serveur web (Windows)** :
   - En terminal sandboxé Windows, ne pas utiliser `msedge --headless --screenshot` ni `chrome --headless --screenshot` (sortie silencieuse sans fichier produit) ; générer les planches `.png` de manière déterministe via un script Python `Pillow` (`PIL`) placé dans `brain/<conversation-id>/scratch/`.
   - Inspecter systématiquement chaque image `.png` produite avec `read_file` avant livraison pour vérifier l'absence de débordement, de chevauchement ou de texte coupé aux bordures.
