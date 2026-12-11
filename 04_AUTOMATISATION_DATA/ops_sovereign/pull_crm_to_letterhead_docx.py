#!/usr/bin/env python3
"""
Passerelle directe CRM <-> Google Antigravity (Lot C).
Convertit un fichier JSON exporte depuis onograph-crm (bouton "Exporter Brief Antigravity")
ou un enregistrement recupere depuis /api/v1/entities/<DemandeProjet|Opportunite>/<ID>
en un couple de livrables jumeaux (.docx editable + .html A4 imprimable PDF) sur le
papier a en-tete officiel 1:1 ONOGRAPH 2026 (4 medaillons Modele A dont Cybersecurite).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
import urllib.request
from datetime import date
from pathlib import Path
from typing import Any, Dict

WORKSPACE_ROOT = Path(__file__).resolve().parents[2]
RENDER_ENGINE = WORKSPACE_ROOT / "06_ECOSYSTEME" / "_shared_stage_gates" / "scripts" / "render_editorial_document.py"
PROFILES_JSON = (
    WORKSPACE_ROOT
    / "04_AUTOMATISATION_DATA"
    / "ops_sovereign"
    / "document_templates"
    / "onograph_document_profiles_2026.json"
)


def clean_ascii(val: Any) -> str:
    return str(val or "").replace("\u2014", "-").replace("\u2013", "-").strip()


def map_division_to_variant(raw_div: str, white_label: bool = False) -> str:
    if white_label:
        return "white_label"
    d = clean_ascii(raw_div).upper()
    if "CYBER" in d:
        return "onograph_cyber"
    if "PRINT" in d:
        return "onograph_onoprint"
    return "onograph_360"


def crm_record_to_editorial_spec(raw: Dict[str, Any]) -> Dict[str, Any]:
    if "doc_meta" in raw and "sections" in raw:
        return raw

    ref = clean_ascii(raw.get("numero_demande") or raw.get("reference") or raw.get("id") or "CRM-2026-001")
    company = clean_ascii(
        raw.get("entreprise_client")
        or raw.get("nom_entreprise")
        or raw.get("client_nom")
        or raw.get("nom_client")
        or "ORGANISATION PARTENAIRE"
    )
    contact = clean_ascii(raw.get("nom_client") or raw.get("nom_contact") or "Direction Generale")
    title = clean_ascii(raw.get("titre_projet") or raw.get("titre") or f"Proposition Technique & Cadrage - {ref}")
    desc = clean_ascii(raw.get("description") or raw.get("notes") or "Cadrage operationnel issu du CRM ONOGRAPH.")

    diag = raw.get("diagnostic_flash_360") or {}
    pre = diag.get("passive_pre_audit") or (raw.get("specifications") or {}).get("passive_pre_audit") or {}
    priorities = diag.get("priorities") or {}

    audit_bullets = pre.get("findings") or [
        "Perimetre initial importe depuis onograph-crm sans ressaisie.",
        "Controle de conformite Stage-Gate (4 remises normalisees) actif.",
    ]

    currency = clean_ascii(diag.get("currency") or raw.get("devise") or "XAF") or "XAF"
    min_b = int(round(float(diag.get("budget_range_min_int") or raw.get("budget_estime") or 450000)))
    max_b = int(round(float(diag.get("budget_range_max_int") or max(min_b, int(min_b * 1.35)))))

    return {
        "schema_version": "2026.2",
        "doc_meta": {
            "category_eyebrow": "PROPOSITION TECHNIQUE & CADRAGE",
            "title": title,
            "subtitle": clean_ascii(diag.get("playbook_label") or "Architecture cible, livrables et cadrage budgetaire"),
            "recipient_company": company,
            "recipient_attention": contact,
            "reference": ref,
            "issue_date": date.today().isoformat(),
            "version_status": "v1.0 - Brouillon issu du CRM soumis au Stop Gate",
            "classification": "C1 - RESTREINT CLIENT",
            "include_toc": True,
            "include_signature_block": True,
        },
        "sections": [
            {
                "heading": "1. Contexte du besoin et synthese du pre-audit passif",
                "level": 1,
                "blocks": [
                    {"type": "paragraph", "text": desc},
                    {"type": "bullets", "items": [clean_ascii(x) for x in audit_bullets]},
                ],
            },
            {
                "heading": "2. Recommandations prioritaires par division",
                "level": 1,
                "blocks": [
                    {
                        "type": "bullets",
                        "items": [
                            f"Studio 360° : {clean_ascii(priorities.get('studio_360') or 'Structurer le parcours digital et les contenus de preuve.')}",
                            f"Cybersecurity : {clean_ascii(priorities.get('cybersecurity') or 'Durcir HTTPS, SPF/DMARC et la conformite Loi n° 2024/017.')}",
                            f"ONOPRINT & HCD : {clean_ascii(priorities.get('onoprint_hcd') or 'Produire les supports institutionnels FOGRA39 et kits HCD.')}",
                        ],
                    },
                    {
                        "type": "callout",
                        "title": "Verrou de gouvernance Stage-Gate",
                        "tone": "accent",
                        "text": "Ce document Word (.docx) est pret a etre enrichi dans Antigravity avant validation finale de la Direction.",
                    },
                ],
            },
            {
                "heading": f"3. Cadrage budgetaire indicatif ({currency})",
                "level": 1,
                "blocks": [
                    {
                        "type": "table",
                        "columns": [
                            {"header": "Poste / Phase", "align": "left", "width_pct": 52},
                            {"header": "Statut", "align": "center", "width_pct": 20},
                            {"header": f"Estimation HT ({currency})", "align": "right", "width_pct": 28},
                        ],
                        "rows": [
                            ["Cadrage & deploiement socle prioritaire (Hypothese basse)", "Planifie 0 %", f"{min_b:,}".replace(",", " ")],
                            ["Programme complet multi-livrables (Hypothese haute)", "Optionnel", f"{max_b:,}".replace(",", " ")],
                        ],
                    }
                ],
            },
        ],
        "signatures": {
            "left_party_label": "Pour ONOGRAPH SARL",
            "left_party_role": "Direction Generale & Pilotage",
            "right_party_label": f"Pour {company}",
            "right_party_role": "Bon pour accord, date, cachet et signature",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Passerelle CRM -> Papier a en-tete DOCX/HTML 1:1")
    parser.add_argument("--brief-json", default="", help="Chemin du fichier brief_antigravity_<REF>.json exporte du CRM")
    parser.add_argument("--api-url", default="", help="URL directe GET /api/v1/entities/<Entity>/<ID>")
    parser.add_argument("--crm-token", default="", help="Jeton Bearer crm_internal_8 si lecture directe API")
    parser.add_argument("--out-dir", default="", help="Dossier de sortie des fichiers .docx et .html")
    parser.add_argument("--white-label", action="store_true", help="Basculer en mode Marque Blanche Client")
    parser.add_argument("--self-test", action="store_true", help="Auto-test hors-ligne dans un dossier temporaire")
    args = parser.parse_args()

    if args.self_test:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            sample_crm = {
                "numero_demande": "DEM-TEST-1TO1",
                "entreprise_client": "PROJET [X]",
                "division_source": "ONOGRAPH_CYBER",
                "titre_projet": "Cadrage Conformite Loi 2024/017",
                "budget_estime": 950000,
            }
            spec = crm_record_to_editorial_spec(sample_crm)
            spec_file = tmp_path / "spec.json"
            spec_file.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
            out_docx = tmp_path / "out.docx"
            out_html = tmp_path / "out.html"
            subprocess.run(
                [
                    sys.executable,
                    str(RENDER_ENGINE),
                    "--profile",
                    str(PROFILES_JSON),
                    "--variant",
                    "onograph_cyber",
                    "--spec",
                    str(spec_file),
                    "--out-docx",
                    str(out_docx),
                    "--out-html",
                    str(out_html),
                ],
                check=True,
            )
            assert out_docx.exists() and out_docx.stat().st_size > 10000
            assert out_html.exists() and "M052618688915Y" in out_html.read_text(encoding="utf-8")
            print(json.dumps({"status": "PASS", "docx_bytes": out_docx.stat().st_size}, ensure_ascii=False))
            return 0

    if args.brief_json:
        raw_record = json.loads(Path(args.brief_json).read_text(encoding="utf-8"))
    elif args.api_url and args.crm_token:
        req = urllib.request.Request(
            args.api_url,
            headers={"Accept": "application/json", "Authorization": f"Bearer {args.crm_token}"},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            raw_record = payload.get("data") or payload
    else:
        raise ValueError("Preciser --brief-json ou (--api-url et --crm-token) ou --self-test.")

    div = raw_record.get("division_source") or raw_record.get("division_suggeree") or "STUDIO_CREA_360"
    variant = map_division_to_variant(str(div), white_label=args.white_label)
    spec = crm_record_to_editorial_spec(raw_record)
    ref_slug = clean_ascii(spec["doc_meta"].get("reference") or "DOSSIER").replace("/", "-")

    out_dir = Path(args.out_dir).resolve() if args.out_dir else Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    spec_out = out_dir / f"{ref_slug}_spec.json"
    docx_out = out_dir / f"{ref_slug}_ONOGRAPH_1TO1.docx"
    html_out = out_dir / f"{ref_slug}_ONOGRAPH_1TO1.html"

    spec_out.write_text(json.dumps(spec, indent=2, ensure_ascii=False), encoding="utf-8")
    subprocess.run(
        [
            sys.executable,
            str(RENDER_ENGINE),
            "--profile",
            str(PROFILES_JSON),
            "--variant",
            variant,
            "--spec",
            str(spec_out),
            "--out-docx",
            str(docx_out),
            "--out-html",
            str(html_out),
        ],
        check=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
