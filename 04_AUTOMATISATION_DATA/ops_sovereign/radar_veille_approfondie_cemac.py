#!/usr/bin/env python3
"""
Radar local de veille approfondie CEMAC (Lot B - Complementaire au Cron Cloud).
Permet d'analyser sans limite de timeout serverless des avis d'appels d'offres ou un fichier JSON/CSV
local issu d'une session de veille, de les classer selon les 3 divisions ONOGRAPH SARL,
et soit de generer un lot JSON pret a importer, soit de le pousser vers POST /api/v1/radar/tenders
avec un jeton interne collaborateur (crm_internal_8). Zero envoi externe automatique.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import urllib.request
from pathlib import Path
from typing import Any, Dict, List

RULES = [
    (
        "ONOGRAPH_CYBER",
        "Grande Entreprise",
        re.compile(
            r"\b(cyber|pentest|iso\s*27001|pssi|securite\s+informatique|soc\b|antic|2024/017|audit\s+si|rgpd)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "ONOPRINT_PRODUCTION",
        "ONG",
        re.compile(
            r"\b(imprimerie|impression|printing|boite[s]?\s+a\s+images|hcd|supports?\s+pedagogiques|signaletique|packaging)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "STUDIO_CREA_360",
        "Institution Publique",
        re.compile(
            r"\b(communication|branding|identite\s+visuelle|design|site\s+web|portail|digital|campagne|plaidoyer|etude\s+de\s+marche|multimedia)\b",
            re.IGNORECASE,
        ),
    ),
]


def clean_ascii(val: Any) -> str:
    return str(val or "").replace("\u2014", "-").replace("\u2013", "-").strip()


def classify_notice(title: str, description: str = "") -> Dict[str, Any]:
    blob = f"{title} {description}"
    for div, seg, rx in RULES:
        if rx.search(blob):
            return {"relevant": True, "division_suggeree": div, "segment": seg}
    return {"relevant": False, "division_suggeree": "STUDIO_CREA_360", "segment": "Institution Publique"}


def normalize_notices(raw_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    seen = set()
    curated: List[Dict[str, Any]] = []
    for item in raw_list:
        title = clean_ascii(item.get("titre") or item.get("title"))
        url = clean_ascii(item.get("url_source") or item.get("url"))
        if not title or not url.startswith(("http://", "https://")):
            continue
        h = hashlib.sha256(url.lower().encode("utf-8")).hexdigest()
        if h in seen:
            continue
        cls = classify_notice(title, clean_ascii(item.get("description")))
        if not cls["relevant"] and not item.get("force_include"):
            continue
        seen.add(h)
        curated.append(
            {
                "titre": title,
                "organisation": clean_ascii(item.get("organisation") or "Institution / Bailleur CEMAC"),
                "url_source": url,
                "date_limite": clean_ascii(item.get("date_limite")) or None,
                "source_veille": clean_ascii(item.get("source_veille") or "Veille Approfondie Antigravity"),
                "division_suggeree": clean_ascii(item.get("division_suggeree") or cls["division_suggeree"]),
                "segment": clean_ascii(item.get("segment") or cls["segment"]),
            }
        )
    return curated


def main() -> int:
    parser = argparse.ArgumentParser(description="Radar local de veille approfondie CEMAC")
    parser.add_argument("--input-json", default="", help="Fichier JSON de notices brutes a filtrer et dedoublonner")
    parser.add_argument("--output-json", default="", help="Chemin de sauvegarde du lot qualifie")
    parser.add_argument("--push-api-url", default="", help="URL optionnelle POST /api/v1/radar/tenders")
    parser.add_argument("--crm-token", default="", help="Jeton Bearer crm_internal_8 pour push optionnel")
    parser.add_argument("--self-test", action="store_true", help="Execute un auto-test hors-ligne deterministe")
    args = parser.parse_args()

    if args.self_test:
        sample = [
            {
                "titre": "Avis d'appel d'offres - Audit de cybersecurite et conformite ISO 27001",
                "organisation": "Institution Financiere CEMAC",
                "url_source": "https://exemple-institution.cm/ao/2026-cyber-01",
            },
            {
                "titre": "Conception et impression de Boites a Images HCD",
                "organisation": "Programme Sante ONG",
                "url_source": "https://exemple-ong.org/tenders/hcd-print-2026",
            },
            {
                "titre": "Fourniture de carburant automobile",
                "organisation": "Administration",
                "url_source": "https://exemple.cm/ao/carburant",
            },
        ]
        res = normalize_notices(sample)
        assert len(res) == 2, f"Attendu 2 pistes pertinentes, obtenu {len(res)}"
        assert res[0]["division_suggeree"] == "ONOGRAPH_CYBER"
        assert res[1]["division_suggeree"] == "ONOPRINT_PRODUCTION"
        print(json.dumps({"status": "PASS", "filtered_count": len(res)}, ensure_ascii=False))
        return 0

    raw_items = json.loads(Path(args.input_json).read_text(encoding="utf-8")) if args.input_json else []
    curated = normalize_notices(raw_items if isinstance(raw_items, list) else raw_items.get("items", []))

    if args.output_json:
        out_p = Path(args.output_json).resolve()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps({"items": curated}, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.push_api_url and args.crm_token and curated:
        req = urllib.request.Request(
            args.push_api_url,
            data=json.dumps({"items": curated}).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {args.crm_token}",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            print(resp.read().decode("utf-8"))
            return 0

    print(json.dumps({"status": "PASS", "curated_count": len(curated)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
