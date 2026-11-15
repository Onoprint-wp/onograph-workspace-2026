#!/usr/bin/env python3
"""UDPF pre-diagnostic helper. Scores are internal triage conventions, not a certification.
Usage: python scripts/assess.py assets/diagnostic.example.json [--output results.json]
"""
import argparse
import json
from pathlib import Path

FACTORS = (
    "business_impact", "data_sensitivity", "money_transactions", "roles_tenants",
    "external_integrations", "offline_resilience", "ai_autonomy", "regulatory_exposure"
)
BASE = {"A": 1, "B": 2, "C": 3, "D": 3, "E": 3}
ROUTES = {1: "Court", 2: "Standard", 3: "Critique"}
SEVERITIES = {0: "aucune", 1: "faible", 2: "significative", 3: "elevee"}


def assess(payload):
    if not isinstance(payload, dict):
        raise ValueError("L'entree doit etre un objet JSON")
    profiles = payload.get("profiles", [])
    if not isinstance(profiles, list) or not profiles:
        raise ValueError("profiles doit etre une liste non vide de A, B, C, D, E")
    profiles = list(dict.fromkeys(str(p).upper() for p in profiles))
    bad = set(profiles) - set(BASE)
    if bad:
        raise ValueError("Profils inconnus: " + ", ".join(sorted(bad)))
    risks = payload.get("risks", {})
    if not isinstance(risks, dict):
        raise ValueError("risks doit etre un objet")
    unknown_factors = sorted(set(risks) - set(FACTORS))
    if unknown_factors:
        raise ValueError("Facteurs inconnus: " + ", ".join(unknown_factors))
    unknown = [key for key in FACTORS if key not in risks or risks[key] is None]
    known = {}
    for key in FACTORS:
        if key in unknown:
            continue
        v = risks[key]
        if type(v) is not int or not (0 <= v <= 3):
            raise ValueError(f"{key} doit etre un entier 0-3 (ou null si inconnu)")
        known[key] = v
    flags = payload.get("hard_stops", [])
    if not isinstance(flags, list) or not all(isinstance(s, str) and s.strip() for s in flags):
        raise ValueError("hard_stops doit etre une liste de descriptions")
    score = sum(known.values())
    floor = max(BASE[p] for p in profiles)
    if unknown:
        risk_route = None  # ne pas feindre la precision de donnees manquantes
    else:
        risk_route = 1 if score <= 7 else 2 if score <= 14 else 3
    route = max(floor, risk_route or 1, 3 if flags else 1)
    gate = "NO-GO AVANT PUBLICATION" if flags else "REVUE DES PREUVES NECESSAIRE"
    if unknown:
        gate = "TRIAGE INCOMPLET - NE PAS CONCLURE SUR LE SCORE"
    maturity = payload.get("maturity", {})
    if maturity and (not isinstance(maturity, dict) or any(k not in [f"D{i}" for i in range(1,10)] for k in maturity)):
        raise ValueError("maturity doit utiliser les cles D1 a D9")
    if isinstance(maturity, dict):
        for key, value in maturity.items():
            if value is not None and (type(value) is not int or not 0 <= value <= 4):
                raise ValueError(f"{key} maturite doit etre entier 0-4 ou null")
    result = {
        "project": payload.get("project", "Sans nom"),
        "profiles": profiles,
        "risk_factors_known": len(known),
        "risk_factors_total": len(FACTORS),
        "unknown_factors": unknown,
        "risk_score_partial": score,
        "risk_score_max": 24,
        "score_complete": not unknown,
        "risk_route": risk_route,
        "profile_floor_route": floor,
        "recommended_route": route,
        "route_label": ROUTES[route],
        "hard_stops": flags,
        "readiness_gate": gate,
        "maturity_known": {k: v for k,v in (maturity or {}).items() if v is not None},
        "warnings": [
            "Scores et seuils = conventions internes de triage, pas normes ISO/NIST.",
            "Le classement ne vaut ni audit de securite ni autorisation de publication.",
            "La criticite reelle peut imposer des exigences superieures au profil."
        ]
    }
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input_json", type=Path)
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    result = assess(json.loads(args.input_json.read_text(encoding="utf-8")))
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
