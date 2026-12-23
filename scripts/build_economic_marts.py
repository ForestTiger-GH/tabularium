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

STRATBOX_REVISION = '607749775b841050183d5b48e0d25ea2b957b8bb'
DATA = Path(__file__).resolve().parents[1] / 'data'
RECORDS = DATA / 'records'
AUTHORITIES = RECORDS / 'russia/authorities'
INDEX = DATA / '_registry/economic-records.json'
PRODUCT = Path('wiki/economic-marts/russia')
REGISTRY = Path('_registry/economic-marts')
MACRO = 'Макроэкономическая_витрина.xlsx'
REGIONAL = {
    'monthly': 'Региональная_витрина_месячная.xlsx',
    'quarterly': 'Региональная_витрина_квартальная.xlsx',
    'annual': 'Региональная_витрина_годовая.xlsx',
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
    from stratbox.domains.fns.common.calendars import aligned, candidate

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


def check_books(folder, audits, through, records):
    """Read the actual XLSX packages again with an independent Excel reader."""
    from openpyxl import load_workbook
    from stratbox.actions.products.economic_marts.national import TABS
    from stratbox.actions.products.economic_marts.snapshot import catalogue
    from stratbox.actions.products.regional_mart.contracts import TOC
    from stratbox.actions.products.regional_mart.periods.catalog import calendar, sheets_for
    from stratbox.shared.reference.geography import ROWS

    axes = calendar(through)
    indicators = catalogue(records['tables'])
    verified = {}
    for period, name in [(None, MACRO), *REGIONAL.items()]:
        file = folder / name
        book = load_workbook(file, keep_links=False)
        try:
            plans = list(sheets_for(role=period)) if period else []
            titles = [p.name for p in plans] if period else list(TABS.values())
            check(book.sheetnames == [TOC, *titles], f'Unexpected tabs in {name}')
            home = book.worksheets[0]
            targets = [row for row in home.iter_rows(min_row=3, max_col=4)
                       if row[3].hyperlink]
            check(len(targets) == len(plans or indicators), f'Contents count in {name}')
            stats = {}
            for i, sheet in enumerate(book.worksheets[1:]):
                role = period or list(TABS)[i]
                key = name + '/' + sheet.title
                link = sheet['A1']
                check(link.value == 'ГЛАВНАЯ' and link.hyperlink.location == f"'{TOC}'!A1"
                      and link.fill.fgColor.rgb.endswith('FFEA00'), f'Home link in {key}')
                check(sheet.freeze_panes == ('B7' if period else 'D7') and sheet['A7'].value,
                      f'Pane or first observation in {key}')
                start = 2 if period else 4
                dates = tuple(sheet.cell(6, j).value.date() for j in range(start, start + len(axes[role])))
                check(dates == axes[role], f'Dates in {key}')
                if period:
                    p, row = plans[i], targets[i]
                    check([cell.value for cell in row[:3]] == [p.title, p.unit, p.source]
                          and row[3].hyperlink.target == p.report
                          and row[0].hyperlink.location == "'" + p.name.replace("'", "''") + "'!A1",
                          f'Source or contents link in {key}')
                    check((sheet['B3'].value, sheet['B4'].value, sheet['A6'].value)
                          == (p.title, p.unit, 'Территория'), f'Heading in {key}')
                    check([sheet.cell(j, 1).value for j in range(7, sheet.max_row + 1)]
                          == [r.display_ru for r in ROWS], f'Territories in {key}')
                    counts = audits['regional']['coverage'][role][p.metric_id]
                    expected = counts['observed'] + counts['calculated']
                else:
                    check([c.value for c in sheet[6][:3]] == ['Показатель', 'Ведомство', 'Единица измерения']
                          and sheet.max_row == len(indicators) + 6, f'Heading in {key}')
                    for j, p in enumerate(indicators, 7):
                        check([sheet.cell(j, c).value for c in (1, 2, 3)] == [p.title, p.publisher, p.unit]
                              and not sheet.cell(j, 2).hyperlink and targets[j-7][0].value == p.title
                              and targets[j-7][i+1].hyperlink.location == f"'{sheet.title}'!A{j}",
                              f'Indicator or links in {key}, row {j}')
                    expected = sum(c['satisfied'] for c in audits['macro']['coverage'][role].values())
                values = sum(value is not None for row in sheet.iter_rows(
                    min_row=7, min_col=start, max_col=start + len(dates) - 1, values_only=True) for value in row)
                check(values == expected, f'{key}: {values} cells, expected {expected}')
                stats[sheet.title] = values
            verified[name] = dict(sha256=digest(file), bytes=file.stat().st_size, sheets=len(book.worksheets),
                                  populated_cells=sum(stats.values()), empty=[s for s, n in stats.items() if not n])
            print(name, verified[name])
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
                    unresolved_count=len(region['unresolved']), rejected=region['rejected'],
                    warnings=region['warnings'], qualifications=region['qualifications'])
    output = stage / REGISTRY / (release + '.json')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + '\n', encoding='utf-8')
    print('Verified', release, 'complete coverage:', manifest['complete'])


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
    registry = REGISTRY / (release + '.json')
    folder = PRODUCT / release
    expected = {registry, *(folder / name for name in NAMES)}
    members = list(stage.rglob('*'))
    check(not any(p.is_symlink() for p in members)
          and {p.relative_to(stage) for p in members if p.is_file()} == expected,
          'Unexpected staged paths')
    for rel in expected:
        dst = DATA / rel
        check(dst.resolve() == dst and dst.is_relative_to(DATA), 'Invalid destination')
        if rel == registry:
            continue
        file = stage / rel
        item = manifest['workbooks'][rel.name]
        check(file.stat().st_size == item['bytes'] and digest(file) == item['sha256'], f'Bad digest: {rel}')
        with zipfile.ZipFile(file) as package:
            check('xl/workbook.xml' in package.namelist() and package.testzip() is None, f'Damaged book: {rel}')
    unchanged = (DATA / registry).exists() or (DATA / folder).exists()
    if unchanged:
        old = json.loads((DATA / registry).read_bytes())
        check(old['snapshot'] == manifest['snapshot'] and old['stratbox'] == STRATBOX_REVISION
              and old['workbooks'] == manifest['workbooks']
              and all(digest(DATA / folder / n) == manifest['workbooks'][n]['sha256'] for n in NAMES),
              'This release already exists with different contents')
        print('The verified edition is already published.')
    else:
        with paths.open('xb') as stream:
            for rel in sorted(expected):
                dst = DATA / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(stage / rel, dst)
                check(digest(dst) == digest(stage / rel), f'Incomplete copy: {rel}')
                stream.write(('data/' + rel.as_posix()).encode() + b'\0')
        print('Ready to commit:', folder, registry)
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as out:
        print(f'changed={int(not unchanged)}', file=out)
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
