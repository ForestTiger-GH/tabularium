"""Local Stratbox bindings. All statistical interpretation belongs to the pinned source package."""
from __future__ import annotations

import csv
from datetime import datetime
from hashlib import sha256
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlsplit

from stratbox.domains.cbr.domain import DOMAIN
from stratbox.domains.minfin import records as fiscal
from stratbox.domains.rosstat.common.population import compact, editions, records as population
from stratbox.sdk.economic_originals import SCOPE
from stratbox.sdk.space.acquisition.sources import invoke
from stratbox.sdk.space.acquisition.writer import _stage, record_rows
from stratbox.shared.data.materials.carriers import Material

BANK = {Path(urlsplit(DOMAIN.series[t].publication.locator).path).name: t for t in SCOPE['bank']}
BUDGET = {f'annex{n}-{t.split(".")[-1]}.xlsx': t
          for t in SCOPE['budget'] for n in [{'fedbud': 3, 'conbud': 8, 'subbud': 6}[t.split('.')[1]]]}


def identify(family, path):
    name = path.name
    if family == 'population':
        target, issue = editions.candidate(name)
        if (target, issue) not in editions.LAYOUTS:
            raise ValueError(f'No reviewed population layout for {name}')
    elif family == 'bank':
        target, issue = BANK[name], 'rolling'
    elif family == 'budget':
        target, issue = BUDGET[name], 'rolling'
    elif family in ('debt', 'issuance'):
        target, = (t for t in SCOPE['industries'] if t.split('.')[-1].startswith(family + '_'))
        issue = datetime.strptime(path.stem[-8:], '%Y%m%d').date().isoformat()
    else:
        target, = SCOPE[family]
        if family == 'escrow':
            issue = datetime.strptime(path.stem, '%d%m%Y').date().isoformat()
        elif family == 'regions':
            issue = datetime.strptime(path.stem, 'info-stat-%m-%Y').strftime('%Y-%m')
        else:
            issue = datetime.strptime(path.stem, '%Y-%m').strftime('%Y-%m')
    return target, issue


def _population(box, item, material, folder):
    target, year = item['target'], item['issue']
    result = invoke(box, 'operation.records.extract_group', {'material': material}, target,
                    format=Path(item['source']).suffix[1:], issue_id=year)
    meta, tables = result['metadata'], result['tables']
    if (meta['coverage'] != 'complete' or meta['source_sha256'] != item['source_sha256']
            or meta['layout_id'] != f'{editions.CHANNELS[target]}-{year}'
            or not {'regions', 'municipalities'} <= set(tables)
            or editions.LAYOUTS[target, year].annual != ('averages' in tables)):
        raise ValueError('Incomplete population release')
    item['findings'] = list(meta['findings'])
    item['hierarchy_totals'] = meta['hierarchy']['counts']['nonempty_totals']
    item['national_deltas'] = dict(meta.get('national_deltas', {}))
    for role, data in tables.items():
        desc = meta['tables'][population.MEMBERS[role]]
        count = sum(1 for _ in population.rows(data, role, target, year,
                                              source_hash=meta['source_sha256'], metadata=desc))
        if (desc['row_count'] != count or desc['sha256'] != sha256(data).hexdigest()
                or desc['size'] != len(data)):
            raise ValueError('Population readback failed')
        name = compact.filename(target, year, role)
        if compact.identify(name) != (target, year, role):
            raise ValueError('Invalid population role')
        (folder / name).write_bytes(data)
        yield name, role, population.SCHEMAS[role], count


def _observations(box, item, path, material):
    family, target, issue = item['family'], item['target'], item['issue']
    if family in ('escrow', 'regions'):
        from stratbox.actions.products.regional_mart.periods.inputs.economy_materials import _decode
        source = SimpleNamespace(target=target, issue=issue, name=path.name, data=lambda: material.data)
        dataset, prefix = _decode(source, SimpleNamespace(checkpoint=lambda: None, warn=print))
    else:
        prefix = ''
        selection = dict(source_name=path.name, issue_id='' if issue == 'rolling' else issue)
        if family in ('debt', 'issuance'):
            selection['as_of'] = issue
        data = {'material': material, 'issue': selection}
        if family == 'national':
            physical = invoke(box, 'command.workbook.decode', {'material': material}, target,
                              workbook_read_profile='exact_source', workbook_sheet_scope='method')['physical']
            data = {'physical': physical, 'issue': selection}
        dataset = invoke(box, 'operation.series.extract_any', data, target, format='xlsx')['dataset']
    if dataset.source_id != target or (issue != 'rolling' and dataset.issue_id != issue):
        raise ValueError('Wrong source or reporting date')
    item['coverage'] = dataset.assessment.status
    item['findings'] = [str(x) for x in dataset.assessment.findings]
    if family == 'budget':
        return dataset, None
    rows = record_rows(dataset)
    if prefix:
        rows = (dict(r, evidence_ref=prefix + r['evidence_ref']) for r in rows)
    return dataset, rows


def convert(box, item, path, folder):
    family, target, issue = item['family'], item['target'], item['issue']
    data = path.read_bytes()
    if sha256(data).hexdigest() != item['source_sha256']:
        raise ValueError('Original changed')
    meta = dict(filename=path.name, issue_id='' if issue == 'rolling' else issue)
    if family == 'population':
        meta['asset_id'] = editions.ASSETS[target]
    material = Material(data, source_id=target, metadata=meta)
    if family == 'population':
        yield from _population(box, item, material, folder)
        return
    dataset, rows = _observations(box, item, path, material)
    if family == 'budget':
        name = fiscal.filename(target, item['available_on'])
        payload = fiscal.encode(dataset)
        recovered = fiscal.decode(target, payload, issue=item['available_on'])
        if fiscal.encode(recovered) != payload:
            raise ValueError('Budget readback failed')
        (folder / name).write_bytes(payload)
        item['observations'] = len(dataset.rows)
        yield name, 'budget', 'minfin.budget', sum(1 for _ in csv.reader(StringIO(payload.decode('utf-8'), newline=''))) - 1
        return
    name = path.stem + '.csv'
    desc = _stage(rows, folder / name, (), None)
    if not desc['row_count']:
        raise ValueError('No source observations')
    yield name, 'observations', 'source-observations.v1', desc['row_count']
