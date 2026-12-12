#!/usr/bin/env python3
"""
Moteur universel de Systeme de Design Documentaire Dynamique (v2026.2) - Projet [X]
Supporte deux architectures de mise en page :
  1. Architecture "full_bleed_plates" (Fidelite 1:1 au papier a en-tete graphique plein bord) :
     - Planche Couverture A4 (210 x 297 mm) ancree en behindDoc="1" relativeFrom="page" dans header2.xml
       + bloc haut-gauche sans logo en tete (TITRE DU DOCUMENT 28pt condense, "A l'attention de :" #B32940,
       NOM DE L'ENTREPRISE 26pt gras avec retrait droit de 80 mm / 4536 twips pour epouser la diagonale)
       + vrai saut de page structurel <w:br w:type="page"/> ;
     - Planche Pages Courantes A4 (210 x 297 mm) ancree en behindDoc="1" dans header1.xml
       + pagination dynamique discrete "Page X / Y" en haut a droite + marge haute 45 mm,
       marges gauche/droite 25 mm et marge basse securisee 35 mm au-dessus du bandeau et du macaron.
  2. Architecture "clean_vector" (Mode Marque Blanche Client ou gabarit vectoriel neutre) :
     - Zero planche ni logo emetteur, en-tete/pied natifs neutres et etancheite 100 %.
"""

from __future__ import annotations

import argparse
import base64
import copy
import html
import json
import mimetypes
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Mm, Pt, RGBColor, Twips

A4_WIDTH_EMU = 7560000    # 210 mm * 36000 EMU/mm
A4_HEIGHT_EMU = 10692000  # 297 mm * 36000 EMU/mm


def clean_text(value: Any) -> str:
    """Normalise le texte et elimine tout tiret cadratin/demi-cadratin (U+2014 / U+2013)."""
    text = str(value if value is not None else "")
    return text.replace("\u2014", "-").replace("\u2013", "-").strip()


def is_technical_hash_or_code(value: str) -> bool:
    t = clean_text(value)
    if not t:
        return False
    low = t.lower()
    if low.startswith(("sha256:", "sha-256:", "=sum(", "http://", "https://")) or "@" in t:
        return True
    return bool(re.fullmatch(r"[0-9a-fA-F]{24,64}", t))


def hex_no_hash(hex_color: str, fallback: str = "1C1C1B") -> str:
    raw = clean_text(hex_color).lstrip("#").upper()
    if len(raw) == 6 and all(c in "0123456789ABCDEF" for c in raw):
        return raw
    return fallback


def hex_to_rgb(hex_color: str, fallback: str = "1C1C1B") -> RGBColor:
    h = hex_no_hash(hex_color, fallback)
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def relative_luminance(hex_color: str) -> float:
    h = hex_no_hash(hex_color, "FFFFFF")
    channels = []
    for idx in (0, 2, 4):
        c = int(h[idx : idx + 2], 16) / 255.0
        channels.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def safe_ink_for_bg(bg_hex: str, requested_ink_hex: str, dark_fallback: str = "#1C1C1B") -> str:
    """Garantit zero texte blanc ou clair sur fond jaune/or ou fond clair."""
    bg_lum = relative_luminance(bg_hex)
    ink_lum = relative_luminance(requested_ink_hex)
    if bg_lum > 0.42 and ink_lum > 0.35:
        return dark_fallback
    return "#" + hex_no_hash(requested_ink_hex, dark_fallback.lstrip("#"))


def resolve_asset_path(profile_path: Path, raw_rel_path: str) -> Optional[Path]:
    if not raw_rel_path:
        return None
    candidate = Path(raw_rel_path)
    if not candidate.is_absolute():
        candidate = (profile_path.parent / candidate).resolve()
    if candidate.exists() and candidate.is_file():
        return candidate
    return None


def encode_image_data_uri(img_path: Optional[Path]) -> str:
    if not img_path or not img_path.exists():
        return ""
    mime, _ = mimetypes.guess_type(str(img_path))
    mime = mime or "image/jpeg"
    b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def add_full_bleed_plate_behind_doc(header_part: Any, plate_path: Path, doc_id: int, alt_descr: str) -> Any:
    """
    Insere une planche graphique A4 plein bord (210 x 297 mm) dans un en-tete Word
    en la convertissant en <wp:anchor behindDoc="1" relativeFrom="page"> a (0, 0).
    Retourne le paragraphe d'en-tete permettant d'ajouter eventuellement une pagination.
    """
    p = header_part.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run()
    run.add_picture(str(plate_path), width=Mm(210), height=Mm(297))

    drawing = run._r.find(qn("w:drawing"))
    inline = drawing.find(qn("wp:inline"))
    graphic = copy.deepcopy(inline.find(qn("a:graphic")))

    # Injecter la description legale accessible dans pic:cNvPr si present
    for elem in graphic.iter():
        if elem.tag.endswith("}cNvPr"):
            elem.set("descr", clean_text(alt_descr))

    anchor_xml = (
        f'<wp:anchor {nsdecls("wp", "a", "pic", "r")} '
        'distT="0" distB="0" distL="0" distR="0" '
        'simplePos="0" relativeHeight="251659264" '
        'behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1">'
        '<wp:simplePos x="0" y="0"/>'
        '<wp:positionH relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionH>'
        '<wp:positionV relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionV>'
        f'<wp:extent cx="{A4_WIDTH_EMU}" cy="{A4_HEIGHT_EMU}"/>'
        '<wp:effectExtent l="0" t="0" r="0" b="0"/>'
        "<wp:wrapNone/>"
        f'<wp:docPr id="{doc_id}" name="Plate_{doc_id}" descr="{html.escape(clean_text(alt_descr), quote=True)}"/>'
        "<wp:cNvGraphicFramePr>"
        '<a:graphicFrameLocks noChangeAspect="1"/>'
        "</wp:cNvGraphicFramePr>"
        "</wp:anchor>"
    )
    anchor = parse_xml(anchor_xml)
    anchor.append(graphic)
    drawing.remove(inline)
    drawing.append(anchor)
    return p


def set_cell_shading(cell: Any, fill_hex: str) -> None:
    h = hex_no_hash(fill_hex, "FFFFFF")
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{h}"/>')
    cell._tc.get_or_add_tcPr().append(shd)


def set_cell_margins(cell: Any, top: int = 100, bottom: int = 100, left: int = 150, right: int = 150) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def set_cell_borders(
    cell: Any,
    top: Optional[tuple] = None,
    bottom: Optional[tuple] = None,
    left: Optional[tuple] = None,
    right: Optional[tuple] = None,
) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    mapping = {"top": top, "bottom": bottom, "left": left, "right": right}
    for side, spec in mapping.items():
        node = OxmlElement(f"w:{side}")
        if spec is None or spec[0] == "none":
            node.set(qn("w:val"), "none")
        else:
            val, sz, col = spec
            node.set(qn("w:val"), val)
            node.set(qn("w:sz"), str(sz))
            node.set(qn("w:space"), "0")
            node.set(qn("w:color"), hex_no_hash(col, "CBD5E1"))
        borders.append(node)
    tc_pr.append(borders)


