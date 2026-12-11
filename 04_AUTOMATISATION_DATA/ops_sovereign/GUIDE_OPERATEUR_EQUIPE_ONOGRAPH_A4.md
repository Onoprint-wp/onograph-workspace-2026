# Guide Opérateur Quotidien de l'Équipe ONOGRAPH (Système Agentique v2.1)

- **Entité** : `ONOGRAPH SARL` • Siège : `RF8G+86X, Simbock, Yaoundé` • SLA : `Réponse sous 24h ouvrées`
- **Principe directeur** : Gemini structure, analyse et rédige ; les scripts déterministes calculent, vérifient et bloquent toute erreur ; **un humain valide toujours avant diffusion ou encaissement**.

---

## 1. Les 5 Documents Collaboratifs Officiels (Google Workspace)

| Usage Quotidien | Document Google Workspace | Règle d'Utilisation |
| :--- | :--- | :--- |
| **Pointage & Imputation RH** | `ONOGRAPH - Presence & Imputation Projets 2026` (`ID : 1LKNnaTFh5_6g0j7AuBQrAQ4sC-ozKR9rJOHzGxL33BU`) | Saisir chaque jour présence, heures et `Project_Ref_Principal`. Synthèse auto chaque lundi `08h00`. |
| **Calendrier Réseaux Sociaux** | `ONOGRAPH - Calendrier Editorial Omnicanal 30 Jours` (`ID : 1z0caMhaPxU7dRkKR8EW1EweXoTT_DNYVFnH8_DdO3LQ`) | Tout post naît en `BROUILLON`. Seule la Direction passe une ligne à `APPROUVE_HUMAIN`. |
| **Livre Blanc Cyber Loi 2024/017** | `ONOGRAPH - Livre Blanc Loi 2024/017 & Souverainete Digitale CEMAC` (`ID : 1xXhoMU0GUUvv3LXf1fUsygMreokWEFVIQF_3FC9wvZU`) | Lead Magnet B2B officiel adossé à `/cyber#configurateur`. |
| **Business Plan Acasia SaaS** | `ONOGRAPH - Business Plan 3 Ans Acasia SaaS (XAF)` (`ID : 1W1mFq3Cq0b3bzHVwlGzRkL52Ckqw95vXXgylGujdd3c`) | Dossier stratégique 7 étapes + 6 Chapeaux CEMAC. |
| **Modèle Financier Acasia XAF** | `ONOGRAPH - Modele Financier 3 Ans Acasia SaaS (XAF)` (`ID : 1ID1uVWe1-kdofm3fl8y1bojpcp27GnEiCOAPUp9LGR4`) | Calculé en entiers stricts `XAF` (`0` flottant manuel). |

---

## 2. Quel Skill Lancer dans Antigravity selon la Mission ?

1. **Nouveau dossier créatif, identité OAPI, print `FOGRA39`, packaging 3D ou vidéo Veo 3** :
   - Initialiser les 4 dossiers obligatoires :
     `python "06_ECOSYSTEME/_shared_stage_gates/scripts/init_and_verify_4outputs.py" --project-dir "<dossier>" --action init --filiere "<FILIERE>"`
   - Invoquer `/agency-design-system` (contraste obligatoire : encre sombre `#030A13` ou `#1C1C1B` sur tout fond jaune/or `#E7C02F` / `#F4CE46`, exports digitaux `<= 500 Ko`, print `PDF/X-1a` `300 DPI` `Bleed 3 mm`).
2. **Étude de marché, Note Conceptuelle ONG ou Business Plan bancable (`XAF` / `EUR`)** :
   - Invoquer `/agency-business-plan-and-studies` -> valider le sommaire et les hypothèses (`Stop Gate 1`) -> exécuter `build_financial_model_xaf.py`.
3. **Livre Blanc B2B, Rapport Annuel ou Guide HCD (`20-100 pages`)** :
   - Invoquer `/agency-whitepaper-triz` -> valider `BOOK_BIBLE.json` (`Stop Gate 1`) -> exiger un score `Guardian >= 8.0 / 10` via `verify_whitepaper_quality.py`.
4. **Campagne Réseaux Sociaux, Article Blog GEO ou Qualification WhatsApp (`+237 692 68 37 58`)** :
   - Invoquer `/agency-copy-geo-2026` (ratio `80 %` Expertise Groupe / `20 %` Ingénierie SaaS B2B sur LinkedIn `11136889`, `0` promo B2C sur LinkedIn corporate).
5. **Site Web, SaaS/ERP ou Application Mobile de A à Z** :
   - Invoquer `/master-web-az`, `/master-saas-az` ou `/master-mobile-az`.

---

## 3. Quatre Règles de Sécurité Non Négociables au Quotidien

1. **Clôture obligatoire en 4 sorties** : aucun projet créatif ou éditorial n'est clos sans `01_SOURCES`, `02_EXPORT_PRINT`, `03_EXPORT_DIGITAL`, `04_VALIDATION_BAT_PV` validés par `init_and_verify_4outputs.py --action verify-close`.
2. **Encaissements Mobile Money & Banque** : exécuter `reconcile_payments_momo_bank.py` sur l'export CSV (`MTN MoMo`, `Orange Money`, `Afriland First Bank`, `SEPA`). Seul le rôle humain `comptable` valide le paiement dans `onograph-crm`.
3. **Hygiène éditoriale & Secrets** : zéro tiret long (`U+2014` / `U+2013`), zéro clé API en clair dans un fichier ou un chat, zéro `git add .` (toujours indexer fichier par fichier).
4. **Contrôle d'un nouveau PC collaborateur** : exécuter `pwsh -File "04_AUTOMATISATION_DATA/ops_sovereign/bootstrap_workstation.ps1"`.
