#!/usr/bin/env python3
"""
Passerelle directe CRM <-> Google Antigravity pour Presentations PowerPoint 16:9 (v2026.3).
Convertit un fichier JSON exporte depuis onograph-crm (bouton "Brief Deck PPTX" ou "Brief Antigravity")
ou un enregistrement recupere depuis /api/v1/entities/<DemandeProjet|Opportunite>/<ID>
en un deck de soutenance .pptx editable (+ apercu .html et Speaker Notes OOXML) habillant
l'offre sur l'un des 5 profils officiels ONOGRAPH 2026, puis qualifie le fichier via
verify_presentation_design_system.py (Exit Code 0 obligatoire).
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
from typing import Any, Dict, List

WORKSPACE_ROOT = Path(__file__).resolve().parents[2]
RENDER_DECK_ENGINE = WORKSPACE_ROOT / "06_ECOSYSTEME" / "_shared_stage_gates" / "scripts" / "render_presentation_deck.py"
VERIFY_DECK_PROBE = WORKSPACE_ROOT / "06_ECOSYSTEME" / "_shared_stage_gates" / "scripts" / "verify_presentation_design_system.py"
PROFILES_JSON = (
    WORKSPACE_ROOT
    / "04_AUTOMATISATION_DATA"
    / "ops_sovereign"
    / "presentation_templates"
    / "onograph_presentation_profiles_2026.json"
)
MANIFEST_JSON = (
    WORKSPACE_ROOT
    / "04_AUTOMATISATION_DATA"
    / "ops_sovereign"
    / "presentation_templates"
    / "presentation_verification_manifest_2026.json"
)


def clean_ascii(val: Any) -> str:
    return str(val or "").replace("\u2014", "-").replace("\u2013", "-").strip()


def truncate_words(text: str, max_words: int) -> str:
    words = clean_ascii(text).split()
    if len(words) <= max_words:
        return " ".join(words)
    return " ".join(words[:max_words]) + "..."


def map_division_to_ppt_variant(raw_div: str, white_label: bool = False, cyber_keynote: bool = False) -> str:
    if white_label:
        return "white_label"
    d = clean_ascii(raw_div).upper()
    if "CYBER" in d:
        return "onograph_cyber_keynote" if cyber_keynote else "onograph_cyber_codir"
    if "PRINT" in d:
        return "onograph_onoprint"
    return "onograph_360"


def crm_record_to_presentation_spec(
    raw: Dict[str, Any],
    variant_id: str,
    deck_mode: str = "codir_soutenance",
    closing_mode: str = "codir",
) -> Dict[str, Any]:
    if "deck_meta" in raw and "slides" in raw:
        return raw

    # Support wrapper payload from exportAntigravityBriefJson
    record = raw.get("crm_record") if isinstance(raw.get("crm_record"), dict) else raw

    ref = clean_ascii(record.get("numero_demande") or record.get("reference") or record.get("id") or "CRM-2026-001")
    company = clean_ascii(
        record.get("entreprise_client")
        or record.get("nom_entreprise")
        or record.get("client_nom")
        or record.get("nom_client")
        or "ORGANISATION PARTENAIRE"
    )
    title = truncate_words(
        record.get("titre_projet") or record.get("titre") or f"Proposition Strategique & Cadrage - {ref}",
        12,
    )
    desc = truncate_words(
        record.get("description") or record.get("notes") or "Cadrage operationnel structure depuis le dossier CRM.",
        24,
    )

    diag = record.get("diagnostic_flash_360") or {}
    pre = diag.get("passive_pre_audit") or (record.get("specifications") or {}).get("passive_pre_audit") or {}
    priorities = diag.get("priorities") or {}
    score_int = int(pre.get("overall_score") or diag.get("score_global") or 68)

    currency = clean_ascii(diag.get("currency") or record.get("devise") or "XAF").upper() or "XAF"
    min_b = int(round(float(diag.get("budget_range_min_int") or record.get("budget_estime") or 1800000)))
    max_b = int(round(float(diag.get("budget_range_max_int") or max(min_b, int(round(min_b * 1.35))))))

    lot1 = int(round(min_b * 0.28))
    lot2 = int(round(min_b * 0.47))
    lot3 = max(0, min_b - lot1 - lot2)
    tva_int = int(round(min_b * 0.1925)) if currency == "XAF" else 0
    ttc_int = min_b + tva_int

    def fmt_amt(n: int) -> str:
        return f"{n:,}".replace(",", " ") + f" {currency}"

    prio_studio = truncate_words(
        priorities.get("studio_360") or "Clarifier la proposition de valeur et les parcours digitaux prioritaires.",
        16,
    )
    prio_cyber = truncate_words(
        priorities.get("cybersecurity") or "Verrouiller TLS, SPF/DMARC et la conformite reglementaire Loi 2024/017.",
        16,
    )
    prio_print = truncate_words(
        priorities.get("onoprint_hcd") or "Normaliser les supports institutionnels FOGRA39 et kits terrain.",
        16,
    )

    findings: List[str] = pre.get("findings") or [
        "Perimetre importe sans ressaisie manuelle.",
        "Gouvernance Stage-Gate a quatre jalons activee.",
    ]
    finding_lead = truncate_words(findings[0], 18)

    slides: List[Dict[str, Any]] = [
        {
            "layout": "M01",
            "title": title,
            "subtitle": truncate_words(diag.get("playbook_label") or "Dispositif cible, jalons Stop Gates et budget certifie.", 16),
            "recipient": company,
            "reference": f"{ref} | {date.today().isoformat()}",
            "speaker_notes": {
                "duration_sec": 60,
                "oral_message": f"Ouverture de la soutenance pour {company} autour du dossier {ref}. Contexte : {desc}",
                "objection_response": "Confirmer d'emblee que chaque phase reste soumise a un jalon formel d'approbation client.",
                "transition_next": "Voici le sommaire en six points de notre recommandation.",
            },
        },
        {
            "layout": "M02",
            "title": "Sommaire Executif",
            "items": [
                "Diagnostic Initial & Score de Surface",
                "Trois Priorites d'Action Immediates",
                "Architecture Cible & Quatre Poles",
                "Cadencement & Portes Stop Gates",
                f"Cadrage Budgetaire ({currency})",
                "Prochaines Etapes & Lancement",
            ],
            "speaker_notes": {
                "duration_sec": 45,
                "oral_message": "Parcours structure du constat factuel jusqu'au chiffrage en entiers stricts et au calendrier de demarrage.",
                "transition_next": "Examinons d'abord les enseignements du pre-audit passif.",
            },
        },
        {
            "layout": "M11",
            "section_num": "01",
            "section_title": "Diagnostic & Posture",
            "action_title": f"Indice initial mesuré a {score_int} sur 100.",
            "score": f"{score_int} / 100",
            "target_note": "Cible J+90 : >= 88 / 100 certifie.",
            "gate_label": "STOP GATE 1 - CADRAGE",
            "risks": [
                {"title": "1. Surface Web", "sub": truncate_words(finding_lead, 7), "sev": "MAJEUR"},
                {"title": "2. Messagerie TLS", "sub": "HTTPS, HSTS, SPF et DMARC.", "sev": "CRITIQUE" if score_int < 55 else "MAJEUR"},
                {"title": "3. Livrables", "sub": "Sources, Print, Digital et PV.", "sev": "CONFORME"},
            ],
            "speaker_notes": {
                "duration_sec": 110,
                "oral_message": f"Presenter factuellement le score {score_int}/100 obtenu sans intrusion et expliquer l'impact metier de chaque constat.",
                "objection_response": "Cet audit initial est 100 % passif ; tout test actif ulterieur fera l'objet d'un mandat ecrit.",
                "transition_next": "Traduisons ces constats en trois chantiers prioritaires.",
            },
        },
        {
            "layout": "M04",
            "section_num": "02",
            "section_title": "Chantiers Prioritaires",
            "action_title": "Trois leviers coordonnes traitent l'image, le digital et la securite.",
            "columns": [
                {"icon": "target", "title": "1. Strategie 360", "body": truncate_words(prio_studio, 10), "kpi": "J1 - J15"},
                {"icon": "shield_check", "title": "2. Cyber & GRC", "body": truncate_words(prio_cyber, 10), "kpi": "J10 - J30", "highlight": "CYBER" in variant_id.upper()},
                {"icon": "printer", "title": "3. Print & Kits", "body": truncate_words(prio_print, 10), "kpi": "FOGRA39", "highlight": "CYBER" not in variant_id.upper()},
            ],
            "speaker_notes": {
                "duration_sec": 110,
                "oral_message": "Montrer la complementarite des poles mobilises sous un chef de projet unique.",
                "transition_next": "Voyons comment nos quatre poles structurent l'ensemble de la chaine.",
            },
        },
        {
            "layout": "M10",
            "section_num": "03",
            "section_title": "Dispositif Integre",
            "action_title": "Quatre expertises complementaires assurent la coherence globale.",
            "quadrants": [
                {"icon": "target", "title": "1. Conseil & Etudes", "body": "Positionnement et cadrage operationnel."},
                {"icon": "pen_tool", "title": "2. Design & Print HD", "body": "Identite visuelle et supports FOGRA39."},
                {"icon": "cpu", "title": "3. Digital & Portail", "body": "Applications metiers et suivi client."},
                {"icon": "shield_check", "title": "4. Cybersecurite", "body": "Audit de posture et conformite legale."},
            ],
            "speaker_notes": {
                "duration_sec": 95,
                "oral_message": "Expliquer le gain de temps pour le client : zero perte d'information entre conseil, studio, dev et securite.",
                "transition_next": "Passons au cadencement en quatre jalons Stop Gates.",
            },
        },
        {
            "layout": "M08",
            "section_num": "04",
            "section_title": "Jalons Stop Gates",
            "action_title": "Quatre portes de validation client securisent delais et qualite.",
            "thesis": "Chaque etape aval requiert la validation formelle du jalon precedent.",
            "pillars": [
                {"title": "1. Cadrage", "body": "Note A4 & perimetre.", "kpi": "J1 - J5"},
                {"title": "2. Creation", "body": "Maquettes & revue.", "kpi": fmt_amt(lot1)},
                {"title": "3. Execution", "body": "Deploiement & tests.", "kpi": fmt_amt(lot2 + lot3)},
                {"title": "4. Recette", "body": "4 sorties & PV.", "kpi": fmt_amt(ttc_int)},
            ],
            "speaker_notes": {
                "duration_sec": 105,
                "oral_message": "Insister sur la visibilite offerte au commanditaire via les quatre jalons Stop Gates.",
                "transition_next": "Detaillons maintenant le cadrage budgetaire en entiers stricts.",
            },
        },
        {
            "layout": "M06",
            "section_num": "05",
            "section_title": f"Budget ({currency})",
            "action_title": f"Socle certifie a {fmt_amt(min_b)} HT.",
            "rows": [
                ["Lot 1 - Cadrage & design", "S1-S2", fmt_amt(lot1)],
                ["Lot 2 - Production cible", "S2-S5", fmt_amt(lot2)],
                ["Lot 3 - QA & transfert", "S5-S6", fmt_amt(lot3)],
                [
                    f"TVA 19,25 %" if currency == "XAF" else "Export HT",
                    "Taxe",
                    fmt_amt(tva_int) if currency == "XAF" else fmt_amt(min_b),
                ],
                ["TOTAL TTC", "6 Sem.", fmt_amt(ttc_int)],
            ],
            "speaker_notes": {
                "duration_sec": 120,
                "oral_message": f"Commenter la ventilation des lots entre l'hypothese socle ({fmt_amt(min_b)} HT) et l'enveloppe haute ({fmt_amt(max_b)} HT).",
                "objection_response": "Tous les montants sont calcules en entiers stricts conformement aux regles fiscales CEMAC/OHADA.",
                "transition_next": "Terminons par les trois prochaines actions immediates.",
            },
        },
        {
            "layout": "M12",
            "title": "Merci !",
            "subtitle": "Prets pour le lancement operationnel" if closing_mode == "codir" else "de votre agreable attention",
            "closing_mode": closing_mode,
            "next_steps": [
                f"Validation de l'offre {ref} & emission Proforma",
                "Ouverture de l'espace Portail Client dedie",
                "Atelier Kick-off & lancement du Lot 1",
            ],
            "speaker_notes": {
                "duration_sec": 60,
                "oral_message": "Conclure en proposant une date precise pour l'atelier Kick-off des validation de la Proforma.",
                "transition_next": "Ouverture de la seance de questions-reponses.",
            },
        },
    ]

    return {
        "schema_version": "2026.3",
        "deck_meta": {
            "title": title,
            "deck_mode": deck_mode,
            "variant": variant_id,
            "crm_reference": ref,
        },
        "slides": slides,
    }


def verify_generated_deck(pptx_path: Path, html_path: Path, variant_id: str, deck_mode: str) -> None:
    manifest = json.loads(MANIFEST_JSON.read_text(encoding="utf-8"))
    is_wl = variant_id == "white_label"
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        mini_manifest = {
            "schema_version": "2026.3",
            "required_agency_tokens": manifest.get("required_agency_tokens", []),
            "forbidden_legacy_tokens": manifest.get("forbidden_legacy_tokens", []),
            "forbidden_in_white_label": manifest.get("forbidden_in_white_label", []),
            "items": [
                {
                    "id": pptx_path.stem,
                    "variant": variant_id,
                    "deck_mode": deck_mode,
                    "is_white_label": is_wl,
                    "max_pptx_kb": 4200 if not is_wl else 950,
                    "pptx": str(pptx_path),
                    "html": str(html_path),
                }
            ],
        }
        m_file = tmp_dir / "single_manifest.json"
        m_file.write_text(json.dumps(mini_manifest, ensure_ascii=False), encoding="utf-8")
        subprocess.run(
            [
                sys.executable,
                str(VERIFY_DECK_PROBE),
                "--templates-dir",
                str(pptx_path.parent),
                "--manifest",
                str(m_file),
            ],
            check=True,
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Passerelle CRM -> Deck PowerPoint 16:9 ONOGRAPH v2026.3")
    parser.add_argument("--brief-json", default="", help="Chemin du fichier brief_antigravity_<REF>.json exporte du CRM")
    parser.add_argument("--api-url", default="", help="URL directe GET /api/v1/entities/<Entity>/<ID>")
    parser.add_argument("--crm-token", default="", help="Jeton Bearer crm_internal_8 si lecture directe API")
    parser.add_argument("--out-dir", default="", help="Dossier de sortie des fichiers .pptx et .html")
    parser.add_argument("--deck-mode", default="codir_soutenance", choices=["speech_deck", "pitch_deck", "codir_soutenance", "audit_restitution"])
    parser.add_argument("--closing-mode", default="codir", choices=["codir", "mascot"])
    parser.add_argument("--cyber-keynote", action="store_true", help="Utiliser la variante 100 % sombre Keynote sur un dossier Cyber")
    parser.add_argument("--white-label", action="store_true", help="Basculer en mode Marque Blanche Client (0 trace ONOGRAPH)")
    parser.add_argument("--self-test", action="store_true", help="Auto-test hors-ligne complet (Cyber CODIR + Marque Blanche) en dossier temporaire")
    args = parser.parse_args()

    if args.self_test:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            for test_case in [
                ("DEM-PPTX-CYBER", "ONOGRAPH_CYBER", False, "codir_soutenance"),
                ("OPP-PPTX-WL", "STUDIO_CREA_360", True, "pitch_deck"),
            ]:
                ref_id, div_src, wl_flag, d_mode = test_case
                sample_crm = {
                    "target_deliverable": "pptx_deck_v2026_3",
                    "crm_record": {
                        "numero_demande": ref_id,
                        "entreprise_client": "PROJET [X]",
                        "division_source": div_src,
                        "titre_projet": "Mise en Conformite & Architecture Cible",
                        "budget_estime": 4850000,
                        "diagnostic_flash_360": {
                            "currency": "XAF",
                            "budget_range_min_int": 4850000,
                            "budget_range_max_int": 6400000,
                            "passive_pre_audit": {"overall_score": 64},
                        },
                    },
                }
                variant = map_division_to_ppt_variant(div_src, white_label=wl_flag)
                spec = crm_record_to_presentation_spec(sample_crm, variant_id=variant, deck_mode=d_mode, closing_mode="codir")
                spec_f = tmp_path / f"{ref_id}_spec.json"
                out_pptx = tmp_path / f"{ref_id}.pptx"
                out_html = tmp_path / f"{ref_id}.html"
                spec_f.write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
                subprocess.run(
                    [
                        sys.executable,
                        str(RENDER_DECK_ENGINE),
                        "--profiles",
                        str(PROFILES_JSON),
                        "--variant",
                        variant,
                        "--spec",
                        str(spec_f),
                        "--out-pptx",
                        str(out_pptx),
                        "--out-html",
                        str(out_html),
                    ],
                    check=True,
                )
                verify_generated_deck(out_pptx, out_html, variant, d_mode)
            print(json.dumps({"status": "PASS", "self_test_cases": 2}, ensure_ascii=False))
            return 0

    if args.brief_json:
        raw_payload = json.loads(Path(args.brief_json).read_text(encoding="utf-8"))
    elif args.api_url and args.crm_token:
        req = urllib.request.Request(
            args.api_url,
            headers={"Accept": "application/json", "Authorization": f"Bearer {args.crm_token}"},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            raw_payload = payload.get("data") or payload
    else:
        raise ValueError("Preciser --brief-json ou (--api-url et --crm-token) ou --self-test.")

    rec = raw_payload.get("crm_record") if isinstance(raw_payload.get("crm_record"), dict) else raw_payload
    div = rec.get("division_source") or rec.get("division_suggeree") or "STUDIO_CREA_360"
    variant = map_division_to_ppt_variant(str(div), white_label=args.white_label, cyber_keynote=args.cyber_keynote)
    spec = crm_record_to_presentation_spec(
        raw_payload,
        variant_id=variant,
        deck_mode=args.deck_mode,
        closing_mode=args.closing_mode,
    )
    ref_slug = clean_ascii(spec["deck_meta"].get("crm_reference") or "DOSSIER").replace("/", "-")

    out_dir = Path(args.out_dir).resolve() if args.out_dir else Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    spec_out = out_dir / f"{ref_slug}_deck_spec.json"
    pptx_out = out_dir / f"{ref_slug}_SOUTENANCE_16X9.pptx"
    html_out = out_dir / f"{ref_slug}_SOUTENANCE_16X9.html"

    spec_out.write_text(json.dumps(spec, indent=2, ensure_ascii=False), encoding="utf-8")
    subprocess.run(
        [
            sys.executable,
            str(RENDER_DECK_ENGINE),
            "--profiles",
            str(PROFILES_JSON),
            "--variant",
            variant,
            "--spec",
            str(spec_out),
            "--out-pptx",
            str(pptx_out),
            "--out-html",
            str(html_out),
        ],
        check=True,
    )
    verify_generated_deck(pptx_out, html_out, variant, args.deck_mode)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