def clear_table_borders(table: Any) -> None:
    tbl_pr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        "</w:tblBorders>"
    )
    tbl_pr.append(borders)


def set_row_cant_split(row: Any, is_header: bool = False) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:cantSplit"))
    if is_header:
        tr_pr.append(OxmlElement("w:tblHeader"))


def append_fld_simple(
    paragraph: Any,
    instr: str,
    placeholder: str,
    font_name: str,
    size_pt: float,
    color_hex: str,
    bold: bool = True,
) -> None:
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), instr)
    run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    r_fonts = OxmlElement("w:rFonts")
    r_fonts.set(qn("w:ascii"), font_name)
    r_fonts.set(qn("w:hAnsi"), font_name)
    r_pr.append(r_fonts)
    if bold:
        r_pr.append(OxmlElement("w:b"))
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size_pt * 2)))
    r_pr.append(sz)
    col = OxmlElement("w:color")
    col.set(qn("w:val"), hex_no_hash(color_hex))
    r_pr.append(col)
    run.append(r_pr)
    t = OxmlElement("w:t")
    t.text = placeholder
    run.append(t)
    fld.append(run)
    paragraph._p.append(fld)


def set_paragraph_bottom_border(paragraph: Any, color_hex: str, sz_eighth_pt: int = 12) -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="{sz_eighth_pt}" w:space="4" w:color="{hex_no_hash(color_hex)}"/>'
        "</w:pBdr>"
    )
    p_pr.append(p_bdr)


def set_heading_outline_level(style: Any, level_zero_based: int) -> None:
    p_pr = style.element.get_or_add_pPr()
    existing = p_pr.find(qn("w:outlineLvl"))
    if existing is not None:
        p_pr.remove(existing)
    out = OxmlElement("w:outlineLvl")
    out.set(qn("w:val"), str(level_zero_based))
    p_pr.append(out)


def configure_docx_styles(doc: Document, variant: Dict[str, Any]) -> None:
    pal = variant["palette"]
    typo = variant["typography"]
    h_font = clean_text(typo.get("heading_font", "Arial"))
    b_font = clean_text(typo.get("body_font", "Calibri"))

    normal = doc.styles["Normal"]
    normal.font.name = b_font
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = hex_to_rgb(pal["body_ink"])
    normal.paragraph_format.line_spacing = 1.32
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)

    h1 = doc.styles["Heading 1"]
    h1.font.name = h_font
    h1.font.size = Pt(15)
    h1.font.bold = True
    h1.font.color.rgb = hex_to_rgb(pal["heading_ink"])
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(5)
    h1.paragraph_format.keep_with_next = True
    set_heading_outline_level(h1, 0)

    h2 = doc.styles["Heading 2"]
    h2.font.name = h_font
    h2.font.size = Pt(12.5)
    h2.font.bold = True
    h2.font.color.rgb = hex_to_rgb(pal["subheading_ink"])
    h2.paragraph_format.space_before = Pt(11)
    h2.paragraph_format.space_after = Pt(4)
    h2.paragraph_format.keep_with_next = True
    set_heading_outline_level(h2, 1)

    h3 = doc.styles["Heading 3"]
    h3.font.name = h_font
    h3.font.size = Pt(11)
    h3.font.bold = True
    h3.font.color.rgb = hex_to_rgb(pal["body_ink"])
    h3.paragraph_format.space_before = Pt(8)
    h3.paragraph_format.space_after = Pt(3)
    h3.paragraph_format.keep_with_next = True
    set_heading_outline_level(h3, 2)


def compose_legal_alt_summary(org: Dict[str, Any]) -> str:
    parts = [
        clean_text(org.get("legal_name", "")),
        clean_text(org.get("address", "")),
        clean_text(org.get("phone_primary", "")),
        clean_text(org.get("whatsapp", "")),
        clean_text(org.get("email", "")),
        clean_text(org.get("website", "")),
        clean_text(org.get("niu", "")),
        clean_text(org.get("rccm", "")),
    ]
    return " | ".join([x for x in parts if x])


