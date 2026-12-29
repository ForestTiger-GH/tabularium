"""Manual stage 3. Read committed records and publish one verified four-book edition."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import zipfile

STRATBOX_REVISION = '10a3089fa0e4d14803ab6b8bdfdff07083c26173'
DATA = Path(__file__).resolve().parents[1] / 'data'
RECORDS = DATA / 'records'
AUTHORITIES = RECORDS / 'russia/authorities'
INDEX = DATA / '_registry/economic-records.json'
PRODUCT = Path('wiki')
REGISTRY = Path('_registry/economic-marts')
MACRO = 'Макроэкономические_данные.xlsx'
REGIONAL = {
    'monthly': 'Региональные_данные_по_месяцам.xlsx',
    'quarterly': 'Региональные_данные_по_кварталам.xlsx',
    'annual': 'Региональные_данные_по_годам.xlsx',
}
NAMES = {MACRO, *REGIONAL.values()}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def release_id(through, snapshot):
    check(re.fullmatch(r'20[0-9]{2}-(0[1-9]|1[0-2])', through), 'Invalid closing month')
    check(re.fullmatch('[a-f0-9]{64}', snapshot), 'Invalid snapshot')
    return f'{through}-{snapshot[:12]}-{STRATBOX_REVISION[:8]}'


def select(as_of, through):
    from stratbox.actions.products.economic_marts.snapshot import TARGETS, WIDE
    from stratbox.actions.products.regional_mart.periods.catalog import OPENING, POPULATION
    from stratbox.domains.russia.fns.common.calendars import aligned, candidate

    index = json.loads(INDEX.read_bytes())
    check(index['format'] == 1, 'Unknown records index')
    selected, population, omitted = [], {}, Counter()
    for item in index['releases'].values():
        target, issue, family = (item[k] for k in ('target', 'issue', 'family'))
        if date.fromisoformat(item['available_on']) > as_of:
            omitted['later_release'] += len(item['tables'])
            continue
        if family == 'population':
            closing = date(int(issue), 1, 1) - timedelta(days=1)
            if not OPENING <= closing <= through:
                omitted['outside_population_window'] += len(item['tables'])
                continue
            check(target in (POPULATION, 'rosstat.population_operational'), target)
            regional = [t for t in item['tables'] if t['role'] == 'regions']
            check(len(regional) == 1, f'Missing or ambiguous regional population in {issue}')
            omitted['other_population_tables'] += len(item['tables']) - 1
            previous = population.get(issue)
            if previous:
                check(previous[0]['target'] != target, f'Competing population releases in {issue}')
                omitted['operational_superseded'] += 1
                if previous[0]['target'] == POPULATION:
                    continue
            population[issue] = item, regional[0]
            continue
        if target not in TARGETS:
            omitted['outside_catalogue'] += len(item['tables'])
            print('Outside the active catalogue:', target)
            continue
        for table in item['tables']:
            selected.append((item, table))

    entries, counts = [], Counter()
    for item, table in selected + list(population.values()):
        family = item['family']
        target = POPULATION if family == 'population' else item['target']
        name = table['path']
        path = RECORDS / name
        check(path.is_file() and path.stat().st_size == table['bytes'], f'Missing or resized CSV: {name}')
        entries.append(dict(path=name, target=target, issue=item['issue'], schema=table['schema'],
                            sha256=table['sha256'], source_sha256=item['source_sha256'],
                            available_on=item['available_on']))
        counts[family] += 1

    # These are already published regional CSVs with no corresponding acquisition stage.
    # Their presence is attested at this checkout. Only the publisher calendar defines alignment.
    for folder, suffix, target in (('1yur', '1-YUR', 'fns.1yur'), ('sme', 'SME-REG', 'fns.sme')):
        first = candidate(target, OPENING + timedelta(days=1))
        last = min(as_of, candidate(target, through + timedelta(days=1)))
        for path in sorted((AUTHORITIES / 'fns' / folder).glob(f'????/????-??-??_{suffix}.csv')):
            issue = date.fromisoformat(path.name[:10])
            if not first <= issue <= last:
                omitted['outside_register_window'] += 1
                continue
            boundary = aligned(target, issue)
            check(path.parent.name == str(issue.year) and boundary and OPENING <= boundary - timedelta(days=1) <= through,
                  f'Unaligned FNS file: {path.name}')
            check(path.is_file() and path.resolve() == path, 'Invalid register table')
            entries.append(dict(path=path.relative_to(RECORDS).as_posix(), target=target, issue=str(issue),
                                available_on=str(as_of), schema=WIDE, sha256=digest(path)))
            counts[folder] += 1
    absent = sorted(TARGETS - {entry['target'] for entry in entries})
    print(f'{len(entries)} CSVs selected:', dict(counts), 'omitted:', dict(omitted), 'absent:', absent)
    return entries, dict(counts=counts, exclusions=omitted, absent_targets=absent)


def _date(cell, expected, key, empty='—'):
    value = cell.value
    if isinstance(value, datetime):
        value = value.date().isoformat()
    else:
        check(value == empty, f'Expected a typed date or {empty} at {key}')
        value = ''
    check(value == expected, f'Last date disagrees at {key}: {value} vs {expected}')


def _values(cells, axis, unit, key):
    """Count zeros as filled and recover the last populated period from the actual cells."""
    number = '#,##0.0;[Red](#,##0.0);0.0' if unit == '%' else '#,##0;[Red](#,##0);0'
    count, latest = 0, ''
    for cell, day in zip(cells, axis, strict=True):
        if cell.value is None:
            continue
        check(cell.number_format == number and (cell.data_type == 'n' or (
            cell.data_type == 's' and re.fullmatch(r'-?[0-9]{16,}', cell.value))),
            f'Wrong value or format in {key}/{cell.coordinate}')
        count += 1
        latest = day.isoformat()
    return count, latest


def _outline(home, start):
    rows, bands = [], {}
    check(not home.sheet_properties.outlinePr.summaryBelow, 'Contents headings must precede details')
    for line in range(start, home.max_row + 1):
        dim = home.row_dimensions[line]
        if dim.outlineLevel == 1:
            check(dim.hidden and not dim.collapsed and bands, f'Bad contents detail at {line}')
            rows.append(line)
        else:
            title = home.cell(line, 1)
            check(not dim.hidden and dim.collapsed and dim.outlineLevel == 0 and title.value
                  and title.fill.fgColor.rgb.endswith('087454'), f'Bad contents section at {line}')
            bands[line] = title.value
    return rows, bands


def _check_labels(sheet, key, *, home=False, regional=False):
    """Verify the published labels and row heights independently of the writer."""
    sizes = {'A1': 15} if home else {'B1': 11, 'C3' if regional else 'B3': 14}
    for line, cells in enumerate(sheet.iter_rows(max_col=sheet.max_column if home else 4), 1):
        if line > 1:
            height = sheet.row_dimensions[line].height
            if not home and line <= 6:
                check(height == 18, f'Header height in {key}, row {line}')
            else:
                check(height in (16.5, 18), f'Row height in {key}, row {line}')
        for cell in cells:
            if isinstance(cell.value, str):
                check(not cell.alignment.wrap_text and not cell.alignment.shrink_to_fit
                      and '\n' not in cell.value and '\r' not in cell.value
                      and cell.font.name == 'Arial' and cell.font.sz == sizes.get(cell.coordinate, 10),
                      f'Expected single-line fixed-size label in {key}/{cell.coordinate}')


def _national_rows(audit, records, country, lines):
    """Derive membership from the actual Russia cells, independently of macro coverage."""
    from stratbox.actions.products.economic_marts.catalogue import catalogue, layout_digest
    active = {metric for metric, roles in country.items() if any(roles.values())}
    plan = catalogue(records['tables'], active)
    declared = audit['layout']
    check(layout_digest(declared) == audit['layout_sha256'], 'National layout digest mismatch')
    check(set(audit['country']['excluded']) == set(country) - active, 'Unaccounted regional measures')
    check(len(lines) == len(plan) == len(declared), 'National contents length')
    for spec, row, line in zip(plan, declared, lines, strict=True):
        check(row['key'] == spec.key and row['row'] == line and row['group'] == spec.group
              and row['title'] == spec.title and row['unit'] == spec.unit and row['publisher'] == spec.publisher
              and row['source_unit'] == spec.source_unit and row['output_scale'] == spec.divisor
              and row['source_scale'] == getattr(spec, 'native_scale', spec.divisor)
              and row['origin'] == ('country' if spec.key in active else 'native'), f'Layout at row {line}')
    sme = [getattr(spec, 'sme', False) for spec in plan]
    check(sme == sorted(sme), 'SME series must be last')
    print('National indicators:', len(plan), 'including', len(active), 'with verified Russia values')
    return plan


def check_books(folder, audits, through, records):
    """Read each finished book independently of the writer and its projection plan."""
    from openpyxl import load_workbook
    from stratbox.actions.products.economic_marts.national import TABS
    from stratbox.actions.products.regional_mart.contracts import TOC
    from stratbox.actions.products.regional_mart.periods.catalog import calendar, sheets_for
    from stratbox.shared.reference.geography import ROWS

    axes = calendar(through)
    country_row, = (r for r in ROWS if r.kind == 'country' and r.geo_id == 'sb-ru:ru'
                    and r.perimeter_id == 'source-declared')
    country = {}
    check(audits['macro']['country']['row_id'] == country_row.row_id, 'Unexpected national perimeter')
    verified = {}
    for period, name in [*REGIONAL.items(), (None, MACRO)]:
        file = folder / name
        book = load_workbook(file, keep_links=False)
        try:
            plans = list(sheets_for(role=period)) if period else []
            titles = [p.name for p in plans] if period else list(TABS.values())
            check(book.sheetnames == [TOC, *titles], f'Unexpected tabs in {name}')
            home = book.worksheets[0]
            _check_labels(home, name + '/' + home.title, home=True)
            start = 8 if period else 7
            lines, bands = _outline(home, start)
            indicators = () if period else _national_rows(audits['macro'], records, country, lines)
            check(len(lines) == len(plans or indicators) and home.freeze_panes == f'A{start}'
                  and home.cell(start-1, 5).value == 'Последняя дата', f'Contents in {name}')
            if period:
                check(home['D7'].value == 'Источник' and not home['A4'].hyperlink, 'Regional navigation')
            else:
                check(list(bands.values()) == list(dict.fromkeys(p.group for p in indicators)),
                      'National sections')
            stats, latest_by_sheet = {}, {}
            for i, sheet in enumerate(book.worksheets[1:]):
                role = period or list(TABS)[i]
                key = name + '/' + sheet.title
                link = sheet['B1']
                check(link.value == 'В ОГЛАВЛЕНИЕ' and link.hyperlink.location == f"'{TOC}'!A1"
                      and link.fill.fgColor.rgb.endswith('FFEA00'), f'Home link in {key}')
                check(sheet.freeze_panes == ('C7' if period else 'E7') and sheet.column_dimensions['A'].hidden
                      and all(c.value is None for c in (*sheet['A'], *sheet[2]))
                      and sheet.row_dimensions[1].height == 36,
                      f'Pane or title area in {key}')
                _check_labels(sheet, key, regional=bool(period))
                col = 3 if period else 5
                dates = tuple(sheet.cell(6, j).value.date() for j in range(col, col + len(axes[role])))
                check(dates == axes[role], f'Dates in {key}')
                values, latest = 0, ''
                if period:
                    p, row = plans[i], home[lines[i]]
                    check([cell.value for cell in row[:4]] == [p.title, p.unit, p.source, 'Открыть источник']
                          and row[3].hyperlink.target == p.report
                          and row[0].hyperlink.location == "'" + p.name.replace("'", "''") + "'!B1",
                          f'Source or contents link in {key}')
                    check((sheet['C3'].value, sheet['C4'].value, sheet['B6'].value)
                          == (p.title, p.unit, 'Территория'), f'Heading in {key}')
                    counts = audits['regional']['coverage'][role][p.metric_id]
                    for region, cells in zip(ROWS, sheet.iter_rows(
                            min_row=7, min_col=2, max_col=col+len(dates)-1), strict=True):
                        check(cells[0].value == region.display_ru, f'Territories in {key}')
                        n, end = _values(cells[1:], dates, p.unit, key)
                        if region.row_id == country_row.row_id:
                            roles = country.setdefault(p.metric_id, {})
                            check(role not in roles, f'Duplicate country row in {key}')
                            roles[role] = {day: cell.value for day, cell in zip(dates, cells[1:], strict=True)
                                           if cell.value is not None}
                        values += n
                        latest = max(latest, end)
                    check(values == counts['observed'] + counts['calculated']
                          and latest == counts['latest'] and p.unit == counts['display_unit'],
                          f'Coverage mismatch in {key}')
                    _date(row[4], latest, key)
                else:
                    check([c.value for c in sheet[6][1:4]] == ['Показатель', 'Ведомство', 'Единица измерения']
                          and sheet.max_row == home.max_row and home.cell(3+i, 1).hyperlink.location
                          == f"'{sheet.title}'!B1", f'Heading in {key}')
                    for j, title in bands.items():
                        check(sheet.cell(j, 2).value == title and not sheet.row_dimensions[j].hidden
                              and sheet.cell(j, 2).fill.fgColor.rgb.endswith('087454'), f'Group in {key}')
                    for j, p in zip(lines, indicators, strict=True):
                        row = home[j]
                        check([sheet.cell(j, c).value for c in (2, 3, 4)] == [p.title, p.publisher, p.unit]
                              and not sheet.cell(j, 3).hyperlink and row[0].value == p.title
                              and row[i+1].hyperlink.location == f"'{sheet.title}'!B{j}"
                              and not sheet.row_dimensions[j].hidden and sheet.row_dimensions[j].outlineLevel == 1
                              and bands[max(k for k in bands if k < j)] == p.group,
                              f'Indicator or links in {key}, row {j}')
                        cells = sheet[j][4:]
                        n, end = _values(cells, dates, p.unit, key)
                        entry = audits['macro']['coverage'][role][p.key]
                        if p.key in country:
                            actual = {day: cell.value for day, cell in zip(dates, cells, strict=True)
                                      if cell.value is not None}
                            check(actual == country[p.key].get(role, {}), f'Country values in {key}, row {j}')
                            check(n == entry['observed'] + entry['calculated']
                                  and entry['zeros'] == sum(value == 0 for value in actual.values()),
                                  f'Country accounting in {key}, row {j}')
                        check(n == entry['satisfied'] + entry.get('supplementary', 0) and end == entry['latest'],
                              f'Coverage in {key}, row {j}')
                        _date(row[i+1], end, key, 'Нет данных')
                        _date(row[4], max(audits['macro']['coverage'][f][p.key]['latest'] for f in TABS), key)
                        values += n
                        latest = max(latest, end)
                    _date(home.cell(3+i, 5), latest, key)
                stats[sheet.title] = values
                latest_by_sheet[sheet.title] = latest
            verified[name] = dict(sha256=digest(file), bytes=file.stat().st_size, sheets=len(book.worksheets),
                                  populated_cells=sum(stats.values()), empty=[s for s, n in stats.items() if not n],
                                  last_periods=latest_by_sheet)
            print(name, sum(stats.values()), 'cells, empty:', verified[name]['empty'])
        finally:
            book.close()
    return verified


def report(audits):
    lines = ['## Economic workbooks', '', '| Product | Period | Filled | Planned | Missing |',
             '|---|---|---:|---:|---:|']
    totals = {}
    for product, audit in audits.items():
        totals[product] = {}
        for role, measures in audit['coverage'].items():
            counts = {field: sum(m[field] for m in measures.values())
                      for field in ('required', 'satisfied', 'missing')}
            check(counts['required'] == counts['satisfied'] + counts['missing'], 'Coverage mismatch')
            lines.append(f"| {product} | {role} | {counts['satisfied']} | {counts['required']} | {counts['missing']} |")
            totals[product][role] = counts
    print('\n'.join(lines))
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as out:
            print('\n'.join(lines), file=out)
    return totals


def build(stage, evidence, complete_only):
    from stratbox.core.execution.contracts import ExecutionSettings
    from stratbox.sdk.economic_marts import build_marts, pin_records, publish_marts

    as_of = datetime.now(timezone(timedelta(hours=3))).date()
    closing = as_of.replace(day=1) - timedelta(days=1)
    through = closing.isoformat()[:7]
    entries, selection = select(as_of, closing)
    print(f'Pinning {sum((RECORDS / e["path"]).stat().st_size for e in entries):,} bytes through {through}')
    records = pin_records(RECORDS, entries, through=through, as_of=as_of, compress=True)
    print('Running cascade.marts.build with', sum(len(t['data']) for t in records['tables']), 'payload bytes')
    settings = ExecutionSettings(max_plan_bytes=512 * 1024**2, max_admitted_plan_bytes=1024 * 1024**2,
                                 max_retained_bytes=1024 * 1024**2).with_parallelism(4)
    edition = build_marts(records, settings=settings)
    audits = {k: json.loads(v['audit']) for k, v in edition.items()}
    snapshot = edition['macro']['snapshot']
    release = release_id(through, snapshot)
    evidence.mkdir(parents=True, exist_ok=True)
    for k, result in edition.items():
        (evidence / f'{k}.json').write_bytes(result['audit'])
    for name in ('observations.jsonl.gz', 'gaps.jsonl.gz'):
        (evidence / name).write_bytes(edition['regional']['evidence'][name])
    region = audits['regional']
    totals = report(audits)
    print('Regional sources:', len(region['sources']), 'rejected:', len(region['rejected']),
          'unresolved geography keys:', len(region['unresolved']))
    print('Rejections:', str(region['rejected'][:8])[:1600])
    print('Geography:', str(region['unresolved'][:6])[:1200])
    print('Warnings:', str(region['warnings'])[:1200])
    check(not region['rejected'], 'A selected records file was rejected. See the regional audit.')
    # The SDK requires a fresh edition below wiki. Only the staging area uses this subdirectory.
    folder = stage / PRODUCT / release
    publish_marts(edition, folder, allow_partial=not complete_only)
    verified = check_books(folder, audits, closing, records)
    manifest = dict(format=1, release=release, through=through, as_of=str(as_of),
                    snapshot=snapshot, stratbox=STRATBOX_REVISION, input_commit=os.environ['GITHUB_SHA'],
                    run_id=os.environ['GITHUB_RUN_ID'], records_index_sha256=digest(INDEX),
                    selection=selection, records=audits['macro']['records'], workbooks=verified, totals=totals,
                    complete=all(part['complete'] for part in edition.values()),
                    coverage={k: v['coverage'] for k, v in audits.items()},
                    macro_revisions=len(audits['macro']['revisions']), regional_totals=region['totals'],
                    national_layout=audits['macro']['layout'], national_layout_sha256=audits['macro']['layout_sha256'],
                    country={k: v for k, v in audits['macro']['country'].items() if k != 'observations' and k != 'sources'},
                    unresolved_count=len(region['unresolved']), rejected=region['rejected'],
                    warnings=region['warnings'], qualifications=region['qualifications'])
    output = stage / REGISTRY / (release + '.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + '\n', encoding='utf-8')
    print('Verified', release, 'complete coverage:', manifest['complete'])


def _compare_national_membership(manifest, directory):
    """Compare the latest published plan. No values are sourced from previous editions."""
    plan = {row['key'] for row in manifest['national_layout']}
    check(plan and len(plan) == len(manifest['national_layout'])
          and all(set(items) == plan for items in manifest['coverage']['macro'].values()),
          'National layout and coverage disagree')
    previous = None
    for path in directory.glob('*.json'):
        if path.stem == manifest['release']:
            continue
        item = json.loads(path.read_bytes())
        if item['through'] <= manifest['through'] and (
                previous is None or int(item['run_id']) > int(previous['run_id'])):
            previous = item
    if previous is None:
        return
    before = set(previous['coverage']['macro']['monthly'])
    print('National indicators since', previous['release'], 'retained', len(plan & before),
          'added', len(plan - before), 'removed', len(before - plan))
    for key in sorted(before - plan):
        explanation = manifest['country']['excluded'].get(key)
        check(explanation and explanation.get('reason'), f'Unexplained loss of national indicator {key}')
        print('No longer present:', key, explanation)


def install(stage, paths):
    """The publishing job has no Stratbox environment and accepts only these five paths."""
    manifests = list((stage / REGISTRY).glob('*.json'))
    check(len(manifests) == 1, 'Expected one edition manifest')
    manifest = json.loads(manifests[0].read_bytes())
    release = release_id(manifest['through'], manifest['snapshot'])
    check(manifest['release'] == release and manifest['stratbox'] == STRATBOX_REVISION
          and manifest['input_commit'] == os.environ['GITHUB_SHA']
          and manifest['run_id'] == os.environ['GITHUB_RUN_ID']
          and manifest['records_index_sha256'] == digest(INDEX)
          and manifest['format'] == 1 and not manifest['rejected'], 'Stale or invalid edition')
    check(set(manifest['workbooks']) == NAMES, 'Incomplete four-book edition')
    _compare_national_membership(manifest, DATA / REGISTRY)
    registry = REGISTRY / (release + '.json')
    sources = {PRODUCT / name: PRODUCT / release / name for name in NAMES}
    sources[registry] = registry
    members = list(stage.rglob('*'))
    check(not any(p.is_symlink() for p in members)
          and {p.relative_to(stage) for p in members if p.is_file()} == set(sources.values()),
          'Unexpected staged paths')
    for rel, src in sources.items():
        dst = DATA / rel
        check(dst.resolve() == dst and dst.is_relative_to(DATA) and (not dst.exists() or dst.is_file()),
              'Invalid destination')
        if rel == registry:
            continue
        file = stage / src
        item = manifest['workbooks'][rel.name]
        check(file.stat().st_size == item['bytes'] and digest(file) == item['sha256'], f'Bad digest: {rel}')
        with zipfile.ZipFile(file) as package:
            check('xl/workbook.xml' in package.namelist() and package.testzip() is None, f'Damaged book: {rel}')
    # Preserve the first receipt for an identical edition. The four live files can
    # still differ, e.g. after the separate appendix step or an earlier snapshot.
    if (DATA / registry).is_file():
        old = json.loads((DATA / registry).read_bytes())
        check(old['snapshot'] == manifest['snapshot'] and old['stratbox'] == STRATBOX_REVISION
              and old['workbooks'] == manifest['workbooks'],
              'This release already exists with different contents')
        del sources[registry]
    changed = [rel for rel, src in sources.items()
               if not (DATA / rel).is_file() or digest(DATA / rel) != digest(stage / src)]
    if changed:
        with paths.open('xb') as stream:
            for rel in sorted(changed):
                dst = DATA / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(stage / sources[rel], dst)
                check(digest(dst) == digest(stage / sources[rel]), f'Incomplete copy: {rel}')
                stream.write(('data/' + rel.as_posix()).encode() + b'\0')
        print('Ready to commit:', sorted(map(str, changed)))
    else:
        print('The four verified files are already current.')
    check(all(digest(DATA / PRODUCT / name) == manifest['workbooks'][name]['sha256'] for name in NAMES),
          'Installed books do not match the edition')
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as out:
        print(f'changed={int(bool(changed))}', file=out)
        print(f'release={release}', file=out)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--build', type=Path, metavar='EVIDENCE')
    mode.add_argument('--publish', type=Path, metavar='PATHS')
    parser.add_argument('--complete-only', action='store_true')
    args = parser.parse_args()
    if args.build:
        build(args.stage, args.build, args.complete_only)
    else:
        install(args.stage, args.publish)
