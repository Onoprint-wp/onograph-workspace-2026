# Méthode Universelle Multi-Agents pour Tout Projet Digital
*Framework standard d'agence : Landing Page, Site Web, Web App & Application Mobile*

---

## 🧭 1. Le Principe : Votre Agence Virtuelle en 5 Rôles

Quel que soit le projet (e-commerce, clinique, école, fintech, restaurant ou artisan), vous ne travaillez plus seul face à une invite de commande vide. Vous pilotez une **équipe virtuelle standardisée** :

```mermaid
flowchart TD
    User["👤 VOUS (Directeur d'Agence & Arbitre Final)"] --> Lead["🤖 AGENT PRINCIPAL (Tech Lead / Product Manager)"]
    
    subgraph Swarm["Équipe Virtuelle Spécialisée (Sous-Agents)"]
        Lead --> A_Strat["1. Agent Business Analyst / Copywriter<br/>(Cadrage, personas, argumentaire)"]
        Lead --> A_UI["2. Agent UI/UX Designer<br/>(Design system, maquettes, responsive)"]
        Lead --> A_Front["3. Agent Frontend Engineer<br/>(Code interface, animations, formulaires)"]
        Lead --> A_Back["4. Agent Backend & Data Engineer<br/>(Base de données, API, sécurité)"]
        Lead --> A_QA["5. Agent QA & Auditeur Sécurité<br/>(Tests cross-browser, SEO, failles)"]
    end
```

---

## 📊 2. Matrice d'Orchestration selon le Type de Projet

| Type de Projet | Complexité | Équipe de Sous-Agents Mobilisée | Outils & MCP Clés | Livrable Final |
|---|---|---|---|---|
| **Landing Page de Vente** | Faible à Moyenne | • Agent Copywriter (CRO)<br>• Agent Frontend (HTML/Tailwind) | `chrome-devtools-mcp`, `page-cro` | 1 page ultra-légère convertissant vers WhatsApp/Stripe (<500ms). |
| **Site Web Institutionnel / Vitrine** | Moyenne | • Agent Rédacteur Contenus<br>• Agent SEO/Balisage<br>• Agent Frontend (Multi-pages) | `seo-audit`, `schema-markup`, `StitchMCP` | Site 5 à 10 pages indexable par Google avec formulaire de contact. |
| **Application Web (SaaS / Portail)** | Élevée | • Agent Architecte Données<br>• Agent Backend / API<br>• Agent Frontend (React/Next.js)<br>• Agent Sécurité (Auth) | `firebase-mcp-server`, `database-design`, `stripe` | Application complète avec connexion compte, tableau de bord et base de données. |
| **Application Mobile** | Élevée | • Agent Mobile (Expo / React Native)<br>• Agent API / Sync Offline<br>• Agent UI Mobile (Touch-first) | `mobile-design`, `expo-deployment` | Application iOS/Android ou PWA installable sur smartphone. |

---

## ⚙️ 3. Le Protocole Universel en 4 Phases (De l'Idée au Déploiement)

Quel que soit le client qui franchit la porte de votre agence, appliquez toujours ces 4 phases :

### Phase 1 : Cadrage Métier & Stratégie (Sous-Agent : Business Analyst)
* **Entrée** : Le brief brut du client (même désordonné).
* **Mission de l'agent** : 
  - Définir les personas (qui achète ? qui utilise ?).
  - Définir la proposition de valeur et les messages clés (structure AIDA).
  - Identifier le modèle économique et les contraintes terrain.
* **Livrable** : `00_CADRAGE_STRATEGIQUE.md`.

### Phase 2 : Architecture & Spécifications (Sous-Agent : Tech Lead)
* **Mission de l'agent** :
  - Définir le schéma de la base de données (entités, relations).
  - Choisir la stack technique optimale (légère, sans complexité inutile).
  - Découper le projet en tâches atomiques.
* **Livrable** : `ARCHITECTURE_SYSTEME.md` + Plan `/plan`.

### Phase 3 : Production Parallèle (Le Swarm d'Agents)
* L'Agent Principal lance 2 ou 3 sous-agents simultanément :
  - **Sous-Agent A (Frontend)** : Assemble l'interface et applique les règles UX.
  - **Sous-Agent B (Backend/Data)** : Monte la base de données (Firebase/Supabase/SQLite) et les connecteurs API.
  - **Sous-Agent C (Contenu/Visuels)** : Rédige les textes définitifs ou prépare les assets graphiques.
* *Gain de temps* : Ce qui prenait 1 semaine se fait en 1 après-midi.

### Phase 4 : Assurance Qualité & Déploiement (Sous-Agent : QA & DevOps)
* **Mission de l'agent** :
  - Vérifier la compatibilité mobile sur différentes résolutions (via `chrome-devtools-mcp`).
  - Auditer les balises SEO (titres, métas, Schema.org).
  - Tester la sécurité (validation des champs, absence de failles XSS).
  - Déployer en production (Firebase Hosting / Vercel).
* **Livrable** : `RAPPORT_DE_RECETTE_ET_LIVRAISON.md`.

---

## 🔒 4. Les 3 Règles d'Or pour Ne Jamais Perdre le Contrôle

1. **Règle de l'Indépendance des Fichiers** : Ne lancez jamais deux sous-agents sur le *même* fichier en même temps (risque de conflit d'écriture). Donnez à chacun son propre fichier de sortie.
2. **Règle du Checkpoint Humain** : Les sous-agents produisent, l'agent principal assemble, mais **vous seul validez** avant le déploiement final.
3. **Règle de Capitalisation (`/learn`)** : À la fin de chaque projet, notez ce qui a bien marché et enregistrez les briques réutilisables dans `06_ECOSYSTEME/` pour les projets des futurs clients.
