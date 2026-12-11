# Procès-Verbal de Vérification Déterministe du Modèle Financier (`ONO-BP-ACASIA-2026`)

- **Moteur exécuté** : `06_ECOSYSTEME/agency-business-plan-and-studies/scripts/build_financial_model_xaf.py`
- **Entrée** : `01_SOURCES/HYPOTHESES_FINANCIERES_ACASIA_XAF.json`
- **Sorties certifiées** : `01_SOURCES/MODELE_FINANCIER_3ANS_ACASIA_XAF.json` et `01_SOURCES/COMPTE_RESULTAT_3ANS_REALISTE_XAF.csv`
- **Contrôles d'intégrité comptable** :
  - Arithmétique 100 % entière (`XAF`) : `PASS` (`0` flottant monétaire).
  - Équilibre `CA HT - Coûts variables = Marge brute` et `Marge brute - Charges fixes = EBITDA` sur les 3 exercices et les 3 scénarios : `PASS`.
  - Trésorerie mensuelle 12 mois positive sur les 3 scénarios (minimum `+984 000 XAF` en scénario pessimiste `80 %`, `+2 320 000 XAF` en scénario réaliste `100 %`) : `PASS`.
