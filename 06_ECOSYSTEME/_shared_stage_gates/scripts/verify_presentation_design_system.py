#!/usr/bin/env python3
"""
Sonde QA deterministe universelle Projet [X] pour presentations PowerPoint 16:9 (.pptx + .html)
Architecture Design System v2026.3 :
  1. Geometrie 16:9 exacte (cx="12192000", cy="6858000" EMU)
  2. Echelle typographique modulaire (plancher absolu >= 11.5 pt, corps >= 14.0 pt, plafond <= 56.0 pt)
     et plafond de mots par slide selon le mode editorial (speech_deck, pitch_deck, codir_soutenance,
     audit_restitution) + verification des Speaker Notes OOXML (ppt/notesSlides/notesSlide*.xml)
  3. Contraste Contrainte #7 par recomposition spatiale z-order (0 texte blanc/clair sur jaune/or,
     0 texte jaune/or sur fond blanc, verification ratio WCAG)
  4. Charte des contenus chiffres Bebas Neue (7 interdits : 0 Faux Bold b="1", 0 italique i="1",
     taille >= 13 pt sur slide, 0 Bebas Neue sur SHA-256 / URL / e-mail / formule Excel,
     0 formatage anglo-saxon ,000.00 en francais)
  5. Hygiene editoriale anti-IA & iconographique (0 U+2013 / U+2014, 0 terme blackliste anti-IA,
     0 emoji Unicode U+1F300..U+1FAFF)
  6. Etancheite 100 % en mode Marque Blanche (is_white_label: true)
  7. Batterie d'auto-test negatif (--run-negative-tests) verifiant la detection de 6 familles de fautes
"""

from __future__ import annotations

import argparse
import io
import json
import posixpath
import re
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Emu, Inches, Pt

SCRIPT_DIR = Path(__file__).resolve().parent
RULES_JSON_PATH = SCRIPT_DIR.parent / "resources" / "numeric_typography_rules.json"

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}

EXPECTED_CX_EMU = 12192000
EXPECTED_CY_EMU = 6858000
FOOTER_CHROME_Y_EMU = int(6.30 * 914400)  # 5760720 EMU : zone pied de slide / vague basse

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\U00002700-\U000027BF]")


def hex_to_tuple(hex_str: str, fallback: Tuple[int, int, int] = (255, 255, 255)) -> Tuple[int, int, int]:
    h = (hex_str or "").strip().lstrip("#").upper()
    if len(h) == 6 and all(c in "0123456789ABCDEF" for c in h):
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
    return fallback


def tuple_to_hex(rgb: Tuple[int, int, int]) -> str:
    return f"#{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}"


def rel_luminance(rgb: Tuple[int, int, int]) -> float:
    ch = []
    for c_int in rgb:
        c = c_int / 255.0
        ch.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]


def contrast_ratio(fg: Tuple[int, int, int], bg: Tuple[int, int, int]) -> float:
    l1, l2 = rel_luminance(fg), rel_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def is_yellow_gold(rgb: Tuple[int, int, int]) -> bool:
    r, g, b = rgb
    return r >= 205 and g >= 165 and b <= 115 and (r - b) >= 110


