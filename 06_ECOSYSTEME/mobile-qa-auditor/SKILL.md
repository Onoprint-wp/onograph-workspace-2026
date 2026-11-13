---
name: mobile-qa-auditor
description: Orchestrateur QA & Auto-Correction v2.0 pour Applications Mobiles (Expo, React Native, Flutter & PWA Terrain Offline-First). Déploie 10 Fiches de Mission (1 Lead + 6 Sous-Agents d'Audit + 3 Correcteurs Cloisonnés), valide l'Émulateur ADB/iOS (avec Fallback Playwright Mobile), la résilience Mode Avion/Outbox SQLite, l'enclave matérielle SecureStore/Biométrie, la Thumb Zone >= 48x48px, le Clavier Virtuel/Safe Areas, les périphériques (Caméra QR, Bluetooth 80mm), la conformité Apple App Store / Google Play (Suppression de compte), la purge (diff === 0) et impose un STOP GATE humain.
---

# 📱 `/mobile-qa-auditor` (v2.0) - Orchestrateur QA & Auto-Correction pour Applications Mobiles (Expo / React Native / Flutter / PWA)

Ce skill s'exécute en **4 Phases** avec **10 Fiches de Mission complètes** (`1 Agent Principal` + `6 Sous-Agents d'Audit en lecture seule` + `3 Sous-Agents Correcteurs à périmètre exclusif`).

---

## 👑 Agent Principal - Lead QA & Architecte Mobile (v2.0)

1. **Objectif Métier** : Garantir qu'aucune application mobile ou PWA terrain ne soit publiée sur l'App Store / Google Play ou déployée auprès des équipes avec un crash en zone blanche (Mode Avion), un jeton stocké en clair hors `SecureStore`, un bouton masqué par le clavier virtuel, un rejet Store (absence de suppression de compte) ou une base polluée (`diff !== 0`).
2. **Skills Combinés** : `/teamwork`, `/goal`, `android_ui_verification`, `ios-debugger-agent`, `mobile-design`, `hig-foundations`, `playwright-skill`, `testing-qa`.
3. **Phase 0 - Auto-Découverte Mobile, Fallback Émulateur & Empreinte `fingerprintBefore`** :
   - Lire `.agents/teamwork/HANDOFF.md` + `app.json` / `package.json` / `pubspec.yaml` / `manifest.json` pour identifier le socle (**Expo / React Native / Flutter / PWA Offline-First**).
   - Exécuter `node scripts/universal_mobile_probe.js <chemin_projet>` pour capturer l'**Empreinte Initiale (`fingerprintBefore`)** et vérifier les prérequis statiques.
   - **Détection Émulateur & Mode Dégradé (*Graceful Fallback*)** :
     - Si un émulateur Android (`adb devices`) ou simulateur iOS est actif $\rightarrow$ exécuter les tests natifs via `android_ui_verification` / `ios-debugger-agent`.
     - Si aucun émulateur n'est démarré $\rightarrow$ basculer automatiquement sur Playwright Mobile (`390x844`, `hasTouch: true`, simulation `offline: true` et *Safe Areas*) sans bloquer l'audit, en le mentionnant dans le rapport.
4. **Phase 1 - Lancement Parallèle des 6 Sous-Agents d'Audit (Lecture Seule)** :
   - Déléguer simultanément l'inspection aux sous-agents **SA1 à SA6** et consigner l'avancement dans `.agents/teamwork/progress.md`.
5. **Phase 2 - Arbitrage & 3 Correcteurs Mobile Cloisonnés** :
   - Lancer **Correcteur A (`Écrans UI / Safe Areas / Clavier`)**, **Correcteur B (`Store Offline SQLite / Outbox / Hooks API`)** et **Correcteur C (`Config Native app.json / Permissions / Stores`)**.
   - **Hygiène Git Chirurgicale** : utiliser exclusivement `git add <fichier_1> <fichier_2>` (interdiction de `git add .`).
6. **Phase 3 - Purge Chirurgicale (`diff === 0`), Rapport Final & `STOP GATE`** :
   - Purger toutes les données `[TEST_QA]` (locales et serveur) et vérifier **`fingerprintAfter === fingerprintBefore` (`diff === 0`)**.
   - Générer `RAPPORT_AUDIT_QA_MOBILE.md` depuis [`resources/template_rapport_qa_mobile.md`](file:///d:/BUREAU%202026/FORMATION%20ANTIGRAVITY/06_ECOSYSTEME/mobile-qa-auditor/resources/template_rapport_qa_mobile.md).
   - **🛑 PORTE 4 (`STOP GATE` Humain)** : S'arrêter après le `100 % PASS` local avant tout build EAS / publication App Store, Google Play ou OTA.

---

## 🔍 PHASE 1 - FICHES DE MISSION DES 6 SOUS-AGENTS D'AUDIT MOBILE (LECTURE SEULE)

### 📲 Sous-Agent 1 (SA1) - Spécialiste Parcours E2E Mobile, Cycle de Vie OS (*Background/Kill*) & Deep Links

1. **Objectif Métier** : Vérifier que l'application survit aux interruptions réelles d'un téléphone (appel entrant, passage en arrière-plan, fermeture forcée par l'OS) sans perdre la saisie de l'utilisateur.
2. **Skills Combinés** : `android_ui_verification`, `ios-debugger-agent`, `playwright-skill`, `e2e-testing`.
3. **Périmètre d'Inspection** : Navigation principale (Tabs/Stack), parcours d'onboarding, création d'entité `[TEST_QA]`, gestionnaire d'état d'application (`AppState`) et schémas d'URL (*Deep Links*).
4. **Protocole de Vérification Détaillé** :
   - **Onboarding & Parcours Critique en $\le 3$ Taps** : Vérifier que l'action cœur de métier (scanner un QR, encaisser, pointer, valider un dossier) s'accompli en moins de 3 interactions.
   - **Résilience au Cycle de Vie OS (*Background / Foreground / Kill App*)** : Remplir un formulaire à 80 %, mettre l'application en arrière-plan puis la rouvrir $\rightarrow$ le brouillon doit être intact.
   - **Anti-Doublon Tactile** : Simuler un double-tap rapide sur le bouton de validation finale (`0` doublon envoyé).
5. **Critères d'Acceptation (*DoD*)** : `0` crash au changement d'état OS, brouillon conservé, `0` doublon au double-tap.
6. **Livrable au Coordinateur** : Journal E2E mobile pour Correcteurs A et B.

---

### 📡 Sous-Agent 2 (SA2) - Spécialiste Résilience *Offline-First*, Mode Avion, SQLite/IndexedDB & Sync `Outbox`

1. **Objectif Métier** : Garantir une continuité opérationnelle totale à 100 % dans les zones blanches réseau (chantiers, routes RN3, sous-sols, coupures data).
2. **Skills Combinés** : `testing-qa`, `playwright-skill`, `database-design`.
3. **Périmètre d'Inspection** : Base locale embarquée (`SQLite`, `WatermelonDB`, `PGlite`, `IndexedDB`), file d'attente `Outbox`, Service Worker et logique de reconnexion.
4. **Protocole de Vérification Détaillé** :
   - **Test du Mode Avion Actif** : Couper le réseau (`offline: true` ou `adb shell cmd connectivity airplane-mode enable`), créer 3 opérations `[TEST_QA]` $\rightarrow$ vérifier l'enregistrement immédiat en base locale et le retour visuel rassurant (*« Enregistré hors-ligne - En attente de synchronisation »*).
   - **File `Outbox` Idempotente & Reconnexion** : Rétablir le réseau $\rightarrow$ vérifier que la file `Outbox` vide automatiquement les 3 opérations avec une **clé d'idempotence UUID** (aucune perte, aucun doublon si le réseau bagotte).
   - **Gestion des Conflits (*Last-Write-Wins* ou Journal de Fusion)** : Vérifier qu'une donnée modifiée hors-ligne ne provoque pas d'écran blanc à la synchronisation.
5. **Critères d'Acceptation (*DoD*)** : `100 %` des actions critiques disponibles en Mode Avion, synchronisation `Outbox` idempotente sans perte ni doublon.
6. **Livrable au Coordinateur** : Rapport de résilience Offline pour le Correcteur B.

---

### 🛡️ Sous-Agent 3 (SA3) - Spécialiste Sécurité Mobile, Enclave `SecureStore`, Biométrie & Anti-IDOR (`403`)

1. **Objectif Métier** : Protéger les jetons d'accès et les données financières même si le téléphone d'un agent ou d'un client est perdu, volé ou inspecté via ADB.
2. **Skills Combinés** : `security-auditor`, `idor-testing`, `broken-authentication`, `secrets-management`.
3. **Périmètre d'Inspection** : Stockage des tokens (`Expo SecureStore` / `Keychain` / `Keystore` vs `AsyncStorage`), verrouillage biométrique, appels API et logs console/ADB.
4. **Protocole de Vérification Détaillé** :
   - **Interdiction d'`AsyncStorage` en Clair pour les Secrets** : Vérifier que les JWT, Refresh Tokens et codes PIN sont stockés exclusivement dans l'enclave matérielle chiffrée (`expo-secure-store`, `react-native-keychain`).
   - **Verrouillage Biométrique / PIN au Retour d'Arrière-Plan** : Vérifier la demande d'authentification (`FaceID` / `TouchID` / `BiometricPrompt` ou PIN) après inactivité sur les écrans sensibles (Caisse, Portefeuille, Admin).
   - **Zéro Fuite dans les Logs (`console.log` / `adb logcat`) & Anti-IDOR (`403`)** : Vérifier qu'aucun mot de passe, token ou numéro de téléphone complet n'est imprimé dans les logs, et que l'API rejette (`403`) tout accès aux données d'un autre `tenant_id`.
5. **Critères d'Acceptation (*DoD*)** : Jetons 100 % dans `SecureStore`, `0` secret dans le bundle ou les logs, `100 %` des tests IDOR bloqués en `403`.
6. **Livrable au Coordinateur** : Audit de sécurité mobile pour Correcteurs B et C.

---

### 👆 Sous-Agent 4 (SA4) - Socle Ergonomie Tactile (`>= 48x48px`), *Safe Areas*, Clavier Virtuel & Mode Soleil/OLED

1. **Objectif Métier** : Assurer une utilisation rapide à une seule main (au pouce), en plein soleil tropical comme de nuit, sans qu'aucun champ ne soit caché par le clavier virtuel.
2. **Skills Combinés** : `mobile-design`, `hig-foundations`, `hig-patterns`, `ui-tokens`, `wcag-audit-patterns`.
3. **Périmètre d'Inspection** : Composants d'interface, `SafeAreaView`, `KeyboardAvoidingView`, `tokens.json`, `.stitch/designs/` sur viewports Smartphone (`390x844`, `360x800`) et Tablette POS (`1024x768`).
4. **Protocole de Vérification Détaillé** :
   - **Loi de Fitts Mobile & *Thumb Zone* ($\ge 48\times48\text{ px}$)** : Vérifier que tous les boutons d'action terrain, pavés numériques de billetage et contrôles de navigation mesurent au moins **`48x48 dp/px`** avec un espacement $\ge 8\text{ px}$.
   - **Test du Clavier Virtuel Ouvert (`KeyboardAvoidingView`)** : Ouvrir le clavier sur le champ le plus bas de chaque formulaire $\rightarrow$ le champ actif et le bouton `Valider` doivent remonter automatiquement et rester 100 % visibles.
   - **Respect des *Safe Areas* (Encoche / Dynamic Island / Barre Geste Basse)** : Vérifier qu'aucun titre ni bouton n'est tronqué par les zones système iOS/Android.
   - **Contraste Plein Soleil & Mode Sombre OLED** : Vérifier le respect de `tokens.json` (`60-30-10`) et un contraste WCAG AA $\ge 4.5:1$ ($\ge 7:1$ recommandé pour les écrans utilisés en extérieur).
5. **Critères d'Acceptation (*DoD*)** : `100 %` des cibles tactiles $\ge 48\times48\text{ px}$, `0` champ masqué par le clavier virtuel, *Safe Areas* respectées.
6. **Livrable au Coordinateur** : Captures écrans mobiles et correctifs UI pour le Correcteur A.

---

### 🔌 Sous-Agent 5 (SA5) - Spécialiste Périphériques Embarqués (Caméra QR, Bluetooth 80mm, GPS, Push) & Sobriété 3G/Batterie

1. **Objectif Métier** : Fiabiliser le dialogue avec le matériel physique du téléphone (scanner QR, imprimante thermique Bluetooth, appareil photo) tout en économisant la batterie et le forfait data 3G.
2. **Skills Combinés** : `mobile-design`, `performance-engineer`.
3. **Périmètre d'Inspection** : Modules Caméra/QR, Bluetooth ESC/POS 80mm, Géolocalisation, Notifications Push, compression d'images et gestion des permissions.
4. **Protocole de Vérification Détaillé** :
   - **Permissions *Just-in-Time* & Gestion du Refus** : Vérifier que les permissions (Caméra, GPS, Notifications, Bluetooth) ne sont demandées qu'au moment de l'action, précédées d'un écran explicatif rassurant, et que le refus affiche un mode alternatif (ex. saisie manuelle du code si la caméra est refusée) sans faire planter l'application.
   - **Compression Photo Locale avant Upload 3G (`<= 0.65`)** : Vérifier que toute photo prise par l'appareil (preuve de livraison, reçu, pièce jointe) est redimensionnée et compressée localement ($\le 300\text{ Ko}$, qualité `0.65`) avant l'envoi réseau.
   - **Sobriété Batterie & Mémoire** : Vérifier l'arrêt immédiat du flux Caméra/GPS dès que l'utilisateur quitte l'écran concerné (`useEffect cleanup`).
5. **Critères d'Acceptation (*DoD*)** : Mode dégradé fonctionnel en cas de permission refusée, compression photo active, `0` fuite mémoire Caméra/GPS.
6. **Livrable au Coordinateur** : État des périphériques et optimisations pour Correcteurs A, B et C.

---

### ⚖️ Sous-Agent 6 (SA6) - Socle Conformité Apple App Store, Google Play, RGPD & `0` Tiret IA (`U+2014`)

1. **Objectif Métier** : Éviter tout rejet lors de la revue Apple App Store / Google Play et garantir une rédaction 100 % humaine conforme aux 6 Cahiers des Charges.
2. **Skills Combinés** : `gdpr-data-handling`, `lex`, `avoid-ai-writing`, `expo-deployment`.
3. **Périmètre d'Inspection** : Écran Profil/Paramètres, `app.json`, `Info.plist`, `AndroidManifest.xml`, *Privacy Manifest* (`PrivacyInfo.xcprivacy`), textes de l'application.
4. **Protocole de Vérification Détaillé** :
   - **Flux Obligatoire de Suppression de Compte In-App (Apple Guideline 5.1.1(v) & Google Play)** : Si l'application permet de créer un compte, vérifier la présence d'un bouton accessible dans `Profil / Paramètres -> Supprimer mon compte` avec confirmation explicite et anonymisation/suppression effective.
   - **Chaînes deJustification des Permissions (`NSCameraUsageDescription`, etc.)** : Vérifier dans `app.json` / `Info.plist` que chaque permission système possède une phrase explicative claire en français (zéro texte générique refusé par Apple).
   - **Conformité **CCÉditorial** (`U+2014 = 0`)** : Vérifier `0` tiret cadratin IA (`-`) et `0` mot banni dans tous les écrans et messages d'alerte.
5. **Critères d'Acceptation (*DoD*)** : Suppression de compte in-app opérationnelle, descriptions de permissions conformes Stores, `0` caractère `U+2014`.
6. **Livrable au Coordinateur** : Liste des correctifs de conformité pour Correcteurs A et C.

---

## 🛠️ PHASE 2 - FICHES DE MISSION DES 3 SOUS-AGENTS CORRECTEURS MOBILE CLOISONNÉS

> **Règle d'Or Anti-Collision & Git Chirurgical** : Chacun des 3 correcteurs intervient exclusivement sur son périmètre de fichiers et commite via `git add <fichier_1> <fichier_2>` (interdiction de `git add .`).

### 🎨 Correcteur A - Chirurgien Écrans UI, *Safe Areas*, Clavier Virtuel & Tactile (`48px`)
- **Périmètre d'Écriture Exclusif** : `src/screens/`, `src/components/`, `app/` (vues et styles). *(Interdiction de modifier le store SQLite ou `app.json`)*.
- **Mission** : Corriger tous les `FAIL` de **SA1 (UI)**, **SA4** et **SA6 (UI)** (`SafeAreaView`, `KeyboardAvoidingView`, boutons $\ge 48\times48\text{ px}$, écran de suppression de compte et suppression des `U+2014`).

### 💾 Correcteur B - Chirurgien Store Offline (SQLite / `Outbox`), `SecureStore` & Hooks Périphériques
- **Périmètre d'Écriture Exclusif** : `src/store/`, `src/db/`, `src/services/`, `src/hooks/`, `sw.js`. *(Interdiction de toucher aux styles ou aux manifestes natifs)*.
- **Mission** : Corriger tous les `FAIL` de **SA2**, **SA3** et **SA5** (persistance Mode Avion, file `Outbox` avec UUID idempotent, migration des tokens vers `SecureStore`, compression photo `0.65` et nettoyage des écouteurs Caméra/GPS).

### ⚙️ Correcteur C - Chirurgien Configuration Native, Permissions & Conformité Stores
- **Périmètre d'Écriture Exclusif** : `app.json`, `eas.json`, `Info.plist`, `AndroidManifest.xml`, `PrivacyInfo.xcprivacy`, `manifest.json`.
- **Mission** : Corriger tous les `FAIL` de **SA6 (Stores)** et **SA5 (Permissions)** (déclarations exactes des permissions iOS/Android, icônes/Splash, configuration Deep Links et règles de sécurité réseau).
