"""Independent, offline originals -> records stage for Tabularium.

Discover real input paths, stage each publication as a unit outside the checkout
and allow a separate publisher to install only verified records and their index.
"""
from __future__ import annotations

import argparse
import csv
from datetime import date, datetime, timedelta, timezone
from hashlib import file_digest
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import traceback

sys.dont_write_bytecode = True
if __package__:
    from .corpus_paths import require_layout
else:
    from corpus_paths import require_layout

STRATBOX_REVISION = '48fc6e8be26b7b0188c223ace48f972fd2af81c0'
# Preserve the original parser revisions for reviewed, unchanged routes.
# This revision changes only population hierarchy rules relative to its parent.
COMPATIBLE = {
    ('16df4648d0ee54a7a963d034e625823fcd204702', '48fc6e8be26b7b0188c223ace48f972fd2af81c0'):
        frozenset({'bank', 'debt', 'issuance', 'escrow'}),
    ('1899420d27ffd52463a10ffb45c23b8e82f13c42', '48fc6e8be26b7b0188c223ace48f972fd2af81c0'):
        frozenset({'budget'}),
    ('5f68412ed0bf639651d07233831817d7733ea09b', '48fc6e8be26b7b0188c223ace48f972fd2af81c0'):
        frozenset({'regions', 'national'}),
}
ROOT = Path(__file__).resolve().parents[1]
BASE = Path('russia/authorities')
SOURCES = ROOT / 'data/originals' / BASE
RECORDS = ROOT / 'data/records' / BASE
INDEX = ROOT / 'data/_registry/economic-records.json'
LIMIT = 96 * 1024**2
ROUTES = {
    'bank': ('cbr', r'[0-9]{2}_[0-9]{2}_[a-zA-Z0-9_-]+\.xlsx', 3),
    'debt': ('cbr/debt-0105a', r'01_05_A_Debt_corp_[0-9]{8}\.xlsx', 3),
    'issuance': ('cbr/issuance-0104a', r'01_04_A_New_loans_corp_[0-9]{8}\.xlsx', 3),
    'escrow': ('cbr/project-finance', r'[0-9]{8}\.(?:xlsx|html)', 2),
    'budget': ('minfin', r'annex[368]-(?:monthly|quarterly|annual)\.xlsx', 1),
    'population': ('rosstat/population-municipalities',
                   r'(?:BUL_MO_[0-9]{4}\.(?:zip|rar|xlsx)|Chisl_MO_01-01-[0-9]{4}\.xlsx)', 3),
    'national': ('rosstat/short-term-indicators', r'[0-9]{4}-[0-9]{2}\.xlsx', 7),
    'regions': ('rosstat/socioeconomic-regions', r'info-stat-[0-9]{2}-[0-9]{4}\.(?:zip|rar)', 1),
}
FISCAL = {'3': 'fedbud', '6': 'subbud', '8': 'conbud'}
PERIOD = {'monthly': 'M', 'quarterly': 'Q', 'annual': 'Y'}


def digest(path):
    with path.open('rb') as stream:
        return file_digest(stream, 'sha256').hexdigest()


def direct(path):
    if path.resolve() != path or path.is_symlink():
        raise ValueError(f'Redirected path {path}')
    return path


def external(path):
    path = direct(Path(path).absolute())
    if path.is_relative_to(ROOT) or ROOT.is_relative_to(path):
        raise ValueError('Use storage outside the checkout.')
    return path


def clean():
    require_layout(ROOT)
    call = lambda *args: subprocess.check_output(['git', '-C', str(ROOT), *args])
    if call('status', '--porcelain', '--untracked-files=all', '--ignored=matching'):
        raise ValueError('Start from a clean checkout.')
    return call('rev-parse', 'HEAD').decode().strip()


def inventory(family):
    root, rule, _ = ROUTES[family]
    folder = direct(SOURCES / root)
    result = []
    if folder.is_dir():
        for path in sorted(folder.iterdir()):
            if re.fullmatch(rule, path.name):
                if not direct(path).is_file() or not 0 < path.stat().st_size <= LIMIT:
                    raise ValueError(f'Invalid source {path.name}')
                result.append(path)
    return result


def plan(selected):
    jobs = {}
    for family in ROUTES if selected == 'all' else [selected]:
        files = inventory(family)
        pieces = min(ROUTES[family][2], len(files))
        for n in range(pieces):
            jobs[f'{family}-{n}'] = files[n::pieces]
    return jobs


def load_index():
    if not direct(INDEX).exists():
        return {}
    index = json.loads(INDEX.read_bytes())
    if index['format'] != 1:
        raise ValueError('Unknown records index')
    return index['releases']


