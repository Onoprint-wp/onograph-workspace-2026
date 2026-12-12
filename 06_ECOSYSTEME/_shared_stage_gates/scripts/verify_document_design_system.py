#!/usr/bin/env python3
"""
Sonde deterministe de qualification du Systeme de Design Documentaire Dynamique (v2026.2)
Verifie sur un dossier de gabarits generes (.docx et .html) :
  1. Integrite OOXML ZIP, plafond de poids adapte au mode (planches plein bord vs vectoriel)
  2. Ancrage plein bord 1:1 (<wp:anchor behindDoc="1" relativeFrom="page">) sur les variantes a planches
  3. Couverture isolee (<w:titlePg/>) + vrai saut de page structurel (<w:br w:type="page"/>)
  4. Numerotation dynamique native Word (champs PAGE et NUMPAGES) et styles Heading 1..3 (outlineLvl)
  5. Conformite legale 2026 et absence totale d'identifiants historiques obsoletes
  6. Etancheite absolue de la variante Marque Blanche (zero planche ni mention agence)
  7. Hygiene typographique (zero U+2014 / U+2013) et contraste
"""

from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path
from typing import List


def read_all_docx_xml(docx_path: Path) -> dict:
    parts = {}
    with zipfile.ZipFile(docx_path, "r") as zf:
        for name in zf.namelist():
            if name.endswith(".xml"):
                parts[name] = zf.read(name).decode("utf-8", errors="replace")
    return parts