def render_body_content_docx(
    doc: Document,
    variant: Dict[str, Any],
    spec: Dict[str, Any],
    usable_width_mm: float,
    blank_letterhead: bool = False,
) -> None:
    pal = variant["palette"]
    typo = variant["typography"]
    org = variant.get("organization", {})
    is_white_label = bool(variant.get("is_white_label", False))
    meta = spec.get("doc_meta", {})

    h_font = clean_text(typo.get("heading_font", "Arial"))
    b_font = clean_text(typo.get("body_font", "Calibri"))
    m_font = clean_text(typo.get("mono_font", "Consolas"))
    num_font = clean_text(typo.get("numeric_font", ""))
    primary_bg = pal["primary_accent"]
    secondary_col = pal["secondary_accent"]

    if blank_letterhead:
        # Fidelite 1:1 au fichier papier a en-tete vierge ("Contenu du document" en Page 2)
        p_body = doc.add_paragraph()
        p_body.paragraph_format.space_after = Pt(8)
        r_body = p_body.add_run("Contenu du document")
        r_body.font.name = b_font
        r_body.font.size = Pt(12)
        r_body.font.bold = True
        r_body.font.color.rgb = hex_to_rgb(pal["heading_ink"])
        return

    sections_data: List[Dict[str, Any]] = spec.get("sections", []) or []
    if meta.get("include_toc", False) and sections_data:
        toc_box = doc.add_table(rows=1, cols=1)
        toc_box.alignment = WD_TABLE_ALIGNMENT.CENTER
        clear_table_borders(toc_box)
        toc_cell = toc_box.cell(0, 0)
        toc_cell.width = Mm(usable_width_mm)
        set_cell_shading(toc_cell, pal["surface_tint"])
        set_cell_margins(toc_cell, top=110, bottom=110, left=160, right=160)
        set_cell_borders(
            toc_cell,
            top=("single", 6, pal["border_subtle"]),
            bottom=("single", 6, pal["border_subtle"]),
            left=("single", 24, primary_bg),
            right=("single", 6, pal["border_subtle"]),
        )
        pt_hdr = toc_cell.paragraphs[0]
        pt_hdr.paragraph_format.space_after = Pt(5)
        rt_hdr = pt_hdr.add_run("SOMMAIRE EXECUTIF")
        rt_hdr.font.name = h_font
        rt_hdr.font.size = Pt(10)
        rt_hdr.font.bold = True
        rt_hdr.font.color.rgb = hex_to_rgb(pal["heading_ink"])

        for sec_item in sections_data:
            lvl = int(sec_item.get("level", 1) or 1)
            if lvl > 2:
                continue
            pt_item = toc_cell.add_paragraph()
            pt_item.paragraph_format.space_after = Pt(2)
            pt_item.paragraph_format.left_indent = Mm(0 if lvl == 1 else 6)
            rt_item = pt_item.add_run(("•  " if lvl == 1 else "-  ") + clean_text(sec_item.get("heading", "")))
            rt_item.font.name = h_font if lvl == 1 else b_font
            rt_item.font.size = Pt(9.2 if lvl == 1 else 8.8)
            rt_item.font.bold = lvl == 1
            rt_item.font.color.rgb = hex_to_rgb(pal["heading_ink"] if lvl == 1 else pal["muted_ink"])

        sp_after_toc = doc.add_paragraph()
        sp_after_toc.paragraph_format.space_after = Pt(4)

    for sec_item in sections_data:
        lvl = max(1, min(3, int(sec_item.get("level", 1) or 1)))
        heading_txt = clean_text(sec_item.get("heading", ""))
        if heading_txt:
            ph = doc.add_paragraph(heading_txt, style=f"Heading {lvl}")
            if lvl == 1:
                set_paragraph_bottom_border(ph, primary_bg, sz_eighth_pt=12)

        for block in sec_item.get("blocks", []) or []:
            btype = clean_text(block.get("type", "paragraph")).lower()
            if btype == "paragraph":
                p = doc.add_paragraph(clean_text(block.get("text", "")), style="Normal")
                p.paragraph_format.space_after = Pt(6)

            elif btype in ("bullets", "numbered"):
                style_name = "List Bullet" if btype == "bullets" else "List Number"
                for item in block.get("items", []) or []:
                    pl = doc.add_paragraph(clean_text(item), style=style_name)
                    pl.paragraph_format.space_after = Pt(3)

            elif btype == "callout":
                cal_tbl = doc.add_table(rows=1, cols=1)
                cal_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                clear_table_borders(cal_tbl)
                set_row_cant_split(cal_tbl.rows[0])
                cc = cal_tbl.cell(0, 0)
                cc.width = Mm(usable_width_mm)
                set_cell_shading(cc, pal["callout_bg"])
                set_cell_margins(cc, top=100, bottom=100, left=160, right=140)
                stripe_col = secondary_col if block.get("tone") == "alert" else primary_bg
                set_cell_borders(
                    cc,
                    top=("single", 4, pal["border_subtle"]),
                    bottom=("single", 4, pal["border_subtle"]),
                    left=("single", 28, stripe_col),
                    right=("single", 4, pal["border_subtle"]),
                )
                pc0 = cc.paragraphs[0]
                pc0.paragraph_format.space_after = Pt(3)
                rc_t = pc0.add_run(clean_text(block.get("title", "Note cle")))
                rc_t.font.name = h_font
                rc_t.font.size = Pt(9.8)
                rc_t.font.bold = True
                rc_t.font.color.rgb = hex_to_rgb(pal["heading_ink"])

                pc1 = cc.add_paragraph()
                pc1.paragraph_format.space_after = Pt(0)
                rc_b = pc1.add_run(clean_text(block.get("text", "")))
                rc_b.font.name = b_font
                rc_b.font.size = Pt(9.5)
                rc_b.font.color.rgb = hex_to_rgb(pal["body_ink"])

                sp_c = doc.add_paragraph()
                sp_c.paragraph_format.space_after = Pt(4)

            elif btype == "table":
                cols = block.get("columns", []) or []
                rows_data = block.get("rows", []) or []
                if not cols:
                    continue
                t = doc.add_table(rows=1 + len(rows_data), cols=len(cols))
                t.alignment = WD_TABLE_ALIGNMENT.CENTER
                clear_table_borders(t)

                col_widths_mm = [
                    Mm(usable_width_mm * (float(c.get("width_pct", 100.0 / len(cols))) / 100.0)) for c in cols
                ]
                hdr_row = t.rows[0]
                set_row_cant_split(hdr_row, is_header=True)
                hdr_bg = pal["dark_surface"]
                hdr_ink = safe_ink_for_bg(hdr_bg, pal.get("dark_surface_ink", "#F8FAFC"))

                for c_idx, col_spec in enumerate(cols):
                    cell = hdr_row.cells[c_idx]
                    cell.width = col_widths_mm[c_idx]
                    t.columns[c_idx].width = col_widths_mm[c_idx]
                    set_cell_shading(cell, hdr_bg)
                    set_cell_margins(cell, top=85, bottom=85, left=100, right=100)
                    set_cell_borders(cell, bottom=("single", 12, primary_bg))
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    align = clean_text(col_spec.get("align", "left")).lower()
                    p.alignment = (
                        WD_ALIGN_PARAGRAPH.RIGHT
                        if align == "right"
                        else (WD_ALIGN_PARAGRAPH.CENTER if align == "center" else WD_ALIGN_PARAGRAPH.LEFT)
                    )
                    r = p.add_run(clean_text(col_spec.get("header", "")))
                    r.font.name = h_font
                    r.font.size = Pt(9)
                    r.font.bold = True
                    r.font.color.rgb = hex_to_rgb(hdr_ink)

                for r_idx, r_vals in enumerate(rows_data):
                    row = t.rows[r_idx + 1]
                    set_row_cant_split(row, is_header=False)
                    first_col_txt = clean_text(r_vals[0] if r_vals else "").lower()
                    is_total_row = first_col_txt.startswith("total") or first_col_txt.startswith("sous-total")
                    row_bg = pal["callout_bg"] if is_total_row else ("#FFFFFF" if r_idx % 2 == 0 else pal["surface_tint"])

                    for c_idx, col_spec in enumerate(cols):
                        val_txt = clean_text(r_vals[c_idx] if c_idx < len(r_vals) else "")
                        cell = row.cells[c_idx]
                        cell.width = col_widths_mm[c_idx]
                        set_cell_shading(cell, row_bg)
                        set_cell_margins(cell, top=75, bottom=75, left=100, right=100)
                        set_cell_borders(
                            cell,
                            top=("single", 8, pal["heading_ink"]) if is_total_row else ("single", 4, pal["border_subtle"]),
                            bottom=("single", 12, pal["heading_ink"]) if is_total_row else ("single", 4, pal["border_subtle"]),
                        )
                        p = cell.paragraphs[0]
                        p.paragraph_format.space_after = Pt(0)
                        align = clean_text(col_spec.get("align", "left")).lower()
                        p.alignment = (
                            WD_ALIGN_PARAGRAPH.RIGHT
                            if align == "right"
                            else (WD_ALIGN_PARAGRAPH.CENTER if align == "center" else WD_ALIGN_PARAGRAPH.LEFT)
                        )
                        r = p.add_run(val_txt)
                        use_bebas_cell = bool(
                            align == "right"
                            and num_font
                            and re.search(r"\d", val_txt)
                            and not is_technical_hash_or_code(val_txt)
                        )
                        if use_bebas_cell:
                            r.font.name = num_font
                            r.font.size = Pt(12.0 if is_total_row else 11.2)
                            r.font.bold = False
                            r.font.italic = False
                            if len(re.sub(r"\D", "", val_txt)) >= 5:
                                sp_el = OxmlElement("w:spacing")
                                sp_el.set(qn("w:val"), "10")
                                r._r.get_or_add_rPr().append(sp_el)
                        else:
                            r.font.name = m_font if align == "right" else b_font
                            r.font.size = Pt(9.2)
                            r.font.bold = is_total_row
                        r.font.color.rgb = hex_to_rgb(pal["heading_ink"] if is_total_row else pal["body_ink"])

                sp_t = doc.add_paragraph()
                sp_t.paragraph_format.space_after = Pt(5)

    if meta.get("include_signature_block", True):
        sig_cfg = spec.get("signatures", {}) or {}
        sp_s = doc.add_paragraph()
        sp_s.paragraph_format.space_before = Pt(8)
        sp_s.paragraph_format.space_after = Pt(2)

        sig_tbl = doc.add_table(rows=1, cols=2)
        sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        clear_table_borders(sig_tbl)
        set_row_cant_split(sig_tbl.rows[0])
        half_w = Mm(usable_width_mm / 2.0)
        sig_tbl.columns[0].width = half_w
        sig_tbl.columns[1].width = half_w

        left_lbl = (
            "Pour l'Emetteur"
            if is_white_label
            else clean_text(sig_cfg.get("left_party_label", f"Pour {org.get('legal_name', 'l Agence')}"))
        )
        parties = [
            (sig_tbl.cell(0, 0), half_w, left_lbl, clean_text(sig_cfg.get("left_party_role", "Direction Generale"))),
            (
                sig_tbl.cell(0, 1),
                half_w,
                clean_text(sig_cfg.get("right_party_label", "Pour le Client")),
                clean_text(sig_cfg.get("right_party_role", "Bon pour accord, date, cachet et signature")),
            ),
        ]
        for cell, w_mm, title_lbl, role_lbl in parties:
            cell.width = w_mm
            set_cell_shading(cell, pal["surface_tint"])
            set_cell_margins(cell, top=100, bottom=280, left=130, right=130)
            set_cell_borders(
                cell,
                top=("single", 12, primary_bg),
                bottom=("single", 6, pal["border_subtle"]),
                left=("single", 6, pal["border_subtle"]),
                right=("single", 6, pal["border_subtle"]),
            )
            ps0 = cell.paragraphs[0]
            ps0.paragraph_format.space_after = Pt(2)
            rs0 = ps0.add_run(title_lbl)
            rs0.font.name = h_font
            rs0.font.size = Pt(9.2)
            rs0.font.bold = True
            rs0.font.color.rgb = hex_to_rgb(pal["heading_ink"])

            ps1 = cell.add_paragraph()
            ps1.paragraph_format.space_after = Pt(18)
            rs1 = ps1.add_run(role_lbl)
            rs1.font.name = b_font
            rs1.font.size = Pt(8.3)
            rs1.font.color.rgb = hex_to_rgb(pal["muted_ink"])