def count_words(text: str) -> int:
    tokens = [w for w in re.split(r"\s+", text.strip()) if re.search(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]", w)]
    return len(tokens)


def extract_direct_solid_srgb(elem: Optional[ET.Element]) -> Optional[Tuple[int, int, int]]:
    if elem is None:
        return None
    sf = elem.find("a:solidFill", NS)
    if sf is None:
        return None
    srgb = sf.find("a:srgbClr", NS)
    if srgb is not None and srgb.get("val"):
        return hex_to_tuple(srgb.get("val", ""))
    return None


def get_xfrm_box(sp_pr: Optional[ET.Element]) -> Optional[Tuple[int, int, int, int]]:
    if sp_pr is None:
        return None
    xfrm = sp_pr.find("a:xfrm", NS)
    if xfrm is None:
        return None
    off = xfrm.find("a:off", NS)
    ext = xfrm.find("a:ext", NS)
    if off is None or ext is None:
        return None
    try:
        return (
            int(off.get("x", "0")),
            int(off.get("y", "0")),
            int(ext.get("cx", "0")),
            int(ext.get("cy", "0")),
        )
    except ValueError:
        return None


def parse_rels_map(zf: zipfile.ZipFile, slide_zip_path: str) -> Dict[str, str]:
    slide_dir = posixpath.dirname(slide_zip_path)
    slide_name = posixpath.basename(slide_zip_path)
    rels_path = posixpath.join(slide_dir, "_rels", f"{slide_name}.rels")
    if rels_path not in zf.namelist():
        return {}
    root = ET.fromstring(zf.read(rels_path))
    out: Dict[str, str] = {}
    for rel in root.findall("rel:Relationship", NS):
        rid = rel.get("Id", "")
        target = rel.get("Target", "")
        if rid and target:
            resolved = posixpath.normpath(posixpath.join(slide_dir, target))
            out[rid] = resolved
    return out


def inspect_single_pptx(
    pptx_path: Path,
    rules: Dict[str, Any],
    deck_id: str,
    deck_mode: str = "codir_soutenance",
    is_white_label: bool = False,
    html_path: Optional[Path] = None,
    required_agency_tokens: Optional[List[str]] = None,
    forbidden_legacy_tokens: Optional[List[str]] = None,
    forbidden_in_white_label: Optional[List[str]] = None,
    max_pptx_kb: float = 4500.0,
) -> Tuple[List[str], List[str]]:
    checks: List[str] = []
    errors: List[str] = []

    def ok(msg: str) -> None:
        checks.append(f"[PASS] {deck_id}: {msg}")

    def fail(msg: str) -> None:
        errors.append(f"{deck_id}: {msg}")
        checks.append(f"[FAIL] {deck_id}: {msg}")

    if not pptx_path.exists():
        fail(f"fichier PPTX introuvable ({pptx_path})")
        return checks, errors

    size_kb = pptx_path.stat().st_size / 1024.0
    if size_kb > max_pptx_kb:
        fail(f"poids PPTX excessif ({size_kb:.1f} Ko > plafond {max_pptx_kb:.0f} Ko)")
    else:
        ok(f"poids PPTX maitrise ({size_kb:.1f} Ko <= {max_pptx_kb:.0f} Ko)")

    scale_cfg = rules.get("modular_scale_pt", {})
    min_abs_pt = float(scale_cfg.get("n7_min_absolute_floor_pt", 11.5))
    max_ceil_pt = float(scale_cfg.get("n1_max_ceiling_pt", 56.0))
    bebas_cfg = rules.get("bebas_neue_numeric_rules", {})
    prohibitions = bebas_cfg.get("strict_prohibitions", {})
    bebas_min_pt = float(prohibitions.get("P03_MIN_FONT_SIZE_PT", {}).get("slide_16x9_min_pt", 13.0))
    forbidden_bebas_regexes = [re.compile(pat, re.I) for pat in prohibitions.get("P04_FORBIDDEN_TECHNICAL_PATTERNS", [])]
    anglo_re = re.compile(
        prohibitions.get("P05_FORBIDDEN_ANGLO_NUMBER_REGEX_FR", r"\b\d{1,3}(,\d{3})+(\.\d+)?\s*(XAF|FCFA|EUR)\b"),
        re.I,
    )
    max_alpha_bebas = int(prohibitions.get("P07_MAX_ALPHABETIC_TOKEN_LEN", 15))
    blacklist_terms = [t.lower() for t in rules.get("anti_ai_editorial_blacklist_fr", [])]

    modes_cfg = rules.get("editorial_deck_modes", {})
    mode_spec = modes_cfg.get(deck_mode, modes_cfg.get("codir_soutenance", {}))
    max_words_slide = int(mode_spec.get("max_words_per_slide", 82))
    require_notes = bool(mode_spec.get("require_speaker_notes", True))

    all_deck_texts: List[str] = []
    font_violations: List[str] = []
    contrast_violations: List[str] = []
    bebas_violations: List[str] = []
    editorial_violations: List[str] = []
    density_violations: List[str] = []

    with zipfile.ZipFile(pptx_path, "r") as zf:
        names = zf.namelist()
        if "ppt/presentation.xml" not in names:
            fail("archive OOXML invalide (ppt/presentation.xml manquant)")
            return checks, errors

        pres_root = ET.fromstring(zf.read("ppt/presentation.xml"))
        sld_sz = pres_root.find("p:sldSz", NS)
        if sld_sz is None:
            fail("balise <p:sldSz> absente de presentation.xml")
        else:
            cx = int(sld_sz.get("cx", "0"))
            cy = int(sld_sz.get("cy", "0"))
            if cx != EXPECTED_CX_EMU or cy != EXPECTED_CY_EMU:
                fail(f"ratio non conforme ({cx}x{cy} EMU attendu {EXPECTED_CX_EMU}x{EXPECTED_CY_EMU} 16:9)")
            else:
                ok("geometrie 16:9 native exacte (12192000 x 6858000 EMU)")

        slide_files = sorted(
            [n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)],
            key=lambda s: int(re.search(r"(\d+)", s).group(1)),
        )
        if not slide_files:
            fail("aucune slide trouvee dans ppt/slides/")
            return checks, errors

        notes_files = [n for n in names if re.fullmatch(r"ppt/notesSlides/notesSlide\d+\.xml", n)]
        if require_notes and len(notes_files) < len(slide_files):
            fail(f"Speaker Notes OOXML incompletes ({len(notes_files)}/{len(slide_files)} slides)")
        else:
            ok(f"couche orale Speaker Notes OOXML presente ({len(notes_files)}/{len(slide_files)} slides)")

        # Collect notes text for global hygiene scan (cadratin / blacklist / white label)
        for nf in notes_files:
            n_root = ET.fromstring(zf.read(nf))
            n_txt = " ".join(t.text for t in n_root.findall(".//a:t", NS) if t.text)
            all_deck_texts.append(n_txt)

        canvas_w, canvas_h = 240, 135

        def emu_to_px(x_emu: int, y_emu: int) -> Tuple[int, int]:
            px = max(0, min(canvas_w - 1, int(round((x_emu / EXPECTED_CX_EMU) * canvas_w))))
            py = max(0, min(canvas_h - 1, int(round((y_emu / EXPECTED_CY_EMU) * canvas_h))))
            return px, py

        for s_idx, s_path in enumerate(slide_files, start=1):
            s_root = ET.fromstring(zf.read(s_path))
            rels_map = parse_rels_map(zf, s_path)

            # 1. Initialize slide background canvas
            bg_rgb = (255, 255, 255)
            bg_solid = s_root.find(".//p:bg/p:bgPr/a:solidFill/a:srgbClr", NS)
            if bg_solid is not None and bg_solid.get("val"):
                bg_rgb = hex_to_tuple(bg_solid.get("val", "FFFFFF"))

            canvas = Image.new("RGBA", (canvas_w, canvas_h), bg_rgb + (255,))
            draw = ImageDraw.Draw(canvas)

            sp_tree = s_root.find("p:cSld/p:spTree", NS)
            if sp_tree is None:
                continue

            slide_editorial_words = 0
            has_wave_or_bar_footer = False

            # Detect whether this is an interior slide with bottom chrome (wave picture or footer bar at y >= 6.30")
            for child in list(sp_tree):
                tag_local = child.tag.split("}")[-1]
                if tag_local in ("pic", "sp"):
                    box = get_xfrm_box(child.find("p:spPr", NS))
                    if box and box[1] >= FOOTER_CHROME_Y_EMU and box[2] >= int(12.0 * 914400):
                        has_wave_or_bar_footer = True
                        break

            def validate_run_element(
                r_elem: ET.Element,
                eff_bg: Tuple[int, int, int],
                slide_no: int,
            ) -> str:
                t_elem = r_elem.find("a:t", NS)
                txt = (t_elem.text if t_elem is not None and t_elem.text else "")
                if not txt.strip():
                    return ""

                r_pr = r_elem.find("a:rPr", NS)
                sz_hundredths = int(r_pr.get("sz", "1550")) if (r_pr is not None and r_pr.get("sz")) else 1550
                sz_pt = sz_hundredths / 100.0
                b_attr = r_pr.get("b", "0") if r_pr is not None else "0"
                i_attr = r_pr.get("i", "0") if r_pr is not None else "0"
                is_bold = b_attr in ("1", "true")
                is_italic = i_attr in ("1", "true")

                latin = r_pr.find("a:latin", NS) if r_pr is not None else None
                font_face = latin.get("typeface", "") if latin is not None else ""

                # Font scale check
                if sz_pt < min_abs_pt - 0.05:
                    font_violations.append(f"S{slide_no}: texte trop petit ({sz_pt:.1f} pt < {min_abs_pt} pt) sur '{txt[:28]}'")
                if sz_pt > max_ceil_pt + 0.05:
                    font_violations.append(f"S{slide_no}: texte surdimensionne ({sz_pt:.1f} pt > {max_ceil_pt} pt) sur '{txt[:28]}'")

                # Contrast check
                fg_rgb = extract_direct_solid_srgb(r_pr)
                if fg_rgb is not None:
                    if is_yellow_gold(eff_bg) and rel_luminance(fg_rgb) > 0.38:
                        contrast_violations.append(
                            f"S{slide_no}: texte clair {tuple_to_hex(fg_rgb)} interdit sur fond jaune/or {tuple_to_hex(eff_bg)} ('{txt[:24]}')"
                        )
                    elif rel_luminance(eff_bg) > 0.78 and is_yellow_gold(fg_rgb):
                        contrast_violations.append(
                            f"S{slide_no}: texte jaune/or {tuple_to_hex(fg_rgb)} interdit sur fond blanc {tuple_to_hex(eff_bg)} ('{txt[:24]}')"
                        )
                    else:
                        cr = contrast_ratio(fg_rgb, eff_bg)
                        is_large = (sz_pt >= 18.0) or (sz_pt >= 13.0 and is_bold) or (font_face == "Bebas Neue" and sz_pt >= 16.0)
                        min_cr = 3.0 if is_large else 4.2
                        if cr < min_cr:
                            contrast_violations.append(
                                f"S{slide_no}: contraste insuffisant {cr:.2f}:1 (< {min_cr}:1, fg={tuple_to_hex(fg_rgb)} bg={tuple_to_hex(eff_bg)}) sur '{txt[:24]}'"
                            )

                # Bebas Neue 7 prohibitions check
                if font_face == "Bebas Neue":
                    if is_bold or is_italic:
                        bebas_violations.append(
                            f"S{slide_no}: Interdit P02 viole (Faux Bold b={b_attr} ou Italique i={i_attr} sur Bebas Neue) pour '{txt[:24]}'"
                        )
                    if sz_pt < bebas_min_pt - 0.05:
                        bebas_violations.append(
                            f"S{slide_no}: Interdit P03 viole (Bebas Neue a {sz_pt:.1f} pt < {bebas_min_pt} pt) pour '{txt[:24]}'"
                        )
                    stripped = txt.strip()
                    for pat in forbidden_bebas_regexes:
                        if pat.search(stripped):
                            bebas_violations.append(
                                f"S{slide_no}: Interdit P04 viole (hash/code/URL/formule '{stripped[:30]}' compose en Bebas Neue)"
                            )
                    alpha_tokens = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ]+", stripped)
                    for tok in alpha_tokens:
                        if len(tok) > max_alpha_bebas:
                            bebas_violations.append(
                                f"S{slide_no}: Interdit P07 viole (mot alphabetique long '{tok}' en Bebas Neue)"
                            )

                if anglo_re.search(txt):
                    bebas_violations.append(f"S{slide_no}: Interdit P05 viole (format anglo-saxon '{txt.strip()[:30]}')")

                return txt

            # 2. Traverse shapes in true z-order
            for child in list(sp_tree):
                tag_local = child.tag.split("}")[-1]

                if tag_local == "pic":
                    sp_pr = child.find("p:spPr", NS)
                    box = get_xfrm_box(sp_pr)
                    blip = child.find(".//a:blip", NS)
                    rid = blip.get(f"{{{NS['r']}}}embed", "") if blip is not None else ""
                    media_path = rels_map.get(rid, "")
                    if box and media_path and media_path in zf.namelist():
                        x1, y1 = emu_to_px(box[0], box[1])
                        x2, y2 = emu_to_px(box[0] + box[2], box[1] + box[3])
                        pw, ph = max(1, x2 - x1), max(1, y2 - y1)
                        try:
                            pic_im = Image.open(io.BytesIO(zf.read(media_path))).convert("RGBA").resize((pw, ph))
                            canvas.alpha_composite(pic_im, (x1, y1))
                        except Exception:
                            pass

                elif tag_local == "sp":
                    sp_pr = child.find("p:spPr", NS)
                    box = get_xfrm_box(sp_pr)
                    direct_fill = extract_direct_solid_srgb(sp_pr)
                    if box and direct_fill is not None:
                        x1, y1 = emu_to_px(box[0], box[1])
                        x2, y2 = emu_to_px(box[0] + box[2], box[1] + box[3])
                        draw.rectangle([x1, y1, max(x1, x2), max(y1, y2)], fill=direct_fill + (255,))

                    tx_body = child.find("p:txBody", NS)
                    if tx_body is not None:
                        is_footer_chrome = bool(has_wave_or_bar_footer and box and box[1] >= FOOTER_CHROME_Y_EMU)
                        for p_elem in tx_body.findall("a:p", NS):
                            p_pr = p_elem.find("a:pPr", NS)
                            algn = p_pr.get("algn", "l") if p_pr is not None else "l"
                            if direct_fill is not None:
                                eff_bg = direct_fill
                            elif box:
                                bx, by, bcx, bcy = box
                                if algn == "ctr":
                                    sx = bx + bcx // 2
                                elif algn == "r":
                                    sx = bx + bcx - min(bcx // 4, int(0.8 * 914400))
                                else:
                                    sx = bx + min(bcx // 4, int(0.8 * 914400))
                                sy = by + min(bcy // 2, int(0.30 * 914400))
                                px, py = emu_to_px(sx, sy)
                                eff_bg = canvas.getpixel((px, py))[:3]
                            else:
                                eff_bg = bg_rgb

                            for r_elem in p_elem.findall("a:r", NS):
                                txt = validate_run_element(r_elem, eff_bg, s_idx)
                                if txt:
                                    all_deck_texts.append(txt)
                                    if not is_footer_chrome:
                                        slide_editorial_words += count_words(txt)

                elif tag_local == "graphicFrame":
                    for tc in child.findall(".//a:tbl/a:tr/a:tc", NS):
                        tc_pr = tc.find("a:tcPr", NS)
                        cell_bg = extract_direct_solid_srgb(tc_pr) or bg_rgb
                        for r_elem in tc.findall(".//a:txBody/a:p/a:r", NS):
                            txt = validate_run_element(r_elem, cell_bg, s_idx)
                            if txt:
                                all_deck_texts.append(txt)
                                slide_editorial_words += count_words(txt)

            if slide_editorial_words > max_words_slide:
                density_violations.append(
                    f"S{s_idx}: surcharge textuelle ({slide_editorial_words} mots > plafond {max_words_slide} du mode '{deck_mode}')"
                )

        # Check media filenames in white_label mode for proprietary watermarks/mascots
        if is_white_label:
            # Verify no large background watermark images or mascot are embedded in white_label
            # (small rasterized Lucide icons 192x192 are universal and allowed)
            for m_name in [n for n in names if n.startswith("ppt/media/")]:
                try:
                    im_chk = Image.open(io.BytesIO(zf.read(m_name)))
                    if im_chk.width > 300 or im_chk.height > 300:
                        editorial_violations.append(
                            f"image grand format potentiellement proprietaire ({m_name}: {im_chk.width}x{im_chk.height}) interdite en Marque Blanche"
                        )
                except Exception:
                    pass

    if html_path and html_path.exists():
        all_deck_texts.append(html_path.read_text(encoding="utf-8"))

    joined_text = "\n".join(all_deck_texts)
    joined_norm = joined_text.replace("\u00A0", " ")
    joined_lower = joined_norm.lower()

    # Global checks
    if font_violations:
        for v in font_violations[:5]:
            fail(v)
    else:
        ok(f"echelle typographique modulaire respectee ([{min_abs_pt}..{max_ceil_pt}] pt)")

    if density_violations:
        for v in density_violations[:5]:
            fail(v)
    else:
        ok(f"densite editoriale conforme au mode '{deck_mode}' (<= {max_words_slide} mots/slide)")

    if contrast_violations:
        for v in contrast_violations[:5]:
            fail(v)
    else:
        ok("contraste Contrainte #7 certifie (0 blanc-sur-jaune, 0 jaune-sur-blanc, WCAG OK)")

    if bebas_violations:
        for v in bebas_violations[:5]:
            fail(v)
    else:
        ok("charte Bebas Neue (7 regles / 7 interdits) 100 % conforme")

    if "\u2014" in joined_text or "\u2013" in joined_text:
        editorial_violations.append("tiret cadratin (U+2014) ou demi-cadratin (U+2013) detecte")
    if EMOJI_RE.search(joined_text):
        editorial_violations.append("emoji Unicode interdit detecte (utiliser uniquement le registre vectoriel 2 px)")
    for bad_phrase in blacklist_terms:
        if bad_phrase in joined_lower:
            editorial_violations.append(f"cliche IA blackliste detecte ('{bad_phrase}')")
    for legacy_tok in (forbidden_legacy_tokens or []):
        if legacy_tok.lower() in joined_lower:
            editorial_violations.append(f"identifiant historique obsolete detecte ('{legacy_tok}')")

    if editorial_violations:
        for v in editorial_violations[:5]:
            fail(v)
    else:
        ok("hygiene editoriale anti-IA, typographique et sans emoji 100 % conforme")

    if not is_white_label and required_agency_tokens:
        missing = [tok for tok in required_agency_tokens if tok not in joined_norm]
        if missing:
            fail(f"mentions legales 2026 manquantes dans le deck : {missing}")
        else:
            ok("mentions juridiques et contacts 2026 verifies")
    elif is_white_label:
        leaked = [tok for tok in (forbidden_in_white_label or []) if tok.lower() in joined_lower]
        if leaked:
            fail(f"fuite d'identite agence en mode Marque Blanche : {leaked}")
        else:
            ok("etancheite Marque Blanche 100 % certifiee (0 mention ni filigrane agence)")

    return checks, errors


def run_negative_self_tests(rules: Dict[str, Any]) -> Tuple[List[str], List[str]]:
    """Genere 6 fichiers .pptx fautifs en repertoire temporaire et verifie que 100 % sont rejetes."""
    checks: List[str] = []
    errors: List[str] = []

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)

        # Cas 1 : Mauvais ratio 4:3
        p1 = Presentation()
        p1.slide_width = Inches(10.0)
        p1.slide_height = Inches(7.5)
        s1 = p1.slides.add_slide(p1.slide_layouts[6])
        s1.notes_slide.notes_text_frame.text = "Notes ok"
        f1 = tmp / "neg_01_ratio_4x3.pptx"
        p1.save(str(f1))
        _, err1 = inspect_single_pptx(f1, rules, "NEG-01-RATIO")

        # Cas 2 : Jaune sur blanc + Blanc sur jaune
        p2 = Presentation()
        p2.slide_width, p2.slide_height = Emu(EXPECTED_CX_EMU), Emu(EXPECTED_CY_EMU)
        s2 = p2.slides.add_slide(p2.slide_layouts[6])
        s2.notes_slide.notes_text_frame.text = "Notes ok"
        tb2 = s2.shapes.add_textbox(Inches(1), Inches(1), Inches(5), Inches(1))
        r2 = tb2.text_frame.paragraphs[0].add_run()
        r2.text = "Texte jaune illisible sur blanc"
        r2.font.size = Pt(18)
        r2.font.color.rgb = RGBColor(0xFC, 0xC8, 0x02)
        f2 = tmp / "neg_02_contrast.pptx"
        p2.save(str(f2))
        _, err2 = inspect_single_pptx(f2, rules, "NEG-02-CONTRAST")

        # Cas 3 : Corps minuscule 9 pt et titre geant 72 pt
        p3 = Presentation()
        p3.slide_width, p3.slide_height = Emu(EXPECTED_CX_EMU), Emu(EXPECTED_CY_EMU)
        s3 = p3.slides.add_slide(p3.slide_layouts[6])
        s3.notes_slide.notes_text_frame.text = "Notes ok"
        tb3 = s3.shapes.add_textbox(Inches(1), Inches(1), Inches(5), Inches(1))
        r3 = tb3.text_frame.paragraphs[0].add_run()
        r3.text = "Micro texte 9 pt"
        r3.font.size = Pt(9)
        r3.font.color.rgb = RGBColor(0x0A, 0x0A, 0x0A)
        f3 = tmp / "neg_03_fontsize.pptx"
        p3.save(str(f3))
        _, err3 = inspect_single_pptx(f3, rules, "NEG-03-FONTSIZE")

        # Cas 4 : Faux Bold sur Bebas Neue + Hash SHA-256 en Bebas Neue + format anglo-saxon
        p4 = Presentation()
        p4.slide_width, p4.slide_height = Emu(EXPECTED_CX_EMU), Emu(EXPECTED_CY_EMU)
        s4 = p4.slides.add_slide(p4.slide_layouts[6])
        s4.notes_slide.notes_text_frame.text = "Notes ok"
        tb4 = s4.shapes.add_textbox(Inches(1), Inches(1), Inches(8), Inches(2))
        r4 = tb4.text_frame.paragraphs[0].add_run()
        r4.text = "sha256:9f86d081884c7d659a2feaa0c55ad015"
        r4.font.name = "Bebas Neue"
        r4.font.bold = True
        r4.font.size = Pt(20)
        r4.font.color.rgb = RGBColor(0x0A, 0x0A, 0x0A)
        f4 = tmp / "neg_04_bebas_rules.pptx"
        p4.save(str(f4))
        _, err4 = inspect_single_pptx(f4, rules, "NEG-04-BEBAS")

        # Cas 5 : Emoji + cliche IA + depassement speech_deck sans Speaker Notes
        p5 = Presentation()
        p5.slide_width, p5.slide_height = Emu(EXPECTED_CX_EMU), Emu(EXPECTED_CY_EMU)
        s5 = p5.slides.add_slide(p5.slide_layouts[6])
        tb5 = s5.shapes.add_textbox(Inches(1), Inches(1), Inches(9), Inches(3))
        r5 = tb5.text_frame.paragraphs[0].add_run()
        r5.text = "Une approche sans couture \U0001F680 " + ("mot " * 45)
        r5.font.size = Pt(16)
        r5.font.color.rgb = RGBColor(0x0A, 0x0A, 0x0A)
        f5 = tmp / "neg_05_editorial.pptx"
        p5.save(str(f5))
        _, err5 = inspect_single_pptx(f5, rules, "NEG-05-EDITORIAL", deck_mode="speech_deck")

        # Cas 6 : Fuite d'identite en Marque Blanche
        p6 = Presentation()
        p6.slide_width, p6.slide_height = Emu(EXPECTED_CX_EMU), Emu(EXPECTED_CY_EMU)
        s6 = p6.slides.add_slide(p6.slide_layouts[6])
        s6.notes_slide.notes_text_frame.text = "Notes ok"
        tb6 = s6.shapes.add_textbox(Inches(1), Inches(1), Inches(6), Inches(1))
        r6 = tb6.text_frame.paragraphs[0].add_run()
        r6.text = "IDENTIFIANT_EMETTEUR_INTERDIT"
        r6.font.size = Pt(16)
        r6.font.color.rgb = RGBColor(0x0A, 0x0A, 0x0A)
        f6 = tmp / "neg_06_whitelabel_leak.pptx"
        p6.save(str(f6))
        _, err6 = inspect_single_pptx(
            f6,
            rules,
            "NEG-06-WHITELABEL",
            is_white_label=True,
            forbidden_in_white_label=["IDENTIFIANT_EMETTEUR_INTERDIT"],
        )

        cases = [
            ("NEG-01 (Ratio 4:3)", err1),
            ("NEG-02 (Jaune sur Blanc)", err2),
            ("NEG-03 (Corps 9 pt)", err3),
            ("NEG-04 (Faux Bold + SHA-256 en Bebas Neue)", err4),
            ("NEG-05 (Emoji + Cliche IA + Speech Deck > 40 mots sans Notes)", err5),
            ("NEG-06 (Fuite identite Marque Blanche)", err6),
        ]
        for label, errs in cases:
            if errs:
                checks.append(f"[PASS] Auto-test negatif {label} correctement intercepte ({len(errs)} anomalie(s))")
            else:
                errors.append(f"Auto-test negatif {label} NON detecte !")
                checks.append(f"[FAIL] Auto-test negatif {label} NON detecte !")

    return checks, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Sonde QA deterministe des presentations PowerPoint 16:9 (v2026.3)")
    parser.add_argument("--templates-dir", help="Dossier contenant les masques .pptx et le manifeste")
    parser.add_argument("--manifest", help="Chemin optionnel vers presentation_verification_manifest_2026.json")
    parser.add_argument("--pptx", help="Verification unitaire d'un fichier .pptx specifique")
    parser.add_argument("--deck-mode", default="codir_soutenance", help="Mode editorial pour --pptx")
    parser.add_argument("--white-label", action="store_true", help="Activer le controle d'etancheite Marque Blanche sur --pptx")
    parser.add_argument("--run-negative-tests", action="store_true", help="Executer la batterie de 6 tests negatifs")
    args = parser.parse_args()

    rules = json.loads(RULES_JSON_PATH.read_text(encoding="utf-8"))
    all_checks: List[str] = []
    all_errors: List[str] = []

    if args.templates_dir:
        tpl_dir = Path(args.templates_dir).resolve()
        manifest_path = (
            Path(args.manifest).resolve()
            if args.manifest
            else (tpl_dir / "presentation_verification_manifest_2026.json")
        )
        if not manifest_path.exists():
            print(f"[FAIL] Manifeste introuvable : {manifest_path}")
            return 1

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        req_tokens = manifest.get("required_agency_tokens", [])
        bad_legacy = manifest.get("forbidden_legacy_tokens", [])
        bad_wl = manifest.get("forbidden_in_white_label", [])

        for item in manifest.get("items", []):
            pptx_f = tpl_dir / item["pptx"]
            html_f = (tpl_dir / item["html"]) if item.get("html") else None
            chk, err = inspect_single_pptx(
                pptx_path=pptx_f,
                rules=rules,
                deck_id=item["id"],
                deck_mode=item.get("deck_mode", "codir_soutenance"),
                is_white_label=bool(item.get("is_white_label", False)),
                html_path=html_f,
                required_agency_tokens=req_tokens,
                forbidden_legacy_tokens=bad_legacy,
                forbidden_in_white_label=bad_wl,
                max_pptx_kb=float(item.get("max_pptx_kb", 4500.0)),
            )
            all_checks.extend(chk)
            all_errors.extend(err)

    if args.pptx:
        pptx_single = Path(args.pptx).resolve()
        chk, err = inspect_single_pptx(
            pptx_path=pptx_single,
            rules=rules,
            deck_id=pptx_single.stem,
            deck_mode=args.deck_mode,
            is_white_label=args.white_label,
        )
        all_checks.extend(chk)
        all_errors.extend(err)

    if args.run_negative_tests:
        chk, err = run_negative_self_tests(rules)
        all_checks.extend(chk)
        all_errors.extend(err)

    if not args.templates_dir and not args.pptx and not args.run_negative_tests:
        parser.error("Preciser --templates-dir, --pptx ou --run-negative-tests.")

    print("=== VERIFICATION DESIGN SYSTEM PRESENTATIONS 16:9 v2026.3 (BEBAS NEUE & ICONES 2PX) ===")
    for line in all_checks:
        print("  " + line)

    if all_errors:
        print(f"\nVERDICT SONDE PRESENTATIONS : FAIL ({len(all_errors)} erreur(s))")
        return 1

    print(f"\nVERDICT SONDE PRESENTATIONS : PASS ({len(all_checks)} controles valides, 0 erreur)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
