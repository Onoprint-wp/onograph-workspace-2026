#!/usr/bin/env python3
"""
Moteur universel Projet [X] de generation de presentations PowerPoint 16:9 (.pptx + apercu .html)
Architecture Design System v2026.3 :
  - 12 Layouts Maitres canoniques (M01 a M12) : Parenthese Solaire / Obsidian / Marque Blanche,
    filigrane architectural droit optionnel, bandeau chapitre degrade 01..09, vague basse concave
    a pastille circulaire emergente, schemas radiaux et cloture bi-mode (Mascotte vs CODIR).
  - Echelle typographique modulaire verrouillee (ratio ~1,22 : 54 / 36 / 44 / 24 / 20 / 18 / 15,5 / 12 pt).
  - Charte des contenus chiffres en Bebas Neue (chasse tabulaire native, b=False anti-Faux-Bold,
    approche +0,038 em spc=38 des 5 chiffres, maintien de Consolas sur SHA-256 et code).
  - Registre vectoriel souverain de 60 pictogrammes Lucide 2 px (rendu supersample @4x -> 192x192 RGBA).
  - Redaction bi-couche (4 modes : speech_deck, pitch_deck, codir_soutenance, audit_restitution)
    avec injection native des Speaker Notes OOXML et calcul du temps total de parole.
"""

from __future__ import annotations

import argparse
import html
import io
import json
import math
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

SCRIPT_DIR = Path(__file__).resolve().parent
RESOURCES_DIR = SCRIPT_DIR.parent / "resources"
RULES_JSON_PATH = RESOURCES_DIR / "numeric_typography_rules.json"
ICONS_JSON_PATH = RESOURCES_DIR / "icon_registry_lucide_2px.json"

SLIDE_W_IN = 13.333
SLIDE_H_IN = 7.5


def clean_text(val: Any) -> str:
    """Normalise le texte et elimine tout tiret cadratin ou demi-cadratin (U+2014 / U+2013)."""
    s = str(val if val is not None else "")
    return s.replace("\u2014", "-").replace("\u2013", "-").strip()


def hex_clean(hex_color: str, fallback: str = "0A0A0A") -> str:
    h = clean_text(hex_color).lstrip("#").upper()
    if len(h) == 6 and all(c in "0123456789ABCDEF" for c in h):
        return h
    return fallback


def hex_to_rgb(hex_color: str, fallback: str = "0A0A0A") -> RGBColor:
    h = hex_clean(hex_color, fallback)
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def hex_to_tuple(hex_color: str, fallback: str = "0A0A0A") -> Tuple[int, int, int]:
    h = hex_clean(hex_color, fallback)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rel_luminance(hex_color: str) -> float:
    r, g, b = [c / 255.0 for c in hex_to_tuple(hex_color, "FFFFFF")]
    ch = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b)]
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]


def contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1, l2 = rel_luminance(fg_hex), rel_luminance(bg_hex)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def safe_ink(bg_hex: str, desired_fg_hex: str, dark_fallback: str = "#0A0A0A", light_fallback: str = "#F8FAFC") -> str:
    """Garantit zero texte blanc sur jaune et zero texte jaune sur blanc (ratio >= 4.5:1)."""
    if contrast_ratio(desired_fg_hex, bg_hex) >= 4.5:
        return "#" + hex_clean(desired_fg_hex)
    bg_lum = rel_luminance(bg_hex)
    return dark_fallback if bg_lum > 0.36 else light_fallback


def is_technical_hash_or_formula(text: str) -> bool:
    t = clean_text(text)
    if not t:
        return False
    low = t.lower()
    if low.startswith("sha256:") or low.startswith("sha-256:") or low.startswith("=sum(") or low.startswith("http"):
        return True
    if "@" in t:
        return True
    if re.fullmatch(r"[0-9a-fA-F]{24,64}", t):
        return True
    return False


def format_french_numeric_display(val: Any) -> str:
    """Formate les nombres selon la regle CEMAC/FR (espaces insecables, virgule decimale, zero .00 sur XAF)."""
    t = clean_text(val)
    if is_technical_hash_or_formula(t):
        return t
    # Convert Anglo-Saxon thousands e.g. 10,076,625.00 XAF -> 10 076 625 XAF
    m_curr = re.match(r"^([+-]?\d{1,3}(?:,\d{3})+)(?:\.00)?\s*(XAF|FCFA|EUR)$", t, flags=re.I)
    if m_curr:
        digits = m_curr.group(1).replace(",", "")
        num = int(digits)
        grouped = f"{num:,}".replace(",", "\u00A0")
        return f"{grouped} {m_curr.group(2).upper()}"
    # Pure integer >= 1000 with optional currency
    m_int = re.match(r"^([+-]?\d{4,})\s*(XAF|FCFA|EUR|%)?$", t, flags=re.I)
    if m_int:
        num = int(m_int.group(1))
        grouped = f"{num:,}".replace(",", "\u00A0")
        unit = f" {m_int.group(2).upper()}" if m_int.group(2) else ""
        return f"{grouped}{unit}"
    # Replace normal spaces inside multi-group digits with non-breaking spaces
    t = re.sub(r"(?<=\d) (?=\d{3}\b)", "\u00A0", t)
    return t


def resolve_asset(base_dir: Path, rel_or_abs: Optional[str]) -> Optional[Path]:
    if not rel_or_abs:
        return None
    p = Path(rel_or_abs)
    if not p.is_absolute():
        p = (base_dir / p).resolve()
    return p if p.exists() else None


