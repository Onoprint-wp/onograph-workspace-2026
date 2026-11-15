# Digital Product Blueprint (UDPF)

Skill de diagnostic et d'architecture relationnelle des produits numeriques A-E.

## Usage

Lire `SKILL.md`, puis la fiche du ou des profils pertinents dans `references/profiles/`. Ne charger que les references necessaires a la mission.

## Scripts

- `python scripts/assess.py assets/diagnostic.example.json` : triage de risque selon un bareme interne.
- `python scripts/scaffold.py 'Nom du projet' --profiles C,D --output /chemin/dossier` : creer un dossier de travail.
- `python scripts/check_blueprint.py /chemin/dossier` : verifier la structure et signaler les champs incomplets.
- `python -m unittest discover -s tests -v` : tests de non-regression.

Le Skill ne certifie aucun produit; le score de triage ne remplace pas des tests de securite, d'accessibilite ou une revue juridique.

## Documentation

`references/diagnostic.md`, `relational-model.md`, `experience.md`, `engineering-trust.md`, `gates.md`, `examples.md` et fiches profils A-E. Modeles disponibles dans `templates/`.
