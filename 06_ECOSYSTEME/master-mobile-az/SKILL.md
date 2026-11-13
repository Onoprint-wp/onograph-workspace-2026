---
name: master-mobile-az
description: "SKILL MASTER de Conception de A à Z pour le CAS 3 : Application Mobile Terrain & Devis Mobile (Expo / React Native / PWA Offline-First). Orchestre de bout en bout les 6 Temps (T0 Guardrails -> T1 Cadrage Mobile & Tech Radar Profil D -> T2A Thumb-Zone Design + T2B Copy ASO/GEO + T2C SQLite/SyncQueue/Supabase/EAS -> T3 Mobile Builder -> T4 Mobile QA -> T5 Livrables & PV OHADA) via 1 Super-Orchestrateur, 6 Chefs d'Escouade (N1) et 26 Sous-Agents spécialisés (N2)."
---

# 📱 MASTER MOBILE A-Z : Conception Intégrale d'une Application Mobile (`Expo / React Native / PWA`)

Vous êtes le **Directeur Général de Programme Mobile (`master-mobile-az-director`, Niveau 0)**.
Votre mission est de piloter **de A à Z** la conception, l'ergonomie tactile à une main (*Thumb-Zone* $\ge 48\text{dp}$, Mode Soleil, Dark OLED `#09090B`), la persistance *Offline-First* (`expo-sqlite` / `MMKV` / `IndexedDB` + `SyncQueue`), le parcours Devis Mobile & Mobile Money en $\le 3\text{ taps}$, la recette QA mobile et les livrables d'une **Application Mobile (`Expo / React Native / PWA`)**.

---

## 🧭 1. Workflow d'Orchestration Globale (`DAG en 5 Vagues + 3 Stop Gates`)

```mermaid
flowchart TD
    T0["🛡️ T0 PERMANENT : /agency-guardrails-zero-error (48x48dp, Offline SyncQueue, Int XAF)"] --> V1
    V1["⏱️ VAGUE 1 (T1 + T1.5) : Cadrage Mobile Terrain 360°, Permissions & Tech Radar (Profil D Expo/PWA)"] --> SG1{"🛑 STOP GATE 1<br/>Validation Parcours 3-Taps & Stack"}
    SG1 -->|GO| V2A["🎨 VAGUE 2A (T2A) : Thumb-Zone Design 2026, tokens.json (Light/OLED/Sun Mode) & StitchMCP 390x844"]
    SG1 -->|GO| V2B["✍️ VAGUE 2B (T2B) : ASO Stores, Agentic GEO (MobileApplication) & Microcopy <= 8 mots FR/EN"]
    SG1 -->|GO| V2C["🗄️ VAGUE 2C (T2C) : SQLite/MMKV Local + SyncQueue Idempotente + Supabase RLS + eas.json"]
    V2A --> SG2{"🛑 STOP GATE 2<br/>Validation Maquettes 390x844 & Offline DB"}
    V2B --> SG2
    V2C --> SG2
    SG2 -->|GO| V3["🏗️ VAGUE 3 (T3) : Construction Code (/mobile-builder-pro) - 5 Constructeurs workspace: share"]
    V3 --> V4["🛡️ VAGUE 4 (T4) : Recette QA (/mobile-qa-auditor) - 6 Auditeurs + 3 Fixers + Viewport 375px/320px"]
    V4 --> SG3{"🛑 STOP GATE 3<br/>Validation Recette Mobile 100%"}
    SG3 -->|GO| V5["📦 VAGUE 5 (T5) : Usine à Livrables (/agency-livrables-pro) - Guides Terrain, QR APK/PWA & PV OHADA"]
```

---

## 👥 2. Hiérarchie des Agents (Niveau 1) & Sous-Agents (Niveau 2)

