---
name: mobile-builder-pro
description: Orchestrateur de Construction d'Applications Mobiles & Devis Mobile (Temps 3C : Expo, React Native, Flutter & PWA Terrain Offline-First). Déploie 6 Fiches de Mission (1 Lead + 5 Constructeurs cloisonnés) intégrant la Chorégraphie MotionSites Devis Mobile (Sticky Bottom Live Quote + Number Ticker), le Filtre unslop, le Bilinguisme i18n FR/EN (+30%), le Thème Light / Dark OLED / Sun Mode (>= 7:1), le Moteur Offline-First (SQLite/IndexedDB + Outbox UUID), l'Enclave SecureStore/Biométrie, la Thumb Zone >= 48x48px et la Conformité Apple App Store / Google Play.
---

# 📱 `/mobile-builder-pro` - Orchestrateur de Construction de A à Z pour Applications Mobiles & Devis Mobile (`Expo / React Native / Flutter / PWA`)

Ce skill constitue le **Temps 3C (`T3C`)** de la chaîne chronologique et peut aussi être lancé **en Tir Direct (`Mode SPRINT ~11 min`)**. Il déploie **6 Fiches de Mission complètes** (`1 Agent Principal` + `5 Sous-Agents Constructeurs à périmètre exclusif`).

---

## 👑 Agent Principal - Lead Architecte Mobile & Coordinateur du Build

1. **Objectif Métier** : Construire une application mobile ou une application de devis mobile fluide à `60 fps` (classée n°1 selon les critères *MotionSites* du benchmark), 100 % fonctionnelle en Mode Avion (`SQLite`/`Outbox`), bilingue (`FR/EN`) et prête pour l'App Store / Google Play.
2. **Skills Combinés** : `/teamwork`, `mobile-design`, `hig-foundations`, `hig-patterns`, `design-spells`, `expo-deployment`.
3. **Phase 0 - Autonomie Sprint (3 Questions Flash) & Verrouillage du Contrat `Outbox`** :
   - Lire `.agents/teamwork/HANDOFF.md` (ou poser max 3 questions fermées avec `(Recommandé)` en Mode Sprint).
   - Figer le schéma local embarqué et le format de la file `Outbox` (`{ id_uuid, action, payload, tenant_id, created_at }`).
4. **Phase 1 - Lancement Coordonné des 5 Sous-Agents Constructeurs (B1 à B5)** :
   - Commits chirurgicaux obligatoires (`git add <fichier_1> <fichier_2>`, interdiction de `git add .`).
5. **Phase 2 - Contrôle de Build (`verify_mobile_build_probe.js`)** avant `/mobile-qa-auditor`.

---

## 🏗️ FICHES DE MISSION DES 5 SOUS-AGENTS CONSTRUCTEURS MOBILE CLOISONNÉS

### 💾 Constructeur B1 - Architecte Moteur *Offline-First* (`SQLite` / `IndexedDB`), File `Outbox` & Survie OS

1. **Objectif Métier** : Garantir zéro perte de saisie en zone blanche réseau (Mode Avion) ou lors de la fermeture de l'app par l'OS mobile.
2. **Skills Combinés** : `database-design`, `react-patterns`.
3. **Périmètre d'Écriture Exclusif** : `src/db/`, `src/store/offline/`, `sw.js`.
4. **Protocole de Construction** :
   - Base locale embarquée + file **`Outbox`** avec clé d'idempotence `UUID v4`, synchronisation automatique au retour réseau (`NetInfo`) et sauvegarde instantanée des brouillons sur `AppState` (*Background / Inactive*).
5. **Critères d'Acceptation (*DoD*)** : `100 %` fonctionnel en Mode Avion, synchronisation idempotente sans doublon.

---

### 🛡️ Constructeur B2 - Ingénieur Sécurité Mobile (`SecureStore`), Biométrie & Client API Multi-Tenant

