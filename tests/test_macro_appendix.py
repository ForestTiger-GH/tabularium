"""Offline publication checks using the current public workbook templates."""
from datetime import date
from io import BytesIO
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import merge_macro_appendix as app


class MacroAppendix(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = (app.WIKI / app.MACRO).read_bytes()
        cls.extra = (app.WIKI / app.APPENDIX).read_bytes()
        cls.merged, cls.audit = app.combine(cls.base, cls.extra)

    def test_exact_intersection_on_all_three_calendars(self):
        source = load_workbook(BytesIO(self.extra), read_only=True)
        base = load_workbook(BytesIO(self.base), read_only=True)
        output = load_workbook(BytesIO(self.merged))
        for book in (source, base, output):
            self.addCleanup(book.close)
        mapping = {m['appendix_row']: m['output_row'] for m in self.audit['mapping']}
        self.assertEqual(len(set(mapping.values())), 45)
        for tab in app.TABS:
            table = source[tab]
            populated = {}
            # Ignore distant formatted columns while reading actual worksheet cells.
            for row in table.iter_rows(max_col=table.max_column):
                for cell in row:
                    if cell.value is not None:
                        populated[cell.row, cell.column] = cell.value
            header = 5 if tab == 'Годовые' else 6
            dates = {v: c for (r, c), v in populated.items() if r == header and c > 3}
            original = list(next(base[tab].iter_rows(min_row=6, min_col=5, values_only=True)))
            self.assertEqual(original, [c.value for c in output[tab][6][4:]])
            self.assertEqual(original[0].date(), date(2019, 12, 31))
            for origin, target in mapping.items():
                expected = [populated.get((origin, dates.get(d))) for d in original]
                self.assertEqual(expected, [cell.value for cell in output[tab][target][4:]], (tab, origin))
                self.assertEqual(populated[origin, 2], output[tab].cell(target, 3).value)
                self.assertEqual(populated[origin, 3], output[tab].cell(target, 4).value)

    def test_replacing_overlay_does_not_duplicate_rows_or_buttons(self):
        repeated, report = app.combine(self.merged, self.extra)
        self.assertEqual(repeated, self.merged)
        self.assertEqual(report['mapping'], self.audit['mapping'])

    def test_no_fallback_to_positional_dates(self):
        tables = app.read_tables(self.extra, app.TABS)
        tables[0][6, 5] = tables[0][6, 4]
        with self.assertRaisesRegex(ValueError, 'Duplicate date'):
            app.calendar(tables[0], app.TABS[0], appendix=True)
        tables[2][6, 4] = ('n', '2020')
        with self.assertRaisesRegex(ValueError, 'Annual header'):
            app.calendar(tables[2], app.TABS[2], appendix=True)

    def test_unreviewed_layout_fails_before_publication(self):
        tables = app.read_tables(self.extra, app.TABS)
        tables[1][12, 1] = tables[1][13, 1]
        with self.assertRaisesRegex(ValueError, 'labels changed'):
            app.appendix_labels(tables)

    def test_failed_validation_leaves_both_files_untouched(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in (app.MACRO, app.APPENDIX):
                shutil.copyfile(app.WIKI / name, root / name)
            with patch.object(app, 'verify', side_effect=ValueError('bad link')):
                with self.assertRaisesRegex(ValueError, 'bad link'):
                    app.merge(root)
            self.assertEqual((root / app.MACRO).read_bytes(), self.base)
            self.assertEqual((root / app.APPENDIX).read_bytes(), self.extra)
            self.assertEqual(len(list(root.iterdir())), 2)


if __name__ == '__main__':
    unittest.main()