def main() -> int:
    default_tpl_dir = Path(__file__).resolve().parents[3] / "04_AUTOMATISATION_DATA" / "ops_sovereign" / "document_templates"
    parser = argparse.ArgumentParser(description="Verification deterministe des gabarits DOCX + HTML A4")
    parser.add_argument("--templates-dir", default=str(default_tpl_dir), help="Dossier contenant les .docx et .html generes")
    parser.add_argument("--manifest", default="", help="Manifeste JSON listant les variantes et tokens attendus")
    args = parser.parse_args()

    tpl_dir = Path(args.templates_dir).resolve()
    manifest_path = Path(args.manifest).resolve() if args.manifest else (tpl_dir / "verification_manifest_2026.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    checks: List[str] = []
    errors: List[str] = []

    def ok(msg: str) -> None:
        checks.append(f"[PASS] {msg}")

    def fail(msg: str) -> None:
        errors.append(msg)
        checks.append(f"[FAIL] {msg}")

    required_agency_tokens: List[str] = manifest.get("required_agency_tokens", [])
    forbidden_legacy_tokens: List[str] = manifest.get("forbidden_legacy_tokens", [])
    forbidden_in_white_label: List[str] = manifest.get("forbidden_in_white_label", [])

    for item in manifest.get("items", []):
        vid = item["id"]
        is_wl = bool(item.get("is_white_label", False))
        is_blank = bool(item.get("blank_letterhead", False))
        expect_plates = bool(item.get("expect_full_bleed_plates", not is_wl))
        max_kb = float(item.get("max_docx_kb", 1100.0 if expect_plates else 180.0))

        docx_file = tpl_dir / item["docx"]
        html_file = tpl_dir / item["html"]

        if not docx_file.exists():
            fail(f"{vid}: fichier DOCX manquant ({docx_file.name})")
            continue
        if not html_file.exists():
            fail(f"{vid}: fichier HTML manquant ({html_file.name})")
            continue

        size_kb = docx_file.stat().st_size / 1024.0
        if size_kb > max_kb:
            fail(f"{vid}: DOCX trop lourd ({size_kb:.1f} Ko > plafond {max_kb:.0f} Ko)")
        else:
            ok(f"{vid}: poids DOCX maitrise ({size_kb:.1f} Ko <= {max_kb:.0f} Ko)")

        xml_map = read_all_docx_xml(docx_file)
        doc_xml = xml_map.get("word/document.xml", "")
        styles_xml = xml_map.get("word/styles.xml", "")
        header_xmls = "\n".join(v for k, v in xml_map.items() if k.startswith("word/header"))
        header_footer_xmls = "\n".join(
            v for k, v in xml_map.items() if k.startswith("word/header") or k.startswith("word/footer")
        )
        all_xml = "\n".join(xml_map.values())
        html_txt = html_file.read_text(encoding="utf-8")

        if "\u2014" in all_xml or "\u2013" in all_xml or "\u2014" in html_txt or "\u2013" in html_txt:
            fail(f"{vid}: caractere U+2014 ou U+2013 detecte")
        else:
            ok(f"{vid}: 0 tiret cadratin/demi-cadratin (DOCX & HTML)")

        if "titlePg" not in doc_xml:
            fail(f"{vid}: <w:titlePg/> absent (couverture non isolee des pages courantes)")
        elif 'w:type="page"' not in doc_xml:
            fail(f'{vid}: vrai saut de page <w:br w:type="page"/> absent')
        else:
            ok(f"{vid}: couverture isolee (<w:titlePg/>) + vrai saut de page structurel")

        if expect_plates:
            anchor_count = header_xmls.count('behindDoc="1"')
            page_rel_count = header_xmls.count('relativeFrom="page"')
            if anchor_count < 2 or page_rel_count < 4:
                fail(f"{vid}: ancrage plein bord 1:1 des 2 planches manquant (behindDoc={anchor_count}, relativeFrom=page:{page_rel_count})")
            elif "B32940" not in doc_xml or 'w:right="4536"' not in doc_xml:
                fail(f"{vid}: typographie couverture 1:1 (#B32940 ou retrait droit 4536 twips / 80 mm) absente")
            else:
                ok(f"{vid}: architecture 1:1 plein bord (2 planches behindDoc=1 + couverture #B32940 / retrait 80 mm) conforme")

        if 'w:instr="PAGE"' not in header_footer_xmls or 'w:instr="NUMPAGES"' not in header_footer_xmls:
            fail(f"{vid}: champs dynamiques PAGE / NUMPAGES manquants")
        else:
            ok(f"{vid}: numerotation dynamique Word PAGE / NUMPAGES active")

        if "outlineLvl" not in styles_xml:
            fail(f"{vid}: styles hierarchiques outlineLvl manquants dans styles.xml")
        elif not is_blank and ("tblHeader" not in doc_xml or "cantSplit" not in doc_xml):
            fail(f"{vid}: garde-fous tableaux (tblHeader/cantSplit) manquants")
        else:
            ok(f"{vid}: feuille de styles (outlineLvl TOC) conforme")

        for bad_tok in forbidden_legacy_tokens:
            if bad_tok.lower() in all_xml.lower() or bad_tok.lower() in html_txt.lower():
                fail(f"{vid}: identifiant historique obsolete detecte ('{bad_tok}')")

        if not is_wl:
            missing = [tok for tok in required_agency_tokens if tok not in all_xml or tok not in html_txt]
            if missing:
                fail(f"{vid}: mentions officielles 2026 manquantes : {missing}")
            else:
                ok(f"{vid}: mentions legales et contacts officiels 2026 complets (DOCX & HTML)")
        else:
            leaked = [
                tok
                for tok in forbidden_in_white_label
                if tok.lower() in all_xml.lower() or tok.lower() in html_txt.lower()
            ]
            if leaked or 'behindDoc="1"' in header_xmls:
                fail(f"{vid}: fuite d'identite ou de planche agence en mode Marque Blanche : {leaked}")
            else:
                ok(f"{vid}: etancheite Marque Blanche 100 % verifiee (0 planche ni mention agence)")

        bad_contrast = re.search(
            r"--primary:\s*#(E7C02F|F4CE46|FFCA00|FFD633|FDCA01)\s*;\s*--primary-ink:\s*#(FFF|FFFFFF|F8FAFC|F4F8FC)\b",
            html_txt,
            re.IGNORECASE,
        )
        if bad_contrast:
            fail(f"{vid}: violation de contraste texte clair sur fond jaune detectee dans le CSS")
        else:
            ok(f"{vid}: contraste encre sombre sur accent jaune/or conforme")

        # Controle optionnel de non-regression Bebas Neue sur L2 (.docx / .html)
        if "Bebas Neue" in doc_xml:
            bad_faux_bold = re.search(
                r"<w:rPr>(?:(?!</w:rPr>).)*?Bebas Neue(?:(?!</w:rPr>).)*?<w:b(?:\s+w:val=\"(?:1|true)\")?\s*/>",
                doc_xml,
                re.DOTALL,
            )
            bad_hash_bebas = re.search(
                r"<w:r>(?:(?!</w:r>).)*?Bebas Neue(?:(?!</w:r>).)*?sha256:(?:(?!</w:r>).)*?</w:r>",
                doc_xml,
                re.IGNORECASE | re.DOTALL,
            )
            if bad_faux_bold or bad_hash_bebas or ("num-bebas" in html_txt and "font-synthesis: none" not in html_txt):
                fail(f"{vid}: violation charte Bebas Neue sur L2 (Faux Bold, SHA-256 ou absence font-synthesis: none)")
            else:
                ok(f"{vid}: charte chiffree Bebas Neue L2 (sans Faux Bold ni hash SHA-256) conforme")

    print("=== VERIFICATION SYSTEME DE DESIGN DOCUMENTAIRE v2026.2 (ARCHITECTURE 1:1) ===")
    for line in checks:
        print("  " + line)

    if errors:
        print(f"\nVERDICT SONDE DOCUMENTAIRE : FAIL ({len(errors)} erreur(s))")
        return 1

    print(f"\nVERDICT SONDE DOCUMENTAIRE : PASS ({len(checks)} controles valides, 0 erreur)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