class IconRasterizer:
    """Rendu vectoriel haute densite (@4x -> 192x192 RGBA) des 60 pictogrammes Lucide 2 px."""

    def __init__(self, registry_path: Path) -> None:
        data = json.loads(registry_path.read_text(encoding="utf-8"))
        self.icons: Dict[str, Any] = data.get("icons", {})
        self._cache: Dict[Tuple[str, str], bytes] = {}

    def render_png_bytes(self, icon_name: str, stroke_hex: str, size_px: int = 192) -> bytes:
        key = (icon_name if icon_name in self.icons else "target", hex_clean(stroke_hex))
        if key in self._cache:
            return self._cache[key]

        spec = self.icons.get(key[0], self.icons["target"])
        ss = 4
        canvas_sz = size_px * ss
        scale = canvas_sz / 24.0
        sw = max(2, int(round(2.15 * scale)))
        rgba = hex_to_tuple(key[1]) + (255,)

        im = Image.new("RGBA", (canvas_sz, canvas_sz), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)

        def pt(x: float, y: float) -> Tuple[float, float]:
            return (x * scale, y * scale)

        def draw_round_line(p1: Tuple[float, float], p2: Tuple[float, float]) -> None:
            dr.line([p1, p2], fill=rgba, width=sw)
            r = sw / 2.0
            for px, py in (p1, p2):
                dr.ellipse([px - r, py - r, px + r, py + r], fill=rgba)

        for op in spec.get("ops", []):
            kind = op[0]
            if kind == "line":
                draw_round_line(pt(op[1], op[2]), pt(op[3], op[4]))
            elif kind == "rect":
                x1, y1 = pt(op[1], op[2])
                x2, y2 = pt(op[3], op[4])
                dr.rounded_rectangle([x1, y1, x2, y2], radius=max(2, int(1.6 * scale)), outline=rgba, width=sw)
            elif kind == "circle":
                cx, cy = pt(op[1], op[2])
                r = op[3] * scale
                if op[3] <= 1.0:
                    dr.ellipse([cx - r * 1.3, cy - r * 1.3, cx + r * 1.3, cy + r * 1.3], fill=rgba)
                else:
                    dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=rgba, width=sw)
            elif kind == "ellipse":
                cx, cy = pt(op[1], op[2])
                rx, ry = op[3] * scale, op[4] * scale
                dr.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=rgba, width=sw)
            elif kind == "arc":
                x1, y1 = pt(op[1], op[2])
                x2, y2 = pt(op[3], op[4])
                dr.arc([x1, y1, x2, y2], start=op[5], end=op[6], fill=rgba, width=sw)
            elif kind == "poly":
                pts = [pt(p[0], p[1]) for p in op[1]]
                for idx in range(len(pts) - 1):
                    draw_round_line(pts[idx], pts[idx + 1])

        out = im.resize((size_px, size_px), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        out.save(buf, format="PNG")
        raw = buf.getvalue()
        self._cache[key] = raw
        return raw


class GraphicPlateCache:
    """Genere en memoire les bandeaux degrades et vagues concaves anti-aliasees."""

    def __init__(self) -> None:
        self._cache: Dict[str, bytes] = {}

    def top_gradient_band(self, left_hex: str, mid_hex: str, bg_hex: str, fade_end_ratio: float = 0.68) -> bytes:
        key = f"band_{left_hex}_{mid_hex}_{bg_hex}_{fade_end_ratio}"
        if key in self._cache:
            return self._cache[key]
        w, h = 1920, 116
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        px = im.load()
        c_left = hex_to_tuple(left_hex)
        c_mid = hex_to_tuple(mid_hex)
        end_x = int(w * fade_end_ratio)
        mid_x = int(end_x * 0.52)
        for x in range(end_x):
            if x <= mid_x:
                t = x / max(1, mid_x)
                r = int(c_left[0] + (c_mid[0] - c_left[0]) * t)
                g = int(c_left[1] + (c_mid[1] - c_left[1]) * t)
                b = int(c_left[2] + (c_mid[2] - c_left[2]) * t)
                a = int(255 - 35 * t)
            else:
                t = (x - mid_x) / max(1, end_x - mid_x)
                r, g, b = c_mid
                a = int(220 * (1.0 - t) ** 1.6)
            for y in range(h):
                px[x, y] = (r, g, b, a)
        buf = io.BytesIO()
        im.save(buf, format="PNG")
        self._cache[key] = buf.getvalue()
        return self._cache[key]

    def concave_wave_footer(self, wave_hex: str, top_border_hex: Optional[str] = None) -> bytes:
        key = f"wave_{wave_hex}_{top_border_hex}"
        if key in self._cache:
            return self._cache[key]
        ss = 2
        w, h = 1920 * ss, 152 * ss
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        fill_rgba = hex_to_tuple(wave_hex) + (255,)

        # Quadratic Bezier concave wave: y(t) from (0, 26) -> control (w/2, 102) -> (w, 22)
        curve_pts: List[Tuple[float, float]] = []
        steps = 160
        p0 = (0.0, 26.0 * ss)
        p1 = (w * 0.5, 100.0 * ss)
        p2 = (float(w), 22.0 * ss)
        for i in range(steps + 1):
            t = i / steps
            u = 1.0 - t
            x = u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0]
            y = u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]
            curve_pts.append((x, y))

        poly_pts = curve_pts + [(float(w), float(h)), (0.0, float(h))]
        dr.polygon(poly_pts, fill=fill_rgba)
        if top_border_hex:
            b_rgba = hex_to_tuple(top_border_hex) + (255,)
            dr.line(curve_pts, fill=b_rgba, width=4 * ss)

        out = im.resize((1920, 152), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        out.save(buf, format="PNG")
        self._cache[key] = buf.getvalue()
        return self._cache[key]


def set_shape_fill(shape, hex_color: str) -> None:
    shape.fill.solid()
    shape.fill.fore_color.rgb = hex_to_rgb(hex_color)


def set_shape_line(shape, hex_color: Optional[str], width_pt: float = 1.0) -> None:
    if not hex_color:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = hex_to_rgb(hex_color)
        shape.line.width = Pt(width_pt)


def style_run(
    run,
    text: str,
    font_name: str,
    size_pt: float,
    color_hex: str,
    bold: bool = False,
    italic: bool = False,
    bebas_numeric: bool = False,
) -> None:
    if bebas_numeric and not is_technical_hash_or_formula(text):
        formatted = format_french_numeric_display(text)
        run.text = formatted
        run.font.name = "Bebas Neue"
        run.font.size = Pt(max(13.0, size_pt))
        # Interdit n°2 : jamais de Faux Bold ni d'italique sur Bebas Neue Bold
        run.font.bold = False
        run.font.italic = False
        run.font.color.rgb = hex_to_rgb(color_hex)
        rPr = run._r.get_or_add_rPr()
        rPr.set("b", "0")
        rPr.set("i", "0")
        digit_count = len(re.sub(r"\D", "", formatted))
        if digit_count >= 5:
            rPr.set("spc", "38")  # Regle n°3 : +0,038 em anti-code-barres
        else:
            rPr.set("spc", "22")
        return

    run.text = clean_text(text)
    if is_technical_hash_or_formula(run.text):
        run.font.name = "Consolas"
        run.font.bold = bold
        run.font.italic = False
    else:
        run.font.name = font_name
        run.font.bold = bold
        run.font.italic = italic
    run.font.size = Pt(size_pt)
    run.font.color.rgb = hex_to_rgb(color_hex)


def add_textbox(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    text: str,
    font_name: str,
    size_pt: float,
    color_hex: str,
    bold: bool = False,
    align=PP_ALIGN.LEFT,
    anchor=MSO_ANCHOR.TOP,
    bebas_numeric: bool = False,
    line_spacing: float = 1.2,
):
    tb = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    r = p.add_run()
    style_run(r, text, font_name, size_pt, color_hex, bold=bold, bebas_numeric=bebas_numeric)
    return tb


def inject_speaker_notes(slide, slide_spec: Dict[str, Any], deck_mode: str, default_sec: int) -> int:
    notes_cfg = slide_spec.get("speaker_notes") or {}
    if isinstance(notes_cfg, str):
        notes_cfg = {"oral_message": notes_cfg}
    dur = int(notes_cfg.get("duration_sec") or default_sec)
    oral = clean_text(
        notes_cfg.get("oral_message")
        or slide_spec.get("action_title")
        or slide_spec.get("title")
        or "Developper le point cle face a l'auditoire en s'appuyant sur la preuve chiffree projetee."
    )
    objection = clean_text(
        notes_cfg.get("objection_response")
        or "Rappeler le verrou de validation humaine (Stop Gate) et la tracabilite sur le portail dedie."
    )
    transition = clean_text(
        notes_cfg.get("transition_next")
        or "Passons maintenant au jalon suivant de notre demonstration."
    )
    full_notes = (
        f"[MODE : {deck_mode.upper()}] [TIMING : {dur} s]\n"
        f"[MESSAGE ORAL] : {oral}\n"
        f"[OBJECTION ANTICIPEE & REPONSE] : {objection}\n"
        f"[TRANSITION] : {transition}"
    )
    notes_slide = slide.notes_slide
    ntf = notes_slide.notes_text_frame
    ntf.text = full_notes
    return dur


class DeckBuilder:
    def __init__(self, profile: Dict[str, Any], profile_base_dir: Path, rules: Dict[str, Any], icon_rast: IconRasterizer) -> None:
        self.profile = profile
        self.base_dir = profile_base_dir
        self.rules = rules
        self.icons = icon_rast
        self.plates = GraphicPlateCache()
        self.is_wl = bool(profile.get("is_white_label", False))
        self.pal = profile.get("palette", {})
        self.typo = profile.get("typography", {})
        self.org = profile.get("organization", {})
        self.assets = profile.get("assets", {})
        self.poles: List[str] = profile.get("service_poles_4", [])

        self.f_display = self.typo.get("display_font", "Arial Narrow")
        self.f_heading = self.typo.get("heading_font", "Arial")
        self.f_body = self.typo.get("body_font", "Calibri")
        self.f_mono = self.typo.get("mono_font", "Consolas")

        self.prs = Presentation()
        self.prs.slide_width = Emu(12192000)
        self.prs.slide_height = Emu(6858000)
        self.blank_layout = self.prs.slide_layouts[6]

    def _set_bg(self, slide, hex_color: str) -> None:
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = hex_to_rgb(hex_color)

    def _add_right_watermark(self, slide, key: str) -> None:
        if self.is_wl:
            return
        p = resolve_asset(self.base_dir, self.assets.get(key))
        if p:
            slide.shapes.add_picture(str(p), Inches(6.95), Inches(0.25), height=Inches(7.0))

    def _add_icon_container_a(self, slide, left_in: float, top_in: float, icon_name: str, dark_box: bool = True, cyber: bool = False) -> None:
        box_sz = 0.47  # ~34 pt
        ic_sz = 0.28   # ~20 pt
        if self.is_wl:
            box_bg = self.pal.get("primary_accent", "#0F172A")
            ic_col = "#FFFFFF"
            bd_col = None
        elif cyber:
            box_bg = "#0D2231" if dark_box else "#030A13"
            ic_col = "#28D9EB" if dark_box else "#F4CE46"
            bd_col = "#28D9EB"
        else:
            box_bg = self.pal.get("chip_bg", "#0A0A0A") if dark_box else self.pal.get("callout_bg", "#FEF9E7")
            ic_col = self.pal.get("solar_gold", "#FCC802") if dark_box else "#0A0A0A"
            bd_col = None if dark_box else self.pal.get("solar_gold", "#FCC802")

        shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left_in), Inches(top_in), Inches(box_sz), Inches(box_sz))
        shp.adjustments[0] = 0.18
        set_shape_fill(shp, box_bg)
        set_shape_line(shp, bd_col, 1.2)
        png_bytes = self.icons.render_png_bytes(icon_name, ic_col, 192)
        off = (box_sz - ic_sz) / 2.0
        slide.shapes.add_picture(io.BytesIO(png_bytes), Inches(left_in + off), Inches(top_in + off), width=Inches(ic_sz), height=Inches(ic_sz))

    def _add_chapter_header(self, slide, sec_num: str, sec_title: str, dark_slide: bool = False) -> None:
        cyber_mode = self.profile.get("style_family") == "cyber"
        if self.is_wl:
            wl_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(SLIDE_W_IN), Inches(0.82))
            set_shape_fill(wl_bar, "#F1F5F9")
            set_shape_line(wl_bar, "#CBD5E1", 0.75)
            band_png = None
            chip_bg = self.pal.get("primary_accent", "#0F172A")
            chip_fg = "#FFFFFF"
            title_fg = self.pal.get("heading_ink", "#0F172A")
        elif dark_slide and cyber_mode:
            band_png = self.plates.top_gradient_band("#0D2638", "#081724", "#030A13", 0.75)
            chip_bg = "#F4CE46"
            chip_fg = "#030A13"
            title_fg = "#F4F8FC"
        elif cyber_mode:
            band_png = self.plates.top_gradient_band("#E2E8F0", "#F1F5F9", "#FFFFFF", 0.70)
            chip_bg = "#030A13"
            chip_fg = "#28D9EB"
            title_fg = "#030A13"
        else:
            gold = self.pal.get("solar_gold", "#FCC802")
            band_png = self.plates.top_gradient_band(gold, "#FDE068", "#FFFFFF", 0.68)
            chip_bg = "#0A0A0A"
            chip_fg = gold
            title_fg = "#0A0A0A"

        if band_png is not None:
            slide.shapes.add_picture(io.BytesIO(band_png), Inches(0), Inches(0), width=Inches(SLIDE_W_IN), height=Inches(0.82))

        chip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.62), Inches(0.16), Inches(0.50), Inches(0.50))
        chip.adjustments[0] = 0.18
        set_shape_fill(chip, chip_bg)
        set_shape_line(chip, None)
        tf = chip.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        style_run(r, sec_num, "Bebas Neue", 21.0, safe_ink(chip_bg, chip_fg), bebas_numeric=True)

        add_textbox(
            slide, 1.26, 0.17, 10.8, 0.48, sec_title,
            self.f_display, 20.0, title_fg, bold=True, anchor=MSO_ANCHOR.MIDDLE
        )

    def _add_footer(self, slide, page_num_int: int, total_pages: int, dark_slide: bool = False) -> None:
        p_str = f"{page_num_int:02d}"
        if self.is_wl:
            bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(7.04), Inches(SLIDE_W_IN), Inches(0.46))
            set_shape_fill(bar, "#F8FAFC")
            set_shape_line(bar, "#CBD5E1", 0.75)
            note = self.org.get("legal_compliance_note", "Document confidentiel etabli en marque blanche")
            add_textbox(slide, 0.62, 7.08, 9.5, 0.36, note, self.f_body, 12.0, "#475569", anchor=MSO_ANCHOR.MIDDLE)
            add_textbox(
                slide, 11.4, 7.06, 1.3, 0.38, f"{p_str} / {total_pages:02d}",
                "Bebas Neue", 16.0, "#0F172A", align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, bebas_numeric=True
            )
            return

        cyber_mode = self.profile.get("style_family") == "cyber"
        if dark_slide and cyber_mode:
            wave_hex = "#071422"
            border_hex = "#F4CE46"
            med_hex = "#F4CE46"
            med_ink = "#030A13"
            pole_ink = "#E2E8F0"
            bullet_col = "#28D9EB"
        else:
            wave_hex = self.pal.get("solar_gold", "#FCC802")
            border_hex = None
            med_hex = wave_hex
            med_ink = "#0A0A0A"
            pole_ink = "#0A0A0A"
            bullet_col = self.pal.get("secondary_accent", "#B32940")

        wave_png = self.plates.concave_wave_footer(wave_hex, border_hex)
        slide.shapes.add_picture(io.BytesIO(wave_png), Inches(0), Inches(6.42), width=Inches(SLIDE_W_IN), height=Inches(1.08))

        # Emergent circular medallion for page number
        med = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(11.78), Inches(6.32), Inches(0.72), Inches(0.72))
        set_shape_fill(med, med_hex)
        set_shape_line(med, border_hex, 1.2)
        mtf = med.text_frame
        mtf.vertical_anchor = MSO_ANCHOR.MIDDLE
        mtf.margin_left = mtf.margin_right = mtf.margin_top = mtf.margin_bottom = 0
        mp = mtf.paragraphs[0]
        mp.alignment = PP_ALIGN.CENTER
        mr = mp.add_run()
        style_run(mr, p_str, "Bebas Neue", 22.0, safe_ink(med_hex, med_ink), bebas_numeric=True)

        # Bottom-left 4 service poles (2x2 grid at 12 pt)
        if len(self.poles) >= 4:
            for col_idx, pair in enumerate([(0, 1), (2, 3)]):
                x_pos = 0.60 + col_idx * 3.55
                tb = slide.shapes.add_textbox(Inches(x_pos), Inches(6.88), Inches(3.45), Inches(0.56))
                tf = tb.text_frame
                tf.word_wrap = False
                tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                for p_i, pole_idx in enumerate(pair):
                    para = tf.paragraphs[0] if p_i == 0 else tf.add_paragraph()
                    para.line_spacing = 1.08
                    rb = para.add_run()
                    style_run(rb, "> ", self.f_body, 12.0, safe_ink(wave_hex, bullet_col), bold=True)
                    rt = para.add_run()
                    style_run(rt, self.poles[pole_idx], self.f_body, 12.0, safe_ink(wave_hex, pole_ink), bold=True)

        # Bottom-right signature script or domain
        sig_asset = resolve_asset(self.base_dir, self.assets.get("tagline_script"))
        if cyber_mode:
            dom = clean_text(self.org.get("website", "")).replace("https://", "")
            dom_col = "#28D9EB" if (dark_slide and cyber_mode) else "#030A13"
            add_textbox(slide, 10.3, 7.08, 2.5, 0.32, dom, self.f_mono, 12.0, safe_ink(wave_hex, dom_col), bold=True, align=PP_ALIGN.RIGHT)
        elif sig_asset:
            slide.shapes.add_picture(str(sig_asset), Inches(10.55), Inches(7.10), height=Inches(0.28))

    # -----------------------------------------------------------------
    # 12 MASTER LAYOUTS (M01 .. M12)
    # -----------------------------------------------------------------
    def build_slide(self, idx: int, total: int, spec: Dict[str, Any], deck_mode: str, default_sec: int) -> int:
        layout = clean_text(spec.get("layout", "M04")).upper()
        slide = self.prs.slides.add_slide(self.blank_layout)

        dispatch = {
            "M01": self._m01_cover,
            "M02": self._m02_toc,
            "M03": self._m03_divider,
            "M04": self._m04_columns,
            "M05": self._m05_split,
            "M06": self._m06_budget_table,
            "M07": self._m07_dark_photo,
            "M08": self._m08_thesis_banner,
            "M09": self._m09_radial_orbits,
            "M10": self._m10_quadrant_wheel,
            "M11": self._m11_risk_matrix,
            "M12": self._m12_closing,
        }
        fn = dispatch.get(layout, self._m04_columns)
        fn(slide, idx, total, spec)
        return inject_speaker_notes(slide, spec, deck_mode, default_sec)

    def _m01_cover(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_mode = self.profile.get("style_family") == "cyber"
        if self.is_wl:
            self._set_bg(slide, "#0F172A")
            panel = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.6), Inches(0), Inches(3.733), Inches(7.5))
            set_shape_fill(panel, "#1E293B")
            set_shape_line(panel, None)
            fg_main, fg_sub, acc = "#FFFFFF", "#CBD5E1", "#94A3B8"
            badge_bg, badge_fg = "#334155", "#F8FAFC"
        elif cyber_mode:
            self._set_bg(slide, "#030A13")
            self._add_right_watermark(slide, "wm_cyber")
            fg_main, fg_sub, acc = "#F4F8FC", "#CBD5E1", "#28D9EB"
            badge_bg, badge_fg = "#F4CE46", "#030A13"
        else:
            gold = self.pal.get("solar_gold", "#FCC802")
            self._set_bg(slide, gold)
            self._add_right_watermark(slide, "wm_gold")
            fg_main, fg_sub, acc = "#0A0A0A", "#1C1C1B", self.pal.get("secondary_accent", "#B32940")
            badge_bg, badge_fg = "#0A0A0A", gold

        # Division badge top-left with generous 0.55" top margin (zero edge collision)
        badge_txt = clean_text(spec.get("eyebrow") or self.profile.get("division_badge", "PROJET [X]"))
        b_shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.68), Inches(0.58), Inches(4.4), Inches(0.44))
        b_shp.adjustments[0] = 0.15
        set_shape_fill(b_shp, badge_bg)
        set_shape_line(b_shp, None)
        btf = b_shp.text_frame
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        br = bp.add_run()
        style_run(br, badge_txt, self.f_display, 13.5, safe_ink(badge_bg, badge_fg), bold=True)

        # Optional secondary division logo (e.g. ONOPRINT) or top-right stacked mark
        if not self.is_wl:
            div_logo = resolve_asset(self.base_dir, self.assets.get("division_logo"))
            top_logo = resolve_asset(self.base_dir, self.assets.get("logo_top_cover"))
            if div_logo:
                slide.shapes.add_picture(str(div_logo), Inches(5.35), Inches(0.55), height=Inches(0.48))
            if top_logo:
                slide.shapes.add_picture(str(top_logo), Inches(11.75), Inches(0.55), height=Inches(0.85))

        # Cover Title (36 pt) + Divider + Subtitle (18 pt)
        add_textbox(
            slide, 0.68, 1.85, 8.3, 1.85,
            clean_text(spec.get("title", "Proposition Strategique & Cadrage")),
            self.f_display, 36.0, fg_main, bold=True, line_spacing=1.08
        )
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.72), Inches(3.82), Inches(1.15), Inches(0.07))
        set_shape_fill(bar, acc)
        set_shape_line(bar, None)

        add_textbox(
            slide, 0.68, 4.05, 7.9, 1.25,
            clean_text(spec.get("subtitle", "Architecture cible, feuille de route jalonnee et gouvernance")),
            self.f_body, 18.0, fg_sub, bold=True, line_spacing=1.32
        )

        # Bottom attribution block cleanly separated
        att_lbl = clean_text(spec.get("attention_label", "A l'attention de :"))
        client = clean_text(spec.get("recipient", "Comite de Direction"))
        ref_str = clean_text(spec.get("reference", "REF-2026-01"))
        add_textbox(slide, 0.68, 5.82, 5.5, 0.35, att_lbl, self.f_body, 13.5, acc if not cyber_mode else "#F4CE46", bold=True)
        add_textbox(slide, 0.68, 6.16, 6.4, 0.48, client, self.f_heading, 18.5, fg_main, bold=True)
        dom = clean_text(self.org.get("website", "")).replace("https://", "")
        meta_right = f"{ref_str}   {dom}".strip()
        add_textbox(slide, 6.8, 6.20, 3.2, 0.40, meta_right, self.f_mono, 13.0, fg_sub, bold=True, align=PP_ALIGN.RIGHT)

    def _m02_toc(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_mode = self.profile.get("style_family") == "cyber"
        if self.is_wl:
            self._set_bg(slide, "#FFFFFF")
            fg, chip_bg, chip_fg = "#0F172A", "#0F172A", "#FFFFFF"
        elif cyber_mode:
            self._set_bg(slide, "#030A13")
            self._add_right_watermark(slide, "wm_cyber")
            fg, chip_bg, chip_fg = "#F4F8FC", "#F4CE46", "#030A13"
        else:
            gold = self.pal.get("solar_gold", "#FCC802")
            self._set_bg(slide, gold)
            self._add_right_watermark(slide, "wm_gold")
            fg, chip_bg, chip_fg = "#0A0A0A", "#0A0A0A", gold

        add_textbox(slide, 0.68, 0.62, 8.5, 0.75, clean_text(spec.get("title", "Sommaire Executif")), self.f_display, 36.0, fg, bold=True)
        items = spec.get("items") or [
            "Diagnostic & Enjeux Prioritaires",
            "Architecture Cible & Dispositif",
            "Gouvernance & Portes de Validation",
            "Feuille de Route & Macro-Planning",
            "Cadrage Budgetaire & Fiscalite",
            "Prochaines Etapes Operationnelles",
        ]
        for i, item_txt in enumerate(items[:8]):
            col = 0 if i < 4 else 1
            row = i % 4
            x = 0.68 + col * 5.65
            y = 1.78 + row * 1.12
            chip = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(0.62), Inches(0.62))
            chip.adjustments[0] = 0.18
            set_shape_fill(chip, chip_bg)
            set_shape_line(chip, None)
            tf = chip.text_frame
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            style_run(r, f"{i+1:02d}", "Bebas Neue", 22.0, safe_ink(chip_bg, chip_fg), bebas_numeric=True)
            add_textbox(slide, x + 0.80, y + 0.05, 4.55, 0.55, clean_text(item_txt), self.f_heading, 18.0, fg, bold=True, anchor=MSO_ANCHOR.MIDDLE)

        if self.is_wl:
            self._add_footer(slide, idx, total)

    def _m03_divider(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        dark_bg = "#0F172A" if self.is_wl else ("#030A13" if self.profile.get("style_family") == "cyber" else "#1C1C1B")
        acc = "#94A3B8" if self.is_wl else ("#F4CE46" if self.profile.get("style_family") == "cyber" else self.pal.get("solar_gold", "#FCC802"))
        self._set_bg(slide, dark_bg)
        if not self.is_wl:
            self._add_right_watermark(slide, "wm_cyber" if self.profile.get("style_family") == "cyber" else "wm_dark_photo")
        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.16), Inches(7.5))
        set_shape_fill(stripe, acc)
        set_shape_line(stripe, None)

        sec_num = clean_text(spec.get("section_num", "01"))
        add_textbox(slide, 0.78, 2.35, 1.65, 1.3, sec_num, "Bebas Neue", 52.0, acc, bebas_numeric=True)
        add_textbox(slide, 2.50, 2.25, 8.8, 0.45, clean_text(spec.get("kicker", "PARTIE STRUCTURANTE")), self.f_display, 14.0, acc, bold=True)
        add_textbox(slide, 2.50, 2.72, 9.2, 1.6, clean_text(spec.get("title", "Diagnostic & Priorites d'Execution")), self.f_display, 36.0, "#FFFFFF", bold=True)
        add_textbox(slide, 2.50, 4.45, 8.5, 0.8, clean_text(spec.get("subtitle", "Synthese factuelle et leviers immediats.")), self.f_body, 16.5, "#CBD5E1")

    def _interior_scaffold(self, slide, idx: int, total: int, spec: Dict[str, Any], force_dark: bool = False) -> Tuple[bool, str, str]:
        cyber_dark = (self.profile.get("default_polarity") == "dark" and not self.is_wl) or force_dark
        bg_hex = "#030A13" if cyber_dark else "#FFFFFF"
        self._set_bg(slide, bg_hex)
        self._add_right_watermark(slide, "wm_cyber" if cyber_dark else "wm_white")
        self._add_chapter_header(
            slide,
            clean_text(spec.get("section_num", f"{max(1, idx-1):02d}")),
            clean_text(spec.get("section_title", "Analyse & Dispositif")),
            dark_slide=cyber_dark,
        )
        fg_main = "#F4F8FC" if cyber_dark else "#0A0A0A"
        fg_body = "#CBD5E1" if cyber_dark else "#1E293B"
        action_title = clean_text(spec.get("action_title") or spec.get("title", "Trois leviers structures securisent l'atteinte des objectifs."))
        add_textbox(slide, 0.62, 0.98, 12.05, 0.78, action_title, self.f_heading, 24.0, fg_main, bold=True, line_spacing=1.15)
        self._add_footer(slide, idx, total, dark_slide=cyber_dark)
        return cyber_dark, fg_main, fg_body

    def _m04_columns(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_dark, fg_main, fg_body = self._interior_scaffold(slide, idx, total, spec)
        cols = spec.get("columns") or [
            {"icon": "target", "title": "1. Constat factuel", "body": "Analyse des frictions actuelles et cadrage des attentes prioritaires."},
            {"icon": "shield_check", "title": "2. Exigence conformite", "body": "Alignement reglementaire, securite des donnees et coherence multi-supports."},
            {"icon": "zap", "title": "3. Dispositif cible", "body": "Pilotage unifie avec quatre jalons de validation humaine tracee.", "highlight": True},
        ]
        n = min(4, max(2, len(cols)))
        gap = 0.28
        total_w = 12.08
        cw = (total_w - gap * (n - 1)) / n
        for i, col in enumerate(cols[:n]):
            x = 0.62 + i * (cw + gap)
            y, ch = 1.92, 4.18
            hi = bool(col.get("highlight", i == n - 1))
            if cyber_dark:
                c_bg = "#0D2231" if not hi else "#06111D"
                c_bd = "#28D9EB" if not hi else "#F4CE46"
                h_col = "#F4CE46" if hi else "#FFFFFF"
                b_col = "#E2E8F0"
            elif self.is_wl:
                c_bg = "#F8FAFC" if not hi else "#F1F5F9"
                c_bd = "#CBD5E1" if not hi else "#0F172A"
                h_col = "#0F172A"
                b_col = "#1E293B"
            else:
                c_bg = "#F8FAFC" if not hi else "#FEF9E7"
                c_bd = "#CBD5E1" if not hi else self.pal.get("solar_gold", "#FCC802")
                h_col = self.pal.get("secondary_accent", "#B32940") if hi else "#0A0A0A"
                b_col = "#1E293B"

            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(cw), Inches(ch))
            card.adjustments[0] = 0.04
            set_shape_fill(card, c_bg)
            set_shape_line(card, c_bd, 1.4)

            self._add_icon_container_a(slide, x + 0.22, y + 0.22, col.get("icon", "target"), dark_box=not hi, cyber=cyber_dark)
            add_textbox(slide, x + 0.20, y + 0.82, cw - 0.40, 0.58, clean_text(col.get("title", "")), self.f_heading, 18.0, safe_ink(c_bg, h_col), bold=True)
            add_textbox(slide, x + 0.20, y + 1.46, cw - 0.40, 1.95, clean_text(col.get("body", "")), self.f_body, 15.5, safe_ink(c_bg, b_col), line_spacing=1.35)
            if col.get("kpi"):
                add_textbox(slide, x + 0.20, y + 3.45, cw - 0.40, 0.55, clean_text(col["kpi"]), "Bebas Neue", 22.0, safe_ink(c_bg, h_col), bebas_numeric=True)

    def _m05_split(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_dark, fg_main, fg_body = self._interior_scaffold(slide, idx, total, spec)
        # Left 42% Dark Synthesis Card + Right 58% Evidence & KPI Bars
        l_bg = "#0D2231" if cyber_dark else ("#0F172A" if self.is_wl else "#1C1C1B")
        acc = "#F4CE46" if cyber_dark else ("#FFFFFF" if self.is_wl else self.pal.get("solar_gold", "#FCC802"))
        l_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.62), Inches(1.92), Inches(4.85), Inches(4.18))
        l_card.adjustments[0] = 0.04
        set_shape_fill(l_card, l_bg)
        set_shape_line(l_card, "#28D9EB" if cyber_dark else None, 1.2)

        add_textbox(slide, 0.88, 2.16, 4.3, 0.45, clean_text(spec.get("left_title", "Equation de Performance")), self.f_heading, 18.0, acc, bold=True)
        add_textbox(slide, 0.88, 2.68, 4.3, 1.85, clean_text(spec.get("left_body", "La standardisation reduit les cycles de validation tout en eliminant les reprises techniques.")), self.f_body, 15.5, "#F1F5F9", line_spacing=1.38)
        add_textbox(slide, 0.88, 4.75, 4.3, 0.35, clean_text(spec.get("kpi_label", "INDICATEUR CLE")), self.f_mono, 12.5, "#94A3B8", bold=True)
        add_textbox(slide, 0.88, 5.10, 4.3, 0.82, clean_text(spec.get("kpi_value", "24,8 %")), "Bebas Neue", 42.0, acc, bebas_numeric=True)

        r_bg = "#06111D" if cyber_dark else "#F8FAFC"
        r_bd = "#28D9EB" if cyber_dark else "#CBD5E1"
        r_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.75), Inches(1.92), Inches(6.95), Inches(4.18))
        r_card.adjustments[0] = 0.04
        set_shape_fill(r_card, r_bg)
        set_shape_line(r_card, r_bd, 1.2)

        bars = spec.get("scenarios") or [
            {"label": "Scenario Pessimiste (-20 %)", "value": "148 000 000 XAF", "ratio": 0.60},
            {"label": "Scenario Central (Base)", "value": "185 000 000 XAF", "ratio": 0.78},
            {"label": "Scenario Optimiste (+25 %)", "value": "231 250 000 XAF", "ratio": 0.95},
        ]
        add_textbox(slide, 6.05, 2.14, 6.3, 0.45, clean_text(spec.get("right_title", "Analyse de Sensibilite & Scenarios")), self.f_heading, 18.0, safe_ink(r_bg, fg_main), bold=True)
        for bi, b_item in enumerate(bars[:3]):
            by = 2.82 + bi * 1.05
            add_textbox(slide, 6.05, by, 3.7, 0.40, clean_text(b_item["label"]), self.f_body, 15.0, safe_ink(r_bg, fg_body), bold=(bi == 1))
            add_textbox(slide, 9.75, by - 0.04, 2.65, 0.44, clean_text(b_item["value"]), "Bebas Neue", 19.0, safe_ink(r_bg, fg_main), align=PP_ALIGN.RIGHT, bebas_numeric=True)
            track = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.05), Inches(by + 0.46), Inches(6.35), Inches(0.18))
            set_shape_fill(track, "#1E293B" if cyber_dark else "#E2E8F0")
            set_shape_line(track, None)
            fill_w = max(0.5, 6.35 * float(b_item.get("ratio", 0.7)))
            bar_f = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.05), Inches(by + 0.46), Inches(fill_w), Inches(0.18))
            bar_col = "#F4CE46" if cyber_dark else ("#0F172A" if self.is_wl else ("#B32940" if bi == 1 else "#0A0A0A"))
            set_shape_fill(bar_f, bar_col)
            set_shape_line(bar_f, None)

    def _m06_budget_table(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_dark, fg_main, fg_body = self._interior_scaffold(slide, idx, total, spec)
        rows_data = spec.get("rows") or [
            ["Lot 1 - Cadrage & Identite 360", "S1 - S2", "2 200 000 XAF"],
            ["Lot 2 - Plateforme Web & Portail", "S2 - S5", "4 150 000 XAF"],
            ["Lot 3 - Securite & Conformite", "S5 - S6", "2 100 000 XAF"],
            ["Sous-total HT / Fiscalite (TVA 19,25 % : 1 626 625 | AIR 5,50 % : 464 750)", "Forfait", "8 450 000 XAF"],
            ["TOTAL TTC CERTIFIE (ENTIERS STRICTS)", "6 Sem.", "10 076 625 XAF"],
        ]
        n_rows = len(rows_data) + 1
        tbl_shp = slide.shapes.add_table(n_rows, 3, Inches(0.62), Inches(1.94), Inches(12.08), Inches(4.08))
        tbl = tbl_shp.table
        tbl.columns[0].width = Inches(7.38)
        tbl.columns[1].width = Inches(1.90)
        tbl.columns[2].width = Inches(2.80)

        headers = ["Lot / Designation Livrable", "Delai", "Montant (XAF)"]
        hdr_bg = "#0D2231" if cyber_dark else ("#0F172A" if self.is_wl else "#0A0A0A")
        for ci, h_txt in enumerate(headers):
            cell = tbl.cell(0, ci)
            cell.fill.solid()
            cell.fill.fore_color.rgb = hex_to_rgb(hdr_bg)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if ci == 2 else (PP_ALIGN.CENTER if ci == 1 else PP_ALIGN.LEFT)
            r = p.add_run()
            style_run(r, h_txt, self.f_heading, 15.5, "#FFFFFF", bold=True)

        for ri, row_vals in enumerate(rows_data, start=1):
            is_last = ri == len(rows_data)
            if is_last:
                r_bg = "#F4CE46" if cyber_dark else ("#0F172A" if self.is_wl else self.pal.get("solar_gold", "#FCC802"))
                r_fg = "#FFFFFF" if self.is_wl else "#0A0A0A"
            elif cyber_dark:
                r_bg = "#06111D" if ri % 2 == 1 else "#091929"
                r_fg = "#F4F8FC"
            else:
                r_bg = "#FFFFFF" if ri % 2 == 1 else "#F8FAFC"
                r_fg = "#1E293B"

            for ci in range(3):
                cell = tbl.cell(ri, ci)
                cell.fill.solid()
                cell.fill.fore_color.rgb = hex_to_rgb(r_bg)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                p = cell.text_frame.paragraphs[0]
                p.alignment = PP_ALIGN.RIGHT if ci == 2 else (PP_ALIGN.CENTER if ci == 1 else PP_ALIGN.LEFT)
                r = p.add_run()
                if ci == 2:
                    style_run(r, row_vals[ci], "Bebas Neue", 18.5 if is_last else 17.0, safe_ink(r_bg, r_fg), bebas_numeric=True)
                else:
                    style_run(r, row_vals[ci], self.f_body, 15.0, safe_ink(r_bg, r_fg), bold=is_last)

    def _m07_dark_photo(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        self._set_bg(slide, "#12151C")
        self._add_right_watermark(slide, "wm_dark_photo")
        self._add_chapter_header(slide, clean_text(spec.get("section_num", "03")), clean_text(spec.get("section_title", "Gouvernance & Engagement")), dark_slide=True)
        add_textbox(
            slide, 0.62, 0.98, 12.05, 0.76,
            clean_text(spec.get("action_title", "Trois garanties operationnelles encadrent chaque livrable jusqu'au PV final.")),
            self.f_heading, 23.5, "#FFFFFF", bold=True
        )
        cards = spec.get("cards") or [
            {"icon": "clipboard_check", "title": "1. Cadrage Deterministe", "body": "Perimetre fige, budget en entiers XAF et planning jalonne des J1."},
            {"icon": "shield_check", "title": "2. Preuve & BAT Certifie", "body": "Suivi en direct sur portail dedie, coffre-fort et norme FOGRA39."},
            {"icon": "users", "title": "3. Transfert d'Autonomie", "body": "Remise des quatre dossiers sources/exports et formation des equipes."},
        ]
        acc = "#94A3B8" if self.is_wl else self.pal.get("solar_gold", "#FCC802")
        for i, c in enumerate(cards[:3]):
            x = 0.62 + i * 4.12
            box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.96), Inches(3.84), Inches(4.06))
            box.adjustments[0] = 0.04
            set_shape_fill(box, "#1C212B")
            set_shape_line(box, acc, 1.3)
            self._add_icon_container_a(slide, x + 0.22, 2.18, c.get("icon", "shield_check"), dark_box=True)
            add_textbox(slide, x + 0.22, 2.82, 3.40, 0.52, clean_text(c["title"]), self.f_heading, 18.0, acc if not self.is_wl else "#FFFFFF", bold=True)
            add_textbox(slide, x + 0.22, 3.42, 3.40, 2.25, clean_text(c["body"]), self.f_body, 15.5, "#F1F5F9", line_spacing=1.38)
        self._add_footer(slide, idx, total, dark_slide=(self.profile.get("style_family") == "cyber"))

    def _m08_thesis_banner(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_dark, fg_main, fg_body = self._interior_scaffold(slide, idx, total, spec)
        # Full-width dark charcoal thesis banner (#262626)
        ban_bg = "#0D2231" if cyber_dark else ("#0F172A" if self.is_wl else "#262626")
        ban = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.78), Inches(SLIDE_W_IN), Inches(1.08))
        set_shape_fill(ban, ban_bg)
        set_shape_line(ban, None)
        add_textbox(
            slide, 0.62, 1.90, 12.08, 0.84,
            clean_text(spec.get("thesis", "Quatre jalons a validation humaine (Stop Gates) garantissent la qualite avant chaque mise en production.")),
            self.f_body, 18.0, "#FFFFFF", bold=True, anchor=MSO_ANCHOR.MIDDLE
        )

        steps = spec.get("pillars") or [
            {"title": "1. Cadrer", "body": "Pre-audit passif & perimetre valide.", "kpi": "J1 - J5"},
            {"title": "2. Concevoir", "body": "Maquettes, charte & prototypes.", "kpi": "2 200 000 XAF"},
            {"title": "3. Deployer", "body": "Socle applicatif & durcissement TLS.", "kpi": "6 250 000 XAF"},
            {"title": "4. Sceller TTC", "body": "TVA 19,25 % incluse (AIR trace).", "kpi": "10 076 625 XAF"},
        ]
        for i, st in enumerate(steps[:4]):
            x = 0.62 + i * 3.08
            hi = i == 3
            c_bg = "#06111D" if cyber_dark else ("#FEF9E7" if (hi and not self.is_wl) else "#F8FAFC")
            c_bd = "#F4CE46" if (cyber_dark and hi) else ("#CBD5E1" if not hi else (self.pal.get("solar_gold", "#FCC802") if not self.is_wl else "#0F172A"))
            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(3.08), Inches(2.86), Inches(3.02))
            card.adjustments[0] = 0.05
            set_shape_fill(card, c_bg)
            set_shape_line(card, c_bd, 1.4)
            add_textbox(slide, x + 0.18, 3.24, 2.50, 0.45, clean_text(st["title"]), self.f_display, 19.5, safe_ink(c_bg, fg_main), bold=True)
            add_textbox(slide, x + 0.18, 3.76, 2.50, 1.35, clean_text(st["body"]), self.f_body, 15.0, safe_ink(c_bg, fg_body), line_spacing=1.35)
            kpi_col = "#F4CE46" if cyber_dark else (self.pal.get("secondary_accent", "#B32940") if (hi and not self.is_wl) else "#0A0A0A")
            add_textbox(slide, x + 0.18, 5.32, 2.50, 0.55, clean_text(st["kpi"]), "Bebas Neue", 20.5, safe_ink(c_bg, kpi_col), bebas_numeric=True)

    def _m09_radial_orbits(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_dark, fg_main, fg_body = self._interior_scaffold(slide, idx, total, spec)
        cx, cy = 6.66, 4.35
        for rad, bd in [(1.75, "#CBD5E1"), (1.32, "#94A3B8")]:
            ring = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - rad), Inches(cy - rad), Inches(rad * 2), Inches(rad * 2))
            ring.fill.background()
            set_shape_line(ring, "#1E293B" if cyber_dark else bd, 1.4)

        hub_col = "#0D2231" if cyber_dark else ("#0F172A" if self.is_wl else "#0A0A0A")
        hub = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - 0.88), Inches(cy - 0.88), Inches(1.76), Inches(1.76))
        set_shape_fill(hub, hub_col)
        set_shape_line(hub, "#F4CE46" if cyber_dark else self.pal.get("solar_gold", "#FCC802"), 2.5)

        center_icon = resolve_asset(self.base_dir, self.assets.get("center_monogram"))
        if center_icon and not self.is_wl:
            slide.shapes.add_picture(str(center_icon), Inches(cx - 0.58), Inches(cy - 0.58), width=Inches(1.16), height=Inches(1.16))
        else:
            add_textbox(slide, cx - 0.75, cy - 0.30, 1.5, 0.6, "360", "Bebas Neue", 32.0, "#FFFFFF", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, bebas_numeric=True)

        nodes = spec.get("nodes") or [
            {"title": "1. Cadrage & Marque", "sub": "Positionnement & depot"},
            {"title": "2. Studio & Print HD", "sub": "Norme FOGRA39 & Kits"},
            {"title": "3. Plateforme & Portail", "sub": "Web, IA & suivi client"},
            {"title": "4. Cybersecurite", "sub": "Audit & conformite"},
            {"title": "5. Impact & ROI", "sub": "Pilotage UTM & perennite"},
        ]
        angles_deg = [180, 138, 90, 42, 0]
        pin_bg = "#F4CE46" if cyber_dark else ("#0F172A" if self.is_wl else self.pal.get("solar_gold", "#FCC802"))
        pin_fg = "#FFFFFF" if self.is_wl else "#0A0A0A"

        for ni, nd in enumerate(nodes[:5]):
            ang = math.radians(angles_deg[ni])
            px = cx + math.cos(ang) * 2.15
            py = cy - math.sin(ang) * 1.92
            pin = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(px - 0.38), Inches(py - 0.38), Inches(0.76), Inches(0.76))
            set_shape_fill(pin, pin_bg)
            set_shape_line(pin, "#0A0A0A" if not cyber_dark else "#FFFFFF", 1.5)
            ptf = pin.text_frame
            ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
            pp = ptf.paragraphs[0]
            pp.alignment = PP_ALIGN.CENTER
            pr = pp.add_run()
            style_run(pr, str(ni + 1), "Bebas Neue", 22.0, safe_ink(pin_bg, pin_fg), bebas_numeric=True)

            if ni in (0, 1):
                lx, lw, al = px - 3.35, 2.85, PP_ALIGN.RIGHT
                ly = py - 0.36
            elif ni == 2:
                lx, lw, al = px + 0.50, 3.60, PP_ALIGN.LEFT
                ly = py - 0.36
            else:
                lx, lw, al = px + 0.50, 3.35, PP_ALIGN.LEFT
                ly = py - 0.36
            add_textbox(slide, lx, ly, lw, 0.42, clean_text(nd["title"]), self.f_heading, 18.0, fg_main, bold=True, align=al)
            add_textbox(slide, lx, ly + 0.38, lw, 0.40, clean_text(nd["sub"]), self.f_body, 14.5, fg_body, bold=True, align=al)

    def _m10_quadrant_wheel(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_dark, fg_main, fg_body = self._interior_scaffold(slide, idx, total, spec)
        quads = spec.get("quadrants") or [
            {"icon": "target", "title": "1. Strategie & Conseil", "body": "Etudes, positionnement, cadrage 360 et feuilles de route."},
            {"icon": "pen_tool", "title": "2. Design, Print & Kits", "body": "Identite visuelle, supports FOGRA39 et boites a images."},
            {"icon": "cpu", "title": "3. Digital, IA & SaaS", "body": "Plateformes web, applications metiers et portail client."},
            {"icon": "shield_check", "title": "4. Cybersecurite & GRC", "body": "Audits de posture, durcissement et conformite legale."},
        ]
        coords = [(0.62, 1.94), (6.82, 1.94), (0.62, 4.10), (6.82, 4.10)]
        for qi, q in enumerate(quads[:4]):
            qx, qy = coords[qi]
            c_bg = "#0D2231" if cyber_dark else ("#FEF9E7" if (qi == 3 and not self.is_wl) else "#F8FAFC")
            c_bd = "#28D9EB" if cyber_dark else "#CBD5E1"
            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(qx), Inches(qy), Inches(5.88), Inches(1.96))
            card.adjustments[0] = 0.06
            set_shape_fill(card, c_bg)
            set_shape_line(card, c_bd, 1.3)

            # Container B Medallion (46 pt = 0.64")
            med_bg = "#F4CE46" if cyber_dark else ("#0F172A" if self.is_wl else self.pal.get("solar_gold", "#FCC802"))
            med_ic = "#FFFFFF" if self.is_wl else "#0A0A0A"
            med = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(qx + 0.24), Inches(qy + 0.28), Inches(0.64), Inches(0.64))
            set_shape_fill(med, med_bg)
            set_shape_line(med, "#0A0A0A" if not self.is_wl else None, 1.4)
            png_b = self.icons.render_png_bytes(q.get("icon", "target"), med_ic, 192)
            slide.shapes.add_picture(io.BytesIO(png_b), Inches(qx + 0.39), Inches(qy + 0.43), width=Inches(0.34), height=Inches(0.34))

            add_textbox(slide, qx + 1.06, qy + 0.22, 4.60, 0.46, clean_text(q["title"]), self.f_heading, 18.0, safe_ink(c_bg, fg_main), bold=True)
            add_textbox(slide, qx + 1.06, qy + 0.72, 4.60, 1.08, clean_text(q["body"]), self.f_body, 15.5, safe_ink(c_bg, fg_body), line_spacing=1.32)

    def _m11_risk_matrix(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_dark, fg_main, fg_body = self._interior_scaffold(slide, idx, total, spec)
        risks = spec.get("risks") or [
            {"title": "R-01 - Politique DMARC non verrouillee", "sub": "Exposition directe a l'usurpation de messagerie", "sev": "CRITIQUE"},
            {"title": "R-02 - MFA partiel sur comptes privileges", "sub": "Mise en conformite reglementaire requise", "sev": "MAJEUR"},
            {"title": "R-03 - Chiffrement TLS 1.3 & Sauvegardes 3-2-1", "sub": "Continuite PRA testee et journalisee", "sev": "CONFORME"},
        ]
        for ri, rk in enumerate(risks[:3]):
            ry = 1.94 + ri * 1.40
            sev = clean_text(rk.get("sev", "MAJEUR")).upper()
            if sev == "CRITIQUE":
                r_bg = "#0D2231" if cyber_dark else "#FEF2F2"
                b_bg, b_fg = "#B32940", "#FFFFFF"
            elif sev == "MAJEUR":
                r_bg = "#0D2231" if cyber_dark else "#FFFBEB"
                b_bg, b_fg = "#FCC802", "#0A0A0A"
            else:
                r_bg = "#0D2231" if cyber_dark else "#F0FDF4"
                b_bg, b_fg = "#15803D", "#FFFFFF"

            row_s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.62), Inches(ry), Inches(7.55), Inches(1.22))
            row_s.adjustments[0] = 0.06
            set_shape_fill(row_s, r_bg)
            set_shape_line(row_s, b_bg, 1.5)
            add_textbox(slide, 0.84, ry + 0.14, 5.45, 0.45, clean_text(rk["title"]), self.f_heading, 17.0, safe_ink(r_bg, fg_main), bold=True)
            add_textbox(slide, 0.84, ry + 0.60, 5.45, 0.48, clean_text(rk["sub"]), self.f_body, 14.5, safe_ink(r_bg, fg_body))

            tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.48), Inches(ry + 0.36), Inches(1.46), Inches(0.48))
            tag.adjustments[0] = 0.15
            set_shape_fill(tag, b_bg)
            set_shape_line(tag, None)
            ttf = tag.text_frame
            ttf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tp = ttf.paragraphs[0]
            tp.alignment = PP_ALIGN.CENTER
            tr = tp.add_run()
            style_run(tr, sev, self.f_heading, 13.0, safe_ink(b_bg, b_fg), bold=True)

        # Right Posture Score Card
        g_bg = "#06111D" if not self.is_wl else "#0F172A"
        g_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.45), Inches(1.94), Inches(4.25), Inches(4.02))
        g_card.adjustments[0] = 0.05
        set_shape_fill(g_card, g_bg)
        set_shape_line(g_card, "#28D9EB" if not self.is_wl else "#334155", 1.5)

        score_acc = "#F4CE46" if not self.is_wl else "#FFFFFF"
        add_textbox(slide, 8.75, 2.20, 3.65, 0.38, "INDICE DE POSTURE", self.f_mono, 13.0, "#28D9EB" if not self.is_wl else "#94A3B8", bold=True)
        add_textbox(slide, 8.75, 2.62, 3.65, 0.95, clean_text(spec.get("score", "64 / 100")), "Bebas Neue", 46.0, score_acc, bebas_numeric=True)
        add_textbox(slide, 8.75, 3.72, 3.65, 1.05, clean_text(spec.get("target_note", "Objectif J+90 apres remediation : 88 / 100 avec tracabilite complete.")), self.f_body, 15.0, "#E2E8F0", line_spacing=1.35)

        gate_b = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.75), Inches(5.05), Inches(3.65), Inches(0.62))
        gate_b.adjustments[0] = 0.14
        gate_fill = score_acc if not self.is_wl else "#334155"
        set_shape_fill(gate_b, gate_fill)
        set_shape_line(gate_b, None)
        gtf = gate_b.text_frame
        gtf.vertical_anchor = MSO_ANCHOR.MIDDLE
        gp = gtf.paragraphs[0]
        gp.alignment = PP_ALIGN.CENTER
        gr = gp.add_run()
        style_run(gr, clean_text(spec.get("gate_label", "STOP GATE 2 - VALIDATION")), self.f_heading, 13.5, safe_ink(gate_fill, "#030A13"), bold=True)

    def _m12_closing(self, slide, idx: int, total: int, spec: Dict[str, Any]) -> None:
        cyber_mode = self.profile.get("style_family") == "cyber"
        closing_mode = clean_text(spec.get("closing_mode") or self.profile.get("default_closing_mode", "codir")).lower()
        if self.is_wl:
            closing_mode = "codir"
            self._set_bg(slide, "#0F172A")
            fg_main, fg_sub, acc = "#FFFFFF", "#CBD5E1", "#94A3B8"
        elif cyber_mode:
            self._set_bg(slide, "#030A13")
            self._add_right_watermark(slide, "wm_cyber")
            fg_main, fg_sub, acc = "#F4F8FC", "#CBD5E1", "#F4CE46"
        else:
            gold = self.pal.get("solar_gold", "#FCC802")
            self._set_bg(slide, gold)
            self._add_right_watermark(slide, "wm_gold")
            fg_main, fg_sub, acc = "#0A0A0A", "#1C1C1B", self.pal.get("secondary_accent", "#B32940")

        # Top-left identity + 4 poles (when not white label)
        if not self.is_wl:
            top_logo = resolve_asset(self.base_dir, self.assets.get("logo_closing") or self.assets.get("logo_top_cover"))
            if top_logo:
                slide.shapes.add_picture(str(top_logo), Inches(0.68), Inches(0.50), height=Inches(0.92))
            for ci, pair in enumerate([(0, 1), (2, 3)]):
                if len(self.poles) >= 4:
                    tb = slide.shapes.add_textbox(Inches(2.05 + ci * 3.65), Inches(0.62), Inches(3.55), Inches(0.75))
                    tf = tb.text_frame
                    for pi, p_idx in enumerate(pair):
                        para = tf.paragraphs[0] if pi == 0 else tf.add_paragraph()
                        r1 = para.add_run()
                        style_run(r1, "> ", self.f_body, 13.0, acc, bold=True)
                        r2 = para.add_run()
                        style_run(r2, self.poles[p_idx], self.f_body, 13.0, fg_main, bold=True)

        # Proportional "Merci !" capped at 54 pt (zero truncation!) + separated address block
        add_textbox(slide, 0.68, 2.08, 5.8, 1.15, clean_text(spec.get("title", "Merci !")), self.f_display, 54.0, fg_main, bold=True, line_spacing=0.98)
        add_textbox(slide, 0.68, 3.28, 5.8, 0.58, clean_text(spec.get("subtitle", "de votre agreable attention")), self.f_display, 22.0, acc, bold=True)

        div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.72), Inches(3.96), Inches(5.2), Inches(0.03))
        set_shape_fill(div, fg_main if not cyber_mode else "#28D9EB")
        set_shape_line(div, None)

        if not self.is_wl:
            addr = clean_text(self.org.get("address", ""))
            ph = clean_text(self.org.get("phone_primary", ""))
            wa = clean_text(self.org.get("whatsapp", ""))
            em = clean_text(self.org.get("email", ""))
            web = clean_text(self.org.get("website", "")).replace("https://", "")
            legal = f"{clean_text(self.org.get('niu', ''))}   {clean_text(self.org.get('rccm', ''))}".strip()

            add_textbox(slide, 0.68, 4.18, 6.1, 0.45, addr, self.f_body, 14.5, fg_sub, bold=True)
            # Phone & WhatsApp with Bebas Neue numbers
            tb_p = slide.shapes.add_textbox(Inches(0.68), Inches(4.64), Inches(6.1), Inches(0.45))
            ptf = tb_p.text_frame
            pp = ptf.paragraphs[0]
            style_run(pp.add_run(), "Tel : ", self.f_body, 14.5, fg_sub, bold=True)
            style_run(pp.add_run(), ph, "Bebas Neue", 17.0, fg_main, bebas_numeric=True)
            style_run(pp.add_run(), "   |   WhatsApp : ", self.f_body, 14.5, fg_sub, bold=True)
            style_run(pp.add_run(), wa, "Bebas Neue", 17.0, fg_main, bebas_numeric=True)

            add_textbox(slide, 0.68, 5.12, 6.1, 0.42, f"{em}   |   {web}", self.f_body, 14.5, fg_sub, bold=True)
            add_textbox(slide, 0.68, 5.60, 6.1, 0.40, legal, self.f_mono, 12.5, fg_sub, bold=True)
        else:
            add_textbox(
                slide, 0.68, 4.25, 5.8, 1.2,
                clean_text(self.org.get("legal_compliance_note", "Document confidentiel etabli en marque blanche pour le commanditaire.")),
                self.f_body, 15.0, fg_sub
            )

        mascot_path = resolve_asset(self.base_dir, self.assets.get("mascot_giraffe"))
        if closing_mode == "mascot" and mascot_path and not self.is_wl:
            slide.shapes.add_picture(str(mascot_path), Inches(7.15), Inches(1.45), height=Inches(6.05))
        else:
            # Institutional CODIR Next Steps Card
            c_bg = "#0D2231" if cyber_mode else ("#1E293B" if self.is_wl else "#0A0A0A")
            c_acc = "#F4CE46" if not self.is_wl else "#FFFFFF"
            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.15), Inches(2.05), Inches(5.48), Inches(4.25))
            card.adjustments[0] = 0.04
            set_shape_fill(card, c_bg)
            set_shape_line(card, "#28D9EB" if cyber_mode else None, 1.3)
            add_textbox(slide, 7.45, 2.32, 4.85, 0.40, "PROCHAINES ETAPES (STOP GATE)", self.f_mono, 13.0, c_acc, bold=True)
            next_steps = spec.get("next_steps") or [
                "Validation de la Note de Cadrage & Proforma",
                "Activation de l'acces Portail Client dedie",
                "Atelier Kick-off & lancement du Sprint 1",
            ]
            for si, st_txt in enumerate(next_steps[:3]):
                sy = 2.92 + si * 0.85
                add_textbox(slide, 7.45, sy, 0.55, 0.48, f"0{si+1}", "Bebas Neue", 20.0, c_acc, bebas_numeric=True)
                add_textbox(slide, 8.05, sy, 4.30, 0.55, clean_text(st_txt), self.f_body, 15.5, "#F8FAFC", bold=True)


