import json
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from assess import assess
from scaffold import scaffold
from check_blueprint import check


class TestSkillScripts(unittest.TestCase):
    def test_route_a(self):
        payload = {
            "project": "Projet [A]",
            "profiles": ["A"],
            "risks": {
                k: 0
                for k in (
                    "business_impact",
                    "data_sensitivity",
                    "money_transactions",
                    "roles_tenants",
                    "external_integrations",
                    "offline_resilience",
                    "ai_autonomy",
                    "regulatory_exposure",
                )
            },
            "hard_stops": [],
        }
        r = assess(payload)
        self.assertEqual(r["recommended_route"], 1)
        self.assertTrue(r["score_complete"])

    def test_floor_c(self):
        p = {"profiles": ["C"], "risks": {}, "hard_stops": []}
        r = assess(p)
        self.assertEqual(r["recommended_route"], 3)
        self.assertFalse(r["score_complete"])

    def test_hardstop(self):
        p = {
            "profiles": ["A"],
            "risks": {
                k: 0
                for k in (
                    "business_impact",
                    "data_sensitivity",
                    "money_transactions",
                    "roles_tenants",
                    "external_integrations",
                    "offline_resilience",
                    "ai_autonomy",
                    "regulatory_exposure",
                )
            },
            "hard_stops": ["Inter-tenant data leak"],
        }
        self.assertEqual(assess(p)["recommended_route"], 3)

    def test_scaffold_and_check(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "blueprint"
            files = scaffold("Projet-test", ["B", "E"], out)
            self.assertGreater(len(files), 4)
            r = check(out)
            self.assertTrue(r["structurally_complete"])
            self.assertEqual(
                json.loads((out / "project_assessment.json").read_text(encoding="utf-8"))["profiles"],
                ["B", "E"],
            )

    def test_scaffold_sop00_subpath_and_root_check(self):
        with tempfile.TemporaryDirectory() as d:
            project_root = Path(d) / "mon-projet-x"
            udpf_dir = project_root / "01_CADRAGE_ET_STACK" / "udpf"
            (project_root / "00_BRIEF_ET_INTRANTS").mkdir(parents=True, exist_ok=True)
            scaffold("Projet [X]", ["C", "D"], udpf_dir)
            r = check(project_root)
            self.assertTrue(r["structurally_complete"])
            for md_file in udpf_dir.glob("*.md"):
                txt = md_file.read_text(encoding="utf-8")
                self.assertNotIn("\u2014", txt)
                self.assertNotIn("\u2013", txt)

    def test_bad_score(self):
        with self.assertRaises(ValueError):
            assess({"profiles": ["B"], "risks": {"business_impact": 5}, "hard_stops": []})


if __name__ == "__main__":
    unittest.main()