def name_of(family, path, role, stamp):
    """Independent host allowlist. No renderer, network, extraction or source rules here."""
    folder = path.parent.relative_to(SOURCES)
    if family == 'population':
        op = path.name.startswith('Chisl')
        year = path.stem[-4:]
        if role == 'averages' and not op:
            return folder / f'{int(year)-1}_POPULATION-AVG.csv'
        tag = {'regions': '', 'municipalities': '-MUN', 'localities': '-LOC'}[role]
        return folder / (year + '-01-01_POPULATION' + tag + ('-OP' if op else '') + '.csv')
    if family == 'budget' and role == 'budget':
        number, basis = path.stem[5:].split('-')
        stamp = date.fromisoformat(stamp).isoformat()
        return folder / FISCAL[number] / f'{stamp}_ANNEX{number}-{PERIOD[basis]}.csv'
    if role != 'observations' or family == 'budget':
        raise ValueError('Unauthorized record type')
    return folder / (path.stem + '.csv')


def checked_csv(path):
    if not direct(path).is_file() or not 0 < path.stat().st_size <= LIMIT:
        raise ValueError(f'Invalid CSV size for {path.name} ({path.stat().st_size} bytes)')
    csv.field_size_limit(2 * 1024**2)
    with path.open(encoding='utf-8', newline='') as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader)
        if not header or not all(header) or len(set(header)) != len(header):
            raise ValueError('Missing or duplicated CSV columns')
        count = 0
        for count, row in enumerate(reader, 1):
            if len(row) != len(header):
                raise ValueError(f'Ragged CSV at {reader.line_num}')
        if not count:
            raise ValueError('No rows')
    return count


def tables(item, path):
    roles = set()
    for entry in item['tables']:
        role = entry['role']
        relative = name_of(item['family'], path, role, item['available_on'])
        if role in roles or entry['path'] != (BASE / relative).as_posix():
            raise ValueError('Unexpected role or output path')
        roles.add(role)
        yield relative, entry
    if not roles or (item['family'] == 'population' and not {'regions', 'municipalities'} <= roles):
        raise ValueError('Incomplete table set')


def inspect(item, path, root, *, parse=True):
    for relative, entry in tables(item, path):
        output = direct(root / relative)
        if (not output.is_file() or output.stat().st_size != entry['bytes']
                or digest(output) != entry['sha256']
                or parse and checked_csv(output) != entry['rows']):
            raise ValueError(f'Record integrity failure {relative}')


def compatible(item):
    return (item['stratbox'] == STRATBOX_REVISION or
            item['family'] in COMPATIBLE.get((item['stratbox'], STRATBOX_REVISION), ()))


def pending(jobs, mode, index):
    """Skip a whole worker only after checking all of its source and table bytes."""
    if mode == 'rebuild':
        return jobs, []
    needed, retained = {}, []
    for job, sources in jobs.items():
        family = job.rsplit('-', 1)[0]
        verified = []
        for source in sources:
            key = source.relative_to(SOURCES).as_posix()
            item = index.get(key)
            if (not item or item['source'] != key or item['family'] != family
                    or not compatible(item) or digest(source) != item['source_sha256']):
                break
            try:
                inspect(item, source, RECORDS, parse=False)
            except (OSError, ValueError):
                break
            verified.append((family, key, 'retained', len(item['tables']),
                             sum(t['rows'] for t in item['tables'])))
        if len(verified) == len(sources):
            retained.extend(verified)
        else:
            needed[job] = sources
    return needed, retained


def extract(box, family, source, stamp, stage, previous, mode):
    from economic_records_stratbox import identify, convert
    key = source.relative_to(SOURCES).as_posix()
    checksum = digest(source)
    target, issue = identify(family, source)
    previous = previous.get(key)
    if previous and previous['source_sha256'] == checksum:
        stamp = previous['available_on']
        if (mode == 'update' and compatible(previous)
                and previous['target'] == target and previous['issue'] == issue):
            try:
                inspect(previous, source, RECORDS, parse=False)
            except ValueError:
                pass
            else:
                return 'retained', previous
    item = dict(source=key, source_sha256=checksum, family=family, target=target, issue=issue,
                available_on=stamp, stratbox=STRATBOX_REVISION, tables=[])
    with tempfile.TemporaryDirectory(dir=stage.parent) as tmp:
        folder = Path(tmp)
        for name, role, schema, count in convert(box, item, source, folder):
            relative = name_of(family, source, role, stamp)
            if name != relative.name or not count:
                raise ValueError(f'Invalid table name or count {name}')
            output = direct(folder / name)
            item['tables'].append(dict(path=(BASE / relative).as_posix(), role=role, schema=schema,
                                       rows=count, bytes=output.stat().st_size, sha256=digest(output)))
        outputs = list(tables(item, source))
        for relative, entry in outputs:
            file = folder / relative.name
            if checked_csv(file) != entry['rows']:
                raise ValueError('CSV count does not match the parser')
        for relative, entry in outputs:
            out = stage / 'payload' / relative
            out.parent.mkdir(exist_ok=True, parents=True)
            if out.exists():
                raise ValueError('Duplicate issue')
            (folder / relative.name).replace(out)
    return 'built', item


