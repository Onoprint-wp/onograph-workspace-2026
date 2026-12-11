# Loi n° 2024/017 & Souveraineté Digitale en Zone CEMAC : Guide Exécutif de Conformité, Gouvernance Cyber & Bouclier Humain HCD

- **Éditeur** : `ONOGRAPH SARL` (*« L'Architecte Invisible de l'Influence Visible »*), Division **ONOGRAPH CYBERSECURITY**
- **Siège social** : `RF8G+86X, Simbock (avant carrefour des sœurs), Yaoundé, Cameroun` (`RCCM : RC/YAO/2016/A/2987` • `NIU : M052618688915Y`)
- **Engagement de réactivité** : cadrage initial et réponse sous **24h ouvrées** (option SLA critique `< 4h` sur convention CERT dédiée)
- **Avertissement méthodologique** : ce guide présente une méthodologie d'accompagnement conseil, d'ingénierie technique et de sensibilisation HCD. Il ne se substitue pas aux autorités étatiques de régulation, d'homologation ou de certification officielle.

---

## Chapitre 1 : Fin de la période transitoire : ce que change réellement la Loi n° 2024/017 pour les organisations en CEMAC

Promulguée le 23 décembre 2024, la **Loi n° 2024/017** relative à la protection des données à caractère personnel au Cameroun a ouvert une période transitoire de dix-huit mois arrivée à échéance le **23 juin 2026**. Depuis cette date, toute entreprise privée, institution publique, organisation non gouvernementale ou filiale opérant auprès de résidents camerounais est tenue de démontrer sa conformité effective, sous peine de sanctions administratives et pécuniaires pouvant atteindre un milliard de francs CFA pour les personnes morales en cas de manquement grave.

Pour un Comité de Direction, l'enjeu dépasse le seul risque réglementaire. Dans les appels d'offres bancaires, industriels, humanitaires et publics en zone CEMAC comme dans les partenariats avec l'Union européenne, la capacité à prouver où résident les données, qui peut les consulter et comment elles sont protégées conditionne directement la signature des contrats. Une simple mention légale copiée sur un site vitrine ne protège plus l'organisation : un contrôleur ou un client grand compte vérifie désormais la concordance entre la gouvernance écrite, l'architecture logicielle réelle et les réflexes quotidiens des collaborateurs.

Quatre obligations structurantes doivent être traitées de concert :
1. **La licéité et la minimisation de la collecte** : chaque formulaire web, guichet physique ou canal WhatsApp Business doit recueillir uniquement les données nécessaires à une finalité explicite, avec information claire vers la politique de confidentialité.
2. **Le registre des activités de traitement** : cartographie vivante recensant les bases clients, dossiers RH, journaux financiers, sous-traitants d'hébergement et flux transfrontaliers encadrés.
3. **L'analyse d'impact et la notification d'incident** : évaluation préalable des traitements sensibles (santé, finance, identité, mineurs) et procédure documentée de réaction rapide en cas de compromission.
4. **La sécurité technique et humaine dès la conception** : cloisonnement des accès par rôle, chiffrement, traçabilité infalsifiable et formation adaptée des équipes opérationnelles.

---

## Chapitre 2 : Cartographie des 6 référentiels applicables en Afrique Centrale et à l'international

Une démarche de mise à niveau durable évite d'empiler des audits redondants. L'approche **Cyber Clarity** développée par **ONOGRAPH CYBERSECURITY** articule six référentiels complémentaires au sein d'un seul socle documentaire et technique :

| Référentiel mobilisé | Périmètre principal | Livrable concret pour l'organisation |
| :--- | :--- | :--- |
| **Loi n° 2024/017 (Cameroun)** | Protection des données à caractère personnel | Registre des traitements, clauses sous-traitants, gouvernance des droits et durées de conservation |
| **Loi n° 2010/012 (ANTIC)** | Cybersécurité, cybercriminalité et confiance numérique | Politique d'usage des systèmes, journalisation légale et préservation des preuves numériques |
| **COBAC R-2023 (CEMAC)** | Établissements bancaires, microfinance et services de paiement | Contrôle interne IT, ségrégation des tâches, continuité d'exploitation et maîtrise des tiers |
| **ISO/IEC 27001 & EBIOS RM** | Système de Management de la Sécurité de l'Information (SMSI) | Politique de Sécurité des Systèmes d'Information (PSSI) et cartographie des scénarios de risques |
| **NIS2 & DORA (Union européenne)** | Filiales, exportateurs de services B2B et prestataires IT vers l'UE | Gestion des risques de la chaîne d'approvisionnement numérique et résilience opérationnelle |
| **OWASP, PTES & ISO 12647-2 (FOGRA39)** | Sécurité applicative/réseau et supports physiques HCD durables | Tests d'intrusion reproductibles et kits pédagogiques imprimés haute résistance par **ONOPRINT** |

Cette convergence permet à une PME en croissance, à une banque régionale ou à une mission humanitaire de satisfaire simultanément aux exigences locales et aux standards de ses bailleurs ou partenaires internationaux.

