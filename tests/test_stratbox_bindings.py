"""Offline checks for the pinned Stratbox checkout and the local corpus adapters."""
from datetime import date
from importlib.util import find_spec
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))


@unittest.skipUnless(find_spec('stratbox'), 'Supply the pinned Stratbox source on PYTHONPATH.')
class StratboxBindings(unittest.TestCase):
    def test_resolve_record_sources_and_population_extraction(self):
        import build_rosstat_population_records as population
        import economic_records_stratbox as sources
        from stratbox.actions.catalog import standard_action_catalog

        self.assertTrue(sources.BANK)
        self.assertTrue(sources.BUDGET)
        self.assertIn(population.ACTION, standard_action_catalog().definitions)
        for name in population.REVIEWED:
            key = sources.identify('population', Path(name))
            self.assertIn(key, sources.editions.LAYOUTS)

    def test_fns_calendar_selects_an_available_register(self):
        import build_economic_marts as marts

        with tempfile.TemporaryDirectory() as directory:
            records = Path(directory).resolve()
            authorities = records / 'russia/authorities'
            path = authorities / 'fns/sme/2026/2026-03-10_SME-REG.csv'
            path.parent.mkdir(parents=True)
            path.write_bytes(b'source,value\nexample,1\n')
            index = records / 'index.json'
            index.write_text('{"format":1,"releases":{}}', encoding='utf-8')
            with patch.multiple(marts, RECORDS=records, AUTHORITIES=authorities, INDEX=index):
                entries, summary = marts.select(date(2026, 4, 1), date(2026, 3, 31))
            self.assertEqual(len(entries), 1)
            self.assertEqual(entries[0]['target'], 'fns.sme')
            self.assertEqual(entries[0]['issue'], '2026-03-10')
            self.assertEqual(summary['counts']['sme'], 1)