1. **Objectif Métier** : Protéger les jetons et les transactions dans l'enclave matérielle du téléphone.
2. **Skills Combinés** : `security-auditor`, `broken-authentication`.
3. **Périmètre d'Écriture Exclusif** : `src/services/auth/`, `src/services/api/`, `src/hooks/useSecurity.ts`.
4. **Protocole de Construction** :
   - Stockage exclusif des JWT/PIN dans `Expo SecureStore` / `Keychain` / `Keystore` (interdiction d'`AsyncStorage` en clair), verrouillage biométrique (`FaceID`/`Empreinte`) et isolation `tenant_id`.
5. **Critères d'Acceptation (*DoD*)** : `0` secret dans `AsyncStorage` ou dans les logs.

---

### 👆 Constructeur B3 - Développeur UI Tactile (`48px`), Devis Mobile `MotionSites` (*Sticky Live Quote*), `i18n FR/EN` & `Dark OLED / Sun Mode`

1. **Objectif Métier** : Appliquer la chorégraphie qui a classé **`MotionSites` 1er sur l'application de devis mobile** : ergonomie au pouce en $\le 3\text{ taps}$, barre de prix collante animée et lisibilité plein soleil.
2. **Skills Combinés** : `mobile-design`, `hig-foundations`, `ui-tokens`, `design-spells`, `swiftui-liquid-glass`.
3. **Périmètre d'Écriture Exclusif** : `src/screens/`, `src/components/`, `app/`, `locales/fr.json`, `locales/en.json`.
4. **Protocole de Construction** :
   - **Configurateur de Devis Mobile / Pré-Diagnostic (*Sticky Bottom Live Quote*)** : Barre inférieure collante dans la *Thumb Zone* affichant le total (`tabular-nums`) qui s'anime en `150 ms` (*Number Ticker*) à chaque option touchée tout en respectant $\text{Prix}(Q+1) \ge \text{Prix}(Q)$.
   - ***Safe Areas*, Clavier Virtuel & Tactile (`>= 48x48px`)** : `SafeAreaView` + `KeyboardAvoidingView` sur tous les écrans (aucun champ masqué par le clavier), boutons élastiques supportant `+30 %` de texte `FR/EN`.
   - **Triple Thème (`Light` / `Dark OLED` / `Sun Mode >= 7:1`)** et `4/4` états UX.
5. **Critères d'Acceptation (*DoD*)** : Cibles $\ge 48\times48\text{ px}$ dans la *Thumb Zone*, *Sticky Live Quote* fluide à `60 fps`, `0` débordement `FR/EN`.

---

### 🔌 Constructeur B4 - Intégrateur Périphériques (Caméra QR Sticker SAV, Bluetooth 80mm, GPS) & Compression 3G (`0.65`)

1. **Objectif Métier** : Connecter l'application au monde physique (scan des **Stickers SAV QR Code**, impression thermique Bluetooth 80mm, photos terrain compressées).
2. **Skills Combinés** : `mobile-design`, `performance-engineer`.
3. **Périmètre d'Écriture Exclusif** : `src/modules/hardware/`, `src/utils/media.ts`.
4. **Protocole de Construction** :
   - Écrans de pré-permission *Just-in-Time* (avec saisie manuelle de repli si refus), scanner QR pour lire les Stickers SAV collés sur les machines, impression Bluetooth ESC/POS 80mm, compression photo locale (`0.65`, $\le 300\text{ Ko}$) et libération mémoire (`cleanup`).
5. **Critères d'Acceptation (*DoD*)** : Repli manuel actif, compression `0.65` opérationnelle, `0` fuite capteur.

---

### 🍎 Constructeur B5 - Spécialiste Conformité Apple App Store, Google Play & Suppression de Compte In-App

1. **Objectif Métier** : Garantir l'acceptation immédiate par Apple et Google lors de la revue Store.
2. **Skills Combinés** : `expo-deployment`, `gdpr-data-handling`, `avoid-ai-writing`.
3. **Périmètre d'Écriture Exclusif** : `app.json`, `eas.json`, `Info.plist`, `AndroidManifest.xml`, `PrivacyInfo.xcprivacy`, `manifest.json`, `src/screens/DeleteAccountScreen.tsx`.
4. **Protocole de Construction** :
   - Flux obligatoire de **suppression de compte in-app** (Apple Guideline 5.1.1(v) & Google Play), justifications de permissions en français/anglais dans `app.json` et `0` tiret `U+2014`.
5. **Critères d'Acceptation (*DoD*)** : Suppression de compte fonctionnelle, `app.json` / `PrivacyInfo.xcprivacy` complets.
