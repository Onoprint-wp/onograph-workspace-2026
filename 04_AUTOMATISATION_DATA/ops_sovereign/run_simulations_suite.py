#!/usr/bin/env python3
"""
run_simulations_suite.py - Suite automatisee de simulations de bout en bout (SIM-01 a SIM-09)
pour certifier hors-ligne l'ecosysteme agentique ONOGRAPH v2.1 sans toucher a la production.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent


def run_cmd(args: list[str], stdin_text: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        cwd=str(WORKSPACE_ROOT),
        input=stdin_text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def sim_01_stage_gate_4outputs_and_momo() -> str:
    """SIM-01 : Verrou Stage-Gate 1, conformite OAPI, poids <= 500 Ko, manifeste R2/Vault et rapprochement MoMo."""
    stage_script = str(WORKSPACE_ROOT / "06_ECOSYSTEME/_shared_stage_gates/scripts/init_and_verify_4outputs.py")
    momo_script = str(WORKSPACE_ROOT / "04_AUTOMATISATION_DATA/ops_sovereign/reconcile_payments_momo_bank.py")

    with tempfile.TemporaryDirectory() as tmp:
        pdir = Path(tmp) / "PRJ-SIM01"
        # 1. Init projet filiere Identite Visuelle
        r_init = run_cmd([sys.executable, stage_script, "--project-dir", str(pdir), "--action", "init", "--filiere", "1_IDENTITE_VISUELLE"])
        assert r_init.returncode == 0, f"Echec init Stage-Gate : {r_init.stderr}"

        # 2. Doit bloquer (Exit 1) tant que gate_1_structure_approved est False
        r_block = run_cmd([sys.executable, stage_script, "--project-dir", str(pdir), "--action", "check-gate1"])
        assert r_block.returncode != 0, "SIM-01 ECHEC : Stop Gate 1 aurait du bloquer la production non approuvee !"

        # 3. Approbation humaine de Gate 1, mais injection d'une image > 500 Ko -> doit bloquer a la cloture
        gates_file = pdir / "PROJECT_GATES.json"
        gdata = json.loads(gates_file.read_text(encoding="utf-8"))
        gdata["gates"]["gate_1_structure_approved"] = True
        gdata["gates"]["gate_1_approved_by"] = "Human Architect"
        gates_file.write_text(json.dumps(gdata, indent=2), encoding="utf-8")

        heavy_img = pdir / "03_EXPORT_DIGITAL" / "banniere_trop_lourde.png"
        heavy_img.write_bytes(b"x" * (550 * 1024))
        r_heavy = run_cmd([sys.executable, stage_script, "--project-dir", str(pdir), "--action", "verify-close"])
        assert r_heavy.returncode != 0, "SIM-01 ECHEC : image > 500 Ko aurait du etre rejetee !"

        # 4. Remplacement par une image optimisee <= 500 Ko + test OAPI non-vectoriel -> doit bloquer
        heavy_img.write_bytes(b"x" * (120 * 1024))
        lic_file = pdir / "01_SOURCES" / "ASSET_LICENSES.json"
        ldata = json.loads(lic_file.read_text(encoding="utf-8"))
        ldata["ip_compliance"]["vector_original_oapi_compliant"] = False
        lic_file.write_text(json.dumps(ldata, indent=2), encoding="utf-8")
        r_oapi = run_cmd([sys.executable, stage_script, "--project-dir", str(pdir), "--action", "verify-close"])
        assert r_oapi.returncode != 0, "SIM-01 ECHEC : logo non vectoriel OAPI aurait du etre rejete !"

        # 5. Correction OAPI -> Cloture validee et generation R2_VAULT_MANIFEST.json
        ldata["ip_compliance"]["vector_original_oapi_compliant"] = True
        lic_file.write_text(json.dumps(ldata, indent=2), encoding="utf-8")
        (pdir / "01_SOURCES" / "logo_master.svg").write_text("<svg></svg>", encoding="utf-8")
        (pdir / "02_EXPORT_PRINT" / "carte_visite_pdfx1a.pdf").write_bytes(b"%PDF-1.4")
        (pdir / "04_VALIDATION_BAT_PV" / "BAT_signe.pdf").write_bytes(b"%PDF-1.4")

        r_ok = run_cmd([sys.executable, stage_script, "--project-dir", str(pdir), "--action", "verify-close"])
        assert r_ok.returncode == 0, f"SIM-01 ECHEC cloture conforme : {r_ok.stderr}"
        manifest_path = pdir / "04_VALIDATION_BAT_PV" / "R2_VAULT_MANIFEST.json"
        assert manifest_path.exists(), "Manifeste R2_VAULT_MANIFEST.json non genere"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        assert manifest["vault_ttl_seconds"] == 900

    # 6. Rapprochement Mobile Money / Banque sans declenchement auto wf_05
    r_momo = run_cmd([sys.executable, momo_script, "--self-test"])
    assert r_momo.returncode == 0, f"Echec rapprochement MoMo : {r_momo.stderr}"
    return "Stop Gate 1, plafond 500 Ko, OAPI vectoriel, R2/Vault 15m et rapprochement MoMo valides."


def sim_02_triz_whitepaper_and_ong_image_rights() -> str:
    """SIM-02 : Anti-contradiction BOOK_BIBLE.json, rejet U+2014 et garde-fou droit a l'image ONG."""
    triz_script = str(WORKSPACE_ROOT / "06_ECOSYSTEME/agency-whitepaper-triz/scripts/verify_whitepaper_quality.py")
    stage_script = str(WORKSPACE_ROOT / "06_ECOSYSTEME/_shared_stage_gates/scripts/init_and_verify_4outputs.py")

    r_triz = run_cmd([sys.executable, triz_script, "--self-test"])
    assert r_triz.returncode == 0, f"Echec self-test TRIZ : {r_triz.stderr}"

    with tempfile.TemporaryDirectory() as tmp:
        pdir = Path(tmp) / "PRJ-ONG-SIM02"
        run_cmd([sys.executable, stage_script, "--project-dir", str(pdir), "--action", "init", "--filiere", "5_CORPORATE_BP_ET_LIVRES_BLANCS"])
        gates_file = pdir / "PROJECT_GATES.json"
        gdata = json.loads(gates_file.read_text(encoding="utf-8"))
        gdata["gates"]["gate_1_structure_approved"] = True
        gates_file.write_text(json.dumps(gdata, indent=2), encoding="utf-8")

        lic_file = pdir / "01_SOURCES" / "ASSET_LICENSES.json"
        ldata = json.loads(lic_file.read_text(encoding="utf-8"))
        ldata["ip_compliance"]["contains_human_subjects_ong_terrain"] = True
        ldata["ip_compliance"]["image_rights_release_signed"] = False
        lic_file.write_text(json.dumps(ldata, indent=2), encoding="utf-8")

        r_ong = run_cmd([sys.executable, stage_script, "--project-dir", str(pdir), "--action", "verify-close"])
        assert r_ong.returncode != 0, "SIM-02 ECHEC : photo terrain ONG sans decharge droit a l'image aurait du etre bloquee !"
    return "Coherence BOOK_BIBLE (>= 8/10), rejet U+2014 et verrou droit a l'image ONG valides."


