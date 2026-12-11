#!/usr/bin/env python3
"""
init_and_verify_4outputs.py - Moteur deterministe Stage-Gate des 6 filieres et des 4 sorties.
Garantit hors-ligne :
1. L'initialisation normalisee d'un dossier projet (4 sorties + PROJECT_GATES.json + ASSET_LICENSES.json).
2. Le blocage strict (Exit Code 1) avant production lourde si gate_1_structure_approved est faux.
3. Le controle de cloture : poids images digitales <= 500 Ko, conformite OAPI / droit a l'image,
   et generation du manifeste d'URI Cloudflare R2 + Coffre-Fort vault_15m.
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

REQUIRED_DIRS = [
    "01_SOURCES",
    "02_EXPORT_PRINT",
    "03_EXPORT_DIGITAL",
    "04_VALIDATION_BAT_PV",
]

VALID_FILIERES = {
    "1_IDENTITE_VISUELLE",
    "2_SUPPORTS_PRINT_ET_HCD",
    "3_DIGITAL_SOCIAL_ET_VIDEO",
    "4_UI_WEB_SAAS_ET_MOBILE",
    "5_CORPORATE_BP_ET_LIVRES_BLANCS",
    "6_PACKAGING_3D_ET_SIGNALETIQUE",
}

WEB_IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif"}


def sha256_short(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def init_project(project_dir: Path, project_ref: str, org_id: str, filiere: str, brand: str) -> int:
    if filiere not in VALID_FILIERES:
        print(f"[FAIL] Filiere invalide '{filiere}'. Attendu : {sorted(VALID_FILIERES)}", file=sys.stderr)
        return 1

    project_dir.mkdir(parents=True, exist_ok=True)
    for d in REQUIRED_DIRS:
        (project_dir / d).mkdir(parents=True, exist_ok=True)

    gates_data = {
        "schema_version": "2.1.0",
        "project_ref": project_ref,
        "organization_id": org_id,
        "source_brand": brand,
        "filiere_code": filiere,
        "gates": {
            "gate_1_structure_approved": False,
            "gate_1_approved_by": None,
            "gate_1_approved_at_utc": None,
            "gate_2_qa_probe_passed": False,
            "gate_3_client_feedback_rounds_used": 0,
            "gate_3_max_feedback_rounds": 2,
            "gate_4_bat_or_pv_sealed": False,
        },
        "storage_pointers": {
            "notebooklm_notebook_id": None,
            "gdrive_sources_folder_id": None,
            "cloudflare_r2_prefix": f"tenants/{org_id}/projects/{project_ref}",
        },
    }
    gates_path = project_dir / "PROJECT_GATES.json"
    if not gates_path.exists():
        gates_path.write_text(json.dumps(gates_data, indent=2, ensure_ascii=False), encoding="utf-8")

    licenses_data = {
        "schema_version": "2.1.0",
        "project_ref": project_ref,
        "ip_compliance": {
            "is_official_logo": filiere == "1_IDENTITE_VISUELLE",
            "vector_original_oapi_compliant": True,
            "ai_bitmap_used_only_for_moodboard_or_mockup": True,
            "contains_human_subjects_ong_terrain": False,
            "image_rights_release_signed": True,
            "contains_audio_or_video_music": False,
            "music_royalty_free_verified": True,
        },
        "fonts": [],
        "assets": [],
    }
    lic_path = project_dir / "01_SOURCES" / "ASSET_LICENSES.json"
    if not lic_path.exists():
        lic_path.write_text(json.dumps(licenses_data, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"[PASS] Dossier Stage-Gate initialise : {project_dir} ({filiere})")
    return 0


def check_gate1(project_dir: Path) -> int:
    gates_path = project_dir / "PROJECT_GATES.json"
    if not gates_path.exists():
        print(f"[FAIL] PROJECT_GATES.json manquant dans {project_dir}", file=sys.stderr)
        return 1
    data = json.loads(gates_path.read_text(encoding="utf-8"))
    if not data.get("gates", {}).get("gate_1_structure_approved", False):
        print("[FAIL] STOP GATE 1 BLOQUANT : structure/plan/piste non approuve (gate_1_structure_approved=false).", file=sys.stderr)
        return 1
    print(f"[PASS] Stop Gate 1 valide pour {data.get('project_ref')}.")
    return 0


def verify_close(project_dir: Path, max_digital_kb: int = 500, doc_code: str = "LIV-01") -> int:
    errors = []
    gates_path = project_dir / "PROJECT_GATES.json"
    if not gates_path.exists():
        print(f"[FAIL] PROJECT_GATES.json manquant dans {project_dir}", file=sys.stderr)
        return 1

    gates_doc = json.loads(gates_path.read_text(encoding="utf-8"))
    gates = gates_doc.get("gates", {})
    if not gates.get("gate_1_structure_approved", False):
        errors.append("gate_1_structure_approved est false (production lancee sans validation amont)")
    if gates.get("gate_3_client_feedback_rounds_used", 0) > gates.get("gate_3_max_feedback_rounds", 2):
        errors.append("Depassement du plafond de tours d'affinage sans avenant valide")

    for d in REQUIRED_DIRS:
        if not (project_dir / d).is_dir():
            errors.append(f"Sous-dossier normalise manquant : {d}")

    lic_path = project_dir / "01_SOURCES" / "ASSET_LICENSES.json"
    if not lic_path.exists():
        errors.append("01_SOURCES/ASSET_LICENSES.json manquant")
    else:
        lic = json.loads(lic_path.read_text(encoding="utf-8")).get("ip_compliance", {})
        if lic.get("is_official_logo") and not lic.get("vector_original_oapi_compliant"):
            errors.append("Non-conformite OAPI : un logotype officiel exige un trace vectoriel original")
        if lic.get("contains_human_subjects_ong_terrain") and not lic.get("image_rights_release_signed"):
            errors.append("Droit a l'image manquant sur un livrable comportant des personnes photographiees")
        if lic.get("contains_audio_or_video_music") and not lic.get("music_royalty_free_verified"):
            errors.append("Licence musicale non verifiee (risque de blocage YouTube/TikTok)")

    digital_dir = project_dir / "03_EXPORT_DIGITAL"
    if digital_dir.is_dir():
        for f in digital_dir.rglob("*"):
            if f.is_file() and f.suffix.lower() in WEB_IMAGE_EXTS:
                size_kb = f.stat().st_size / 1024.0
                if size_kb > max_digital_kb:
                    errors.append(f"Image digitale trop lourde : {f.name} ({size_kb:.1f} Ko > {max_digital_kb} Ko)")

    if errors:
        for e in errors:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1

    org_id = gates_doc.get("organization_id", "org_projet_x")
    project_ref = gates_doc.get("project_ref", "PRJ-X")
    r2_prefix = f"tenants/{org_id}/projects/{project_ref}/{doc_code}"
    bundle_entries = {}
    folder_map = {
        "01_SOURCES": "01_sources",
        "02_EXPORT_PRINT": "02_print",
        "03_EXPORT_DIGITAL": "03_digital",
        "04_VALIDATION_BAT_PV": "04_validation",
    }
    for local_d, r2_sub in folder_map.items():
        items = []
        for f in sorted((project_dir / local_d).rglob("*")):
            if f.is_file() and f.name != "R2_VAULT_MANIFEST.json":
                digest = sha256_short(f)
                r2_key = f"{r2_prefix}/{r2_sub}/{f.stem}_{digest}{f.suffix.lower()}"
                items.append({"file": f.name, "bytes": f.stat().st_size, "r2_object_key": r2_key})
        bundle_entries[local_d] = items

    manifest = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "organization_id": org_id,
        "project_ref": project_ref,
        "doc_code": doc_code,
        "r2_bundle_prefix": r2_prefix,
        "vault_ttl_seconds": 900,
        "outputs": bundle_entries,
    }
    manifest_path = project_dir / "04_VALIDATION_BAT_PV" / "R2_VAULT_MANIFEST.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[PASS] Cloture 4 sorties validee et manifeste R2/Vault genere : {manifest_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Stage-Gate & 4-Outputs deterministic controller")
    parser.add_argument("--project-dir", required=True, help="Chemin du dossier projet")
    parser.add_argument("--action", required=True, choices=["init", "check-gate1", "verify-close"])
    parser.add_argument("--project-ref", default="PRJ-X-001")
    parser.add_argument("--org-id", default="org_projet_x")
    parser.add_argument("--brand", default="marque_mere")
    parser.add_argument("--filiere", default="1_IDENTITE_VISUELLE")
    parser.add_argument("--doc-code", default="LIV-01")
    parser.add_argument("--max-digital-kb", type=int, default=500)
    args = parser.parse_args()

    pdir = Path(args.project_dir)
    if args.action == "init":
        return init_project(pdir, args.project_ref, args.org_id, args.filiere, args.brand)
    if args.action == "check-gate1":
        return check_gate1(pdir)
    return verify_close(pdir, args.max_digital_kb, args.doc_code)


if __name__ == "__main__":
    sys.exit(main())
