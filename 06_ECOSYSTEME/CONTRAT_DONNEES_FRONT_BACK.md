# Cahier des Charges Technique : Couplage Frontend + Back-Office pour Site Web (`Projet [X]`)
*Gabarit d'architecture universelle réutilisable quel que soit le secteur d'activité*

---

## 1. Contrat d'Interface Frontend -> Back-Office (Capture de Lead & Simulateur)

Quand un visiteur soumet un formulaire ou un pré-diagnostic sur le site web, le Frontend envoie cet objet JSON vers le Back-Office (tous les montants sont en entiers `Int` conformes à la Loi 3) :

```json
{
  "event": "NOUVELLE_DEMANDE_LEAD",
  "source_page": "[slug-page-source]",
  "horodatage": "2026-10-28T07:30:00Z",
  "utm_source": "[canal-acquisition-ou-ai-referral]",
  "client": {
    "nom_ou_entreprise": "[NOM_CLIENT_OU_ENTREPRISE]",
    "telephone_whatsapp": "+[INDICATIF_PAYS] 000000000",
    "localite": "[VILLE_OU_QUARTIER]"
  },
  "besoin": {
    "type_offre": "[CATEGORIE_SERVICE_OU_PRODUIT]",
    "option_ou_reference": "[FORMULE_MODELE_OU_OPTION]",
    "contexte_declare": "[PARAMETRES_ISSUS_DU_SIMULATEUR]",
    "montant_estime_int": 45000,
    "message": "[BESOIN_SPECIFIQUE_DU_CLIENT]"
  }
}
```

---

## 2. Contrat d'Interface Back-Office -> Frontend (Configuration Dynamique du Site)

Le Frontend lit ce flux pour mettre à jour instantanément les informations commerciales sans toucher au code HTML :

```json
{
  "site_settings": {
    "nom_commercial": "[NOM_PROJET_X]",
    "telephone_principal": "+[INDICATIF_PAYS] 000000000",
    "whatsapp_direct": "[NUMERO_E164_SANS_PLUS]",
    "disponibilite_active": true,
    "delai_engagement_sla": "[EX: Reponse garantie en 15 min / Livraison 24h]"
  },
  "tarifs_phares": {
    "offre_decouverte_int": 15000,
    "forfait_recurrent_mensuel_int": 30000,
    "offre_complete_int": 45000
  },
  "bandeau_alerte": {
    "actif": true,
    "texte": "[MESSAGE_DYNAMIQUE_SAISONNIER_OU_DISPONIBILITE]"
  }
}
```
