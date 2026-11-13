#!/usr/bin/env python3
"""
audit_citations_template.py (FICHE 04 - [x]-kpi-monitor)
Script autonome sans dépendance externe pour calculer la Part de Voix IA (Share of Model - SoV)
et le Taux de Recommandation #1 à partir du panier de 50 requêtes stratégiques.
"""
import csv
import json
import sys
from pathlib import Path

def evaluate_sov(csv_path: str, brand_name: str):
    path = Path(csv_path)
    if not path.exists():
        print(json.dumps({"status": "ERROR", "message": f"Fichier introuvable: {csv_path}"}))
        sys.exit(1)

    total = 0
    mentioned = 0
    ranked_first = 0

    with path.open(mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += 1
            response_text = (row.get("llm_response") or "").lower()
            first_choice = (row.get("first_recommended_brand") or "").strip().lower()
            if brand_name.lower() in response_text:
                mentioned += 1
            if first_choice == brand_name.lower():
                ranked_first += 1

    sov_pct = round((mentioned / total) * 100, 2) if total else 0.0
    top1_pct = round((ranked_first / total) * 100, 2) if total else 0.0

    report = {
        "brand": brand_name,
        "totalQueries": total,
        "mentionsCount": mentioned,
        "top1Count": ranked_first,
        "shareOfVoicePct": sov_pct,
        "top1RecommendationPct": top1_pct
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    csv_file = sys.argv[1] if len(sys.argv) > 1 else "panier_50_requetes.csv"
    brand = sys.argv[2] if len(sys.argv) > 2 else "PROJET_X"
    evaluate_sov(csv_file, brand)
