"""Offline checks for the registry's source routes and publication boundary."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
SCRIPT = "generate_corporate_disclosures_registry.py"


class CorporateDisclosuresRegistry(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        scripts = self.root / "scripts"
        scripts.mkdir()
        for name in (SCRIPT, "corpus_paths.py"):
            shutil.copyfile(REPO / "scripts" / name, scripts / name)
        self.output = self.root / "data/_registry/corporate-disclosures.md"
        self.ru = self.root / "data/readables/russia/corporate-disclosures"
        self.world = self.root / "data/readables/world/corporate-disclosures"
        for path in (
            self.ru / "financial-reporting/ifrs/2025/БАНК_2025М12_МСФО.md",
            self.ru / "financial-reporting/ifrs/2026/БАНК_2026М3_МСФО.md",
            self.ru / "financial-reporting/ras/БАНК_2026М3_РСБУ.md",
            self.ru / "financial-reporting/ras-banks/form-0409101/bridge.md",
            self.ru / "annual-reports/БАНК_2025М12_ГОДОВОЙ.md",
            self.ru / "issuer-reports/БАНК_2025М12_ЭМИТЕНТ.html",
            self.ru / "strategies/README.md",
            self.world / "financial-reporting/2026/US_BANK_2026-03-31_10-Q.html",
            self.world / "annual-reports/README.md",
            self.world / "strategies/README.md",
        ):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("fixture", encoding="utf-8")

    def invoke(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-B", str(self.root / "scripts" / SCRIPT), *args],
            cwd=self.root / "scripts",
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return result

    def test_links_resolve_from_registry_and_rebuild_is_stable(self):
        self.invoke()
        content = self.output.read_text(encoding="utf-8")
        self.assertEqual(content.count("## "), 4)
        self.assertIn("БАНК_2026М3_МСФО.md", content)
        self.assertNotIn("БАНК_2025М12_МСФО.md", content)
        self.assertNotIn("bridge.md", content)
        links = re.findall(r"\]\(([^)]+)\)", content)
        self.assertEqual(len(links), 5)
        for link in links:
            self.assertTrue(link.startswith("../readables/"))
            self.assertTrue((self.output.parent / link).is_file())
        self.invoke("--check")
        self.invoke()
        self.assertEqual(self.output.read_bytes(), content.encode("utf-8"))

    def test_missing_source_stops_before_writing(self):
        (self.world / "strategies").rename(self.world / "missing")
        self.assertIn(b"Missing or redirected", self.invoke(success=False).stderr)
        self.assertFalse(self.output.exists())

    def test_empty_family_preserves_previous_registry(self):
        self.invoke()
        data = self.output.read_bytes()
        (self.ru / "financial-reporting/ras/БАНК_2026М3_РСБУ.md").rename(
            self.ru / "financial-reporting/ras/README.md"
        )
        self.assertIn(b"Empty or missing", self.invoke(success=False).stderr)
        self.assertEqual(self.output.read_bytes(), data)

    def test_workflow_stages_only_the_generated_registry(self):
        flow = (REPO / ".github/workflows/update-corporate-disclosures-registry.yml").read_text(
            encoding="utf-8"
        )
        self.assertIn("REGISTRY_PATH: " + self.output.relative_to(self.root).as_posix(), flow)
        self.assertIn('git add -- "$REGISTRY_PATH"', flow)
        self.assertIn('git diff --cached --quiet -- "$REGISTRY_PATH"', flow)
