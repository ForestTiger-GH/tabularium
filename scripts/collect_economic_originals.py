"""Manual acquisition of economic originals. The publishing process needs only Python and Git."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import asdict
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

sys.dont_write_bytecode = True
if __package__:
    from .corpus_paths import ORIGINALS, require_layout
else:
    from corpus_paths import ORIGINALS, require_layout

ROOT = Path(__file__).resolve().parents[1]
STRATBOX_REVISION = '16df4648d0ee54a7a963d034e625823fcd204702'
FAMILIES = ('bank', 'industries', 'escrow', 'population', 'national', 'regions', 'budget')
BASE = 'russia/authorities/'
FOLDERS = {
    'cbr': (r'[0-9]{2}_[0-9]{2}_[A-Za-z0-9_-]+\.xlsx', 'Bank of Russia rolling statistics and dated series'),
    'cbr/debt-0105a': (r'01_05_A_Debt_corp_\d{8}\.xlsx', 'Corporate debt by economic activity'),
    'cbr/issuance-0104a': (r'01_04_A_New_loans_corp_\d{8}\.xlsx', 'Corporate lending by economic activity'),
    'cbr/project-finance': (r'\d{8}\.(?:xlsx|html)', 'Project finance and escrow by reporting date'),
    'minfin': (r'annex[368]-(?:monthly|quarterly|annual)\.xlsx', 'Ministry of Finance budget publications'),
    'rosstat': (r'(?!)', 'Rosstat publications'),
    'rosstat/short-term-indicators': (r'\d{4}-\d{2}\.xlsx', 'Short-term economic indicators'),
    'rosstat/socioeconomic-regions': (r'info-stat-\d{2}-\d{4}\.(?:zip|rar)', 'Regional economic releases'),
    'rosstat/population-municipalities': (
        r'(?:BUL_MO_\d{4}\.(?:xlsx|zip|rar)|Chisl_MO_01-01-\d{4}\.xlsx)', 'Population by municipality'),
}
MAX_FILE = 96 * 1024**2
BUDGET = 768 * 1024**2


def _git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def _clean():
    require_layout(ROOT)
    if _git('status', '--porcelain', '--untracked-files=all', '--ignored=matching'):
        raise ValueError('Use a clean checkout, including ignored paths.')
    return _git('rev-parse', 'HEAD').decode().strip()


def _outside(value):
    path = Path(value).absolute()
    if path.resolve() != path or path.is_relative_to(ROOT) or ROOT.is_relative_to(path):
        raise ValueError('Use a separate temporary directory outside the corpus.')
    return path


def destination(root, name):
    key = PurePosixPath(name)
    folder = str(key.parent).removeprefix(BASE)
    if (str(key) != name or not name.startswith(BASE) or folder not in FOLDERS
            or not re.fullmatch(FOLDERS[folder][0], key.name, re.ASCII | re.IGNORECASE)):
        raise ValueError(f'Unapproved originals path: {name!r}')
    path = root / ORIGINALS / key
    if path.resolve() != path or path.is_symlink():
        raise ValueError('Redirected path.')
    root_dir = root / ORIGINALS
    for part in key.parts:
        if (root_dir / part).is_symlink():
            raise ValueError('Redirected name in the approved route.')
        if root_dir.is_dir() and any(p.name.casefold() == part.casefold() and p.name != part
                                      for p in root_dir.iterdir()):
            raise ValueError('Case collision.')
        root_dir = root_dir / part
    return path


def _check_body(file, entry):
    if (not file.is_file() or file.resolve() != file or not 0 < file.stat().st_size <= MAX_FILE
            or file.stat().st_size != entry['size']):
        raise ValueError('Unexpected artifact size or file type.')
    body = file.read_bytes()
    if sha256(body).hexdigest() != entry['sha256']:
        raise ValueError('Changed original.')
    extension = PurePosixPath(entry['path']).suffix.lower()
    if extension in ('.xlsx', '.zip'):
        with ZipFile(file) as archive:
            items = archive.infolist()
            if (not items or len(items) > 20000 or sum(item.file_size for item in items) > 1024**3
                    or any(item.flag_bits & 1 for item in items)
                    or extension == '.xlsx' and not {'[Content_Types].xml', 'xl/workbook.xml'} <= set(archive.namelist())
                    or archive.testzip() is not None):
                raise ValueError('Damaged archive or workbook.')
    elif extension == '.rar' and not body.startswith(b'Rar!\x1a\x07'):
        raise ValueError('Invalid RAR publication.')
    elif extension == '.html' and b'<table' not in body.lower():
        raise ValueError('Missing report table.')


def _publish(root, bundle, head, manifest_hash):
    index = bundle / 'manifest.json'
    if index.resolve() != index or index.stat().st_size > 4 * 1024**2:
        raise ValueError('Invalid manifest.')
    raw = index.read_bytes()
    if sha256(raw).hexdigest() != manifest_hash:
        raise ValueError('Manifest digest mismatch.')
    manifest = json.loads(raw)
    if manifest['base'] != head or manifest['stratbox'] != STRATBOX_REVISION:
        raise ValueError('Checkout or acquisition version changed.')
    writes, seen, size = {}, set(), 0
    for entry in manifest['entries']:
        name = entry['path']
        dest = destination(root, name)
        file = bundle / 'payload' / name
        size += entry['size']
        if name.casefold() in seen or size > BUDGET or entry['status'] not in ('new', 'revised'):
            raise ValueError('Invalid batch or duplicate path.')
        seen.add(name.casefold())
        _check_body(file, entry)
        old = sha256(dest.read_bytes()).hexdigest() if dest.exists() else ''
        if old != entry['before'] or bool(old) != (entry['status'] == 'revised'):
            raise ValueError('Original changed after inventory.')
        writes[dest] = (file, entry['sha256'], old)
        parent = dest.parent
        while parent != root / ORIGINALS / BASE:
            route = parent.relative_to(root / ORIGINALS / BASE).as_posix()
            readme = parent / 'README.md'
            if readme.is_symlink():
                raise ValueError('Redirected route note.')
            if not readme.exists() and readme not in writes:
                note = ('# ' + FOLDERS[route][1] + '\n\nOriginal publications retained byte for byte. '
                        'Only dated series use subdirectories.\n').encode()
                writes[readme] = (note, sha256(note).hexdigest(), '')
            parent = parent.parent
    files = {f for f in bundle.rglob('*') if f.is_file() or f.is_symlink()}
    if files != {index, *(bundle / 'payload' / item['path'] for item in manifest['entries'])}:
        raise ValueError('Undeclared bundle contents.')
    backups, created = {}, []
    with tempfile.TemporaryDirectory(dir=bundle.parent) as tmp:
        try:
            for dest, (source, digest, old) in writes.items():
                if dest.resolve() != dest or (sha256(dest.read_bytes()).hexdigest() if dest.exists() else '') != old:
                    raise ValueError('Destination changed before installation.')
                parent = dest.parent
                while not parent.exists():
                    created.append(parent)
                    parent = parent.parent
                dest.parent.mkdir(parents=True, exist_ok=True)
                backup = Path(tmp) / str(len(backups)) if old else None
                if backup:
                    shutil.copy2(dest, backup)
                backups[dest] = backup
                with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as out:
                    temp = Path(out.name)
                    try:
                        if isinstance(source, bytes):
                            out.write(source)
                        else:
                            with source.open('rb') as stream:
                                shutil.copyfileobj(stream, out)
                    except BaseException:
                        out.close()
                        temp.unlink(missing_ok=True)
                        raise
                try:
                    if sha256(temp.read_bytes()).hexdigest() != digest:
                        raise ValueError('Copy verification failed.')
                    temp.chmod(0o644)
                    os.replace(temp, dest)
                finally:
                    temp.unlink(missing_ok=True)
        except BaseException:
            for dest, backup in reversed(list(backups.items())):
                if backup:
                    shutil.copy2(backup, dest)
                else:
                    dest.unlink(missing_ok=True)
            for path in sorted(set(created), key=lambda p: len(p.parts), reverse=True):
                path.rmdir()
            raise
    return sorted(dest.relative_to(root).as_posix() for dest in writes)


def _report(results):
    counts = Counter(item.status for item in results)
    lines = ['## Economic originals', '', f'Stratbox `{STRATBOX_REVISION}`', '',
             '| Decision | Issues |', '|---|---:|', *[f'| {key} | {count} |' for key, count in sorted(counts.items())]]
    failures = [r for r in results if r.status not in ('new', 'revised', 'planned', 'retained')]
    if failures:
        lines.extend(['', '### Unavailable or deferred issues', ''])
        for item in failures:
            reason = re.sub(r'[^A-Za-z0-9_ .:-]', ' ', item.reason)[:150]
            lines.append(f'- {item.target} {item.issue} — {item.status} {reason}')
    lines.extend(['', '<details><summary>Originals by destination</summary>', '',
                  '| Source | Issue | Decision | Location | Bytes | SHA-256 |',
                  '|---|---|---|---|---:|---|'])
    for item in results:
        if not item.path:
            continue
        digest = item.sha256 or item.before
        checksum = f'`{digest}`' if digest else '—'
        if digest and not item.sha256:
            checksum = 'prior ' + checksum
        lines.append(f'| `{item.target}` | {item.issue or "current"} | {item.status} | '
                     f'`{ORIGINALS}/{item.path}` | {item.size or "—"} | {checksum} |')
    lines.extend(['', '</details>'])
    return lines, failures


def _fetch(args, bundle, head):
    from stratbox.sdk.economic_originals import DEFAULT_FAMILIES, collect_originals

    def progress(item, done, total):
        print(f'{done}/{total} remaining={total-done} {item.target} {item.issue} {item.status}', flush=True)

    payload = bundle / 'payload'
    payload.mkdir(parents=True)
    results = collect_originals(ROOT / ORIGINALS, payload, start=args.start, stop=args.stop,
        families=DEFAULT_FAMILIES if args.family == 'all' else (args.family,),
        refresh=args.refresh, preview=not args.write, budget=BUDGET, progress=progress)
    if _clean() != head:
        raise ValueError('Checkout changed during collection.')
    lines, failures = _report(results)
    print('\n'.join(lines))
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with _outside(os.environ['GITHUB_STEP_SUMMARY']).open('a', encoding='utf-8') as out:
            print('\n'.join(lines), file=out)
    if not results or len(failures) == len(results):
        raise ValueError('No usable issue in this selection. See acquisition decisions.')
    entries = [asdict(r) for r in results if r.status in ('new', 'revised')]
    for entry in entries:
        destination(ROOT, entry['path'])
    body = json.dumps(dict(base=head, stratbox=STRATBOX_REVISION, entries=entries), sort_keys=True).encode()
    (bundle / 'manifest.json').write_bytes(body)
    digest = sha256(body).hexdigest()
    if os.getenv('GITHUB_OUTPUT'):
        with _outside(os.environ['GITHUB_OUTPUT']).open('a', encoding='utf-8') as out:
            print(f'manifest_sha={digest}', file=out)
            print(f'changed={len(entries)}', file=out)
    return digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--family', choices=('all', *FAMILIES), default='all')
    parser.add_argument('--start', default='2019-12')
    parser.add_argument('--stop', default=None)
    parser.add_argument('--refresh', action='store_true')
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--bundle')
    parser.add_argument('--publish', metavar='MANIFEST_SHA')
    parser.add_argument('--paths-file')
    args = parser.parse_args()
    head = _clean()
    with tempfile.TemporaryDirectory(prefix='economic-originals-') as tmp:
        bundle = _outside(args.bundle or Path(tmp) / 'bundle')
        if args.publish:
            if not args.bundle or not args.paths_file or not args.write:
                parser.error('Publishing requires a verified bundle, path list and --write.')
            digest = args.publish
        else:
            if bundle.exists():
                raise ValueError('Use a new bundle directory.')
            digest = _fetch(args, bundle, head)
            if args.bundle or not args.write:
                return
        names = _publish(ROOT, bundle, head, digest)
        if args.paths_file:
            _outside(args.paths_file).write_bytes(b''.join(name.encode() + b'\0' for name in names))
        print(f'Installed {len(names)} files in {ORIGINALS}.')


if __name__ == '__main__':
    main()
