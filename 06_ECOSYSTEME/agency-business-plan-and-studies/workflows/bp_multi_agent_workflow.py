#!/usr/bin/env python3
"""
bp_multi_agent_workflow.py - Orchestration multi-agents Business Plan & Etudes de Marche
(6 Chapeaux de De Bono CEMAC + 3 Rounds + Verrou Stage-Gate 1 + Moteur Financier Entier XAF/EUR).
Compatible avec une execution locale deterministe ou une orchestration run_workflow.
"""
import json
import subprocess
import sys
from pathlib import Path

SIX_THINKING_HATS_CEMAC = [
    {"hat": "white", "focus": "Faits macroeconomiques verifiables, statistiques INS/BEAC/CEMAC, taille de marche TAM/SAM/SOM"},
    {"hat": "red", "focus": "Perception client, frictions d'adoption culturelle et psychologie d'achat locale"},
    {"hat": "black", "focus": "Risques reglementaires OHADA/OAPI, fiscalite DGI (TVA 19.25%, AIR 5.5%), ruptures logistiques/energie"},
    {"hat": "yellow", "focus": "Leviers de croissance, effets de reseau, partenariats institutionnels et scalabilite sous-regionale"},
    {"hat": "green", "focus": "Differenciation produit/service, canaux d'acquisition hybrides ( terrain + digital + Mobile Money)"},
    {"hat": "blue", "focus": "Synthese decisionnelle Go/No-Go, feuille de route en 4 phases et jalons financiers"},
]

MAX_RETRIES_PER_STAGE = 3


def init_bp_workspace(project_dir: Path, project_ref: str, currency: str = "XAF") -> dict:
    """Initialise le dossier d'etude et le registre d'etat multi-agents pour un Projet [X]."""
    state_path = project_dir / "01_SOURCES" / "BP_WORKFLOW_STATE.json"
    state_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema_version": "2.1.0",
        "project_ref": project_ref,
        "currency": currency,
        "max_retries_per_stage": MAX_RETRIES_PER_STAGE,
        "stages": [
            {"id": "S1_NOTEBOOKLM_SOURCING", "status": "PENDING", "retries": 0},
            {"id": "S2_DE_BONO_3_ROUNDS", "status": "PENDING", "retries": 0, "hats": SIX_THINKING_HATS_CEMAC},
            {"id": "S3_STOP_GATE_1_CLIENT_HYPOTHESES", "status": "LOCKED_AWAITING_HUMAN", "retries": 0},
            {"id": "S4_FINANCIAL_ENGINE_INTEGER", "status": "PENDING", "retries": 0},
            {"id": "S5_EDITORIAL_7_SECTIONS_AND_4_OUTPUTS", "status": "PENDING", "retries": 0},
        ],
    }
    state_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return {"state_path": str(state_path), "stages_count": len(payload["stages"])}


def check_gate1_unlocked(project_dir: Path) -> bool:
    """Interdit le lancement de la redaction finale tant que gate_1_structure_approved n'est pas True."""
    gates_file = project_dir / "PROJECT_GATES.json"
    if not gates_file.exists():
        return False
    data = json.loads(gates_file.read_text(encoding="utf-8"))
    g1 = data.get("gates", {}).get("gate_1_structure_approved", False)
    return g1 is True


def run_financial_engine_self_check() -> bool:
    script_path = Path(__file__).resolve().parent.parent / "scripts" / "build_financial_model_xaf.py"
    proc = subprocess.run([sys.executable, str(script_path), "--self-test"], capture_output=True, text=True)
    return proc.returncode == 0


if __name__ == "__main__":
    ok = run_financial_engine_self_check()
    if not ok:
        print("[FAIL] Echec de verification du moteur financier entier.")
        sys.exit(1)
    print("[PASS] Module bp_multi_agent_workflow pret (6 Chapeaux CEMAC + Stop-Gate 1 + Moteur Entier XAF/EUR).")
