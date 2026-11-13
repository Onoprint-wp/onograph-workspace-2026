# Cahier des Charges Technique : Couplage Frontend + Back-Office pour Site Web
*Gabarit d'architecture d'agence réutilisable*

---

## 1. Contrat d'Interface Frontend ➔ Back-Office (La Capture de Lead)

Quand un visiteur soumet un formulaire sur le site web, le Frontend envoie cet objet JSON vers le Back-Office :

```json
{
  "event": "NOUVELLE_DEMANDE_LEAD",
  "source_page": "landing-page-depannage",
  "horodatage": "2026-10-28T07:30:00Z",
  "client": {
    "nom_ou_entreprise": "Imprimerie Nationale Express",
    "telephone_whatsapp": "+237 699 00 00 00",
    "quartier": "Akwa, Douala"
  },
  "besoin": {
    "type_service": "Dépannage d'Urgence",
    "modele_machine": "Ricoh MP C3004",
    "code_panne_declare": "SC542",
    "message": "Le four ne chauffe plus, voyant rouge clignotant"
  }
}
```

---

## 2. Contrat d'Interface Back-Office ➔ Frontend (La Configuration du Site)

Le Frontend lit ce fichier pour afficher les informations sans toucher au code HTML :

```json
{
  "site_settings": {
    "nom_commercial": "UlriTech Copieurs",
    "telephone_urgence": "+237 600 00 00 00",
    "whatsapp_urgence": "237600000000",
    "technicien_de_garde": true,
    "delai_intervention_garanti": "2 heures"
  },
  "tarifs_phares": {
    "diagnostic_deplacement_fcfa": 15000,
    "forfait_contrat_mensuel_fcfa": 30000,
    "rouleau_fusion_moyen_fcfa": 45000
  },
  "bandeau_alerte": {
    "actif": true,
    "texte": "⚠️ Permanence dépannage active ce week-end pour les imprimeries"
  }
}
```
