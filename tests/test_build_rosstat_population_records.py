"""Filesystem behavior of the offline population builder, without optional SDK imports."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_rosstat_population_records as builder


class PopulationPublication(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.stage = self.root / "stage"
        self.stage.mkdir()
        self.folder = self.root / builder.RECORDS / builder.COLLECTION
        self.files = {"regions": b"subjects\n", "municipalities": b"details\n"}

    def test_flat_channels_and_repeat(self):
        for kind in ("bulletin", "operational"):
            builder.check_or_stage(self.root, self.stage, "2024", kind, self.files)
        self.assertFalse(self.folder.exists())
        builder.publish(self.root, self.stage)
        self.assertEqual({p.name for p in self.folder.glob("*.csv")}, {
            "2024-01-01_POPULATION.csv", "2024-01-01_POPULATION-MUN.csv",
            "2024-01-01_POPULATION-OP.csv", "2024-01-01_POPULATION-MUN-OP.csv",
        })
        self.assertFalse(any(p.is_dir() for p in self.folder.iterdir()))
        self.assertEqual(builder.check_or_stage(self.root, None, "2024", "bulletin", self.files),
                         "unchanged")
        self.stage.mkdir()
        builder.check_or_stage(self.root, self.stage, "2012", "bulletin", self.files)
        builder.publish(self.root, self.stage)
        self.assertEqual(len(list(self.folder.glob("*.csv"))), 6)

    def test_dry_run_and_conflict(self):
        self.assertEqual(builder.check_or_stage(self.root, None, "2025", "operational", self.files),
                         "would create")
        self.assertFalse(self.folder.exists())
        self.folder.mkdir(parents=True)
        existing = self.folder / "2025-01-01_POPULATION-OP.csv"
        existing.write_bytes(self.files["regions"])
        with self.assertRaises(ValueError):
            builder.check_or_stage(self.root, self.stage, "2025", "operational", self.files)
        other = self.folder / "2025-01-01_POPULATION-MUN-OP.csv"
        other.write_bytes(b"prior")
        with self.assertRaises(ValueError):
            builder.check_or_stage(self.root, self.stage, "2025", "operational", self.files)
        self.assertEqual(other.read_bytes(), b"prior")
        self.assertFalse(list(self.stage.iterdir()))

    def test_collision_during_publish_rolls_back(self):
        self.folder.mkdir(parents=True)
        builder.check_or_stage(self.root, self.stage, "2020", "bulletin", self.files)
        conflict = self.folder / "2020-01-01_POPULATION.csv"
        conflict.write_bytes(b"concurrent")
        with self.assertRaises(FileExistsError):
            builder.publish(self.root, self.stage)
        self.assertEqual(conflict.read_bytes(), b"concurrent")
        self.assertFalse((self.folder / "2020-01-01_POPULATION-MUN.csv").exists())