def worker(args, head, jobs):
    from stratbox.sdk import StrategyBox
    stage = external(args.directory)
    stage.mkdir(parents=True)
    family = args.worker.rsplit('-', 1)[0]
    stamp = datetime.now(timezone(timedelta(hours=3))).date().isoformat()
    previous = load_index()
    results = []
    paths = jobs[args.worker]
    with StrategyBox(providers={'http': None}, provider_discovery=False) as box:
        for i, path in enumerate(paths, 1):
            print(f'{args.worker} {i}/{len(paths)} remaining={len(paths)-i} {path.name}', flush=True)
            try:
                status, item = extract(box, family, path, stamp, stage, previous, args.mode)
            except Exception as exc:
                traceback.print_exc(limit=12)
                status, item = 'failed', dict(source=path.relative_to(SOURCES).as_posix(),
                    error=f'{type(exc).__name__} {getattr(exc, "code", "")} {str(exc)[:300]}')
            results.append(dict(status=status, item=item))
            print(status, [(e['role'], e['rows'], e['bytes']) for e in item.get('tables', [])], flush=True)
    if clean() != head:
        raise ValueError('Checkout changed during processing')
    (stage / 'manifest.json').write_text(json.dumps(dict(base=head, worker=args.worker,
        stratbox=STRATBOX_REVISION, results=results), sort_keys=True, default=str), encoding='utf-8')


NOTES = {
    'cbr/debt-0105a': 'Bank of Russia corporate debt by activity',
    'cbr/issuance-0104a': 'Bank of Russia corporate loan issuance by activity',
    'cbr/project-finance': 'Bank of Russia project finance and escrow',
    'rosstat/short-term-indicators': 'Rosstat short-term economic indicators',
    'rosstat/socioeconomic-regions': 'Rosstat regional industrial production',
    'minfin': 'Ministry of Finance budget records',
    'minfin/fedbud': 'Federal budget, Annex 3',
    'minfin/conbud': 'Consolidated budget, Annex 8',
    'minfin/subbud': 'Regional budgets, Annex 6',
}


def protected_population(path, item):
    if item['family'] != 'population':
        return False
    with path.open(encoding='utf-8-sig', newline='') as stream:
        first = next(csv.DictReader(stream), {})
    return (first.get('source_sha256') == item['source_sha256']
            and first.get('issue_id') == item['issue'] and 'cell_evidence' in first)


