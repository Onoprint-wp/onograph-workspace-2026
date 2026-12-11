# Runbook Souverain : Cloudflare (Email & R2), Encaissements et Routine RH

Ce guide d'exploitation formalise les parametres deterministes hors code applicatif pour l'ecosysteme ONOGRAPH (`onograph.online`, Cloudflare R2, rapprochement financier CEMAC/SEPA et gestion RH interne).

## 1. Délivrabilité Email Souveraine (`@onograph.online` sur Cloudflare DNS)

Pour eviter tout rejet spam des notifications du portail client (`/portal`), des alertes `wf_01..wf_05` et des relances commerciales :

1. **Enregistrement SPF (`TXT` sur `@`)** :
   - Autoriser explicitement Google Workspace (`_spf.google.com`) et le relais transactionnel retenu, avec terminaison `-all` (ou `~all` durant une phase d'observation de 14 jours maximum).
   - Exemple type : `v=spf1 include:_spf.google.com ~all` (ajouter l'include du fournisseur SMTP transactionnel si actif, sans depasser 10 lookups DNS).
2. **Signature DKIM (`TXT` ou `CNAME` selon fournisseur)** :
   - Activer la cle DKIM 2048 bits dans Google Workspace Admin (`google._domainkey.onograph.online`) et sur le service transactionnel.
3. **Politique DMARC (`TXT` sur `_dmarc.onograph.online`)** :
   - Phase initiale (observation) : `v=DMARC1; p=quarantine; pct=100; adkim=s; aspf=s;`
   - Cible production apres verification d'alignement : `v=DMARC1; p=reject; adkim=s; aspf=s;`
4. **Regle anti-spam agentique** :
   - Aucun envoi massif froid (*cold outreach*) ne doit partir du domaine racine `@onograph.online`. Tout email client prepare par un agent passe en **brouillon Gmail** (*Draft-First*).

## 2. Nomenclature Multi-Tenant Cloudflare R2 & Coffre-Fort `vault_15m`

Chaque livrable valide par le moteur Stage-Gate (`init_and_verify_4outputs.py`) genere un manifeste `R2_VAULT_MANIFEST.json` respectant strictement l'isolation par organisation :

```text
tenants/{organization_id}/projects/{project_ref}/{doc_code}/
  ├── 01_sources/{nom}_{sha256_12}.{ext}
  ├── 02_print/{nom}_{sha256_12}.pdf
  ├── 03_digital/{nom}_{sha256_12}.{png|jpg|webp|svg|mp4}
  └── 04_validation/{bat_ou_pv_signe}_{sha256_12}.pdf
```

- **Acces public direct au bucket R2** : desactive (`Block Public Access`).
- **Telechargement client** : exclusivement via jeton ephemere signe de 15 minutes (`vault_15m`, `TTL = 900s`) emis par le portail apres verification d'appartenance `organization_id` et du statut financier lorsque requis.
- **Cycle de vie (*Lifecycle*)** : purge automatique des téléversements multipart incomplets apres 7 jours.

## 3. Rapprochement Mobile Money (`MTN` / `Orange`) & Banques (`Afriland` / `SEPA`)

En attendant ou en complement d'un webhook bancaire direct :
1. Exporter le releve CSV hebdomadaire/quotidien (`MTN MoMo`, `Orange Money`, `Afriland First Bank` ou `SEPA EUR`).
2. Executer hors-ligne :
   ```powershell
   python "04_AUTOMATISATION_DATA/ops_sovereign/reconcile_payments_momo_bank.py" --invoices-json "factures_ouvertes.json" --tx-csv "releve.csv" --output-json "bordereau_comptable.json"
   ```
3. Le role humain **`comptable`** verifie le bordereau (notamment la retenue a la source `AIR 5,5 %` sur les règlements CEMAC ou les acomptes partiels) avant de valider manuellement l'encaissement dans `onograph-crm` (ce qui declenche `wf_05_facture_payee`).

## 4. Routine RH Interne (Remplacement des 3 Workflows `n8n` RH)

Les anciens fichiers `n8n` de fiche de presence hebdomadaire sont remplaces sans cout SaaS additionnel par Google Workspace natif :
1. **Collecte quotidienne** : Google Form interne (restreint aux comptes de l'agence) alimentant un Google Sheet mensuel verrouille (`Feuille de Presence & Imputation Projets`).
2. **Synthese hebdomadaire automatisee (`/schedule` Antigravity)** :
   - Declenchement chaque lundi matin (`08h00`, fuseau `Africa/Douala`).
   - Lecture du Google Sheet de la semaine ecoulee (`gsheets`), calcul des heures presentes, retards et repartition par `project_ref`.
   - Creation d'un **brouillon Gmail** recapitulatif destine a la Direction (`gmail`, mode *Draft-First*).
