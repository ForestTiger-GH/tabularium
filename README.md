# 📜 Tabularium

Tabularium is an independent, public collection of financial statements, corporate disclosures, economic statistics and institutional research from Russia and around the world. It preserves primary publications alongside machine-readable observations so analysts and AI agents can trace a figure to its source, check what it measures and compare editions.

**Did a bank’s network grow?** [Bank of Russia records](data/records/russia/authorities/cbr/service-network/) show 139 offices for the bank registered under No. 1810 on 16 December 2026 and 142 on 31 December. In the 27 regions where the bank appears on both dates, the count fell from 139 to 138. Four additional regions contributed one office each to the second total. [Follow the comparison](docs/01-About/03-reader-and-curator-tasks/02-one-day-with-a-saved-selection.md) to see how the choice of regions changes the answer.

## Where to start

| Task | Starting point |
| --- | --- |
| Find a company report or strategy | [Corporate disclosures index](data/_registry/corporate-disclosures.md). For earlier editions, browse [Russia](data/readables/russia/) or [World](data/readables/world/). |
| Check the original wording, table or footnote | [Readable publications](data/readables/) and selected [original publisher files](data/originals/). |
| Load observations into a notebook | [Source records](data/records/) from [public authorities](data/records/russia/authorities/) and [corporate reports](data/records/russia/corporate-disclosures/). For regional data, see [Reading from Stratbox](data/#reading-from-stratbox). |
| Explore economic indicators | [National and regional workbooks for Russia](data/wiki/) and the [inputs and coverage of each base edition](data/_registry/economic-marts/). |
| Check a revision or a blank cell | [Worked examples](docs/01-About/02-from-publication-to-answer/) explain a revised Sber comparison and a missing Rosstat value. |
| Understand the project | [About Tabularium](docs/01-About/) introduces the collection and the [engineering reference](docs/) describes the proposed product. |

## Data verification notice

> [!WARNING]
> Tabularium is a source-faithful research corpus and may contain transcription, extraction, parsing, conversion, or source-level errors. Do not rely on the repository as the sole source for material decisions. Verify important information against the original primary source.

## Scope

The [data guide](data/) distinguishes three forms of evidence. A source may appear in just one.

- **Originals** preserve selected files byte for byte.
- **Readables** preserve the publisher’s words, tables and notes, including native HTML where suitable. For large datasets such as [regulatory bank reports](data/readables/russia/corporate-disclosures/financial-reporting/ras-banks/), retrieval guides document access at the official source.
- **Records** hold selected observations, including direct captures. Matching column names alone do not establish comparability. Check units, periods, entities and geographic coverage. A blank, a suppressed value, a failed retrieval and a reported zero have different meanings.

Calculations, interpretation and cross-source harmonization belong outside the evidence layers. The [wiki](data/wiki/) holds selected generated products. To cite a result, record the edition and Git revision, then follow the inputs back to the publisher. See [historical citations](data/#historical-citations) for older paths. If the original is no longer available and a third party preserved a copy, cite that copy’s actual provenance.

## Corpus map

### Russia

- [Corporate disclosures](data/readables/russia/corporate-disclosures/) cover [financial reporting](data/readables/russia/corporate-disclosures/financial-reporting/) under IFRS and Russian Accounting Standards, [annual reports](data/readables/russia/corporate-disclosures/annual-reports/), [operating results](data/readables/russia/corporate-disclosures/operational/), [issuer reports](data/readables/russia/corporate-disclosures/issuer-reports/) and [strategies, guidance and forecasts](data/readables/russia/corporate-disclosures/strategies/).
- [Public authorities](data/readables/russia/authorities/)
  - [Bank of Russia](data/readables/russia/authorities/cbr/) — [Medium-Term Forecast](data/readables/russia/authorities/cbr/medium-term-forecast/) and monthly [Banking Sector Dynamics](data/readables/russia/authorities/cbr/banking-sector-dynamics/).
  - [Ministry of Economic Development](data/readables/russia/authorities/ministry-of-economic-development/) — [Socio-Economic Development Forecast](data/readables/russia/authorities/ministry-of-economic-development/socio-economic-development-forecast/).
  - [Rosstat](data/readables/russia/authorities/rosstat/) — [Social and Economic Situation of Russia](data/readables/russia/authorities/rosstat/socioeconomic-russia/).
- [Surveys and market reports](data/readables/russia/surveys/)
  - [DOM.RF Analytics](data/readables/russia/surveys/dom-rf-analytics/) — [Largest Mortgage Banks Results](data/readables/russia/surveys/dom-rf-analytics/largest-mortgage-banks-results/).
  - [Moscow Exchange](data/readables/russia/surveys/moex-exchange/) — index reviews, trading volumes, secondary bond trading, market results and retail activity.
  - [SPB Exchange](data/readables/russia/surveys/spb-exchange/) — trading results.

### World

- [Corporate disclosures](data/readables/world/corporate-disclosures/) — [financial statements and regulatory filings](data/readables/world/corporate-disclosures/financial-reporting/), including SEC filings where applicable, [annual and integrated reports](data/readables/world/corporate-disclosures/annual-reports/) and [strategies, guidance and forecasts](data/readables/world/corporate-disclosures/strategies/).
- [Public authorities](data/readables/world/authorities/) — collection structure for central banks, statistical agencies, regulators and international institutions.
- [Research and surveys](data/readables/world/surveys/) — [Anthropic](data/readables/world/surveys/usa-anthropic/), [Stanford](data/readables/world/surveys/usa-stanford/), [McKinsey](data/readables/world/surveys/usa-mckinsey/) and the [International Cocoa Organization](data/readables/world/surveys/icco/).

### Source observations

| Source | Collections |
| --- | --- |
| [Bank of Russia](data/records/russia/authorities/cbr/) | [Daily bank-by-region snapshots](data/records/russia/authorities/cbr/service-network/bank-offices.md) and [monthly territorial totals](data/records/russia/authorities/cbr/service-network/territorial-offices.md) use different dates and groupings. Also see [corporate debt](data/records/russia/authorities/cbr/debt-0105a/), [new lending](data/records/russia/authorities/cbr/issuance-0104a/) and [project finance and escrow](data/records/russia/authorities/cbr/project-finance/). |
| [Ministry of Finance](data/records/russia/authorities/minfin/) | Federal, consolidated and regional budget tables. |
| [Federal Tax Service](data/records/russia/authorities/fns/) | [Registered legal entities (Form 1-YUR)](data/records/russia/authorities/fns/1yur/) and [regional SME register counts](data/records/russia/authorities/fns/sme/). |
| [Rosstat](data/records/russia/authorities/rosstat/) | Municipal population, short-term indicators and regional industrial production. |
| [Banks and financial groups](data/readables/russia/corporate-disclosures/financial-reporting/ifrs/) | [Paired IFRS extracts](data/records/russia/corporate-disclosures/financial-reporting/ifrs/) by entity and period. The companion adds observations and review notes to the main extract. |

### Native Rosstat source archives

- [Short-Term Economic Indicators](data/originals/russia/authorities/rosstat/short-term-indicators/) — original XLSX workbooks.
- [Population of the Russian Federation by Municipalities](data/originals/russia/authorities/rosstat/population-municipalities/) — annual bulletins and municipal tables.
- [Social and Economic Situation of Russia’s Regions](data/originals/russia/authorities/rosstat/socioeconomic-regions/) — regional bulletin archives.

## Documentation and product design

Use [Science](docs/06-Science/) to assess evidence, compare periods and interpret revisions. For the target product, follow the [requirements](docs/02-What/) through [operating procedures](docs/03-How/), [architecture](docs/04-Architecture/) and [low-level design](docs/05-LLD/).

The proposed system uses [GitHub Actions and Git history](docs/03-How/08-recovery-and-reassessment/) to run public checks without a dedicated server. It would publish [Tabularius bulletins on GitHub Pages](docs/05-LLD/04-editions-and-delivery/). Readers would use [Explorer](docs/05-LLD/05-reading-and-assistance/) to save and revisit comparisons, with optional access to a local assistant via the Model Context Protocol (MCP). For the automation implemented in this repository, see the [workflows](.github/workflows/).

## How the collection is updated

Scheduled workflows [capture daily office counts](.github/workflows/capture-cbr-offices.yml), [check monthly territorial releases](.github/workflows/capture-cbr-offices-reg.yml) and [monitor publications and collect tax statistics](.github/workflows/publication-monitor.yml). The economic workbook pipeline uses separate manual runs. Collection, extraction and workbook generation each use a pinned revision of Stratbox.

<details>
<summary><strong>Manual workflows for economic originals, CSV records and workbooks</strong></summary>

Run each stage separately on the public repository’s `main` branch. Completing one stage does not start the next. The tax and office series have their own direct capture workflows.

### Manual economic originals

[Collect economic originals](.github/workflows/collect-economic-originals.yml) accepts a family and a range of closed observation months. The default `all` covers Bank of Russia workbooks, corporate lending by industry, project finance, Rosstat indicators, regional archives and population publications. Select `budget` separately for nine Ministry of Finance workbooks.

| Mode | Result |
| --- | --- |
| `preview` | Check the local inventory and publication listings. Fixed URLs remain candidates until downloaded. |
| `collect` | Retrieve current workbooks and missing dated issues. Keep unchanged bytes and report unavailable issues. |
| `refresh` | Also recheck retained dated issues for publisher revisions. A format change requires separate review. |

The default range starts in December 2019 and ends with the last closed month in Moscow. The calendar includes the months needed for the opening annual flow and handles exceptional escrow dates. Split requests by family or dates at the 768 MiB batch limit.

Expand **Originals by destination** in the run summary for paths, sizes and SHA-256 values. A preview marks a saved hash as `prior`. The summary lists unavailable issues. A selection with no usable issues fails.

The [collector](scripts/collect_economic_originals.py) has read-only access to the repository and loads Stratbox outside the checkout. A separate publishing job verifies the manifest, base commit, bytes, formats and destinations before staging changed originals and necessary directory notes. If another publication advances `main`, repeat the dispatch on the current revision.

### Manual economic records

[Build economic records](.github/workflows/build-economic-records.yml) reads retained originals. Choose a family or all available collections. The [builder](scripts/build_economic_records.py) leaves calendar gaps open without fetching files or adding placeholder rows.

| Mode | Result |
| --- | --- |
| `update` | Reuse an indexed release when its source and all CSV digests match and its Stratbox revision is current or reviewed for the family. Process new and revised releases. |
| `rebuild` | Rerun the selected parsers on local originals. Preserve identical files. |

In the [source-to-table index](data/_registry/economic-records.json), resolve source paths under `data/originals/russia/authorities/` and table paths under `data/records/`. Check both digests. The availability date records the first local build in Moscow for those source bytes. The publisher’s release date can differ.

Read-only workers extract the tables. A separate job verifies and publishes the named paths together. Inspect rejected inputs in the workflow summary. Rejected releases and missing originals leave earlier accepted tables intact.

### Manual economic workbooks

[Build economic marts](.github/workflows/build-economic-marts.yml) reads committed CSVs offline. The [publisher](scripts/build_economic_marts.py) runs two Stratbox scenarios on one snapshot and replaces the national workbook and three regional workbooks (monthly, quarterly and annual) together. With `available`, missing observations remain blank. With `complete`, any coverage gap blocks publication.

[Merge macro appendix](.github/workflows/merge-macro-appendix.yml) optionally adds the supplied appendix to the national workbook, preserving the base dates and all three regional books. Repeat this step after each base build if you need the additional series.

</details>

## Licensing

Original Tabularium contributions are dedicated to the public domain under CC0 1.0 Universal to the extent that contributors hold the relevant rights.

Third-party source materials and source-derived content preserved or represented in this repository are excluded from that dedication and remain subject to the rights, legal status, and terms applicable to their original sources.

See [LICENSE](LICENSE) for the canonical CC0 1.0 Universal legal text and [NOTICE.md](NOTICE.md) for the scope of that dedication, treatment of third-party materials, provenance, and source-fidelity limitations.
