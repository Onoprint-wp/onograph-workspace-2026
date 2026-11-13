# Spécifications Fonctionnelles & Techniques : SaaS Portail Maintenance
*Application Web Multi-Rôles de Gestion de Tickets et Maintenance Bureautique*

---

## 1. Rôles & Matrice des Droits (RBAC)

| Fonctionnalité | Administrateur (Ulrich) | Client (Secrétariat / Imprimerie) | Technicien Terrain |
|---|:---:|:---:|:---:|
| Déclarer une nouvelle panne | ✅ | ✅ | ✅ |
| Voir la liste de TOUS les tickets | ✅ | ❌ (Seulement les siens) | ❌ (Seulement ses assignations) |
| Modifier le statut d'un ticket | ✅ | ❌ | ✅ (*"En route"*, *"Résolu"*) |
| Consulter le Chiffre d'Affaires | ✅ | ❌ | ❌ |
| Télécharger les fiches d'intervention | ✅ | ✅ | ✅ |
| Gérer les contrats & tarification | ✅ | ❌ (Lecture de son contrat) | ❌ |

---

## 2. Modèle de Données (Structure JSON / SQL)

```json
{
  "ticket": {
    "id": "TCK-2026-001",
    "client_id": "CLI-88",
    "nom_client": "Secrétariat Moderne SARL",
    "telephone": "+237 677 00 00 00",
    "machine": "Ricoh MP C3004",
    "code_erreur": "SC542",
    "urgence": "N1 (Bloquant)",
    "statut": "EN_ROUTE",
    "date_creation": "2026-10-28 07:15:00",
    "technicien_assigne": "Ulrich",
    "cout_estime_fcfa": 45000
  }
}
```

---

## 3. Cycle de Vie d'un Ticket (Machine à États)

```
[1. OUVERT] ➔ [2. ASSIGNÉ] ➔ [3. TECHNICIEN EN ROUTE] ➔ [4. EN COURS D'INTERVENTION] ➔ [5. RÉSOLU] ➔ [6. CLÔTURÉ & FACTURÉ]
```
