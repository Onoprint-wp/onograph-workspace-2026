#!/usr/bin/env python3
"""Generate a new project blueprint folder from templates.
Usage:
  python scripts/scaffold.py "Projet [X]" --profiles C,D --output "<projet>/01_CADRAGE_ET_STACK/udpf"
  python scripts/scaffold.py "Projet [X]" --profiles A --output "<dossier>" --allow-existing
"""
import argparse
import json
from datetime import date
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
FILES = {
    "brief.md": "00_product_brief.md",
    "diagnostic.md": "01_diagnostic.md",
    "relational-blueprint.md": "02_relational_blueprint.md",
    "adr.md": "03_architecture_decision.md",
    "agent-task.md": "04_agent_task.md",
    "data-contract.md": "05_data_contract.md",
    "gate-report.md": "06_gate_report.md",
}


def scaffold(project, profiles, output, allow_existing=False):
    if not project.strip():
        raise ValueError("Nom projet vide")
    if not profiles or set(profiles) - set("ABCDE"):
        raise ValueError("Profils doivent etre A-E")
    output = Path(output)
    if output.exists() and any(output.iterdir()):
        if not allow_existing:
            raise FileExistsError(f"Le dossier {output} n'est pas vide; refus d'ecrasement")
        collisions = [dest for dest in list(FILES.values()) + ["project_assessment.json"] if (output / dest).exists()]
        if collisions:
            raise FileExistsError(f"Fichiers UDPF deja presents dans {output}: {', '.join(collisions)}")
    output.mkdir(parents=True, exist_ok=True)
    for name, dest in FILES.items():
        txt = (BASE / "templates" / name).read_text(encoding="utf-8")
        txt = txt.replace("[PROJECT]", project).replace("[DATE]", date.today().isoformat())
        (output / dest).write_text(txt, encoding="utf-8")
    data = {
        "project": project,
        "profiles": profiles,
        "risks": {
            k: None
            for k in (
                "business_impact",
                "data_sensitivity",
                "money_transactions",
                "roles_tenants",
                "external_integrations",
                "offline_resilience",
                "ai_autonomy",
                "regulatory_exposure",
            )
        },
        "hard_stops": [],
        "maturity": {f"D{i}": None for i in range(1, 10)},
        "created": date.today().isoformat(),
    }
    (output / "project_assessment.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    readme_path = output / "README.md"
    if not readme_path.exists():
        readme_path.write_text(
            f"# {project} - dossier UDPF\n\nProfils : {', '.join(profiles)}.\n"
            "\nRemplir les documents avec sources, preuves, versions et responsables.\n"
            "Les placeholders sont intentionnels : ils signalent un travail a effectuer.\n"
            "Executer `assess.py project_assessment.json` apres attribution des risques, puis `check_blueprint.py <dossier>`.\n",
            encoding="utf-8",
        )
    return list(output.iterdir())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("project")
    ap.add_argument("--profiles", default="A")
    ap.add_argument("--output", required=True)
    ap.add_argument(
        "--allow-existing",
        action="store_true",
        help="Autoriser l'ajout des fichiers UDPF dans un dossier projet SOP-00 existant sans ecraser de fichier.",
    )
    opts = ap.parse_args()
    profiles = list(dict.fromkeys(x.strip().upper() for x in opts.profiles.split(",") if x.strip()))
    for path in scaffold(opts.project, profiles, opts.output, allow_existing=opts.allow_existing):
        print(path)


if __name__ == "__main__":
    main()