---

## Chapitre 3 : Le Bouclier Technologique : Row-Level Security, AuditLog SHA-256, Coffre-Fort 15 minutes et tests d'intrusion

La majorité des fuites de données observées dans les applications métier provient de trois faiblesses architecturales récurrentes : un contrôle d'accès vérifié uniquement dans l'interface graphique, des fichiers sensibles échangés par liens permanents ou messagerie grand public, et des journaux d'événements modifiables après coup.

Pour éliminer ces angles morts, le **Bouclier technologique** préconise quatre verrous déterministes :
1. **Cloisonnement serveur et `Row-Level Security` (`RLS`)** : sur toute base PostgreSQL multi-rôles ou multi-organisations, les politiques d'isolation sont exécutées au niveau du moteur SQL lui-même. Toute requête API vérifie systématiquement l'appartenance de la ressource à l'organisation authentifiée (protection anti-IDOR), tandis que les clés d'administration serveur restent strictement confinées hors du navigateur.
2. **Chaînage cryptographique des journaux (`AuditLog SHA-256`)** : chaque validation contractuelle, opération financière ou consultation d'un document confidentiel génère une entrée horodatée en UTC dont l'empreinte `SHA-256` intègre celle de l'événement précédent. Toute altération ou suppression ultérieure rompt immédiatement la chaîne lors du contrôle d'intégrité. Conformément au droit comptable OHADA, les pièces financières ne subissent jamais de suppression physique mais uniquement une annulation tracée par écriture d'avoir.
3. **Coffre-fort documentaire à expiration courte (`15 minutes`)** : les rapports d'audit, contrats signés et livrables techniques ne doivent jamais résider dans un compartiment cloud public. Leur remise s'effectue via un portail à authentification stricte générant des liens signés éphémères de quinze minutes, révocables à tout instant et associés à un circuit d'approbation séquentiel (`Validation Technique 1/2` puis `Direction Générale 2/2`).
4. **Tests d'intrusion encadrés et contre-audit `J+30`** : aucun test offensif ne démarre sans mandat écrit et accord de confidentialité (NDA). Chaque campagne **Offensif (Pentest, Red Teaming & Audit IT/OT)** livre un rapport exécutif pour la Direction, un rapport technique noté selon `CVSS v3.1` pour les équipes IT, ainsi qu'un contre-audit de remédiation à trente jours pour attester que les correctifs ont effectivement refermé les vulnérabilités.

---

## Chapitre 4 : Le Bouclier Humain HCD : transformer les équipes en première ligne de défense

L'expérience terrain montre qu'un attaquant contourne volontiers un pare-feu coûteux lorsqu'un simple message usurpant l'identité d'un fournisseur, d'un opérateur Mobile Money ou d'un dirigeant suffit à obtenir un identifiant ou un virement urgent. Or, les formations purement théoriques envoyées par courriel produisent peu d'effet durable, particulièrement lorsque l'organisation compte des agences régionales, des ateliers, des chauffeurs ou des antennes rurales peu connectées.

L'approche **Human-Centered Design (HCD)** développée conjointement par **ONOGRAPH 360**, **ONOGRAPH CYBERSECURITY** et l'atelier industriel **ONOPRINT** adapte la prévention aux conditions réelles de travail :
- **Boîtes à images cyber bilingues (`FR/EN`)** : chevalets pédagogiques visuels permettant aux responsables d'équipe d'animer en quinze minutes des briefings concrets sur l'hameçonnage, la protection des postes, la vérification des changements de RIB et le signalement immédiat d'une anomalie, même sans vidéoprojecteur ni connexion Internet.
- **Fiches réflexes plastifiées et affichage anti-UV (`FOGRA39`)** : supports durables posés aux postes critiques (accueil, caisse, comptabilité, secrétariat, salle serveur) rappelant les trois vérifications obligatoires avant toute transmission de donnée personnelle ou validation de règlement.
- **Campagnes d'hameçonnage simulé et arènes CTF** : mesure factuelle du taux de clic avant et après sensibilisation pour l'ensemble du personnel, complétée par des exercices pratiques en laboratoire souverain (*Capture The Flag* Red/Blue Team) pour les administrateurs systèmes et développeurs.

---

## Chapitre 5 : Résilience opérationnelle, sauvegardes immuables 3-2-1 et continuité sous contraintes CEMAC

En Afrique Centrale, un Plan de Reprise et de Continuité d'Activité (`PRA/PCA` aligné sur `ISO 22301`) doit intégrer simultanément le risque cyber (rançongiciel chiffrant les serveurs en ligne) et les aléas d'infrastructure (coupure électrique ou instabilité de liaison fibre/4G).

