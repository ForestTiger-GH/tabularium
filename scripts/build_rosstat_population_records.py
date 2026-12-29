#!/usr/bin/env python3
"""Build local Rosstat population records from the reviewed Tabularium originals.

Run from the checkout with Python 3.11+ and the Stratbox revision pinned in build_economic_records.py
(excel and excel-legacy extras). No download, persistent SDK profile or Git write.

    python -B scripts/build_rosstat_population_records.py --dry-run
    python -B scripts/build_rosstat_population_records.py --year 2024
    python -B scripts/build_rosstat_population_records.py
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from corpus_paths import ORIGINALS, RECORDS, require_layout

ROOT = Path(__file__).resolve().parents[1]
COLLECTION = Path("russia/authorities/rosstat/population-municipalities")
SOURCE_REVISION = "6a924486d905d3af230ece08b8101183602b9cda"
ACTION = "operation.records.extract_group"
ROLES = ("regions", "municipalities")

# SHA-256 of the outer file and count of nonempty totals on the municipal sheet.
# Recheck each new edition against the publisher before extending this list.
REVIEWED = {
    "BUL_MO_2012.zip": ("83d9a6a0026235542e03a570927891af3e0bb0e54df0433d5b30d4b001521ecd", 25896),
    "BUL_MO_2013.zip": ("37791d3230211395628d7e8cb92b42ecc84e847f6b8d0794646062827b587218", 25764),
    "BUL_MO_2014.zip": ("37ab79dfc4e880d1d5c132cba5bd51f419d6d0918f469da90dcb71042bdd2cba", 25521),
    "BUL_MO_2015.zip": ("ba73d81709f45613d36b6e4a24754b0c0482abd3e79f57d2e0e00f4825ab6531", 25670),
    "BUL_MO_2016.zip": ("80f0c44b09ba4ab244d5cf2e75a1f602dd2bbcc6819a0cc789f0406a54f51d3b", 25148),
    "BUL_MO_2017.zip": ("53405c960a0875b4ef8057543bab1a2b6f060d13d54fd32c99354c3ac92b7909", 25034),
    "BUL_MO_2018.zip": ("18d7be8b1de957a8d5ab46e1dde7245221ede8e54b4521e6388d4dd5ffcb501e", 24655),
    "BUL_MO_2019.zip": ("ff2c8a6a3d1185e64d998bce006d31c8c9d65fcde4d2ee9a364fb9463fe7e3c0", 24295),
    "BUL_MO_2020.zip": ("0d918cec7df2e4cda38b17750d3c4fe37aa83a216df8af01e833c1e5b20b3fb5", 23558),
    "BUL_MO_2021.zip": ("2775a2bd56ac2ebf61a1b389874a7f2c965dd52c9a71df66ea991b8b3b4321a2", 22904),
    "BUL_MO_2022.xlsx": ("bfbf55cfb81ee7a31a4d2700878548cb0ab70a464c15c3c94ecb8636bb2bcd33", 22250),
    "BUL_MO_2023.xlsx": ("6759601d7a94dd16c11cb8ef1173e94c5edba10149c4e38c9f10cc4198c2c443", 21069),
    "BUL_MO_2024.xlsx": ("25f020e9a4662d27a06ce7f87b9771004abd9c172a651da62c5be1090f70dcfe", 20407),
    "Chisl_MO_01-01-2020.xlsx": ("b71c309b9467e8204137839edb62d4a804f7bedd45063fe7bb40556626d1fec3", 23558),
    "Chisl_MO_01-01-2021.xlsx": ("58fea3b14350de7e2f4f8836ac04e14983a9103eea63fa668d20b96490ac1171", 22904),
    "Chisl_MO_01-01-2022.xlsx": ("afbeffcd8b5822a9f415ed237dd73dbd134e329eb9e5684127f495a844f7c608", 22242),
    "Chisl_MO_01-01-2023.xlsx": ("6473906f2ea7059a2a2341b6542fb45be8421996a79c42dbf87ca7acbc48f7f1", 21069),
    "Chisl_MO_01-01-2024.xlsx": ("6af1b4c3687ec4fc855977e244c0f68e0ec5eb3bed8c24a826364937375442f2", 20407),
    "Chisl_MO_01-01-2025.xlsx": ("96ec196a9d03c94762f7ded05fd5126217073c4a7029a4b2a3c23038cbf3258d", 19716),
}


def local_path(root, relative):
    """Keep inputs and publication paths inside the physical checkout."""
    path = root / relative
    if path.is_symlink() or path.resolve() != path:
        raise ValueError(f"Redirected path: {relative}")
    return path


def select(root, year, channel):
    from stratbox.domains.russia.rosstat.common.population.editions import CHANNELS, LAYOUTS, candidate

    source = local_path(root, Path(ORIGINALS) / COLLECTION)
    for path in sorted(source.iterdir()):
        if path.name not in REVIEWED and path.suffix.lower() in {".zip", ".rar", ".xlsx"}:
            print(f"Outside reviewed set: {path.name}")
    selected = []
    for name in REVIEWED:
        key = candidate(name)
        if key not in LAYOUTS:
            raise ValueError(f"Stratbox has no reviewed layout for {name}")
        target, issue = key
        kind = CHANNELS[target]
        if (year and issue != year) or (channel and kind != channel):
            continue
        path = local_path(root, source.relative_to(root) / name)
        if not path.is_file():
            raise FileNotFoundError(f"Missing original: {path}")
        data = path.read_bytes()
        if sha256(data).hexdigest() != REVIEWED[name][0]:
            raise ValueError(f"Original SHA-256 mismatch: {path}")
        selected.append((path, target, issue, kind, data))
    if not selected:
        raise ValueError("No reviewed release matches these filters.")
    return selected


def extract(box, path, target, issue, kind, data):
    from stratbox.domains.russia.rosstat.common.population.editions import ASSETS, LAYOUTS
    from stratbox.domains.russia.rosstat.common.population.records import MEMBERS
    from stratbox.shared.data.materials.carriers import Material

    digest, expected_totals = REVIEWED[path.name]
    edition = LAYOUTS[target, issue]
    material = Material(data, source_id=target, metadata={
        "issue_id": issue, "asset_id": ASSETS[target], "filename": path.name,
    })
    with box.invoke(ACTION, target=target, inputs={"material": material},
                    parameters={"format": path.suffix[1:], "issue_id": issue}) as result:
        if result.outcome != "succeeded":
            for item in result.diagnostics:
                print("  Diagnostic:", getattr(item, "code", "unknown"), file=sys.stderr)
        result.require()
        metadata = result.output("metadata")
        if (metadata["source_sha256"] != digest or metadata["coverage"] != "complete"
                or metadata["layout_id"] != f"{kind}-{issue}"):
            raise ValueError("Incomplete extraction or wrong original")
        tables = result.output("tables")
        if metadata["hierarchy"]["counts"]["nonempty_totals"] != expected_totals:
            raise ValueError("Unexpected number of published population totals")
        # Stratbox has already read back and validated every row of both CSVs.
        files = {}
        for role in ROLES:
            payload = tables[role]
            info = metadata["tables"][MEMBERS[role]]
            if (info["coverage"] != "complete" or len(payload) != info["size"]
                    or sha256(payload).hexdigest() != info["sha256"]):
                raise ValueError(f"Invalid output: {role}")
            if role == "regions" and info["row_count"] != edition.subject_rows:
                raise ValueError("Unexpected subject coverage")
            files[role] = payload
            print(f"  {role}: {info['row_count']} rows, {len(payload)} bytes", flush=True)
        if edition.regional:
            deltas = metadata["national_deltas"]
            if len(deltas) != (6 if edition.annual else 3) or any(delta != 0 for delta in deltas.values()):
                raise ValueError("Bulletin regional controls failed")
        return files, tuple(metadata["findings"])


def filenames(issue, kind):
    """The unsuffixed publication is the bulletin, OP is the separate release."""
    if not (len(issue) == 4 and issue.isascii() and issue.isdigit()):
        raise ValueError(f"Invalid reference year: {issue}")
    suffix = {"bulletin": "", "operational": "-OP"}[kind]
    stem = f"{issue}-01-01_POPULATION"
    return {"regions": stem + suffix + ".csv", "municipalities": stem + "-MUN" + suffix + ".csv"}


def navigation():
    source = f"https://github.com/ForestTiger-GH/tabularium/tree/{SOURCE_REVISION}"
    return {
        "README.md": (
            "# Population by municipality\n\n"
            f"Keep the [original publications]({source}/{ORIGINALS}/{COLLECTION.as_posix()}) "
            "separate by channel. The date is 1 January of the reference year. "
            "POPULATION holds regional perimeters and POPULATION-MUN the municipal "
            "hierarchy. A final -OP identifies the operational publication. "
            "The other series is the annual bulletin.\n\n"
            "Counts are in persons. The 2012 bulletin and the operational series use "
            "subject rows on the municipal sheet. For 2013-2017 use the published "
            "closing stocks from column G of the three sheets in table 4. Cell evidence "
            "identifies each sheet. From 2018 bulletins include prior-year means. "
            "The 2023 municipal sheets repeat the Nenets block. Both copies remain. "
            "Identical regional totals appear once in the regional table. Overlapping perimeters, "
            "parent rows, missing cells and quality flags must be retained. "
            "Read source codes as text.\n"
        ),
        ".gitattributes": "*.csv -text\n",
    }


def check_or_stage(root, stage, issue, kind, files):
    if set(files) != set(ROLES):
        raise ValueError("Both record tables are required")
    names = filenames(issue, kind)
    paths = {role: local_path(root, Path(RECORDS) / COLLECTION / name)
             for role, name in names.items()}
    if any(path.exists() for path in paths.values()):
        for role, path in paths.items():
            if not path.is_file() or path.read_bytes() != files[role]:
                raise ValueError(f"Existing pair differs or is incomplete: {path}")
        return "unchanged"
    if stage is None:
        return "would create"
    for role, name in names.items():
        path = stage / name
        with path.open("xb") as stream:
            stream.write(files[role])
        if path.read_bytes() != files[role]:
            raise OSError(f"Write verification failed for {path}")
    return "staged"


def publish(root, stage):
    """Expose the initial collection at once. Add later pairs without clobbering."""
    folder = local_path(root, Path(RECORDS) / COLLECTION)
    folder.parent.mkdir(parents=True, exist_ok=True)
    publisher = local_path(root, folder.parent.relative_to(root) / "README.md")
    if not publisher.is_file():
        with publisher.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write("# Rosstat\n\n- [Population by municipality](population-municipalities/)\n")
    for name, body in navigation().items():
        if not local_path(root, folder.relative_to(root) / name).is_file():
            (stage / name).write_text(body, encoding="utf-8", newline="\n")
    if not folder.exists():
        stage.rename(folder)
        return
    added = []
    try:
        for path in sorted(stage.iterdir()):
            destination = folder / path.name
            os.link(path, destination)
            added.append(destination)
    except BaseException:
        for path in reversed(added):
            if path.exists() and path.samefile(stage / path.name):
                path.unlink()
        raise


def build(root, releases, stage):
    from stratbox.sdk import StrategyBox

    with StrategyBox(providers={"http": None}, provider_discovery=False) as box:
        for path, target, issue, kind, data in releases:
            print(f"{path.name} ...", flush=True)
            files, findings = extract(box, path, target, issue, kind, data)
            status = check_or_stage(root, stage, issue, kind, files)
            print(f"  {status} {issue}-01-01 {kind} (2 CSV)", flush=True)
            if findings:
                print("  Source findings:", ", ".join(findings))
            del files


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--year", help="January reference year, e.g. 2024")
    parser.add_argument("--channel", choices=("bulletin", "operational"))
    parser.add_argument("--dry-run", action="store_true",
                        help="Extract and compare the tables without writing any files")
    args = parser.parse_args(argv)
    require_layout(ROOT)
    releases = select(ROOT, args.year, args.channel)
    if args.dry_run:
        build(ROOT, releases, None)
    else:
        with TemporaryDirectory(dir=ROOT / RECORDS, prefix=".population-") as tmp:
            stage = Path(tmp) / COLLECTION.name
            stage.mkdir()
            build(ROOT, releases, stage)
            publish(ROOT, stage)
    print(f"Checked {len(releases)} releases, {2 * len(releases)} CSV files.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ImportError as exc:
        sys.exit(f"Install Stratbox with excel and excel-legacy extras. {exc}")
    except Exception as exc:
        sys.exit(f"Population extraction stopped: {exc}")
