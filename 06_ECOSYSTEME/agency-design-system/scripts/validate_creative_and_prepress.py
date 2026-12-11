#!/usr/bin/env python3
"""
validate_creative_and_prepress.py - Validateur deterministe hors-ligne :
1. Prompts visuels Nano Banana en 7 blocs obligatoires + ratio valide.
2. Garde-fou de contraste chromatique (interdiction de texte blanc/clair sur fond jaune/or).
3. Conformite prepresse Print & Packaging (PDF/X-1a, FOGRA39, TAC <= 300%, >= 300 DPI, Bleed >= 3mm, Safe >= 4mm, Outlines).
4. Storyboard narratif Flow / Veo 3 (ancre statique + 3 actes + regle anti-deepfake).
"""
import argparse
import json
import sys
from pathlib import Path

REQUIRED_PROMPT_BLOCKS = [
    "1_shot_type",
    "2_subject_details",
    "3_action_movement",
    "4_context_decor",
    "5_lighting_mood",
    "6_visual_style_and_ratio",
    "7_negative_exclusions",
]

ALLOWED_RATIOS = {"1:1", "4:5", "16:9", "9:16", "3:2", "4:3", "2:1"}
GOLD_BGS = {"#E7C02F", "#FFCA00", "#FFD633", "#F4CE46"}
LIGHT_TEXTS = {"#FFFFFF", "#FFF", "#F8FAFC", "#F4F8FC", "#E2E8F0"}


def validate_nano_banana_prompt(spec: dict) -> tuple[bool, list[str]]:
    errors = []
    for block in REQUIRED_PROMPT_BLOCKS:
        val = str(spec.get(block, "")).strip()
        if len(val) < 3:
            errors.append(f"Bloc Nano Banana manquant ou trop court : '{block}'")
    ratio = str(spec.get("aspect_ratio", "")).strip()
    if ratio not in ALLOWED_RATIOS:
        errors.append(f"Ratio invalide '{ratio}' (attendu : {sorted(ALLOWED_RATIOS)})")
    return len(errors) == 0, errors


def validate_color_pair(bg_hex: str, fg_hex: str) -> tuple[bool, str]:
    bg = (bg_hex or "").strip().upper()
    fg = (fg_hex or "").strip().upper()
    if bg in GOLD_BGS and fg in LIGHT_TEXTS:
        return False, f"CONTRASTE INTERDIT : texte clair ({fg}) sur fond jaune/or ({bg}). Imposer #030A13 ou #1C1C1B."
    return True, "OK"


def validate_prepress_spec(spec: dict) -> tuple[bool, list[str]]:
    errors = []
    if "FOGRA39" not in str(spec.get("color_profile", "")).upper():
        errors.append("Profil colorimetrique invalide : ISO Coated v2 (FOGRA39) requis.")
    if float(spec.get("tac_pct", 999)) > 300.0:
        errors.append(f"Encrage total TAC excessif : {spec.get('tac_pct')}% > 300%.")
    if int(spec.get("dpi", 0)) < 300:
        errors.append(f"Resolution insuffisante : {spec.get('dpi')} DPI < 300 DPI.")
    if float(spec.get("bleed_mm", 0)) < 3.0:
        errors.append(f"Fonds perdus insuffisants : {spec.get('bleed_mm')} mm < 3.0 mm.")
    if float(spec.get("safe_zone_mm", 0)) < 4.0:
        errors.append(f"Zone de securite insuffisante : {spec.get('safe_zone_mm')} mm < 4.0 mm.")
    if not bool(spec.get("fonts_outlined", False)):
        errors.append("Polices non vectorisees (fonts_outlined=false).")
    if str(spec.get("export_standard", "")).upper() != "PDF/X-1A":
        errors.append("Standard d'export print requis : PDF/X-1a.")
    return len(errors) == 0, errors