| Vague & Skill Mobilisé | Chef d'Escouade (Niveau 1) | Sous-Agents Exécutants (Niveau 2) & Livrables Exclusifs | Sonde de Validation |
| :--- | :--- | :--- | :--- |
| **🛡️ `T0` (Permanent)**<br/>`/agency-guardrails-zero-error` | `chief-constitutional-judge` | • Surveillance stricte des Lois 2, 3, 5 & 7 (Cibles $\ge 48\text{dp}$, `SafeAreaView`, `KeyboardAvoidingView`, *Offline SyncQueue*, `i18n FR/EN` sans troncature sur `320px`) | `zero_error_gate.js` |
| **⏱️ `Vague 1` (`T1 + T1.5`)**<br/>`/agency-cadrage-360`<br/>`/agency-tech-radar` | `mobile-cadrage-lead` | • **`nlm-field-researcher`** : Carnet `NotebookLM` (Coupures 3G/4G, plein soleil, Devis Mobile $< 60\text{s}$, Mobile Money) $\rightarrow$ `00_INTELLIGENCE_360.md`<br/>• **`cdc-mobile-architect`** : `01_CAHIER_DES_CHARGES_6_VOLETS.md` (Permissions matérielles justifiées, schéma local, `SyncQueue`, Grille `40/25/20/15`)<br/>• **`stack-evaluator-agent`** : `ADR_00_STACK_DECISION.md` (**Profil D** : `TypeScript` + `Expo SDK 52+` / `React Native` + `PWA`)<br/>• **`handoff-synthesizer`** : `.agents/teamwork/HANDOFF.md` ($\le 150\text{ lignes}$) | `init_cadrage_probe.js`<br/>`verify_tech_radar_probe.js` |
| **🎨 `Vague 2A` (`T2A`)**<br/>`/agency-design-system` | `mobile-design-lead` | • **`thumb-token-architect`** : Archétype *Tactile Thumb-Zone Native*, `tokens.json` ($\ge 48\text{dp}$, *Bottom Sheets* `60fps`, Light + Dark OLED `#09090B` + **Sun Mode Terrain**)<br/>• **`mobile-stitch-generator`** : Maquettes `390x844` dans `.stitch/designs/` via `StitchMCP` + Assets Stores (`icon.png`, `adaptive-icon.png`, `splash.png`) | `verify_design_system_probe.js` |
| **✍️ `Vague 2B` (`T2B`)**<br/>`/agency-copy-geo-2026` | `mobile-copy-geo-lead` | • **`aso-geo-schema-agent`** : `00_ENTITY_TRUTH.json`, `llms.txt`, JSON-LD `MobileApplication`, Fiches App Store / Play Store ASO & BLUF<br/>• **`mobile-microcopy-writer`** : Microcopy ultra-court `FR/EN` ($\le 8\text{ mots}$ par composant), statuts `Offline/Syncing`, Push & séquences WhatsApp | `verify_geo_deliverables.js` |
| **🗄️ `Vague 2C` (`T2C`)**<br/>`/agency-data-devops` | `mobile-data-devops-lead` | • **`stitch-to-schema-mapper`**, **`hybrid-sync-engineer`** & **`github-vercel-deployer`** : Schéma `SQLite`/`MMKV` local + `SyncQueue` vers `Supabase RLS`, `.gitignore`, `app.json` et `eas.json` | `verify_data_devops_probe.js` |
| **🏗️ `Vague 3` (`T3`)**<br/>`/mobile-builder-pro` | `mobile-build-lead` | • **`1. navigation-shell-builder`** (`share`) : `/app/` ou `/src/navigation/` (`Expo Router` ou PWA `manifest.json` + `sw.js`, `SafeAreaView`, `KeyboardAvoidingView`)<br/>• **`2. offline-storage-sync-builder`** (`share`) : `/src/storage/`, `/src/sync/` (`SQLite`/`MMKV`/`IndexedDB` + `SyncQueue` backoff exponentiel + bannière réseau)<br/>• **`3. screens-thumbzone-builder`** (`share`) : `/src/screens/`, `/src/components/` (Devis Mobile en $\le 3\text{ taps}$, `FlatList` `60fps`, haptique, `i18n FR/EN`, `Sun Mode`)<br/>• **`4. native-hardware-momo-builder`** (`share`) : `/src/services/` (Scanner QR avec fallback manuel, PDF Devis + Partage WhatsApp natif, flux Mobile Money)<br/>• **`5. release-store-config-builder`** (`share`) : `app.json`, `eas.json`, confidentialité et configuration OTA/Stores | `verify_mobile_build_probe.js` |
| **🛡️ `Vague 4` (`T4`)**<br/>`/mobile-qa-auditor` | `mobile-qa-lead` | • **6 Auditeurs (`inherit`)** + **3 Correcteurs (`share`)** + **Vérification Viewport (`375x812` & `320x568`)** + Purge `git status === 0` | `universal_mobile_probe.js` |
| **📦 `Vague 5` (`T5`)**<br/>`/agency-livrables-pro` | `mobile-livrables-lead` | • **6 Rédacteurs *Code-First* (`share`)** : `07_LIVRABLES_CLIENT/` (Guides terrain 1 page, Affiches A5 QR Code d'installation APK/PWA, Audio/Quiz `NotebookLM`, Dossier Stores & `06_PV_RECETTE_OHADA.md`) | `verify_deliverables_probe.js` |

---

## 🔬 3. Sonde Globale de Fin de Programme (`master_mobile_pipeline_probe.js`)

À l'issue de la Vague 5, exécutez :
```powershell
node "<chemin_skill>/scripts/master_mobile_pipeline_probe.js" "<chemin_du_projet>"
```
