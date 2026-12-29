"""Host controls for the offline records stage. No downloads or runtime providers."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import build_economic_records as app


class EconomicRecords(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.inputs = self.root / 'originals'
        self.outputs = self.root / 'records'
        self.inputs.mkdir()
        self.outputs.mkdir()
        change = patch.multiple(app, SOURCES=self.inputs, RECORDS=self.outputs)
        change.start()
        self.addCleanup(change.stop)

    def test_inventory_partitions_existing_issues_only(self):
        self.assertEqual(app.plan('all'), {})
        folder = self.inputs / 'cbr' / 'debt-0105a'
        folder.mkdir(parents=True)
        for day in ('20200101', '20200401', '20200601', '20200701'):
            (folder / f'01_05_A_Debt_corp_{day}.xlsx').write_bytes(b'original')
        (folder / 'README.md').touch()
        (folder / 'incomplete.xlsx.part').touch()
        plan = app.plan('all')
        self.assertEqual(len(plan), 3)
        members = [p for paths in plan.values() for p in paths]
        self.assertEqual(len(members), 4)
        self.assertEqual(set(members), set(folder.glob('*.xlsx')))
        self.assertEqual(app.plan('budget'), {})

    def test_no_symlink_traversal(self):
        target = self.root / 'unrelated'
        target.mkdir()
        (self.inputs / 'minfin').symlink_to(target, target_is_directory=True)
        with self.assertRaises(ValueError):
            app.plan('budget')

    def test_distinct_population_channels_and_prior_annual_mean(self):
        folder = self.inputs / 'rosstat/population-municipalities'
        regular = folder / 'BUL_MO_2023.xlsx'
        early = folder / 'Chisl_MO_01-01-2023.xlsx'
        self.assertEqual(app.name_of('population', regular, 'averages', '').name, '2022_POPULATION-AVG.csv')
        self.assertEqual(app.name_of('population', early, 'municipalities', '').name, '2023-01-01_POPULATION-MUN-OP.csv')
        self.assertNotEqual(app.name_of('population', early, 'regions', ''),
                            app.name_of('population', regular, 'regions', ''))
        with self.assertRaises(ValueError):
            list(app.tables(dict(family='population', available_on='', tables=[]), regular))

    def test_csv_count_path_and_bytes_are_verified(self):
        source = self.inputs / 'cbr/project-finance/01012020.html'
        path = self.outputs / 'cbr/project-finance/01012020.csv'
        path.parent.mkdir(parents=True)
        path.write_bytes(b'period,value\n2019,5\n')
        entry = dict(role='observations', path='russia/authorities/cbr/project-finance/01012020.csv',
                     sha256=app.digest(path), bytes=path.stat().st_size, rows=1)
        item = dict(family='escrow', available_on='', tables=[entry])
        app.inspect(item, source, self.outputs)
        path.write_bytes(b'period,value\n2019,6\n')
        with self.assertRaises(ValueError):
            app.inspect(item, source, self.outputs)
        entry['path'] = '../../wiki/other.csv'
        with self.assertRaises(ValueError):
            list(app.tables(item, source))
        path.write_bytes(b'region,total\nr,1,2\n')
        with self.assertRaises(ValueError):
            app.checked_csv(path)

    def test_skip_requires_an_unchanged_input_and_each_verified_table(self):
        source = self.inputs / 'cbr/project-finance/01012020.html'
        source.parent.mkdir(parents=True)
        source.write_bytes(b'publication')
        key = source.relative_to(self.inputs).as_posix()
        path = self.outputs / 'cbr/project-finance/01012020.csv'
        path.parent.mkdir(parents=True)
        path.write_bytes(b'a,b\n1,2\n')
        table = dict(role='observations', path='russia/authorities/cbr/project-finance/01012020.csv',
                     sha256=app.digest(path), bytes=path.stat().st_size, rows=1)
        item = dict(source=key, family='escrow', source_sha256=app.digest(source),
                    stratbox=app.STRATBOX_REVISION, available_on='', tables=[table])
        plan = app.plan('all')
        index = {key: item}
        self.assertEqual(app.pending(plan, 'rebuild', index), (plan, []))
        self.assertEqual(app.pending(plan, 'update', index)[0], {})
        self.assertEqual(app.pending(plan, 'update', {})[0], plan)
        source.write_bytes(b'new')
        self.assertEqual(app.pending(plan, 'update', index)[0], plan)
        source.write_bytes(b'publication')
        path.write_bytes(b'a,b\n1,3\n')
        self.assertEqual(app.pending(plan, 'update', index)[0], plan)
        path.unlink()
        self.assertEqual(app.pending(plan, 'update', index)[0], plan)

    def test_reuse_requires_the_reviewed_family_and_both_revision_pins(self):
        item = dict(family='bank', stratbox='16df4648d0ee54a7a963d034e625823fcd204702')
        self.assertFalse(app.compatible(item))
        with patch.object(app, 'STRATBOX_REVISION', '48fc6e8be26b7b0188c223ace48f972fd2af81c0'):
            self.assertTrue(app.compatible(item))
            self.assertFalse(app.compatible(dict(item, family='population')))
            self.assertFalse(app.compatible(dict(item, stratbox='f' * 40)))

    def test_manual_trigger_only(self):
        content = (app.ROOT / '.github/workflows/build-economic-records.yml').read_text(encoding='utf-8')
        self.assertIn('on:\n  workflow_dispatch:', content)
        for trigger in ('push:', 'schedule:', 'workflow_run:'):
            self.assertNotIn(trigger, content)
        self.assertIn('github.event.repository.private == false', content)
        self.assertNotIn('git add -A', content)
        self.assertNotIn('collect_economic_originals.py', content)