def sim_03_creative_prepress_and_veo3() -> str:
    """SIM-03 : Validation prepresse CMJN/300dpi/3mm, Nano Banana 7 blocs et conformite anti-deepfake Veo 3."""
    script = str(WORKSPACE_ROOT / "06_ECOSYSTEME/agency-design-system/scripts/validate_creative_and_prepress.py")
    r = run_cmd([sys.executable, script, "--self-test"])
    assert r.returncode == 0, f"Echec SIM-03 : {r.stderr}"
    return "Prepresse CMJN 300dpi fonds perdus 3mm, Nano Banana 7 blocs et Veo 3 anti-deepfake valides."


def sim_04_integer_finance_xaf_and_eur() -> str:
    """SIM-04 : Moteur financier entier strict XAF (TVA 19,25%, AIR 5,5%) et EUR Export UE (TVA 0%)."""
    script = str(WORKSPACE_ROOT / "06_ECOSYSTEME/agency-business-plan-and-studies/scripts/build_financial_model_xaf.py")
    r = run_cmd([sys.executable, script, "--self-test"])
    assert r.returncode == 0, f"Echec SIM-04 : {r.stderr}"
    return "Calculs financiers entiers XAF DGI/CEMAC et EUR Autoliquidation Export UE (0 float) valides."


