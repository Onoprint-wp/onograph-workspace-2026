# Tunnel d'Acquisition Lead Magnet B2B : Calendrier 30 Jours -> Livre Blanc -> CRM ONOGRAPH

Ce fichier relie directement le **Pilote #1 (`ONO-OMNI-2026-12` - Calendrier Omnicanal 30 Jours)** au **Pilote #2 (`ONO-WP-2026-12` - Livre Blanc Loi n° 2024/017)** et au backend souverain `POST /api/v1/webhooks/leads`.

## 1. Mécanique de Conversion B2B (Zéro friction, conforme Loi n° 2024/017)

1. **Entrée Trafic** : Posts LinkedIn `11136889` (`S1-LI-01`, `S2-LI-03`), vidéo YouTube `@onograph` (`S4`) et article pilier Blog GEO.
2. **Capture Qualifiée (`/quote` ou `/cyber#configurateur`)** :
   - Champs requis : `Nom & Fonction`, `Courriel professionnel`, `Organisation`, `Téléphone / WhatsApp`, case de consentement explicite Loi n° `2024/017` + champ *honeypot* anti-robot.
   - Attribution UTM recommandée :
     `https://www.onograph.online/cyber?utm_source=linkedin&utm_medium=lead_magnet&utm_campaign=livre-blanc-loi-2024-017&source_brand=corporate_group#configurateur`
3. **Remise Sécurisée & Suivi Commercial (`SLA 24h ouvrées`)** :
   - Remise du Livre Blanc et création automatique d'une opportunité qualifiée (`source_brand: "corporate_group"`, `utm_campaign: "livre-blanc-loi-2024-017"`) dédoublonnée sur 24h dans `onograph-crm`.
