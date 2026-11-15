#!/usr/bin/env python3
"""Perform a mechanical completeness check on a project blueprint folder.
A passed structural check is NOT a product/security certification.
"""
import argparse
import json
import re
from pathlib import Path

REQUIRED = [
    "00_product_brief.md",
    "01_diagnostic.md",
    "02_relational_blueprint.md",
    "06_gate_report.md",
    "project_assessment.json",
]
PLACEHOLDER_PATTERN = re.compile(r"\[(?:PROJECT|PROBLEME|PUBLICS|SOURCE|TEST|STATUT|[A-Z][A-Z_0-9 /-]{2,})\]")


def resolve_target_folder(folder):
    folder = Path(folder)
    udpf_sub = folder / "01_CADRAGE_ET_STACK" / "udpf"
    if not (folder / "project_assessment.json").exists() and udpf_sub.exists():
        return udpf_sub
    return folder


def check(folder):
    folder = resolve_target_folder(folder)
    missing = [f for f in REQUIRED if not (folder / f).exists()]
    inspection = {}
    for p in sorted(folder.glob("*.md")):
        content = p.read_text(encoding="utf-8")
        inspection[p.name] = {
            "size_bytes": p.stat().st_size,
            "placeholders": len(PLACEHOLDER_PATTERN.findall(content)),
        }
    diagnosis = {
        "directory": str(folder),
        "files_missing": missing,
        "files_checked": inspection,
        "notes": [
            "La presence de fichiers ne constitue pas une preuve de conformite.",
            "Les placeholders sont un indicateur d'incompletude, pas un verdict. Reviser manuellement les preuves.",
        ],
    }
    p = folder / "project_assessment.json"
    if p.exists():
        try:
            content = json.loads(p.read_text(encoding="utf-8"))
            diagnosis["assessment_missing_factors"] = [
                k for k, v in content.get("risks", {}).items() if v is None
            ]
        except (ValueError, OSError) as exc:
            diagnosis["assessment_error"] = str(exc)
    diagnosis["structurally_complete"] = not missing
    return diagnosis


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("folder")
    args = ap.parse_args()
    r = check(args.folder)
    print(json.dumps(r, ensure_ascii=False, indent=2))
    if not r["structurally_complete"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