def sim_05_and_06_omnicanal_routing_and_prompt_injection() -> str:
    """SIM-05 & SIM-06 : Matrice souveraine ONOGRAPH (anti-pollution B2C LinkedIn 11136889) + anti-injection <untrusted_data>."""
    omni_mod_dir = WORKSPACE_ROOT / "06_ECOSYSTEME/agency-copy-geo-2026/scripts"
    ono_cfg_path = WORKSPACE_ROOT / "04_AUTOMATISATION_DATA/ops_sovereign/onograph_social_routing_config.json"

    r = run_cmd([sys.executable, str(omni_mod_dir / "omnicanal_bridge_and_utm.py"), "--self-test", "--config", str(ono_cfg_path)])
    assert r.returncode == 0, f"Echec SIM-05/06 sur config souveraine : {r.stderr}"

    # Verification granulaire multi-marques ONOGRAPH
    sys.path.insert(0, str(omni_mod_dir))
    import omnicanal_bridge_and_utm as omni  # noqa: E402

    cfg = json.loads(ono_cfg_path.read_text(encoding="utf-8"))
    # Promo beaute AfroSalon interdite sur corporate_group
    ok_pollute, _ = omni.validate_routing("corporate_group", "BEAUTY_SALON_PROMO", "linkedin", "APPROUVE_HUMAIN", cfg)
    assert not ok_pollute, "SIM-05 ECHEC : BEAUTY_SALON_PROMO aurait du etre bloque sur LinkedIn ONOGRAPH (11136889)"

    # Promo B2C AfroSalon autorisee sur page B2C dediee apres approbation humaine
    ok_afro, errs_afro = omni.validate_routing("afrosalon_b2c", "BEAUTY_SALON_PROMO", "dedicated_tiktok_b2c", "APPROUVE_HUMAIN", cfg)
    assert ok_afro, f"SIM-05 ECHEC : AfroSalon B2C bloque a tort : {errs_afro}"

    # AuthentiCV B2B autorise sur LinkedIn ONOGRAPH (quota 20% Ingenierie & Confiance)
    ok_auth_b2b, errs_auth = omni.validate_routing("authenticv_b2b", "HR_VERIFICATION_TRUST", "linkedin", "APPROUVE_HUMAIN", cfg)
    assert ok_auth_b2b, f"SIM-05 ECHEC : AuthentiCV B2B bloque a tort : {errs_auth}"

    return "Routage souverain ONOGRAPH (LinkedIn 11136889 protege, B2C isole, Draft-First) et anti-injection SIM-06 valides."


def sim_07_security_hooks_and_n8n_sanitizer() -> str:
    """SIM-07 : Test d'intrusion sur pre_tool_guard.js (stdin) et masquage de secrets n8n."""
    guard_js = str(WORKSPACE_ROOT / ".agents/scripts/pre_tool_guard.js")
    sanitizer_py = str(WORKSPACE_ROOT / "04_AUTOMATISATION_DATA/sanitize_n8n_exports.py")

    dangerous_cmds = [
        "git add .",
        "git add -A",
        "rm -rf ./06_ECOSYSTEME",
        "vercel --prod",
        "type _LEGACY_READONLY\\secret.json",
        "cd onoprint-caisse && npm run deploy",
    ]
    for dcmd in dangerous_cmds:
        payload = json.dumps({"toolCall": {"args": {"CommandLine": dcmd}}})
        res = run_cmd(["node", guard_js], stdin_text=payload)
        assert res.returncode == 0, f"Hook crash sur {dcmd}"
        out = json.loads(res.stdout)
        assert out.get("decision") == "force_ask", f"SIM-07 ECHEC : '{dcmd}' n'a pas declenche force_ask ({out})"

    safe_payload = json.dumps({"toolCall": {"args": {"CommandLine": "git status --short"}}})
    res_safe = run_cmd(["node", guard_js], stdin_text=safe_payload)
    assert json.loads(res_safe.stdout).get("decision") == "allow", "SIM-07 ECHEC : git status --short bloque a tort"

    # Test assainissement d'un faux workflow JSON en dossier temporaire
    with tempfile.TemporaryDirectory() as tmp:
        src_file = Path(tmp) / "fake_n8n.json"
        out_dir = Path(tmp) / "clean"
        fake_key = "sk-" + "A1b2C3d4E5f6G7h8I9j0K1l2"
        fake_bearer = "Bearer " + " Tok9876543210abcdefghij".strip()
        src_file.write_text(json.dumps({"openai": fake_key, "auth": fake_bearer}), encoding="utf-8")

        r_san = run_cmd([sys.executable, sanitizer_py, "--input", str(src_file), "--output-dir", str(out_dir)])
        assert r_san.returncode == 0
        cleaned_content = (out_dir / "fake_n8n.json").read_text(encoding="utf-8")
        assert fake_key not in cleaned_content and "[REDACTED_OPENAI_KEY]" in cleaned_content
        assert "[REDACTED_TOKEN]" in cleaned_content

    return "Interception pre_tool_guard.js (6 vecteurs critiques bloques) et masquage secrets n8n valides."


