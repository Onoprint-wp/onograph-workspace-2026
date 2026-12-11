# Fiche de Validation & Bon à Tirer Éditorial (BAT - Stop Gate 2)

- **Dossier** : `ONO-OMNI-2026-12` (`Calendrier Éditorial Omnicanal 30 Jours ONOGRAPH`)
- **Filière Stage-Gate** : `3_DIGITAL_SOCIAL_ET_VIDEO`
- **État actuel** : `gate_1_structure_approved = true` | `gate_4_bat_or_pv_sealed = false` (Mode `BROUILLON` *Draft-First*)

## Contrôles Déterministes Pré-Validation

1. **Ratio éditorial Groupe** : `16/20` (`80 %`) Expertises ONOGRAPH 360 / CYBERSECURITY / ONOPRINT et `4/20` (`20 %`) Ingénierie SaaS B2B (`Acasia SaaS` & architecture financière/3G).
2. **Étanchéité algorithmique LinkedIn (`11136889`)** : `0` publication `B2C_MASS` ni promotion B2C grand public.
3. **Charte Obsidian & Prépresse** : encre sombre `#030A13` / `#1C1C1B` sur tout fond jaune/or `#F4CE46` / `#E7C02F`, spécification A4 `ISO Coated v2 (FOGRA39)` `300 DPI` `Bleed 3 mm`.
4. **Hygiène éditoriale ONOGRAPH** : `0` caractère `U+2014` ou `U+2013`, `0` nom historique ou client fictif interdit, coordonnées exactes (`Simbock, Yaoundé`, SLA `24h ouvrées`).

## Instruction de Déblocage pour Diffusion

Pour autoriser la mise en ligne d'une publication :
1. Remplacer `BROUILLON` par `APPROUVE_HUMAIN` sur la ligne concernée dans `01_SOURCES/CALENDRIER_OMNICANAL_30J_12COL.csv`.
2. Une fois l'ensemble du mois validé, passer `"gate_4_bat_or_pv_sealed": true` dans `PROJECT_GATES.json`.
