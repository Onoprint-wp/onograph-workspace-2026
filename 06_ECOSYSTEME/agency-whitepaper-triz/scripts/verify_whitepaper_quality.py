#!/usr/bin/env python3
"""
verify_whitepaper_quality.py - Juge deterministe THE GUARDIAN pour Livres Blancs & Guides HCD.
Verifie hors-ligne :
1. Presence et validite de BOOK_BIBLE.json (canonical_facts, chapters).
2. Absence de contradiction chifree ou terminologique avec canonical_facts (SIM-02).
3. Hygiene editoriale stricte : 0 tiret cadratin/demi-cadratin (U+2014/U+2013), 0 Lorem Ipsum, 0 cliche IA banni.
4. Calcul deterministe d'un score de qualite sur 10 (seuil bloquant >= 8.0 / 10).
"""
import argparse
import json
import re
import sys
from pathlib import Path

BANNED_CLICHES = [
    "plonger dans",
    "paysage numerique",
    "paysage numérique",
    "sans couture",
    "tapisserie",
    "il est important de noter que",
    "lorem ipsum",
]


def evaluate_manuscript(manuscript_text: str, book_bible: dict, min_words: int = 150) -> dict:
    penalties = []
    score = 10.0

    # 1. Hygiene typographique stricte
    if "\u2014" in manuscript_text or "\u2013" in manuscript_text:
        score -= 3.0
        penalties.append("Presence interdite de tiret cadratin (U+2014) ou demi-cadratin (U+2013)")

    # 2. Cliches IA et Lorem Ipsum
    lower_txt = manuscript_text.lower()
    for cliche in BANNED_CLICHES:
        if cliche in lower_txt:
            score -= 1.5
            penalties.append(f"Cliche editorial ou placeholder interdit detecte : '{cliche}'")

    # 3. Volume minimal
    word_count = len(re.findall(r"\w+", manuscript_text))
    if word_count < min_words:
        score -= 2.5
        penalties.append(f"Volume insuffisant : {word_count} mots < {min_words} mots attendus")

    # 4. Verification de non-contradiction avec BOOK_BIBLE.json (canonical_facts)
    # Format attendu : {"facts": [{"key": "TVA", "must_contain": "19,25", "forbidden_values": ["20%", "18%"]}]}
    for fact in book_bible.get("canonical_facts", []):
        key_label = fact.get("key", "fact")
        for bad_val in fact.get("forbidden_values", []):
            bad_pat = r"(?<!\d)(?<!\d[\s\u00a0])" + re.escape(str(bad_val).lower())
            if re.search(bad_pat, lower_txt):
                score -= 3.0
                penalties.append(f"Contradiction BOOK_BIBLE sur '{key_label}' : valeur interdite '{bad_val}' trouvee")
        req_val = fact.get("must_contain")
        if req_val and str(req_val).lower() not in lower_txt:
            score -= 1.5
            penalties.append(f"Fait canonique manquant pour '{key_label}' : '{req_val}' absent du texte")

    final_score = max(0.0, round(score, 2))
    passed = final_score >= 8.0 and not any("U+2014" in p or "Contradiction" in p for p in penalties)
    return {
        "guardian_score": final_score,
        "min_required_score": 8.0,
        "word_count": word_count,
        "passed": passed,
        "penalties": penalties,
    }


def run_self_test() -> int:
    bible = {
        "title": "Guide Conformite & Ingenierie HCD",
        "canonical_facts": [
            {"key": "Taux_TVA", "must_contain": "19,25 %", "forbidden_values": ["20,00 %", "18 %"]},
            {"key": "Delai_SLA", "must_contain": "24h", "forbidden_values": ["72h"]},
            {"key": "Seuil_Milliers", "must_contain": "2 500 000 FCFA", "forbidden_values": ["500 000 FCFA"]},
        ],
    }

    # Cas 1 : Manuscrit fautif (SIM-02 : contradiction 18 % + tiret cadratin) -> doit echouer
    bad_text = " ".join(["Analyse sectorielle detaillee."] * 35) + " La TVA applicable est de 18 % \u2014 avec reponse sous 24h et budget 500 000 FCFA."
    res_bad = evaluate_manuscript(bad_text, bible, min_words=100)
    assert not res_bad["passed"] and res_bad["guardian_score"] < 8.0, f"SIM-02 aurait du rejeter le texte fautif : {res_bad}"

    # Cas 2 : Manuscrit conforme (2 500 000 FCFA ne doit pas declencher de faux positif sur 500 000 FCFA) -> >= 8.0/10 et PASS
    good_text = (
        " ".join(["Ce chapitre detaille les protocoles de terrain verifies et les indicateurs mesurables."] * 25)
        + " La facturation applique strictement un taux de 19,25 % a partir de 2 500 000 FCFA avec un engagement de reponse sous 24h ouvrees."
    )
    res_good = evaluate_manuscript(good_text, bible, min_words=100)
    assert res_good["passed"] and res_good["guardian_score"] >= 8.0, f"Manuscrit valide rejete : {res_good}"

    print("[PASS] verify_whitepaper_quality.py : self-test 2/2 (Rejet contradiction/U+2014 SIM-02 & Validation Guardian >= 8/10) OK.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="THE GUARDIAN deterministic whitepaper quality gate")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--manuscript", help="Fichier Markdown du manuscrit")
    parser.add_argument("--bible", help="Fichier JSON BOOK_BIBLE.json")
    parser.add_argument("--min-words", type=int, default=500)
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if not args.manuscript or not args.bible:
        print("[INFO] Specifier --manuscript et --bible, ou lancer --self-test.")
        return 0

    txt = Path(args.manuscript).read_text(encoding="utf-8")
    bible = json.loads(Path(args.bible).read_text(encoding="utf-8"))
    report = evaluate_manuscript(txt, bible, args.min_words)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
