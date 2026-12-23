"""Host-only checks. No external provider or analytical dependency is used."""
from hashlib import sha256
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import collect_economic_originals as app


class Originals(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name).resolve()
        self.root, self.bundle = base / 'checkout', base / 'batch'
        self.root.mkdir()
        (self.root / app.ORIGINALS).mkdir(parents=True)
        self.name = app.BASE + 'cbr/debt-0105a/01_05_A_Debt_corp_20260101.xlsx'
        self.path = self.root / app.ORIGINALS / self.name
        self.payload = self.bundle / 'payload' / self.name
        self.payload.parent.mkdir(parents=True)
        with ZipFile(self.payload, 'w') as archive:
            archive.writestr('xl/workbook.xml', '<workbook/>')
            archive.writestr('[Content_Types].xml', '<Types/>')
        self.body = self.payload.read_bytes()
        self.entry = dict(status='new', path=self.name, before='', size=len(self.body),
                          sha256=sha256(self.body).hexdigest())

    def publish(self, entries=None):
        data = json.dumps(dict(base='pin', stratbox=app.STRATBOX_REVISION,
                               entries=entries or [self.entry])).encode()
        (self.bundle / 'manifest.json').write_bytes(data)
        return app._publish(self.root, self.bundle, 'pin', sha256(data).hexdigest())

    def test_allowed_routes_only(self):
        for name in ('../records/table.csv', '/outside.xlsx', 'cbr/subfolder/f.xlsx',
                     'rosstat/short-term-indicators/2020/2020-01.xlsx', 'cbr/.git/config',
                     'cbr/README.md', 'cbr/project-finance/01012026.html/../../file'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                app.destination(self.root, app.BASE + name)
        for name in ('cbr/01_05_D_Debt_subj.xlsx', 'cbr/project-finance/01012026.xlsx',
                     'minfin/annex6-annual.xlsx', 'rosstat/short-term-indicators/2025-11.xlsx',
                     'rosstat/socioeconomic-regions/info-stat-10-2025.rar',
                     'rosstat/population-municipalities/Chisl_MO_01-01-2025.xlsx'):
            accepted = app.destination(self.root, app.BASE + name)
            self.assertEqual(accepted, self.root / app.ORIGINALS / app.BASE / name)

    def test_exact_bytes_and_no_secondary_layers(self):
        sentinel = self.root / 'data/records/example.csv'
        sentinel.parent.mkdir()
        sentinel.write_bytes(b'unchanged')
        names = self.publish()
        self.assertEqual(self.path.read_bytes(), self.body)
        self.assertEqual(len(names), 3)
        self.assertEqual(sentinel.read_bytes(), b'unchanged')
        files = {f.relative_to(self.root).as_posix() for f in self.root.rglob('*') if f.is_file()}
        self.assertEqual(files, {*names, 'data/records/example.csv'})
        self.assertTrue(all(name.startswith(app.ORIGINALS + '/') for name in names))
        with self.assertRaises(ValueError):
            self.publish()
        self.assertEqual(self.path.read_bytes(), self.body)

    def test_invalid_payload_and_extra_files_are_rejected_before_publication(self):
        self.payload.write_bytes(b'<html>unavailable</html>')
        with self.assertRaises(ValueError):
            self.publish()
        self.payload.write_bytes(self.body)
        (self.bundle / 'state.sqlite').write_bytes(b'foreign')
        with self.assertRaises(ValueError):
            self.publish()
        self.assertFalse(self.path.parent.exists())

    def test_duplicate_and_rollback(self):
        with self.assertRaises(ValueError):
            self.publish([self.entry, self.entry])
        original = app.os.replace
        def fail_on_route_note(src, dest):
            if dest.name == 'README.md':
                raise OSError('simulated installation failure')
            original(src, dest)
        with patch.object(app.os, 'replace', side_effect=fail_on_route_note), self.assertRaises(OSError):
            self.publish()
        self.assertFalse(self.path.exists())
        self.assertEqual(list((self.root / app.ORIGINALS).iterdir()), [])

    def test_report_distinguishes_plans_and_retained_bytes(self):
        from types import SimpleNamespace
        def row(status, path=self.name, **changes):
            fields = dict(target='cbr.corporate_lending.debt_0105a', issue='2026-01-01', status=status,
                          path=path, before='', sha256='', size=0, reason='')
            return SimpleNamespace(**{**fields, **changes})
        old = '1' * 64
        current = sha256(self.body).hexdigest()
        failed = row('not_listed', path='', reason='no match')
        lines, failures = app._report([row('planned', before=old), failed,
                                       row('retained', sha256=current, size=len(self.body))])
        report = '\n'.join(lines)
        self.assertIn('prior `' + old + '`', report)
        self.assertIn(current, report)
        self.assertIn(app.ORIGINALS + '/' + self.name, report)
        self.assertEqual(failures, [failed])

    def test_workflow_only_has_manual_dispatch(self):
        text = (app.ROOT / '.github/workflows/collect-economic-originals.yml').read_text(encoding='utf-8')
        self.assertIn('on:\n  workflow_dispatch:', text)
        self.assertNotIn('schedule:', text)
        self.assertNotIn('git add -A', text)
        self.assertIn('default: preview', text)
        self.assertEqual(text.count('github.event.repository.private == false'), 2)
        self.assertEqual(text.count('contents: write'), 1)
