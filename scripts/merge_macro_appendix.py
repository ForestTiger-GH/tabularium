"""One manual, offline overlay of the two published XLSX files in data/wiki.

The base workbook owns the three calendars and the template, including its
drawing buttons. The appendix owns the exact cell values and their dates.
Only sheet data, internal navigation and the two section styles are rewritten.
"""
from __future__ import annotations

import argparse
from calendar import monthrange
from collections import Counter
from copy import deepcopy
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from openpyxl import load_workbook
from openpyxl.utils import coordinate_to_tuple, get_column_letter
from openpyxl.utils.datetime import from_excel, to_excel

WIKI = Path(__file__).resolve().parents[1] / 'data/wiki'
MACRO = 'Макроэкономические_данные.xlsx'
APPENDIX = 'appendix_fix.xlsx'
HOME = 'Оглавление'
TABS = ('Месячные', 'Квартальные', 'Годовые')
START = date(2019, 12, 31)
LABEL_WIDTH = 165
NS = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
ET.register_namespace('', NS)
ET.register_namespace('r', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships')
X = '{' + NS + '}'
SHEET = 'xl/worksheets/sheet{}.xml'
Cell = tuple[str, str]  # Cell type and unrounded XML literal, or decoded text.

# The A:C labels of rows 7-60 identify this particular manual template.
# Updating observations or adding dates does not change this signature.
LABELS = (
    '2e3fa366e9a9bcb5c0ac0f654956ca9271c9240e86fcbf50d1e2462c1ebc13a1',
    '9555d8547a110c6a804c9e72b0559f4dc9b23913c8ad45bc3d3e1fd3c9130d38',
    'a0d35936a854ad859efdde087337191000ad613b817fcb3e7853091d1aefdf06',
)
HEADINGS = {7, 14, 21, 33, 38, 43, 47, 50, 57}
APP_ROWS = set(range(7, 61)) - HEADINGS
# Insert new sections before the named base sections. Preserve the two extra
# household lending perimeters together under their own source heading.
SECTIONS = {
    'Государственные финансы': (
        ('Инфляция · потребительские цены', 34, 37),
        ('Индекс цен производителей (без нефтепереработки металлов)', 39, 42),
    ),
    'Юридические лица и банкротства': (
        ('Процентные ставки', 22, 23),
        ('Доходность ОФЗ по срокам', 24, 32),
        ('Валютные курсы на конец периода', 8, 13),
        ('Валютные курсы в среднем за период', 15, 20),
    ),
    'Кредитование АПК': (
        ('Кредитование физических лиц с учетом нерезидентов и приобретенных прав требования', 48, 49),
    ),
    'Средства физических лиц и счета эскроу': (('Средства государства', 54, 56),),
}
# Insert alongside the matching base perimeter, after its currency breakdown.
FX = ' · иностранная валюта и драгоценные металлы'
AFTER = {
    ('Кредитование ЮЛ и ИП',
     'Кредиты юридическим лицам и индивидуальным предпринимателям · задолженность' + FX): (44, 46),
    ('Средства клиентов · всего, организации и ИП', 'Средства клиентов' + FX): (51, 53),
    ('Средства физических лиц и счета эскроу', 'Средства физических лиц без эскроу' + FX): (58, 60),
}


def require(test, message):
    if not test:
        raise ValueError(message)


@dataclass(frozen=True)
class Line:
    title: str
    publisher: str = ''
    unit: str = ''
    row: int = 0
    added: bool = False

    @property
    def heading(self):
        return not self.publisher


def text(node):
    return ''.join(t.text or '' for t in node.iter(X + 't'))


def read_tables(data, names):
    """Read real cells only. The monthly appendix has formatting up to column 16078."""
    result = []
    with ZipFile(BytesIO(data)) as archive:
        require(archive.testzip() is None, 'Damaged workbook')
        workbook = ET.fromstring(archive.read('xl/workbook.xml'))
        sheets = workbook.find(X + 'sheets')
        require(tuple(s.get('name') for s in sheets) == names, 'Unexpected sheets or order')
        props = workbook.find(X + 'workbookPr')
        require(props is None or props.get('date1904', '0') in ('0', 'false'), 'Unexpected Excel epoch')
        relations = {r.get('Id'): r.get('Target') for r in ET.fromstring(archive.read('xl/_rels/workbook.xml.rels'))}
        strings = []
        if 'xl/sharedStrings.xml' in archive.namelist():
            strings = [text(si) for si in ET.fromstring(archive.read('xl/sharedStrings.xml'))]
        for index, sheet in enumerate(sheets, 1):
            target = relations[sheet.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]
            require(target in (SHEET.format(index)[3:], '/' + SHEET.format(index)), 'Unexpected sheet binding')
            cells = {}
            with archive.open(SHEET.format(index)) as stream:
                for _, cell in ET.iterparse(stream):
                    if cell.tag != X + 'c':
                        if cell.tag == X + 'row':
                            cell.clear()
                        continue
                    ref = cell.get('r')
                    require(cell.find(X + 'f') is None, f'Expected fixed observations at {names[index-1]}!{ref}')
                    kind, value = cell.get('t', 'n'), cell.findtext(X + 'v')
                    if kind == 'inlineStr':
                        kind, value = 's', text(cell)
                    elif kind == 's':
                        value = strings[int(value)]
                    cell.clear()
                    if value is None or value == '':
                        continue
                    key = coordinate_to_tuple(ref)
                    require(key not in cells and kind in ('s', 'n', 'e'), f'Unexpected cell {ref}')
                    if kind == 'n':
                        require(Decimal(value).is_finite(), f'Invalid value at {ref}')
                    cells[key] = (kind, value)
            result.append(cells)
    return result


def value(cells, r, c):
    return cells.get((r, c), (None, None))[1]


def calendar(cells, tab, *, appendix):
    start = 4 if appendix else 5
    header = 5 if appendix and tab == 'Годовые' else 6
    cols = sorted(c for r, c in cells if r == header and c >= start)
    require(cols and cols == list(range(start, cols[-1] + 1)), f'Noncontiguous header in {tab}')
    result = {}
    for c in cols:
        kind, raw = cells[header, c]
        require(kind == 'n' and Decimal(raw) == int(Decimal(raw)), f'Invalid date in {tab}')
        day = from_excel(int(Decimal(raw))).date()
        require(day.day == monthrange(day.year, day.month)[1], f'Expected month end: {day}')
        require(day.month % (1, 3, 12)[TABS.index(tab)] == 0, f'Unexpected date in {tab}: {day}')
        if header == 5:
            require(value(cells, 6, c) == str(day.year), f'Annual header mismatch: {day}')
        require(day not in result, f'Duplicate date in {tab}: {day}')
        result[day] = c
    require(all(c in cols for r, c in cells if r >= 7 and c >= start), f'Unlabelled observations in {tab}')
    if not appendix:
        require(list(result) == sorted(result) and min(result) == START, f'Unexpected macro calendar: {tab}')
    return result


def appendix_labels(tables):
    for tab, sheet, expected in zip(TABS, tables, LABELS, strict=True):
        labels = [[value(sheet, row, col) for col in (1, 2, 3)] for row in range(7, 61)]
        require(sha256(json.dumps(labels, ensure_ascii=False).encode()).hexdigest() == expected,
                f'Appendix labels changed in {tab}. Review the row map before publishing.')
        for (r, c), (kind, raw) in sheet.items():
            require(r <= 60, f'Unexpected appendix row in {tab}: {r}')
            if r >= 7 and c >= 4:
                require(r in APP_ROWS and (kind in ('n', 'e') or not raw.strip()),
                        f'Unexpected appendix observation in {tab}, row {r}')
    # Two comparisons have month/quarter/year-specific wording in the source.
    # A common label keeps the three row plans identical.
    return {i: Line('ИПЦ, период к предыдущему периоду' if i in (35, 40) else value(tables[0], i, 1),
                    value(tables[0], i, 2), value(tables[0], i, 3), i, True) for i in APP_ROWS}


def row_plan(base, extra):
    """Recognize our complete prior overlay and replace it. A partial match is unsafe."""
    home, *sheets = base
    groups = {g for blocks in SECTIONS.values() for g, _, _ in blocks}
    keys = {(line.title, line.publisher, line.unit) for line in extra.values()}
    old, overlay, original = [], [], []
    bottom = max(r for r, _ in home)
    require(all(max(r for r, _ in cells) == bottom for cells in sheets), 'Inconsistent base dimensions')
    def fields(sheet, tab, row):
        title, publisher, unit = (value(sheet, row, i) or '' for i in (2, 3, 4))
        if [publisher, unit] == [t + ' →' for t in TABS if t != tab]:
            return (title, '', '')
        return (title, publisher, unit)

    for row in range(7, bottom + 1):
        label = fields(sheets[0], TABS[0], row)
        title, publisher, unit = label
        require(title and value(home, row, 1) == title and bool(publisher) == bool(unit)
                and all(fields(sheet, tab, row) == label for tab, sheet in zip(TABS, sheets, strict=True)),
                f'Inconsistent base label at row {row}')
        old.append(label)
        if (not publisher and title in groups) or label in keys:
            overlay.append(label)
        else:
            original.append(Line(*label, row))
    result = []
    current = None
    for line in original:
        if line.heading:
            current = line.title
            for heading, first, last in SECTIONS.get(current, ()):
                result.append(Line(heading, added=True))
                result.extend(extra[i] for i in range(first, last+1))
        result.append(line)
        if not line.heading and (current, line.title) in AFTER:
            first, last = AFTER[current, line.title]
            result.extend(extra[i] for i in range(first, last+1))
    added = [line.row for line in result if line.added and not line.heading]
    require(sorted(added) == sorted(APP_ROWS), 'Missing or duplicate appendix insertion point')
    require(not overlay or old == [(r.title, r.publisher, r.unit) for r in result],
            'Partial or reordered previous overlay. Use a fresh base workbook.')
    return result


def project(base, app, plan):
    axes, values, totals = {}, {}, {}
    for tab, primary, extra in zip(TABS, base[1:], app, strict=True):
        axis = axes[tab] = calendar(primary, tab, appendix=False)
        dates = calendar(extra, tab, appendix=True)
        out = values[tab] = {}
        counts = Counter()
        for row, item in enumerate(plan, 7):
            if item.heading:
                continue
            source, index = (extra, dates) if item.added else (primary, axis)
            points = out[row] = {}
            for day in axis:
                point = source.get((item.row, index.get(day)))
                if point is None:
                    continue
                require(point[0] == 'n' or item.added and (point[0] == 'e' or not point[1].strip()),
                        f'Unexpected cell in {tab}, row {row}')
                points[day] = point
                if point[0] == 'n':
                    counts['appendix' if item.added else 'base'] += 1
                else:
                    counts['errors' if point[0] == 'e' else 'whitespace'] += 1
        require(counts['appendix'] and counts['base'], f'No matching data in {tab}')
        totals[tab] = dict(counts, start=str(min(axis)), end=str(max(axis)))
    return axes, values, totals


def last_dates(plan, values):
    latest = {}
    for r, line in enumerate(plan, 7):
        if line.heading:
            section = r
            latest[r] = [None] * 3
            continue
        latest[r] = [max((day for day, point in values[t][r].items() if point[0] == 'n'), default=None)
                     for t in TABS]
        for j, day in enumerate(latest[r]):
            previous = latest[section][j]
            if day and (not previous or day > previous):
                latest[section][j] = day
    return latest


def serialize(root):
    return ET.tostring(root, encoding='UTF-8', xml_declaration=True)


def section_styles(raw):
    """Reuse the template fonts, alignment and the original green section fill."""
    root = ET.fromstring(raw)
    styles = root.find(X + 'cellXfs')
    require([int(s.get('numFmtId')) for s in list(styles)[:22]] ==
            [0, 0, 0, 0, 0, 164, 0, 0, 164, 0, 0, 0, 0, 165, 166, 0, 167, 0, 167, 166, 168, 169],
            'Unknown workbook styles. Review the template before overlaying the appendix.')
    result = []
    for template, fill in ((2, 7), (2, 3), (5, 5)):
        style = deepcopy(styles[template])
        style.set('fillId', str(fill))
        style.set('fontId', '7' if template == 2 else '2')
        matches = [i for i, existing in enumerate(styles) if ET.tostring(existing) == ET.tostring(style)]
        if not matches:
            matches.append(len(styles))
            styles.append(style)
        result.append(matches[0])
    styles.set('count', str(len(styles)))
    return serialize(root), result


def write_cell(row, col, style, value=None, *, target=None, links=None):
    ref = get_column_letter(col) + row.get('r')
    cell = ET.SubElement(row, X + 'c', r=ref, s=str(style))
    if value is None:
        return
    if isinstance(value, date):
        kind, raw = 'n', str(int(to_excel(value)))
    elif isinstance(value, str):
        kind, raw = 's', value
    else:
        kind, raw = value
    if kind == 's':
        cell.set('t', 'inlineStr')
        t = ET.SubElement(ET.SubElement(cell, X + 'is'), X + 't')
        if raw.strip() != raw:
            t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        t.text = raw
    else:
        if kind == 'e':
            cell.set('t', 'e')
        ET.SubElement(cell, X + 'v').text = raw
    if target:
        display = value.strftime('%d.%m.%Y') if isinstance(value, date) else raw
        ET.SubElement(links, X + 'hyperlink', ref=ref, location=target, display=display)


def jump(tab, row, col='B'):
    return f"'{tab}'!{col}{row}"


def dated_link(tab, row, day, axes):
    return jump(tab, row, get_column_letter(axes[tab][day]) if day else 'B')


def detail_style(row, line, old):
    if not line.added:
        require(old in ('14', '16', '18', '19'), f'Unexpected format at row {line.row}')
    fractional = line.row < 44 if line.added else old in ('16', '18')
    return ((16 if fractional else 19), 17) if row % 2 else ((18 if fractional else 14), 15)


def worksheet(raw, tab, plan, axes, values, latest, styles):
    sheet = ET.fromstring(raw)
    data = sheet.find(X + 'sheetData')
    links = sheet.find(X + 'hyperlinks')
    merges = sheet.find(X + 'mergeCells')
    top = 5 if tab == HOME else 3
    require(len(merges) >= top and len(links) >= (3 if tab == HOME else 1), 'Missing template navigation')
    del merges[top:]
    merges.set('count', str(len(merges)))
    del links[3 if tab == HOME else 1:]
    old_styles = {int(row.get('r')): row.get('s') for row in data}
    del data[6:]
    width = 5 if tab == HOME else 4 + len(axes[tab])
    sheet.find(X + 'dimension').set('ref', f'A1:{get_column_letter(width)}{6+len(plan)}')
    nav, light, date_style = styles
    sheet.find(X + 'cols')[0 if tab == HOME else 1].set('width', str(LABEL_WIDTH))
    view = sheet.find(X + 'sheetViews')[0]
    view.set('zoomScale', '80')
    view.set('zoomScaleNormal', '80')
    group_index = 0
    if tab == HOME:
        for i in range(3):
            day = max(v[i] for v in latest.values() if v[i] is not None)
            data[i+2][-1].find(X + 'v').text = str(int(to_excel(day)))
        data[2][1].find('.//' + X + 't').text = 'Нажмите «+» слева, чтобы раскрыть раздел. Стрелки ведут на листы данных.'
        data[3][1].find('.//' + X + 't').text = 'Дата в строке показателя ведёт к последнему значению за выбранный период.'
    else:
        # Keep the original B1 drawing and cell link. Add frequency switches to its right.
        require(data[0][0].get('r') == 'B1', 'Missing return button')
        del data[0][1:]
        for j, dest in enumerate((t for t in TABS if t != tab), 3):
            write_cell(data[0], j, nav, dest + ' →', target=jump(dest, 1), links=links)
    for r, item in enumerate(plan, 7):
        row = ET.SubElement(data, X + 'row', r=str(r), ht='18' if item.heading else '16.5', customHeight='1')
        if item.heading:
            if tab == HOME:
                row.set('collapsed', '1')
                group_index += 1
                write_cell(row, 1, 6, item.title)
                for j, dest in enumerate(TABS, 2):
                    write_cell(row, j, nav if group_index % 2 else light, dest + ' →',
                               target=jump(dest, r), links=links)
                write_cell(row, 5, date_style, max((d for d in latest[r] if d), default='—'))
            else:
                write_cell(row, 2, 6, item.title)
                for j, dest in enumerate((t for t in TABS if t != tab), 3):
                    write_cell(row, j, nav, dest + ' →', target=jump(dest, r), links=links)
                for col in range(5, width + 1):
                    write_cell(row, col, 6)
            continue
        row.set('outlineLevel', '1')
        if tab == HOME:
            row.set('hidden', '1')
            write_cell(row, 1, 7, item.title)
            for j, (dest, day) in enumerate(zip(TABS, latest[r], strict=True), 2):
                write_cell(row, j, 8, day or 'Нет данных', target=dated_link(dest, r, day, axes), links=links)
            write_cell(row, 5, 5, max((d for d in latest[r] if d), default='—'))
        else:
            number, label = detail_style(r, item, old_styles.get(item.row))
            row.set('s', str(number))
            row.set('customFormat', '1')
            write_cell(row, 2, 7, item.title)
            write_cell(row, 3, label, item.publisher)
            write_cell(row, 4, label, item.unit)
            for day, point in values[tab][r].items():
                write_cell(row, axes[tab][day], number, point)
    return serialize(sheet)


def render(source, plan, axes, values, latest):
    """Keep untouched OOXML parts, including shapes, their targets and print titles."""
    output = BytesIO()
    with ZipFile(BytesIO(source)) as old, ZipFile(output, 'w') as new:
        style_xml, styles = section_styles(old.read('xl/styles.xml'))
        replace = {'xl/styles.xml': style_xml}
        for index, name in enumerate((HOME, *TABS), 1):
            path = SHEET.format(index)
            replace[path] = worksheet(old.read(path), name, plan, axes, values, latest, styles)
        # Match the original two-cell button to the wider B column. Keep all
        # anchors, colours, embedded captions and drawing relationships intact.
        for i in range(1, 4):
            path = f'xl/drawings/drawing{i}.xml'
            drawing = old.read(path)
            before = b'<a:ext cx="9467850" cy="457200"'
            after = f'<a:ext cx="{LABEL_WIDTH * 7 * 9525}" cy="457200"'.encode()
            require(before in drawing or after in drawing, 'Unrecognized B1 shape')
            replace[path] = drawing.replace(before, after)
        for path in old.namelist():
            info = ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            new.writestr(info, replace[path] if path in replace else old.read(path), compress_type=ZIP_DEFLATED)
    return output.getvalue()


def verify(data, plan, axes, points, latest):
    """Check all stored literals, blank positions and destinations after serialization."""
    raw = read_tables(data, (HOME, *TABS))
    for tab, sheet in zip(TABS, raw[1:], strict=True):
        require(calendar(sheet, tab, appendix=False) == axes[tab], f'Calendar changed: {tab}')
        actual = {(r, c): cell for (r, c), cell in sheet.items() if r >= 7 and c >= 5}
        expected = {(r, axes[tab][day]): cell for r, series in points[tab].items() for day, cell in series.items()}
        require(actual == expected, f'Observation or gap changed in {tab}')
    with ZipFile(BytesIO(data)) as archive:
        for i in range(1, 4):
            path = f'xl/drawings/_rels/drawing{i}.xml.rels'
            require(ET.fromstring(archive.read(path))[0].get('Target') == '#' + jump(HOME, 1, 'A'),
                    f'Invalid button on sheet {i}')
    book = load_workbook(BytesIO(data))
    try:
        index = book[HOME]
        require(index.freeze_panes == 'A7' and index.max_row == len(plan)+6, 'Damaged contents')
        def check_link(cell, location):
            require(cell.hyperlink and cell.hyperlink.location == location and not cell.hyperlink.target,
                    f'Wrong link: {cell.parent.title}!{cell.coordinate}')

        def check_day(cell, day, blank):
            require((cell.is_date and cell.value.date() == day) if day else cell.value == blank,
                    f'Wrong last date: {cell.parent.title}!{cell.coordinate}')

        for i, tab in enumerate(TABS):
            sheet = book[tab]
            require(sheet.freeze_panes == 'E7' and sheet.column_dimensions['A'].hidden
                    and sheet.max_row == index.max_row and sheet.max_column == len(axes[tab])+4
                    and all(c.value is None for c in sheet[2]) and sheet['B1'].value == 'В ОГЛАВЛЕНИЕ'
                    and sheet['B1'].fill.fgColor.rgb.endswith('FFEA00'), f'Unexpected template: {tab}')
            check_link(sheet['B1'], jump(HOME, 1, 'A'))
            check_link(index.cell(i+3, 1), jump(tab, 1))
            check_day(index.cell(i+3, 5), max(v[i] for v in latest.values() if v[i]), '—')
            switches = [name for name in TABS if name != tab]
            for j, dest in enumerate(switches, 3):
                check_link(sheet.cell(1, j), jump(dest, 1))
            for r, line in enumerate(plan, 7):
                group = index.row_dimensions[r]
                require(index.cell(r, 1).value == sheet.cell(r, 2).value == line.title
                        and not sheet.row_dimensions[r].hidden and group.hidden != line.heading
                        and group.collapsed == line.heading and group.outlineLevel == int(not line.heading),
                        f'Wrong layout: {tab}, row {r}')
                check_day(index.cell(r, 5), max((v for v in latest[r] if v), default=None), '—')
                link = index.cell(r, i+2)
                if line.heading:
                    check_link(link, jump(tab, r))
                    for j, dest in enumerate(switches, 3):
                        check_link(sheet.cell(r, j), jump(dest, r))
                else:
                    require((sheet.cell(r, 3).value, sheet.cell(r, 4).value) == (line.publisher, line.unit),
                            f'Wrong publisher or unit: {tab}, row {r}')
                    day = latest[r][i]
                    check_day(link, day, 'Нет данных')
                    check_link(link, dated_link(tab, r, day, axes))
    finally:
        book.close()


def combine(source, appendix):
    base = read_tables(source, (HOME, *TABS))
    app = read_tables(appendix, TABS)
    plan = row_plan(base, appendix_labels(app))
    axes, points, totals = project(base, app, plan)
    latest = last_dates(plan, points)
    result = render(source, plan, axes, points, latest)
    verify(result, plan, axes, points, latest)
    mapping = []
    for r, line in enumerate(plan, 7):
        if line.heading:
            section = line.title
        elif line.added:
            mapping.append(dict(appendix_row=line.row, output_row=r, section=section, title=line.title,
                                publisher=line.publisher, unit=line.unit))
    report = dict(base_sha256=sha256(source).hexdigest(), appendix_sha256=sha256(appendix).hexdigest(),
                  output_sha256=sha256(result).hexdigest(), counts=totals, mapping=mapping,
                  indicators=sum(not row.heading for row in plan), sections=sum(row.heading for row in plan))
    return result, report


def merge(wiki=WIKI):
    """Do not touch the live file until the whole candidate has passed readback."""
    macro, extra = wiki / MACRO, wiki / APPENDIX
    require(all(p.is_file() and not p.is_symlink() for p in (macro, extra)), 'Expected two regular workbooks')
    source, appendix = macro.read_bytes(), extra.read_bytes()
    result, report = combine(source, appendix)
    if source != result:
        with NamedTemporaryFile(dir=wiki, prefix='.macro-', suffix='.tmp', delete=False) as tmp:
            candidate = Path(tmp.name)
            try:
                tmp.write(result)
                tmp.flush()
                os.fsync(tmp.fileno())
                tmp.close()
                candidate.chmod(macro.stat().st_mode & 0o777)
                require(candidate.read_bytes() == result, 'Incomplete write')
                require(macro.read_bytes() == source and extra.read_bytes() == appendix, 'Input changed during merge')
                os.replace(candidate, macro)
            finally:
                candidate.unlink(missing_ok=True)
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, help='Optional audit JSON outside the data tree')
    args = parser.parse_args()
    if args.report:
        require(not args.report.resolve().is_relative_to(WIKI.parent.resolve()) and not args.report.exists(),
                'Use a new report file outside data')
    report = merge()
    if args.report:
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'mapping'}, ensure_ascii=False, indent=2))
