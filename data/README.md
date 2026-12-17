# Public data

Choose the role needed for the question. A source may appear in just one role. Keep a single stored copy of each artifact.

| Directory | Use |
|---|---|
| [`_registry/`](_registry/) | Find publications through maintained indexes. |
| [`originals/`](originals/) | Inspect selected, byte-preserved publisher files. |
| [`readables/`](readables/) | Read source documents, faithful representations and remote retrieval contracts. |
| [`records/`](records/) | Load published observations according to the rules of the source series. |
| [`wiki/`](wiki/) | Consult separately identified, generated products. |

## Source addresses

Share the source prefix across available roles. Official collections use `<scope>/authorities/<publisher>/<collection>/`. Corporate reports retain the reporting family and standard, with the entity and reporting perimeter established by the actual disclosure. For instance, both the [IFRS reports](readables/russia/corporate-disclosures/financial-reporting/ifrs/) and their [records](records/russia/corporate-disclosures/financial-reporting/ifrs/) share a year under the same prefix. Filenames, period partitions and coverage may differ.

Keep the publication, representation, observation, transformation and analytical conclusion traceable separately. Check the source revision, unit, period, perimeter and disclosure status before reuse. An absent counterpart does not imply a missing publication or a zero value.

## Reading from Stratbox

Use this directory as the external archive argument for the four supported regional CSV series. Open a separate working profile outside the checkout. For a regional notebook set `ARCHIVE_FOLDER` to the checkout's `data` directory and `DATA_ROOT` to that independent profile.

```python
from pathlib import Path
from stratbox.sdk import DataSpace

archive = Path("tabularium/data").resolve()
with DataSpace.open("stratbox-local", mode="offline", network="offline") as space:
    refs = space.import_regional_archive(archive)
    if not refs:
        raise ValueError("No regional records were found. Check the archive root.")
```

Compare targets, dates, original names, sizes and SHA-256 values with the selected Git revision. A non-empty result alone does not establish complete coverage. Preserve conflicting revisions separately. For original-file intake, stage only the approved publisher files for one collection outside Git. Keep SDK state, temporary deliveries and database files outside the public corpus.

## Historical citations

Use the [address helper](../scripts/migrated_flake_paths.py) to locate current regional CSVs and IFRS materials. Older citations retain their recorded paths. For exact evidence, verify the recorded hash or open the pinned Git object in history. New records use current paths. Never alter an old event, manifest or extraction solely to refresh a link.

For old GitHub and raw URLs, pin the [last revision with the former layout](https://github.com/ForestTiger-GH/tabularium/tree/2151ff0c3587a4f2bd70d98978b304a6f7cdc524) or update the path on `main`. An older edition may require its own earlier revision.

| Former address | Current address relative to `data/` |
|---|---|
| `registry/` | `_registry/` |
| `originals/` | `originals/`. Under Rosstat use `short-term-indicators`, `population-municipalities` and `socioeconomic-regions` in place of `short-term-economic-indicators`, `population-by-municipality` and `social-economic-position-regions` respectively. |
| `scrolls/` | `readables/`. Under Russian authorities use `cbr` for `bank-of-russia` and `rosstat/socioeconomic-russia` for `rosstat/social-economic-position-russia`. |
| `flakes/organizations/legal-entity-population/` | `records/russia/authorities/fns/1yur/` |
| `flakes/organizations/sme-register-population/` | `records/russia/authorities/fns/sme/` |
| `flakes/banking/service-network/{bank-regional-offices,territorial-offices}/` | `records/russia/authorities/cbr/service-network/`. Keep the year and full filename to distinguish the series. |
| `flakes/ifrs/<period>/` | `records/russia/corporate-disclosures/financial-reporting/ifrs/<year>/<period>/`. The two templates stay at the series root. |
