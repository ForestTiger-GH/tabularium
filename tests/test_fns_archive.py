"""Offline publication archive tests using disposable FNS records."""
from datetime import date
from hashlib import sha256
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import capture_fns_sme as source
import fns_archive as archive
import migrate_fns_1yur_canonical as migration


class ArchiveChecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        for directory in ("_registry", "originals", "readables", "records", "wiki"):
            (self.root / "data" / directory).mkdir(parents=True)
        (self.root / "data/README.md").touch()
        self.path = self.root / source.file_for(date(2026, 11, 10))
        self.path.parent.mkdir(parents=True)
        rows = {f"{i:02}": (f"{i:02}", f"Region {i}", "10", "2", "1", "0", "7", "0", "0")
                for i in range(1, 90)}
        self.data = source.write_csv(rows)
        self.event = {
            "type": "PUBLISHED_UPDATED",
            "reference_date": "2026-11-10",
            "csv_path": "flakes/organizations/sme-register-population/2026/2026-11-10_SME-REG.csv",
            "csv_sha256": sha256(self.data).hexdigest(),
        }

    def check_archive(self, *events):
        return archive.verify_archive(self.root, source, events)

    def test_current_csv_uses_last_event_without_rewriting_history(self):
        self.path.write_bytes(self.data)
        first = dict(self.event, type="BASELINE_IMPORTED", csv_sha256="a"*64,
                     csv_path="scrolls/russia/authorities/federal-tax-service/"
                              "sme-registry-statistics/2026/2026-11-10_SME-REG.csv")
        self.assertEqual(self.check_archive(first, self.event, {"type": "NOTIFIED"}), 1)
        self.assertTrue(first["csv_path"].startswith("scrolls/"))
        self.assertTrue(self.event["csv_path"].startswith("flakes/"))
        self.assertEqual(self.path.read_bytes(), self.data)

    def test_empty_missing_extra_or_unjournaled_records_fail(self):
        with self.assertRaisesRegex(ValueError, "EMPTY_FNS_COLLECTION"):
            self.check_archive(self.event)
        self.path.write_bytes(self.data)
        next_path = source.file_for(date(2026, 12, 10))
        next_event = dict(self.event, reference_date="2026-12-10", csv_path=next_path.as_posix())
        with self.assertRaisesRegex(ValueError, "FNS_MEMBERSHIP_MISMATCH"):
            self.check_archive(self.event, next_event)
        with self.assertRaisesRegex(ValueError, "FNS_MEMBERSHIP_MISMATCH"):
            self.check_archive()
        (self.root / next_path).write_bytes(self.data)
        with self.assertRaisesRegex(ValueError, "FNS_MEMBERSHIP_MISMATCH"):
            self.check_archive(self.event)

    def test_hash_and_date_must_agree_with_publication(self):
        self.path.write_bytes(self.data)
        with self.assertRaisesRegex(ValueError, "FNS_EVENT_HASH_MISMATCH"):
            self.check_archive(dict(self.event, csv_sha256="b"*64))
        with self.assertRaisesRegex(ValueError, "FNS_EVENT_PATH_MISMATCH"):
            self.check_archive(dict(self.event, reference_date="2026-10-10"))

    def test_redirected_record_rejected(self):
        other = self.root / "other"
        other.write_bytes(self.data)
        self.path.symlink_to(other)
        with self.assertRaisesRegex(ValueError, "INVALID_FNS_RECORD_PATH"):
            self.check_archive(self.event)

    def test_publication_requires_own_journal_and_current_paths(self):
        current = self.path.relative_to(self.root).as_posix()
        journal = "events.jsonl"
        self.assertTrue(archive.publication_paths_valid([journal, current], source, journal))
        self.assertFalse(archive.publication_paths_valid([current], source, journal))
        for name in (self.event["csv_path"], current.replace("sme/", "1yur/"),
                     current.replace("sme/", "sme/other/"), current.replace("2026/", "2025/")):
            with self.subTest(path=name):
                self.assertFalse(archive.publication_paths_valid([journal, name], source, journal))


class SnapshotChecks(unittest.TestCase):
    def test_dated_qa_scope_excludes_new_publications(self):
        dates = sorted(item["reference_date"] for item, _, _ in migration.snapshot_entries())
        self.assertEqual(len(dates), 178)
        self.assertEqual((dates[0], dates[-1]), ("2012-01-01", "2026-11-01"))
        self.assertNotIn("2015-07-01", dates)

    def test_historical_qa_rejects_revised_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "record.csv"
            path.write_bytes(b"revision")
            item = {"reference_date": "2020-01-01", "canonical_csv_sha256": "c"*64}
            with patch.object(migration, "snapshot_entries", return_value=[(item, path, {})]):
                with self.assertRaisesRegex(migration.MigrationError, "HISTORICAL_SNAPSHOT_REQUIRED"):
                    migration.snapshot_files()


if __name__ == "__main__":
    unittest.main()