def render_companion_html(spec: Dict[str, Any], profile: Dict[str, Any], total_sec: int) -> str:
    """Genere un apercu HTML 16:9 leger et auto-portant des slides et Speaker Notes."""
    title = html.escape(clean_text(spec.get("deck_meta", {}).get("title", "Presentation Projet [X]")))
    mode = html.escape(clean_text(spec.get("deck_meta", {}).get("deck_mode", "codir_soutenance")))
    mins, secs = divmod(total_sec, 60)
    is_wl = bool(profile.get("is_white_label", False))
    pal = profile.get("palette", {})
    acc = pal.get("primary_accent", "#0F172A") if is_wl else pal.get("solar_gold", "#FCC802")
    acc_ink = safe_ink(acc, "#0A0A0A")

    cards_html = []
    for idx, sl in enumerate(spec.get("slides", []), start=1):
        l_code = html.escape(clean_text(sl.get("layout", "M04")))
        s_title = html.escape(clean_text(sl.get("action_title") or sl.get("title", f"Slide {idx}")))
        notes = sl.get("speaker_notes") or {}
        if isinstance(notes, str):
            oral = html.escape(clean_text(notes))
        else:
            oral = html.escape(clean_text(notes.get("oral_message", "Point cle oral structure en Speaker Notes.")))
        cards_html.append(
            f"""<section class="slide-card">
              <div class="slide-top"><span class="num">{idx:02d}</span><strong>{l_code}</strong></div>
              <h2>{s_title}</h2>
              <p class="notes"><strong>Speaker Notes :</strong> {oral}</p>
            </section>"""
        )

    org = profile.get("organization", {})
    footer_legal = (
        html.escape(clean_text(org.get("legal_compliance_note", "")))
        if is_wl
        else html.escape(
            f"{clean_text(org.get('legal_name',''))} | {clean_text(org.get('address',''))} | {clean_text(org.get('niu',''))} | {clean_text(org.get('rccm',''))}"
        )
    )

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8"/>
<title>{title}</title>
<style>
  body {{ font-family: 'Cabin', Calibri, Arial, sans-serif; background:#0F172A; color:#F8FAFC; margin:0; padding:28px; }}
  header {{ border-bottom:2px solid {acc}; padding-bottom:14px; margin-bottom:22px; display:flex; justify-content:space-between; align-items:center; }}
  .badge {{ background:{acc}; color:{acc_ink}; padding:5px 12px; border-radius:4px; font-weight:700; font-family:'Bebas Neue','Roboto Condensed',sans-serif; letter-spacing:0.04em; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(360px, 1fr)); gap:16px; }}
  .slide-card {{ background:#1E293B; border:1px solid #334155; border-radius:8px; padding:16px; aspect-ratio:16/9; display:flex; flex-direction:column; justify-content:space-between; }}
  .slide-top {{ display:flex; justify-content:space-between; align-items:center; font-size:13px; color:#94A3B8; }}
  .num {{ background:{acc}; color:{acc_ink}; padding:2px 8px; border-radius:4px; font-family:'Bebas Neue',sans-serif; font-size:16px; }}
  h2 {{ font-size:17px; margin:8px 0; color:#FFFFFF; line-height:1.25; }}
  .notes {{ font-size:12.5px; color:#CBD5E1; background:rgba(15,23,42,0.65); padding:8px 10px; border-radius:4px; margin:0; }}
  footer {{ margin-top:24px; font-size:12px; color:#94A3B8; border-top:1px solid #334155; padding-top:12px; }}
</style>
</head>
<body>
<header>
  <div>
    <h1 style="margin:0;font-size:22px;">{title}</h1>
    <div style="font-size:13px;color:#94A3B8;margin-top:4px;">Mode editorial : {mode} | Duree orale estimee : {mins} min {secs:02d} s</div>
  </div>
  <span class="badge">{len(cards_html):02d} SLIDES 16:9</span>
</header>
<main class="grid">{''.join(cards_html)}</main>
<footer>{footer_legal}</footer>
</body>
</html>"""


def default_showcase_spec(profile: Dict[str, Any], variant_id: str) -> Dict[str, Any]:
    """Genere un jeu complet de 12 slides couvrant les 12 layouts M01..M12 pour un masque maitre."""
    is_wl = bool(profile.get("is_white_label", False))
    closing_mode = profile.get("default_closing_mode", "codir")
    org_target = "COMITE D'INVESTISSEMENT" if is_wl else "COMITE DE DIRECTION PARTENAIRE"
    return {
        "schema_version": "2026.3",
        "deck_meta": {
            "title": clean_text(profile.get("sample_deck_title", "Proposition Strategique & Cadrage 360")),
            "deck_mode": "codir_soutenance",
            "variant": variant_id,
        },
        "slides": [
            {
                "layout": "M01",
                "title": clean_text(profile.get("sample_deck_title", "Architecture Cible & Feuille de Route")),
                "subtitle": clean_text(profile.get("sample_deck_subtitle", "Dispositif integre, jalons de gouvernance et budget certifie.")),
                "recipient": org_target,
                "reference": "REF-2026-360",
            },
            {"layout": "M02", "title": "Sommaire Executif"},
            {"layout": "M03", "section_num": "01", "title": "Diagnostic & Priorites d'Execution"},
            {
                "layout": "M04",
                "section_num": "01",
                "section_title": "Diagnostic & Enjeux de Performance",
                "action_title": "La centralisation operationnelle elimine les frictions et securise les delais.",
            },
            {
                "layout": "M05",
                "section_num": "02",
                "section_title": "Analyse de Sensibilite & Scenarios",
                "action_title": "Le scenario central atteint son equilibre d'exploitation des le quatorzieme mois.",
            },
            {
                "layout": "M06",
                "section_num": "03",
                "section_title": "Cadrage Budgetaire & Fiscalite",
                "action_title": "La ventilation financiere en entiers stricts garantit une transparence totale.",
            },
            {
                "layout": "M07",
                "section_num": "04",
                "section_title": "Gouvernance & Engagement Qualite",
                "action_title": "Trois garanties operationnelles encadrent chaque livrable jusqu'au PV final.",
            },
            {
                "layout": "M08",
                "section_num": "04",
                "section_title": "Cadencement & Portes de Validation",
                "action_title": "Quatre jalons sous validation humaine structurent le deploiement en six semaines.",
            },
            {
                "layout": "M09",
                "section_num": "05",
                "section_title": "Ecosysteme & Creation de Valeur",
                "action_title": "Cinq vagues complementaires relient le cadrage initial a la performance durable.",
            },
            {
                "layout": "M10",
                "section_num": "05",
                "section_title": "Architecture des Quatre Poles",
                "action_title": "Quatre expertises articulees couvrent l'ensemble de la chaine de production.",
            },
            {
                "layout": "M11",
                "section_num": "06",
                "section_title": "Matrice des Risques & Conformite",
                "action_title": "Les ecarts prioritaires font l'objet d'un plan de remediation sous quatre-vingt-dix jours.",
            },
            {
                "layout": "M12",
                "title": "Merci !",
                "subtitle": "Prets pour le lancement operationnel" if closing_mode == "codir" else "de votre agreable attention",
                "closing_mode": closing_mode,
            },
        ],
    }


def generate_deck(
    profiles_path: Path,
    variant_id: str,
    out_pptx: Path,
    out_html: Optional[Path] = None,
    spec_data: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    profiles_doc = json.loads(profiles_path.read_text(encoding="utf-8"))
    variants = profiles_doc.get("variants", {})
    if variant_id not in variants:
        raise ValueError(f"Variante inconnue '{variant_id}'. Disponibles : {list(variants.keys())}")

    profile = variants[variant_id]
    rules = json.loads(RULES_JSON_PATH.read_text(encoding="utf-8"))
    icon_rast = IconRasterizer(ICONS_JSON_PATH)

    spec = spec_data or default_showcase_spec(profile, variant_id)
    deck_mode = clean_text(spec.get("deck_meta", {}).get("deck_mode", "codir_soutenance")).lower()
    modes_cfg = rules.get("editorial_deck_modes", {})
    default_sec = int(modes_cfg.get(deck_mode, {}).get("target_seconds_per_slide", 100))

    builder = DeckBuilder(profile, profiles_path.parent, rules, icon_rast)
    slides_list = spec.get("slides", [])
    total = len(slides_list)
    total_sec = 0
    for idx, sl_spec in enumerate(slides_list, start=1):
        total_sec += builder.build_slide(idx, total, sl_spec, deck_mode, default_sec)

    out_pptx.parent.mkdir(parents=True, exist_ok=True)
    builder.prs.save(str(out_pptx))

    if out_html:
        out_html.parent.mkdir(parents=True, exist_ok=True)
        out_html.write_text(render_companion_html(spec, profile, total_sec), encoding="utf-8")

    return {
        "variant": variant_id,
        "slides_count": total,
        "deck_mode": deck_mode,
        "estimated_duration_sec": total_sec,
        "pptx_path": str(out_pptx),
        "html_path": str(out_html) if out_html else None,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generateur universel de presentations PowerPoint 16:9 (v2026.3)")
    parser.add_argument("--profiles", required=True, help="Chemin vers le JSON des profils de presentation")
    parser.add_argument("--variant", default="default", help="Identifiant du profil a utiliser")
    parser.add_argument("--spec", help="Chemin optionnel vers presentation_spec.json")
    parser.add_argument("--out-pptx", required=True, help="Chemin de sortie du fichier .pptx")
    parser.add_argument("--out-html", help="Chemin optionnel de sortie de l'apercu .html")
    args = parser.parse_args()

    profiles_path = Path(args.profiles).resolve()
    spec_data = json.loads(Path(args.spec).resolve().read_text(encoding="utf-8")) if args.spec else None
    res = generate_deck(
        profiles_path=profiles_path,
        variant_id=args.variant,
        out_pptx=Path(args.out_pptx).resolve(),
        out_html=Path(args.out_html).resolve() if args.out_html else None,
        spec_data=spec_data,
    )
    print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