def validate_veo3_storyboard(spec: dict) -> tuple[bool, list[str]]:
    errors = []
    if not spec.get("static_keyframe_anchor"):
        errors.append("Ancre visuelle statique (keyframe Nano Banana) manquante avant animation Veo 3.")
    acts = spec.get("acts", {})
    for act_key in ("act_1_hook_setup", "act_2_transformation", "act_3_resolution_cta"):
        if len(str(acts.get(act_key, "")).strip()) < 5:
            errors.append(f"Acte narratif Veo 3 manquant : {act_key}")
    if spec.get("uses_unauthorized_realistic_human_face", False):
        errors.append("Violation garde-fou anti-deepfake Veo 3 : visage realiste non autorise interdit.")
    return len(errors) == 0, errors


def run_self_test() -> int:
    # 1. Prompt Nano Banana valide
    good_prompt = {
        "1_shot_type": "Plan moyen en contre-plongee",
        "2_subject_details": "Flacon verre ambre etiquette mate doree",
        "3_action_movement": "Gouttes de condensation fraiches sur la paroi",
        "4_context_decor": "Table basalte sombre atelier artisanal",
        "5_lighting_mood": "Eclairage studio dramatique contre-jour chaud",
        "6_visual_style_and_ratio": "Photorealiste editorial grain subtil 4:5",
        "7_negative_exclusions": "Pas de texte parasite, pas de watermark, pas de flou",
        "aspect_ratio": "4:5",
    }
    ok_p, errs_p = validate_nano_banana_prompt(good_prompt)
    assert ok_p, f"Prompt valide rejete : {errs_p}"

    # 2. Prompt incomplet rejete
    bad_prompt = {"1_shot_type": "Gros plan", "aspect_ratio": "16:9"}
    ok_bp, _ = validate_nano_banana_prompt(bad_prompt)
    assert not ok_bp, "Prompt incomplet aurait du etre rejete"

    # 3. Contraste jaune/blanc bloque
    ok_c_bad, _ = validate_color_pair("#E7C02F", "#FFFFFF")
    ok_c_good, _ = validate_color_pair("#E7C02F", "#030A13")
    assert not ok_c_bad and ok_c_good, "Echec garde-fou contraste jaune/or"

    # 4. Prepresse FOGRA39 valide vs invalide
    good_print = {
        "color_profile": "ISO Coated v2 (FOGRA39)",
        "tac_pct": 280,
        "dpi": 300,
        "bleed_mm": 3.0,
        "safe_zone_mm": 4.0,
        "fonts_outlined": True,
        "export_standard": "PDF/X-1a",
    }
    ok_pr, errs_pr = validate_prepress_spec(good_print)
    assert ok_pr, f"Prepresse valide rejete : {errs_pr}"
    ok_pr_bad, _ = validate_prepress_spec({**good_print, "bleed_mm": 1.0})
    assert not ok_pr_bad, "Bleed < 3mm aurait du etre rejete"

    # 5. Storyboard Veo 3
    good_veo = {
        "static_keyframe_anchor": "03_EXPORT_DIGITAL/keyframe_01.webp",
        "acts": {
            "act_1_hook_setup": "Plan large salle serveur nocturne calme",
            "act_2_transformation": "Onde lumineuse cyan securisant les baies",
            "act_3_resolution_cta": "Verrouillage bouclier numerique final",
        },
        "uses_unauthorized_realistic_human_face": False,
    }
    ok_v, errs_v = validate_veo3_storyboard(good_veo)
    assert ok_v, f"Storyboard Veo 3 valide rejete : {errs_v}"

    print("[PASS] validate_creative_and_prepress.py : self-test 5/5 (Nano Banana 7 blocs, Contraste Or, FOGRA39, Veo 3) OK.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Creative & Prepress deterministic validator")
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--spec-json", help="Fichier JSON de specification a valider")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()
    if args.spec_json:
        data = json.loads(Path(args.spec_json).read_text(encoding="utf-8"))
        ok, errs = validate_prepress_spec(data)
        if not ok:
            for e in errs:
                print(f"[FAIL] {e}", file=sys.stderr)
            return 1
        print("[PASS] Specification prepresse conforme.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