def publish(args, head, jobs):
    batches = external(args.directory)
    index = load_index()
    jobs, summaries = pending(jobs, args.mode, index)
    files, seen = {}, set()
    errors = 0
    for name, sources in jobs.items():
        folder = direct(batches / name)
        manifest = direct(folder / 'manifest.json')
        if not manifest.is_file():
            raise ValueError(f'No delivery from {name}')
        batch = json.loads(manifest.read_bytes())
        if batch['base'] != head or batch['worker'] != name or batch['stratbox'] != STRATBOX_REVISION:
            raise ValueError('Batch does not belong to this checkout')
        expected = {manifest}
        for source, row in zip(sources, batch['results'], strict=True):
            family = name.rsplit('-', 1)[0]
            key = source.relative_to(SOURCES).as_posix()
            status, item = row['status'], row['item']
            if item['source'] != key:
                raise ValueError('Source inventory mismatch')
            if status == 'failed':
                print(f'Failed {key} {item["error"]}', flush=True)
                errors += 1
                summaries.append((family, key, status, 0, 0))
                continue
            if (item['family'] != family or item['source_sha256'] != digest(source)
                    or not compatible(item)
                    or status == 'built' and item['stratbox'] != STRATBOX_REVISION):
                raise ValueError(f'Input changed {key}')
            old = index.get(key)
            if status == 'retained' and old == item:
                inspect(item, source, RECORDS, parse=False)
            elif status == 'built':
                inspect(item, source, folder / 'payload')
            else:
                raise ValueError(f'Unexpected disposition for {key}')
            old_hashes = {t['path']: t['sha256'] for t in (old or {}).get('tables', [])}
            for relative, entry in tables(item, source):
                dest = direct(RECORDS / relative)
                if dest in seen:
                    raise ValueError(f'Conflicting releases {relative}')
                seen.add(dest)
                if status == 'built':
                    payload = folder / 'payload' / relative
                    expected.add(payload)
                    if dest.exists():
                        before = digest(dest)
                        if before == entry['sha256']:
                            continue
                        if old_hashes.get(entry['path']) != before and not protected_population(dest, item):
                            raise ValueError(f'Unmanaged or locally changed CSV {relative}')
                    files[dest] = payload
            index[key] = item
            summaries.append((family, key, status, len(item['tables']), sum(t['rows'] for t in item['tables'])))
        if expected != {p for p in folder.rglob('*') if p.is_file() or p.is_symlink()}:
            raise ValueError(f'Unexpected batch contents for {name}')
    for relative, title in NOTES.items():
        folder = direct(RECORDS / relative)
        note = direct(folder / 'README.md')
        if not note.exists() and any(p.is_relative_to(folder) for p in files):
            if relative == 'minfin':
                info = ('See [federal](fedbud/), [consolidated](conbud/) and [regional](subbud/) tables. '
                        'The filename date is the local edition date. The headings identify observation periods.')
            elif relative.startswith('minfin/'):
                info = 'One validated matrix per frequency and retained edition. Preserve the published period basis.'
            else:
                info = ('A separate CSV preserves the native observations of each stored release. '
                        'Keep revision dates distinct. The corresponding publisher files are in originals.')
            files[note] = ('# ' + title + '\n\n' + info + '\n').encode()
    if index:
        body = (json.dumps(dict(format=1, releases=index), ensure_ascii=False,
                           indent=2, sort_keys=True) + '\n').encode()
        if not INDEX.exists() or INDEX.read_bytes() != body:
            files[INDEX] = body
    if clean() != head:
        raise ValueError('Checkout changed before installation')
    names = []
    for dest, src in files.items():
        dest.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(src, bytes):
            dest.write_bytes(src)
        else:
            checksum = digest(src)
            shutil.move(src, dest)
            if digest(dest) != checksum:
                raise ValueError(f'Copy verification failed {dest}')
        names.append(dest.relative_to(ROOT).as_posix())
    report = ['## Economic records', '', '| Family | Built | Retained | Failed | CSV | Rows |',
              '|---|---:|---:|---:|---:|---:|']
    for family in ROUTES:
        items = [s for s in summaries if s[0] == family]
        if items:
            totals = [sum(s[2] == v for s in items) for v in ('built', 'retained', 'failed')]
            totals.extend(sum(s[k] for s in items) for k in (3, 4))
            report.append('| ' + family + ' | ' + ' | '.join(map(str, totals)) + ' |')
    report.extend(['', *['- Failed ' + s[1] for s in summaries if s[2] == 'failed']])
    print('\n'.join(report))
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with external(os.environ['GITHUB_STEP_SUMMARY']).open('a', encoding='utf-8') as out:
            print('\n'.join(report), file=out)
    external(args.paths_file).write_bytes(b''.join(p.encode() + b'\0' for p in sorted(names)))
    with external(os.environ['GITHUB_OUTPUT']).open('a', encoding='utf-8') as out:
        print(f'failed={errors}', file=out)
        print(f'changed={len(names)}', file=out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--family', choices=('all', *ROUTES), default='all')
    parser.add_argument('--mode', choices=('update', 'rebuild'), default='update')
    stages = parser.add_mutually_exclusive_group()
    stages.add_argument('--worker')
    stages.add_argument('--publish', action='store_true')
    parser.add_argument('--directory')
    parser.add_argument('--paths-file')
    args = parser.parse_args()
    head = clean()
    jobs = plan(args.family)
    if args.worker:
        worker(args, head, jobs)
    elif args.publish:
        if not args.paths_file or not os.getenv('GITHUB_OUTPUT'):
            parser.error('Installation requires the Actions host and an explicit allowlist file.')
        publish(args, head, jobs)
    else:
        print(f'{sum(map(len, jobs.values()))} available original files')
        jobs, retained = pending(jobs, args.mode, load_index())
        print(f'{len(retained)} verified releases in unchanged batches')
        for key, sources in jobs.items():
            print(f'{key} {len(sources)} originals')
        if os.getenv('GITHUB_OUTPUT'):
            with external(os.environ['GITHUB_OUTPUT']).open('a', encoding='utf-8') as out:
                matrix = [dict(worker=key, folder=ROUTES[key.rsplit('-', 1)[0]][0]) for key in jobs]
                print('jobs=' + json.dumps(matrix), file=out)


if __name__ == '__main__':
    main()