Trois règles d'ingénierie garantissent une continuité mesurable avec un objectif de temps de reprise inférieur à quatre heures (`RTO < 4h`) sur les fonctions vitales :
1. **Sauvegarde souveraine `3-2-1` chiffrée** : conserver au moins trois copies des actifs critiques (base SQL transactionnelle, compartiments documentaires, dépôts de configuration), sur deux technologies distinctes, dont une copie chiffrée hors-ligne isolée du réseau de production afin qu'un rançongiciel ne puisse l'atteindre.
2. **Preuve trimestrielle de restauration froide (*Restore Drill*)** : une sauvegarde non testée n'est qu'une hypothèse. Chaque trimestre, une restauration réelle sur environnement isolé doit être exécutée, chronométrée et consignée dans le registre de disponibilité.
3. **Architecture applicative tolérante aux coupures (*Offline-First*)** : pour les points d'encaissement, ateliers et opérations de terrain, privilégier une persistance locale structurée synchronisée par file idempotente vers le cloud souverain dès le rétablissement de la liaison, sans saisie papier intermédiaire ni perte d'écriture comptable.

---

## Chapitre 6 : Feuille de route 30-60-90 jours, auto-diagnostic CODIR et repères budgétaires

### 1. Plan de déploiement pragmatique en 3 jalons
- **Jours 1 à 30 (Visibilité & Urgences)** : nomination du référent protection des données, inventaire des traitements et des accès privilégiés, audit externe non intrusif, activation de l'authentification forte, sécurisation des sauvegardes hors-ligne `3-2-1` et mise à jour des mentions légales **Loi n° 2024/017**.
- **Jours 31 à 60 (Durcissement & Gouvernance)** : rédaction de la PSSI et de la matrice RACI, déploiement des politiques `Row-Level Security` et du coffre-fort documentaire, test d'intrusion sous mandat écrit sur le périmètre exposé, et distribution des kits physiques HCD aux postes sensibles.
- **Jours 61 à 90 (Preuve & Amélioration Continue)** : contre-audit de remédiation `J+30`, premier exercice complet de restauration froide (`Restore Drill`), campagne de phishing simulé de contrôle et remise du dossier consolidé de conformité au Comité de Direction.

### 2. Repères budgétaires publics des 6 pôles d'expertise ONOGRAPH Cybersecurity

Les montants indicatifs de départ ci-dessous sont exprimés hors taxes (facturation conforme DGI/OHADA en zone CEMAC avec **TVA de 19,25 %** et retenue à la source AIR applicable selon régime, ou facturation export B2B SEPA en euros hors taxes) :

| Pôle d'Expertise ONOGRAPH Cybersecurity | Livrables Clés Inclus | Seuil Indicatif CEMAC (`FCFA HT`) | Seuil Indicatif Europe (`EUR HT`) |
| :--- | :--- | :---: | :---: |
| **Pôle 01 • Offensif** (*Pentest, Red Teaming & Audit IT/OT*) | Mandat & RoE, rapport exécutif DG, rapport technique CVSS v3.1 + contre-audit `J+30` | Dès **2 500 000 FCFA HT** | Dès **3 800 EUR HT** |
| **Pôle 02 • Défensif & CERT** (*SOC Managé & Banque d'Heures*) | Supervision co-gérée, suivi temps réel des heures CERT, SLA standard **24h ouvrées** (option `< 4h`) | Dès **1 800 000 FCFA HT** / trim. | Dès **2 750 EUR HT** / trim. |
| **Pôle 03 • Conformité** (*GRC, Loi 2024/017, ISO 27001, NIS2 & ANTIC*) | PSSI sur mesure, cartographie des risques EBIOS RM, registre des traitements et dossier d'audit | Dès **3 000 000 FCFA HT** | Dès **4 500 EUR HT** |
| **Pôle 04 • Exclusivité HCD** (*Boîtes à Images Cyber & Phishing*) | Lot de 100 kits bilingues (chevalets HCD, fiches réflexes **ONOPRINT**, affiches anti-UV) + baromètre phishing | Dès **2 200 000 FCFA HT** | Dès **3 400 EUR HT** |
| **Pôle 05 • Académie** (*Bootcamps Intensifs & Arènes CTF*) | Laboratoire CTF souverain, exercices Red/Blue Team et certificats de cohorte vérifiables | Dès **350 000 FCFA HT** / part. | Dès **550 EUR HT** / part. |
| **Pôle 06 • Résilience** (*Continuité PRA/PCA & Sauvegardes*) | Plan ISO 22301 (`RTO < 4h`), architecture de sauvegarde hors-ligne et exercice de restauration froide | Dès **2 800 000 FCFA HT** | Dès **4 200 EUR HT** |

---

### Passer à l'action avec ONOGRAPH Cybersecurity

Pour obtenir sous **24h ouvrées** une note de cadrage adaptée à la taille et au secteur de votre organisation :
- **Configurateur en ligne** : `https://www.onograph.online/cyber#configurateur`
- **Siège du Groupe** : `RF8G+86X, Simbock (avant carrefour des sœurs), Yaoundé, Cameroun`
- **Ligne directe** : `+237 670 72 80 87` • **WhatsApp Business** : `+237 692 68 37 58` • **Courriel** : `info@onograph.online`
