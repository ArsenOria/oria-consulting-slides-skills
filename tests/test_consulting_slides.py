import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "skills/consulting-slide-audit/scripts/audit_slides.py"
BRIEF = ROOT / "skills/consulting-redesign-brief/scripts/build_brief.py"


def load_module(script):
    spec = importlib.util.spec_from_file_location(script.stem, script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fixture(name):
    return json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))


audit = load_module(AUDIT)
brief = load_module(BRIEF)


class ConsultingSlidesTests(unittest.TestCase):
    def assert_example(self, script, source, expected):
        result = subprocess.run(
            [sys.executable, str(script), str(ROOT / "examples" / source)],
            check=True, capture_output=True, text=True, encoding="utf-8",
        )
        self.assertEqual(result.stdout, (ROOT / "examples" / expected).read_text(encoding="utf-8"))
        self.assertEqual(result.stderr, "")

    def test_audit_example_matches_cli(self):
        self.assert_example(AUDIT, "deck-inventory.json", "slide-audit.md")

    def test_brief_example_matches_cli(self):
        self.assert_example(BRIEF, "redesign-request.json", "redesign-brief.md")

    def test_audit_rejects_bad_box_types_and_lengths(self):
        for box in ([True, 0.2, 0.3, 0.4], [0.2, 0.3, 0.4], [0.1, 0.2, 0, 0.4],
                    [0.1, 0.2, 0.3, float("nan")]):
            with self.subTest(box=box):
                inventory = fixture("deck-inventory.json")
                inventory["slides"][1]["elements"][1]["box"] = box
                with self.assertRaisesRegex(ValueError, "box"):
                    audit.audit(inventory)

    def test_audit_rejects_duplicate_element_ids(self):
        inventory = fixture("deck-inventory.json")
        elements = inventory["slides"][1]["elements"]
        elements[1]["id"] = elements[0]["id"]
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            audit.audit(inventory)

    def test_audit_escapes_slide_markup(self):
        inventory = fixture("deck-inventory.json")
        inventory["slides"][0]["title"] = "Agenda | <Draft> *v2*"
        report = audit.render(audit.audit(inventory))
        self.assertIn(r"Agenda \| \<Draft\> \*v2\*", report)

    def test_titles_are_checked_by_slide_kind(self):
        inventory = fixture("deck-inventory.json")
        inventory["slides"][0]["title"] = "Agenda"
        inventory["slides"][1]["title"] = " Agenda: "
        _, results = audit.audit(inventory)
        self.assertEqual(results[0][2], [])
        self.assertEqual(results[1][2][0][0], "Topic title")

    def test_geometry_cutoffs_and_intentional_background(self):
        elements = [
            ("background", "decoration", (-0.01, 0, 1, 1), None),
            ("first", "text", (0.03, 0.03, 0.25, 0.25), 12),
            ("second", "chart", (0.23, 0.03, 0.25, 0.25), None),
        ]
        findings = audit.layout_findings(elements)
        self.assertEqual([finding[0] for finding in findings], ["Content overlap"])
        self.assertIn("20% of the smaller box", findings[0][1])

    def test_brief_rejects_unknown_title_evidence(self):
        request = fixture("redesign-request.json")
        request["slide"]["title_evidence_ids"].append("national-impact")
        with self.assertRaisesRegex(ValueError, "unknown evidence 'national-impact'"):
            brief.build_brief(request)

    def test_brief_rejects_unknown_source(self):
        request = fixture("redesign-request.json")
        request["evidence"][0]["source_id"] = "unlisted-file"
        with self.assertRaisesRegex(ValueError, "unknown source 'unlisted-file'"):
            brief.build_brief(request)

    def test_brief_rejects_duplicate_source_and_empty_evidence(self):
        request = fixture("redesign-request.json")
        request["sources"].extend(request["sources"])
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            brief.build_brief(request)
        request = fixture("redesign-request.json")
        request["evidence"] = []
        with self.assertRaisesRegex(ValueError, "nonempty array"):
            brief.build_brief(request)

    def test_invalid_unicode_reports_error_on_stderr(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "broken.json"
            input_path.write_bytes(b"\xff")
            for script in (AUDIT, BRIEF):
                with self.subTest(script=script.name):
                    result = subprocess.run([sys.executable, str(script), str(input_path)],
                                            capture_output=True, text=True)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, "")
                    self.assertIn("error:", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