def build_docx(
    variant: Dict[str, Any],
    spec: Dict[str, Any],
    profile_path: Path,
    out_docx: Path,
    blank_letterhead: bool = False,
) -> None:
    doc = Document()
    configure_docx_styles(doc, variant)

    pal = variant["palette"]
    typo = variant["typography"]
    org = variant.get("organization", {})
    is_white_label = bool(variant.get("is_white_label", False))
    meta = spec.get("doc_meta", {})

    h_font = clean_text(typo.get("heading_font", "Arial"))
    b_font = clean_text(typo.get("body_font", "Calibri"))
    m_font = clean_text(typo.get("mono_font", "Consolas"))
    cover_title_font = clean_text(typo.get("cover_title_font", "Arial Narrow"))

    plates_cfg = variant.get("background_plates", {}) or {}
    cover_plate = None if is_white_label else resolve_asset_path(profile_path, clean_text(plates_cfg.get("cover_path", "")))
    interior_plate = (
        None if is_white_label else resolve_asset_path(profile_path, clean_text(plates_cfg.get("interior_path", "")))
    )
    use_full_bleed_plates = bool(cover_plate and interior_plate and not is_white_label)

    section = doc.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.different_first_page_header_footer = True

    if use_full_bleed_plates:
        # ARCHITECTURE 1:1 DU TEMPLATE PAPIER A EN-TETE PLEIN BORD
        # Marges exactes : haut 45 mm (2552 twips), gauche/droite 25 mm (1417 twips),
        # bas securise a 35 mm (au-dessus du bandeau jaune et du sommet du macaron droit a 33,9 mm).
        section.top_margin = Mm(45)
        section.bottom_margin = Mm(35)
        section.left_margin = Mm(25)
        section.right_margin = Mm(25)
        section.header_distance = Mm(18)
        section.footer_distance = Mm(10)
        usable_w_mm = 160.0

        legal_alt = compose_legal_alt_summary(org)

        # Planche 1 : Couverture plein bord (header2.xml / first_page_header)
        add_full_bleed_plate_behind_doc(section.first_page_header, cover_plate, doc_id=12, alt_descr=legal_alt)
        section.first_page_footer.paragraphs[0].text = ""

        # Planche 2 : Pages courantes plein bord (header1.xml / header) + Page X / Y discret en haut a droite
        hdr_p = add_full_bleed_plate_behind_doc(section.header, interior_plate, doc_id=11, alt_descr=legal_alt)
        hdr_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        ref_txt = clean_text(meta.get("reference", ""))
        if ref_txt and not blank_letterhead:
            r_ref = hdr_p.add_run(f"{ref_txt}  •  ")
            r_ref.font.name = m_font
            r_ref.font.size = Pt(8)
            r_ref.font.color.rgb = hex_to_rgb(pal["muted_ink"])
        r_pg = hdr_p.add_run("Page ")
        r_pg.font.name = b_font
        r_pg.font.size = Pt(8.5)
        r_pg.font.color.rgb = hex_to_rgb(pal["muted_ink"])
        append_fld_simple(hdr_p, "PAGE", "2", h_font, 8.5, pal["heading_ink"], bold=True)
        r_sep = hdr_p.add_run(" / ")
        r_sep.font.name = b_font
        r_sep.font.size = Pt(8.5)
        r_sep.font.color.rgb = hex_to_rgb(pal["muted_ink"])
        append_fld_simple(hdr_p, "NUMPAGES", "2", h_font, 8.5, pal["heading_ink"], bold=True)

        section.footer.paragraphs[0].text = ""

        # BLOC COUVERTURE HAUT-GAUCHE FIDELE 1:1 AU MODELE ORIGINAL (sans logo en haut, retrait droit 80 mm)
        title_str = "TITRE DU DOCUMENT" if blank_letterhead else clean_text(meta.get("title", "TITRE DU DOCUMENT"))
        company_str = (
            "NOM DE L'ENTREPRISE" if blank_letterhead else clean_text(meta.get("recipient_company", "NOM DE L'ENTREPRISE"))
        )

        p_title = doc.add_paragraph()
        p_title.paragraph_format.right_indent = Mm(45)
        p_title.paragraph_format.space_before = Pt(0)
        p_title.paragraph_format.space_after = Pt(14 if blank_letterhead else 6)
        p_title.paragraph_format.line_spacing = 1.08
        r_t = p_title.add_run(title_str.upper())
        r_t.font.name = cover_title_font
        r_t.font.size = Pt(28)  # w:sz="56" exact du template original
        r_t.font.bold = True
        r_t.font.color.rgb = hex_to_rgb(pal["heading_ink"])

        if not blank_letterhead and meta.get("subtitle"):
            p_sub = doc.add_paragraph()
            p_sub.paragraph_format.right_indent = Mm(68)
            p_sub.paragraph_format.space_after = Pt(14)
            p_sub.paragraph_format.line_spacing = 1.25
            r_s = p_sub.add_run(clean_text(meta["subtitle"]))
            r_s.font.name = b_font
            r_s.font.size = Pt(11)
            r_s.font.color.rgb = hex_to_rgb(pal["muted_ink"])

        p_att = doc.add_paragraph()
        p_att.paragraph_format.right_indent = Twips(4536)  # 4536 twips (80 mm) exact du template original
        p_att.paragraph_format.space_before = Pt(6)
        p_att.paragraph_format.space_after = Pt(4)
        r_att = p_att.add_run("À l'attention de :")
        r_att.font.name = b_font
        r_att.font.size = Pt(12)
        r_att.font.bold = True
        r_att.font.color.rgb = hex_to_rgb("#B32940")  # Couleur exacte B32940 du template original

        p_comp = doc.add_paragraph()
        p_comp.paragraph_format.right_indent = Twips(4536)  # 4536 twips (80 mm) exact du template original
        p_comp.paragraph_format.space_after = Pt(6)
        p_comp.paragraph_format.line_spacing = 1.1
        r_comp = p_comp.add_run(company_str)
        r_comp.font.name = h_font
        r_comp.font.size = Pt(26)  # w:sz="52" exact du template original
        r_comp.font.bold = True
        r_comp.font.color.rgb = hex_to_rgb(pal["heading_ink"])

        if not blank_letterhead:
            meta_bits = [
                clean_text(variant.get("division_badge", "")),
                f"Ref : {clean_text(meta.get('reference', ''))}" if meta.get("reference") else "",
                f"Date : {clean_text(meta.get('issue_date', ''))}" if meta.get("issue_date") else "",
            ]
            p_meta = doc.add_paragraph()
            p_meta.paragraph_format.right_indent = Mm(82)
            p_meta.paragraph_format.space_after = Pt(0)
            r_meta = p_meta.add_run("  •  ".join([x for x in meta_bits if x]))
            r_meta.font.name = b_font
            r_meta.font.size = Pt(8.8)
            r_meta.font.color.rgb = hex_to_rgb(pal["muted_ink"])

        # VRAI SAUT DE PAGE STRUCTUREL (remplace les 16 paragraphes vides)
        doc.add_page_break()

        render_body_content_docx(doc, variant, spec, usable_width_mm=usable_w_mm, blank_letterhead=blank_letterhead)

    else:
        # ARCHITECTURE VECTORIELLE NEUTRE (Mode Marque Blanche Client)
        section.top_margin = Mm(25)
        section.bottom_margin = Mm(27)
        section.left_margin = Mm(20)
        section.right_margin = Mm(20)
        section.header_distance = Mm(9)
        section.footer_distance = Mm(9)
        usable_w_mm = 170.0

        primary_bg = pal["primary_accent"]
        secondary_col = pal["secondary_accent"]

        section.first_page_header.paragraphs[0].text = ""
        fp0 = section.first_page_footer.paragraphs[0]
        fp0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_wl = fp0.add_run(clean_text(org.get("legal_compliance_note", "Document confidentiel")))
        r_wl.font.name = b_font
        r_wl.font.size = Pt(8.5)
        r_wl.font.color.rgb = hex_to_rgb(pal["muted_ink"])

        hdr = section.header
        hdr.paragraphs[0].text = ""
        hdr_tbl = hdr.add_table(rows=1, cols=2, width=Mm(170))
        hdr_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        clear_table_borders(hdr_tbl)
        hc0, hc1 = hdr_tbl.cell(0, 0), hdr_tbl.cell(0, 1)
        hc0.width, hc1.width = Mm(65), Mm(105)
        set_cell_borders(hc0, bottom=("single", 10, primary_bg))
        set_cell_borders(hc1, bottom=("single", 10, primary_bg))
        set_cell_margins(hc0, top=40, bottom=60, left=0, right=80)
        set_cell_margins(hc1, top=40, bottom=60, left=80, right=0)

        hr0 = hc0.paragraphs[0].add_run(clean_text(meta.get("reference", "DOSSIER")))
        hr0.font.name = m_font
        hr0.font.size = Pt(8.5)
        hr0.font.color.rgb = hex_to_rgb(pal["muted_ink"])

        hp1 = hc1.paragraphs[0]
        hp1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hr1 = hp1.add_run(clean_text(meta.get("title", "")))
        hr1.font.name = b_font
        hr1.font.size = Pt(8.5)
        hr1.font.color.rgb = hex_to_rgb(pal["muted_ink"])

        ftr = section.footer
        ftr.paragraphs[0].text = ""
        ftr_tbl = ftr.add_table(rows=1, cols=2, width=Mm(170))
        ftr_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        clear_table_borders(ftr_tbl)
        fc0, fc1 = ftr_tbl.cell(0, 0), ftr_tbl.cell(0, 1)
        fc0.width, fc1.width = Mm(134), Mm(36)
        set_cell_borders(fc0, top=("single", 12, primary_bg))
        set_cell_borders(fc1, top=("single", 12, primary_bg))
        set_cell_margins(fc0, top=70, bottom=30, left=0, right=80)
        set_cell_margins(fc1, top=70, bottom=30, left=60, right=0)

        r_wl_f = fc0.paragraphs[0].add_run(
            f"{clean_text(org.get('legal_compliance_note', 'Document confidentiel'))}  •  {clean_text(meta.get('classification', ''))}"
        )
        r_wl_f.font.name = b_font
        r_wl_f.font.size = Pt(7.8)
        r_wl_f.font.color.rgb = hex_to_rgb(pal["muted_ink"])

        fp_num = fc1.paragraphs[0]
        fp_num.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_pg_lbl = fp_num.add_run("Page ")
        r_pg_lbl.font.name = h_font
        r_pg_lbl.font.size = Pt(8.5)
        r_pg_lbl.font.color.rgb = hex_to_rgb(pal["heading_ink"])
        append_fld_simple(fp_num, "PAGE", "2", h_font, 8.5, pal["heading_ink"], bold=True)
        r_pg_sep = fp_num.add_run(" / ")
        r_pg_sep.font.name = b_font
        r_pg_sep.font.size = Pt(8.5)
        r_pg_sep.font.color.rgb = hex_to_rgb(pal["muted_ink"])
        append_fld_simple(fp_num, "NUMPAGES", "2", h_font, 8.5, pal["heading_ink"], bold=True)

        # Couverture neutre Marque Blanche
        sp_top = doc.add_paragraph()
        sp_top.paragraph_format.space_before = Pt(36)
        p_title = doc.add_paragraph()
        p_title.paragraph_format.space_after = Pt(12)
        rt = p_title.add_run(clean_text(meta.get("title", "TITRE DU DOCUMENT")).upper())
        rt.font.name = h_font
        rt.font.size = Pt(26)
        rt.font.bold = True
        rt.font.color.rgb = hex_to_rgb(pal["heading_ink"])

        if meta.get("subtitle"):
            ps = doc.add_paragraph()
            ps.paragraph_format.space_after = Pt(20)
            rs = ps.add_run(clean_text(meta["subtitle"]))
            rs.font.name = b_font
            rs.font.size = Pt(12)
            rs.font.color.rgb = hex_to_rgb(pal["muted_ink"])

        pa = doc.add_paragraph()
        pa.paragraph_format.space_after = Pt(4)
        ra = pa.add_run("À l'attention de :")
        ra.font.name = h_font
        ra.font.size = Pt(11)
        ra.font.bold = True
        ra.font.color.rgb = hex_to_rgb(secondary_col)

        pc = doc.add_paragraph()
        pc.paragraph_format.space_after = Pt(8)
        rc = pc.add_run(clean_text(meta.get("recipient_company", "NOM DE L'ENTREPRISE")))
        rc.font.name = h_font
        rc.font.size = Pt(22)
        rc.font.bold = True
        rc.font.color.rgb = hex_to_rgb(pal["heading_ink"])

        doc.add_page_break()
        render_body_content_docx(doc, variant, spec, usable_width_mm=usable_w_mm, blank_letterhead=blank_letterhead)

    out_docx.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_docx))


