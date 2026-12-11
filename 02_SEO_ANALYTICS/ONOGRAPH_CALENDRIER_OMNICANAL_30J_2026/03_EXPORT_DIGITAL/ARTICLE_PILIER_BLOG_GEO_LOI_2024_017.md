# Loi n° 2024/017 au Cameroun : guide pratique de mise en conformité technique et organisationnelle pour les entreprises B2B

> **Résumé exécutif (BLUF - 48 mots)** : Depuis l'échéance de la période transitoire de la **Loi n° 2024/017** au Cameroun, toute organisation traitant des données personnelles s'expose à des contrôles effectifs. Une mise en conformité solide repose sur cinq piliers vérifiables : registre des traitements, cloisonnement `Row-Level Security`, chiffrement, journalisation `SHA-256` et formation humaine.

---

## Quelles entreprises sont concernées en zone CEMAC ?

Toute personne morale publique ou privée, PME, institution, ONG ou filiale internationale collectant, hébergeant ou traitant des données relatives à des personnes établies au Cameroun entre dans le périmètre d'application de la **Loi n° 2024/017 du 23 décembre 2024**. Pour les prestataires B2B, cette conformité conditionne désormais la signature et le renouvellement des contrats cadres avec les donneurs d'ordres institutionnels.

## Comparatif : conformité documentaire de façade vs gouvernance technique vérifiable

<table>
  <thead>
    <tr>
      <th>Exigence Loi n° 2024/017</th>
      <th>Approche fragile (risque en audit)</th>
      <th>Architecture recommandée par ONOGRAPH CYBERSECURITY</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Contrôle d'accès aux dossiers</td>
      <td>Filtrage uniquement dans l'interface web</td>
      <td>Politiques PostgreSQL <code>ROW LEVEL SECURITY</code> + vérification serveur anti-IDOR</td>
    </tr>
    <tr>
      <td>Échange de pièces sensibles</td>
      <td>Pièces jointes non chiffrées ou liens publics</td>
      <td>Coffre-fort documentaire à jetons signés temporaires (expiration 15 minutes)</td>
    </tr>
    <tr>
      <td>Traçabilité des opérations</td>
      <td>Journaux texte modifiables sans empreinte</td>
      <td>Chaînage d'audit <code>SHA-256</code> immuable et horodaté en UTC</td>
    </tr>
    <tr>
      <td>Facteur humain et sous-traitants</td>
      <td>Charte informatique non lue</td>
      <td>Ateliers et supports visuels HCD adaptés aux postes opérationnels</td>
    </tr>
  </tbody>
</table>

## Feuille de route en 30 jours pour un DSI ou dirigeant

1. **Semaine 1 - Cartographie et diagnostic passif** : recenser les bases clients, formulaires web, flux WhatsApp/email, prestataires cloud et expositions DNS/TLS.
2. **Semaine 2 - Durcissement des accès et des secrets** : activer le moindre privilège par rôle, isoler les clés d'administration côté serveur et sécuriser les sauvegardes chiffrées `3-2-1`.
3. **Semaine 3 - Encadrement juridique et mentions publiques** : publier une politique de confidentialité exacte, le registre des activités de traitement et la procédure de notification d'incident.
4. **Semaine 4 - Test d'intrusion et sensibilisation HCD** : éprouver les contrôles techniques et former les équipes exposées (accueil, comptabilité, RH, direction).

- **Besoin d'un diagnostic ou d'un accompagnement PSSI ?** Contactez **ONOGRAPH CYBERSECURITY** (`RF8G+86X, Simbock, Yaoundé` • Réponse sous 24h ouvrées) via `https://www.onograph.online/cyber#configurateur`.

---

## Données structurées JSON-LD (`@graph` prêt pour intégration SSR)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://www.onograph.online/#organization",
      "name": "ONOGRAPH SARL",
      "url": "https://www.onograph.online",
      "slogan": "L'Architecte Invisible de l'Influence Visible",
      "email": "info@onograph.online",
      "telephone": "+237 670 72 80 87",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "RF8G+86X, Simbock (avant carrefour des soeurs)",
        "addressLocality": "Yaounde",
        "addressCountry": "CM"
      },
      "sameAs": [
        "https://www.linkedin.com/company/onograph/",
        "https://www.youtube.com/@onograph",
        "https://www.facebook.com/onograph2020",
        "https://www.tiktok.com/@onographagency"
      ]
    },
    {
      "@type": "Article",
      "headline": "Loi n° 2024/017 au Cameroun : guide pratique de mise en conformite technique et organisationnelle pour les entreprises B2B",
      "author": { "@id": "https://www.onograph.online/#organization" },
      "publisher": { "@id": "https://www.onograph.online/#organization" },
      "inLanguage": "fr-CM",
      "mainEntityOfPage": "https://www.onograph.online/cyber"
    },
    {
      "@type": "FAQPage",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "Comment prouver techniquement sa conformite a la Loi n° 2024/017 lors d'un audit B2B ?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Par la combinaison d'un registre des traitements a jour, d'un cloisonnement serveur Row-Level Security, de journaux d'audit chaines SHA-256, de sauvegardes chiffrees testees et d'une sensibilisation documentee des equipes."
          }
        }
      ]
    }
  ]
}
```
