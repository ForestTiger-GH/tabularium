"""Local Stratbox bindings. All statistical interpretation belongs to the pinned source package."""
from __future__ import annotations

import csv
from collections import Counter
from datetime import datetime
from hashlib import sha256
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlsplit

from stratbox.domains.russia.cbr.domain import DOMAIN
from stratbox.domains.russia.minfin import records as fiscal
from stratbox.domains.russia.rosstat.common.population import compact, editions, records as population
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
    from stratbox.core.formats.archives.members import RarArchiveReader
    from stratbox.domains.russia.rosstat.methods.population.extract import encode
    from stratbox.domains.russia.rosstat.series.population import RULES, OPERATIONAL_RULES

    rules = RULES if target == editions.BULLETIN else OPERATIONAL_RULES
    fmt = Path(item['source']).suffix[1:]
    context = SimpleNamespace(parameters=dict(format=fmt, issue_id=year), budget=None,
                              checkpoint=lambda: None,
                              provider=lambda name: {'archive_reader': RarArchiveReader()}[name])
    result = encode({'material': material}, rules, context)
    meta, tables = result['metadata'], result['tables']
    if (meta['coverage'] != 'complete' or meta['source_sha256'] != item['source_sha256']
            or meta['layout_id'] != f'{editions.CHANNELS[target]}-{year}'
            or not {'regions', 'municipalities'} <= set(tables)
            or editions.LAYOUTS[target, year].annual != ('averages' in tables)):
        raise ValueError('Incomplete population release')
    item['findings'] = list(meta['findings'])
    item['hierarchy_totals'] = meta['hierarchy']['counts']['nonempty_totals']
    item['national_deltas'] = dict(meta.get('national_deltas', {}))
    from build_rosstat_population_records import REVIEWED
    known = REVIEWED.get(Path(item['source']).name)
    if known and known[0] == item['source_sha256'] and known[1] != item['hierarchy_totals']:
        raise ValueError(f'Population input control failed: {item["hierarchy_totals"]} versus {known[1]}')
    item['coverage'] = result['assessment'].status
    item['value_statuses'] = {role: dict(meta['tables'][population.MEMBERS[role]]['status_counts'])
                              for role in tables}
    item['hierarchy'] = meta['hierarchy']['counts']
    item['hierarchy_findings'] = dict(meta['hierarchy'].get('findings', {}))
    item['unresolved_examples'] = list(meta['hierarchy'].get('unresolved', ()))
    item['cell_findings'] = {role: meta['tables'][population.MEMBERS[role]]['examples']
                             for role in tables if meta['tables'][population.MEMBERS[role]]['examples']}
    item['qualified_homonyms'] = list(meta['hierarchy'].get('qualified_homonyms', ()))
    item['regional_differences'] = list(meta.get('regional_differences', ()))
    if (item['hierarchy']['municipalities'] != meta['tables'][population.MEMBERS['municipalities']]['row_count']
            or item['hierarchy']['localities'] != meta['tables'].get(population.MEMBERS['localities'], {}).get('row_count', 0)):
        raise ValueError('Unreconciled municipal hierarchy')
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


def _national(material, issue):
    """Keep decoded cells local to a single extraction, outside subsequent plan inputs."""
    from stratbox.domains.russia.rosstat.methods.tables.extraction import decode_kep2, extract
    from stratbox.domains.russia.rosstat.methods.interpretation.tables import interpret
    from stratbox.domains.russia.rosstat.methods.validation.observations import validate
    from stratbox.domains.russia.rosstat.series.kep2 import RULES

    context = SimpleNamespace(parameters=dict(issue_id=issue, workbook_read_profile='exact_source',
                              workbook_sheet_scope='method'), budget=None, checkpoint=lambda: None)
    physical = decode_kep2({'material': material}, RULES, context)
    tables = extract(physical, RULES, context)
    interpreted = interpret(tables, RULES, context)
    return validate(interpreted, RULES, context)['dataset']


def _observations(box, item, path, material):
    family, target, issue = item['family'], item['target'], item['issue']
    if family == 'national':
        dataset, prefix = _national(material, issue), ''
    elif family in ('escrow', 'regions'):
        from stratbox.actions.products.regional_mart.periods.inputs.economy_materials import _decode
        source = SimpleNamespace(target=target, issue=issue, name=path.name, data=lambda: material.data)
        dataset, prefix = _decode(source, SimpleNamespace(checkpoint=lambda: None, warn=print))
    else:
        prefix = ''
        selection = dict(source_name=path.name, issue_id='' if issue == 'rolling' else issue)
        if family in ('debt', 'issuance'):
            selection['as_of'] = issue
        data = {'material': material, 'issue': selection}
        dataset = invoke(box, 'operation.series.extract_any', data, target, format='xlsx')['dataset']
    if dataset.source_id != target or (issue != 'rolling' and dataset.issue_id != issue):
        raise ValueError('Wrong source or reporting date')
    item['coverage'] = dataset.assessment.status
    item['findings'] = [str(x) for x in dataset.assessment.findings]
    if family == 'national':
        item['value_statuses'] = dict(Counter(row['value_status'] for row in dataset.rows))
        item['indicators'] = sorted({row['indicator_id'] for row in dataset.rows})
        if not item['value_statuses'].get('reported'):
            raise ValueError('No reported national observations')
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
    elif family == 'national':
        meta['asset_id'] = 'main_workbook'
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