def esc(value: Any) -> str:
    return html.escape(clean_text(value))


def build_html_a4(
    variant: Dict[str, Any],
    spec: Dict[str, Any],
    profile_path: Path,
    out_html: Path,
    blank_letterhead: bool = False,
) -> None:
    pal = variant["palette"]
    typo = variant["typography"]
    org = variant.get("organization", {})
    is_white_label = bool(variant.get("is_white_label", False))
    meta = spec.get("doc_meta", {})

    primary_bg = "#" + hex_no_hash(pal["primary_accent"])
    primary_ink = safe_ink_for_bg(primary_bg, pal.get("primary_accent_ink", "#1C1C1B"))
    secondary_col = "#" + hex_no_hash(pal["secondary_accent"])
    dark_surface = "#" + hex_no_hash(pal["dark_surface"])
    dark_ink = safe_ink_for_bg(dark_surface, pal.get("dark_surface_ink", "#F8FAFC"))

    plates_cfg = variant.get("background_plates", {}) or {}
    cover_plate = None if is_white_label else resolve_asset_path(profile_path, clean_text(plates_cfg.get("cover_path", "")))
    interior_plate = (
        None if is_white_label else resolve_asset_path(profile_path, clean_text(plates_cfg.get("interior_path", "")))
    )
    use_full_bleed_plates = bool(cover_plate and interior_plate and not is_white_label)

    cover_uri = encode_image_data_uri(cover_plate) if use_full_bleed_plates else ""
    interior_uri = encode_image_data_uri(interior_plate) if use_full_bleed_plates else ""

    sections_data: List[Dict[str, Any]] = spec.get("sections", []) or []
    body_parts: List[str] = []

    if blank_letterhead:
        body_parts.append('<p style="font-size:12pt;font-weight:700;color:var(--heading-ink);">Contenu du document</p>')
    else:
        if meta.get("include_toc", False) and sections_data:
            items_html = []
            for s in sections_data:
                lvl = int(s.get("level", 1) or 1)
                if lvl <= 2:
                    cls = "toc-l1" if lvl == 1 else "toc-l2"
                    prefix = "• " if lvl == 1 else "- "
                    items_html.append(f'<div class="{cls}">{prefix}{esc(s.get("heading", ""))}</div>')
            body_parts.append(
                '<div class="toc-card"><div class="toc-title">SOMMAIRE EXECUTIF</div>'
                + "".join(items_html)
                + "</div>"
            )

        for s in sections_data:
            lvl = max(1, min(3, int(s.get("level", 1) or 1)))
            if s.get("heading"):
                body_parts.append(f"<h{lvl}>{esc(s['heading'])}</h{lvl}>")
            for block in s.get("blocks", []) or []:
                btype = clean_text(block.get("type", "paragraph")).lower()
                if btype == "paragraph":
                    body_parts.append(f"<p>{esc(block.get('text', ''))}</p>")
                elif btype in ("bullets", "numbered"):
                    tag = "ul" if btype == "bullets" else "ol"
                    lis = "".join(f"<li>{esc(it)}</li>" for it in (block.get("items", []) or []))
                    body_parts.append(f"<{tag}>{lis}</{tag}>")
                elif btype == "callout":
                    tone_cls = "callout callout--alert" if block.get("tone") == "alert" else "callout"
                    body_parts.append(
                        f'<div class="{tone_cls}">'
                        f'<div class="callout-title">{esc(block.get("title", "Note cle"))}</div>'
                        f'<div>{esc(block.get("text", ""))}</div>'
                        "</div>"
                    )
                elif btype == "table":
                    cols = block.get("columns", []) or []
                    rows_data = block.get("rows", []) or []
                    ths = "".join(
                        f'<th style="width:{float(c.get("width_pct", 25)):.1f}%;text-align:{esc(c.get("align", "left"))};">{esc(c.get("header", ""))}</th>'
                        for c in cols
                    )
                    trs = []
                    for r_vals in rows_data:
                        first_txt = clean_text(r_vals[0] if r_vals else "").lower()
                        row_cls = (
                            ' class="row-total"'
                            if (first_txt.startswith("total") or first_txt.startswith("sous-total"))
                            else ""
                        )
                        tds = []
                        for idx, c in enumerate(cols):
                            align = clean_text(c.get("align", "left")).lower()
                            val = clean_text(r_vals[idx] if idx < len(r_vals) else "")
                            if align == "right":
                                if typo.get("numeric_font") and re.search(r"\d", val) and not is_technical_hash_or_code(val):
                                    num_cls = ' class="num num-bebas"'
                                else:
                                    num_cls = ' class="num"'
                            else:
                                num_cls = ""
                            tds.append(f'<td{num_cls} style="text-align:{esc(align)};">{esc(val)}</td>')
                        trs.append(f"<tr{row_cls}>{''.join(tds)}</tr>")
                    body_parts.append(f"<table><thead><tr>{ths}</tr></thead><tbody>{''.join(trs)}</tbody></table>")

        if meta.get("include_signature_block", True):
            sig_cfg = spec.get("signatures", {}) or {}
            left_lbl = (
                "Pour l'Emetteur"
                if is_white_label
                else clean_text(sig_cfg.get("left_party_label", f"Pour {org.get('legal_name', 'l Agence')}"))
            )
            body_parts.append(
                f"""
                <div class="sig-grid">
                  <div class="sig-box">
                    <div class="sig-title">{esc(left_lbl)}</div>
                    <div class="sig-role">{esc(sig_cfg.get("left_party_role", "Direction Generale"))}</div>
                  </div>
                  <div class="sig-box">
                    <div class="sig-title">{esc(sig_cfg.get("right_party_label", "Pour le Client"))}</div>
                    <div class="sig-role">{esc(sig_cfg.get("right_party_role", "Bon pour accord, date, cachet et signature"))}</div>
                  </div>
                </div>
                """
            )

    title_str = "TITRE DU DOCUMENT" if blank_letterhead else clean_text(meta.get("title", "TITRE DU DOCUMENT"))
    company_str = (
        "NOM DE L'ENTREPRISE" if blank_letterhead else clean_text(meta.get("recipient_company", "NOM DE L'ENTREPRISE"))
    )

    if use_full_bleed_plates:
        cover_bg_css = f"background-image: url('{cover_uri}'); background-size: 210mm 297mm; background-repeat: no-repeat;"
        inter_bg_css = f"background-image: url('{interior_uri}'); background-size: 210mm 297mm; background-repeat: no-repeat;"
        sheet_pad = "45mm 25mm 35mm 25mm"
        meta_bits = [
            clean_text(variant.get("division_badge", "")),
            f"Ref : {clean_text(meta.get('reference', ''))}" if meta.get("reference") else "",
            f"Date : {clean_text(meta.get('issue_date', ''))}" if meta.get("issue_date") else "",
        ]
        cover_inner_html = f"""
        <div class="plate-cover-block">
          <h1 class="plate-cover-title">{esc(title_str.upper())}</h1>
          {f'<p class="plate-cover-sub">{esc(meta["subtitle"])}</p>' if (not blank_letterhead and meta.get("subtitle")) else ""}
          <div class="plate-att-label">À l'attention de :</div>
          <div class="plate-company-name">{esc(company_str)}</div>
          {f'<div class="plate-cover-meta">{esc("  •  ".join([x for x in meta_bits if x]))}</div>' if not blank_letterhead else ""}
        </div>
        <div class="sr-only">{esc(compose_legal_alt_summary(org))}</div>
        """
        ref_prefix = f"{esc(meta.get('reference', ''))}  •  " if (meta.get("reference") and not blank_letterhead) else ""
        inter_inner_html = f"""
        <div class="plate-page-num">{ref_prefix}<strong>Page 2 / 2</strong></div>
        <main>{"".join(body_parts)}</main>
        <footer class="sr-only">{esc(compose_legal_alt_summary(org))}</footer>
        """
    else:
        cover_bg_css = ""
        inter_bg_css = ""
        sheet_pad = "25mm 20mm 27mm 20mm"
        cover_inner_html = f"""
        <div style="margin-top:20mm;">
          <h1 class="plate-cover-title" style="padding-right:0;">{esc(title_str.upper())}</h1>
          {f'<p class="plate-cover-sub" style="padding-right:0;">{esc(meta["subtitle"])}</p>' if meta.get("subtitle") else ""}
          <div class="plate-att-label" style="color:var(--secondary);padding-right:0;">À l'attention de :</div>
          <div class="plate-company-name" style="padding-right:0;">{esc(company_str)}</div>
        </div>
        <div class="wl-footer">{esc(org.get("legal_compliance_note", "Document confidentiel"))}</div>
        """
        inter_inner_html = f"""
        <header class="wl-header">
          <span>{esc(meta.get("reference", "DOSSIER"))}</span>
          <span>{esc(title_str)}</span>
        </header>
        <main>{"".join(body_parts)}</main>
        <footer class="wl-footer wl-footer--row">
          <span>{esc(org.get("legal_compliance_note", "Document confidentiel"))}</span>
          <strong>Page 2 / 2</strong>
        </footer>
        """

    html_doc = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(title_str)}</title>
  <style>
    :root {{
      --primary: {primary_bg};
      --primary-ink: {primary_ink};
      --secondary: {secondary_col};
      --dark-surface: {dark_surface};
      --dark-ink: {dark_ink};
      --heading-ink: #{hex_no_hash(pal["heading_ink"])};
      --subheading-ink: #{hex_no_hash(pal["subheading_ink"])};
      --body-ink: #{hex_no_hash(pal["body_ink"])};
      --muted-ink: #{hex_no_hash(pal["muted_ink"])};
      --surface-tint: #{hex_no_hash(pal["surface_tint"])};
      --callout-bg: #{hex_no_hash(pal["callout_bg"])};
      --border-subtle: #{hex_no_hash(pal["border_subtle"])};
      --font-heading: {typo.get("web_heading_stack", "'Arial Narrow', Arial, sans-serif")};
      --font-body: {typo.get("web_body_stack", "Calibri, Arial, sans-serif")};
      --font-mono: {typo.get("web_mono_stack", "Consolas, monospace")};
      --font-numeric: {typo.get("web_numeric_stack", typo.get("web_mono_stack", "Consolas, monospace"))};
    }}
    * {{ box-sizing: border-box; }}
    @page {{ size: A4 portrait; margin: 0; }}
    body {{
      margin: 0;
      padding: 24px 0;
      background: #CBD5E1;
      color: var(--body-ink);
      font-family: var(--font-body);
      font-size: 10.5pt;
      line-height: 1.42;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .a4-sheet {{
      width: 210mm;
      min-height: 297mm;
      margin: 0 auto 24px auto;
      padding: {sheet_pad};
      background-color: #FFFFFF;
      box-shadow: 0 12px 32px rgba(15, 23, 42, 0.16);
      position: relative;
      display: flex;
      flex-direction: column;
      page-break-after: always;
      break-after: page;
    }}
    .a4-sheet:last-child {{ page-break-after: auto; break-after: auto; }}
    .a4-sheet--cover {{ {cover_bg_css} }}
    .a4-sheet--interior {{ {inter_bg_css} }}
    @media print {{
      body {{ background: #FFFFFF; padding: 0; }}
      .a4-sheet {{ margin: 0; box-shadow: none; }}
    }}
    .sr-only {{
      position: absolute;
      width: 1px;
      height: 1px;
      padding: 0;
      margin: -1px;
      overflow: hidden;
      clip: rect(0, 0, 0, 0);
      white-space: nowrap;
      border: 0;
    }}
    .plate-cover-title {{
      font-family: var(--font-heading);
      font-size: 28pt;
      font-weight: 700;
      line-height: 1.08;
      letter-spacing: 0.01em;
      color: var(--heading-ink);
      margin: 0 0 10px 0;
      padding-right: 45mm;
      border: none;
    }}
    .plate-cover-sub {{
      font-size: 11pt;
      color: var(--muted-ink);
      margin: 0 0 16px 0;
      padding-right: 68mm;
    }}
    .plate-att-label {{
      font-size: 12pt;
      font-weight: 700;
      color: #B32940;
      margin: 10px 0 4px 0;
      padding-right: 80mm;
    }}
    .plate-company-name {{
      font-family: var(--font-heading);
      font-size: 26pt;
      font-weight: 700;
      line-height: 1.1;
      color: var(--heading-ink);
      margin: 0 0 8px 0;
      padding-right: 80mm;
    }}
    .plate-cover-meta {{
      font-size: 8.8pt;
      color: var(--muted-ink);
      padding-right: 82mm;
    }}
    .plate-page-num {{
      position: absolute;
      top: 22mm;
      right: 25mm;
      font-size: 8.5pt;
      color: var(--muted-ink);
    }}
    .wl-header {{
      display: flex;
      justify-content: space-between;
      border-bottom: 2px solid var(--primary);
      padding-bottom: 6px;
      margin-bottom: 16px;
      font-size: 8.5pt;
      color: var(--muted-ink);
    }}
    .wl-footer {{
      margin-top: auto;
      border-top: 1px solid var(--border-subtle);
      padding-top: 8px;
      font-size: 8pt;
      color: var(--muted-ink);
      text-align: center;
    }}
    .wl-footer--row {{
      display: flex;
      justify-content: space-between;
      text-align: left;
    }}
    .toc-card {{
      background: var(--surface-tint);
      border: 1px solid var(--border-subtle);
      border-left: 4px solid var(--primary);
      padding: 10px 14px;
      margin-bottom: 14px;
    }}
    .toc-title {{ font-family: var(--font-heading); font-weight: 700; font-size: 9.8pt; color: var(--heading-ink); margin-bottom: 4px; }}
    .toc-l1 {{ font-family: var(--font-heading); font-weight: 700; font-size: 9pt; color: var(--heading-ink); margin-bottom: 2px; }}
    .toc-l2 {{ font-size: 8.6pt; color: var(--muted-ink); padding-left: 12px; margin-bottom: 2px; }}
    main h1 {{
      font-family: var(--font-heading);
      font-size: 14.5pt;
      color: var(--heading-ink);
      border-bottom: 2px solid var(--primary);
      padding-bottom: 3px;
      margin: 14px 0 7px 0;
    }}
    main h2 {{
      font-family: var(--font-heading);
      font-size: 12pt;
      color: var(--subheading-ink);
      margin: 11px 0 5px 0;
    }}
    main h3 {{
      font-family: var(--font-heading);
      font-size: 10.5pt;
      color: var(--body-ink);
      margin: 8px 0 4px 0;
    }}
    p {{ margin: 0 0 7px 0; }}
    ul, ol {{ margin: 0 0 8px 0; padding-left: 18px; }}
    li {{ margin-bottom: 3px; }}
    .callout {{
      background: var(--callout-bg);
      border: 1px solid var(--border-subtle);
      border-left: 4px solid var(--primary);
      padding: 9px 13px;
      margin: 8px 0 12px 0;
    }}
    .callout--alert {{ border-left-color: var(--secondary); }}
    .callout-title {{ font-family: var(--font-heading); font-weight: 700; color: var(--heading-ink); margin-bottom: 2px; }}
    table {{ width: 100%; border-collapse: collapse; margin: 8px 0 12px 0; font-size: 9pt; }}
    th {{
      background: var(--dark-surface);
      color: var(--dark-ink);
      font-family: var(--font-heading);
      font-weight: 700;
      padding: 7px 9px;
      border-bottom: 2px solid var(--primary);
    }}
    td {{ padding: 6px 9px; border-bottom: 1px solid var(--border-subtle); }}
    tbody tr:nth-child(even) {{ background: var(--surface-tint); }}
    tbody tr.row-total {{
      background: var(--callout-bg);
      font-weight: 700;
      color: var(--heading-ink);
      border-top: 1.5px solid var(--heading-ink);
      border-bottom: 2px solid var(--heading-ink);
    }}
    td.num {{ font-family: var(--font-mono); font-variant-numeric: tabular-nums; }}
    td.num-bebas {{
      font-family: var(--font-numeric);
      font-size: 11.5pt;
      font-weight: 700;
      font-synthesis: none;
      font-style: normal;
      letter-spacing: 0.038em;
      font-variant-numeric: tabular-nums;
    }}
    .sig-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin-top: 12px;
    }}
    .sig-box {{
      background: var(--surface-tint);
      border: 1px solid var(--border-subtle);
      border-top: 3px solid var(--primary);
      padding: 10px 12px 32px 12px;
    }}
    .sig-title {{ font-family: var(--font-heading); font-weight: 700; font-size: 9.2pt; color: var(--heading-ink); }}
    .sig-role {{ font-size: 8.2pt; color: var(--muted-ink); margin-top: 2px; }}
  </style>
</head>
<body>
  <section class="a4-sheet a4-sheet--cover">
    {cover_inner_html}
  </section>
  <section class="a4-sheet a4-sheet--interior">
    {inter_inner_html}
  </section>
</body>
</html>
"""
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(html_doc, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generateur DOCX + HTML A4 du Systeme de Design Documentaire v2026.2")
    parser.add_argument("--profile", required=True, help="Chemin du fichier JSON de profil de marque/charte")
    parser.add_argument("--variant", default="", help="Cle de la variante dans variants (defaut: default_variant)")
    parser.add_argument("--spec", required=True, help="Chemin du fichier JSON de contenu structure du document")
    parser.add_argument("--out-docx", default="", help="Chemin de sortie du fichier .docx")
    parser.add_argument("--out-html", default="", help="Chemin de sortie du fichier .html A4")
    parser.add_argument(
        "--blank-letterhead",
        action="store_true",
        help="Genere le papier a en-tete vierge 1:1 (TITRE DU DOCUMENT / A l'attention de / NOM DE L'ENTREPRISE / Contenu du document)",
    )
    args = parser.parse_args()

    profile_path = Path(args.profile).resolve()
    spec_path = Path(args.spec).resolve()

    profile_data = json.loads(profile_path.read_text(encoding="utf-8"))
    spec_data = json.loads(spec_path.read_text(encoding="utf-8"))

    variants = profile_data.get("variants", {})
    variant_key = args.variant or profile_data.get("default_variant") or next(iter(variants.keys()))
    if variant_key not in variants:
        raise ValueError(f"Variante '{variant_key}' introuvable dans {profile_path}. Disponibles : {list(variants.keys())}")

    variant = variants[variant_key]
    if not args.out_docx and not args.out_html:
        raise ValueError("Preciser au moins --out-docx ou --out-html.")

    if args.out_docx:
        build_docx(variant, spec_data, profile_path, Path(args.out_docx).resolve(), blank_letterhead=args.blank_letterhead)
    if args.out_html:
        build_html_a4(variant, spec_data, profile_path, Path(args.out_html).resolve(), blank_letterhead=args.blank_letterhead)

    print(
        json.dumps(
            {
                "status": "PASS",
                "variant": variant_key,
                "blank_letterhead": bool(args.blank_letterhead),
                "is_white_label": bool(variant.get("is_white_label", False)),
                "out_docx": str(Path(args.out_docx).resolve()) if args.out_docx else None,
                "out_html": str(Path(args.out_html).resolve()) if args.out_html else None,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
