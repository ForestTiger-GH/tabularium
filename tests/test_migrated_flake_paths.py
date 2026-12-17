"""Current and historical source addresses, independent of the working directory."""
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from corpus_paths import require_layout
from migrated_flake_paths import current_csv_path, current_ifrs_path


class EconomicRoutes(unittest.TestCase):
    def test_two_generations_and_current_paths(self):
        for old, prior, current, name in (
            ("bank-of-russia/credit-institution-structural-units",
             "banking/service-network/bank-regional-offices", "cbr/service-network", "2026-12-01_OFFICES.csv"),
            ("bank-of-russia/credit-institution-structural-units",
             "banking/service-network/territorial-offices", "cbr/service-network", "2026-12-01_OFFICES-REG.csv"),
            ("federal-tax-service/legal-entity-registration",
             "organizations/legal-entity-population", "fns/1yur", "2026-11-01_1-YUR.csv"),
            ("federal-tax-service/sme-registry-statistics",
             "organizations/sme-register-population", "fns/sme", "2016-08-01_SME-REG.csv"),
        ):
            suffix = f"/{name[:4]}/{name}"
            expected = f"data/records/russia/authorities/{current}{suffix}"
            for original in ("scrolls/russia/authorities/" + old, "flakes/" + prior):
                with self.subTest(path=original):
                    self.assertEqual(current_csv_path(original + suffix), expected)
                    self.assertEqual(current_csv_path(Path(expected)), expected)
                    self.assertTrue((ROOT / expected).is_file())

    def test_unrelated_paths_do_not_rewrite(self):
        for path in ("scrolls/russia/authorities/rosstat/README.md",
                     "scrolls/russia/authorities/bank-of-russia/credit-institution-structural-units/README.md",
                     "scrolls/russia/authorities/federal-tax-service/legal-entity-registration-extra/2015/a.csv"):
            self.assertEqual(current_csv_path(path), path)

    def test_inconsistent_dates_and_series_fail(self):
        for tail in ("2026/2025-11-01_1-YUR.csv", "2026/2026-02-31_1-YUR.csv",
                     "2026/2026-11-10_SME-REG.csv", "2026/2026-11-02_1-YUR.csv"):
            with self.assertRaises(ValueError):
                current_csv_path("flakes/organizations/legal-entity-population/" + tail)

    def test_no_path_escape(self):
        for unsafe in ("../data/x", "/data/x", "a/../b", "C:/file", "a\\b", "//host/directory"):
            for resolve in (current_ifrs_path, current_csv_path):
                with self.assertRaises(ValueError):
                    resolve(unsafe)

    def test_ifrs_report_and_supplement(self):
        family = "russia/corporate-disclosures/financial-reporting/ifrs"
        for old, new in (
            (f"scrolls/{family}/2026/СБЕР_2026М9_МСФО.md",
             f"data/readables/{family}/2026/СБЕР_2026М9_МСФО.md"),
            ("flakes/ifrs/2026М09/2026М09_СБЕР_B.csv",
             f"data/records/{family}/2026/2026М09/2026М09_СБЕР_B.csv"),
        ):
            self.assertEqual(current_ifrs_path(old), new)
            self.assertEqual(current_ifrs_path(new), new)
            self.assertTrue((ROOT / new).is_file())
        with self.assertRaises(ValueError):
            current_ifrs_path("flakes/ifrs/2026М09/2026М06_СБЕР.csv")

    def test_layout_guard(self):
        require_layout(ROOT)
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            with self.assertRaises(ValueError):
                require_layout(root)
            for role in ("originals", "readables", "records", "_registry", "wiki"):
                (root / "data" / role).mkdir(parents=True)
            (root / "data/README.md").touch()
            require_layout(root)
            (root / "flakes").mkdir()
            with self.assertRaises(ValueError):
                require_layout(root)


if __name__ == "__main__":
    unittest.main()