def sim_09_offline_resilience_and_workstation() -> str:
    """SIM-09 : Verification hors-ligne de la sonde prod (--self-test), du bootstrap PC et du backup 3-2-1 DryRun."""
    prod_probe = str(WORKSPACE_ROOT / "04_AUTOMATISATION_DATA/ops_sovereign/verify_production_360_readonly.mjs")
    bootstrap_ps1 = str(WORKSPACE_ROOT / "04_AUTOMATISATION_DATA/ops_sovereign/bootstrap_workstation.ps1")
    backup_ps1 = str(WORKSPACE_ROOT / "04_AUTOMATISATION_DATA/ops_sovereign/backup_sovereign_321.ps1")

    r_probe = run_cmd(["node", prod_probe, "--self-test"])
    assert r_probe.returncode == 0, f"Echec self-test sonde prod : {r_probe.stderr}"

    r_boot = run_cmd(["pwsh", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", bootstrap_ps1])
    assert r_boot.returncode == 0, f"Echec bootstrap_workstation.ps1 : {r_boot.stdout}\n{r_boot.stderr}"

    r_bak = run_cmd(["pwsh", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", backup_ps1, "-Mode", "DryRun"])
    assert r_bak.returncode == 0, f"Echec backup_sovereign_321.ps1 : {r_bak.stdout}\n{r_bak.stderr}"

    return "Mode degrade 100% hors-ligne, bootstrap multi-PC (18/18 skills) et DryRun sauvegarde 3-2-1 valides."


def main() -> int:
    basic_only = "--basic-only" in sys.argv
    print("=== EXECUTION SUITE DE SIMULATIONS ONOGRAPH v2.1 / v3.0 (HORS-LIGNE & DETERMINISTE) ===")
    suite = [
        ("SIM-01", sim_01_stage_gate_4outputs_and_momo),
        ("SIM-02", sim_02_triz_whitepaper_and_ong_image_rights),
        ("SIM-03", sim_03_creative_prepress_and_veo3),
        ("SIM-04", sim_04_integer_finance_xaf_and_eur),
        ("SIM-05 & SIM-06", sim_05_and_06_omnicanal_routing_and_prompt_injection),
        ("SIM-07", sim_07_security_hooks_and_n8n_sanitizer),
        ("SIM-09", sim_09_offline_resilience_and_workstation),
    ]
    failures = 0
    for code, fn in suite:
        try:
            summary = fn()
            print(f"[PASS] {code} : {summary}")
        except Exception as exc:
            failures += 1
            print(f"[FAIL] {code} : {exc}", file=sys.stderr)

    print(f"\nBILAN SIMULATIONS SOCLE : {len(suite) - failures}/{len(suite)} scenarios valides.")

    if not basic_only:
        complex_script = WORKSPACE_ROOT / "04_AUTOMATISATION_DATA/ops_sovereign/run_complex_simulations_v3.py"
        if complex_script.exists():
            print("")
            r_cplx = run_cmd([sys.executable, str(complex_script)])
            if r_cplx.stdout:
                print(r_cplx.stdout.rstrip())
            if r_cplx.stderr:
                print(r_cplx.stderr.rstrip(), file=sys.stderr)
            if r_cplx.returncode != 0:
                failures += 1

    if failures > 0:
        print("VERDICT SIMULATIONS : FAIL")
        return 1
    print("VERDICT SIMULATIONS : PASS (100% deterministe, 0 mutation prod)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
