# 🧭 ADR-00 : DÉCISION D'ORIENTATION TECHNOLOGIQUE & CHOIX DES LANGAGES
*Document d'Architecture Décisionnelle verrouillé au Temps `T1.5` avant implémentation*

- **Projet** : `[NOM_PROJET_X]`
- **Cas Typologique** : `[Cas 1 : Site Vitrine | Cas 2 : SaaS/ERP/POS | Cas 3 : App Mobile]`
- **Profil Retenu** : **`[PROFIL A | PROFIL B | PROFIL C | PROFIL D | PROFIL E]`**
- **Statut** : `VALIDÉ - VERROUILLÉ POUR LE BUILD (T3)`

---

## 1. Notation des 7 Critères Décisionnels (`/5`)

| Critère d'Évaluation | Score (`/5`) | Justification Métier & Terrain |
| :--- | :---: | :--- |
| **1. Complexité Métier & RBAC** | `[X]/5` | `[Justification]` |
| **2. Contrainte Offline-First Terrain** | `[X]/5` | `[Justification]` |
| **3. Criticité Arithmétique & Financière (`XAF`)** | `[X]/5` | `[Justification]` |
| **4. Exigence SEO & Agentic GEO (`SSR`)** | `[X]/5` | `[Justification]` |
| **5. Cible Matérielle (Web / POS 80mm / Mobile)** | `[X]/5` | `[Justification]` |
| **6. Budget Cloud & Autonomie Client** | `[X]/5` | `[Justification]` |
| **7. Intensité IA Embarquée & Données Mouvantes** | `[0-5]/5` | `[Justification + arbitrage données : statique / SQL / RAG]` |

---

## 2. Stack Technologique & Langages Verrouillés

- **Langage Principal** : `[Ex: TypeScript 5.x strict / HTML5+CSS3+JS ES6+]`
- **Mode d'Ingénierie IA Retenu** : `[NONE | BUILD_TIME | PUBLIC_READONLY | TENANT_RAG_HITL | OFFLINE_ASYNC_QUEUE | BATCH_WORKFLOW]`
- **Framework Front-End / Mobile** : `[Ex: Next.js 15 App Router / Expo SDK 52 / Vanilla JS]`
- **Styling & Animations** : `[Ex: Tailwind CSS + Radix UI + Framer Motion GPU 60fps]`
- **ORM & Base Locale (Offline)** : `[Ex: Prisma + SQLite (dev.db / better-sqlite3 / IndexedDB)]`
- **Base Cloud, Auth & Sécurité** : `[Ex: Supabase PostgreSQL + @supabase/ssr + RLS activé]`
- **Tests & Sondes Qualité** : `[Ex: Vitest + Playwright + Sonde Node.js]`
- **Hébergement & CI/CD** : `[Ex: GitHub + Vercel (vercel.json) / EAS (eas.json)]`
