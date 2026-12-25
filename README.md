# 📜 Tabularium

Machine-readable corpus of primary public financial, corporate, statistical, and institutional publications, plus documented bridges to canonical high-volume primary datasets.

## Manual economic originals

[Collect economic originals](.github/workflows/collect-economic-originals.yml) runs only on an explicit
dispatch from public main. Choose a closed observation month range and a family. The default `all`
covers the required Bank of Russia workbooks, corporate activity reports, project finance, Rosstat
short-term indicators, regional archives and population publications. The optional `budget` family
selects nine Ministry of Finance workbooks separately. FNS and service-network captures retain
their independent direct-to-records routes.

| Mode | Result |
| --- | --- |
| `preview` | Check the local inventory and relevant publication listings. Fixed URLs are candidates until downloaded. |
| `collect` | Retrieve current workbooks and missing dated issues. Keep unchanged bytes and report unavailable issues. |
| `refresh` | Also recheck retained dated issues for publisher revisions. A format change requires separate review. |

The default range starts in December 2019. The issue calendar includes the months required for
the opening annual flow and the actual exceptional escrow dates. The end defaults to the last
closed month in Moscow. Split large requests by family or dates when the 768 MiB batch limit is reached.
An unavailable issue stays visible in the run summary. A selection with no usable issues fails.
The run summary lists unavailable issues separately. Expand **Originals by destination** for the selected
paths, sizes and SHA-256 values. A preview marks the previously saved hash as `prior` when available.
If another publication moves main, repeat the dispatch on the current revision.

The [collector](scripts/collect_economic_originals.py) loads pinned Stratbox sources outside the checkout.
Its acquisition job has read access. An independent publishing job validates the manifest digest, base
commit, byte identities, formats and destinations. Only the exact changed originals and minimal route
notes are staged. Current workbooks share a publisher directory. Dated publications have one series
directory. Runtime state and the transfer manifest stay outside the corpus. This workflow does not
run the records or wiki stages.

## Manual economic records

[Build economic records](.github/workflows/build-economic-records.yml) is the independent second stage.
Choose a family or use all available collections. The [builder](scripts/build_economic_records.py)
enumerates local originals. Gaps in an issue calendar do not generate requests or placeholder rows.
It does not run acquisition, update direct FNS or office captures, or publish workbooks.

| Mode | Work performed |
|---|---|
| `update` | Reuse an indexed release when its source and all CSV digests match and its Stratbox revision is current or reviewed for this family. Process new and revised releases. |
| `rebuild` | Run the selected parsers again from the local originals. Retain identical files unchanged. |

Read the [source-to-table index](data/_registry/economic-records.json) with the
[public-authority collections](data/records/russia/authorities/). Source paths are relative to
`data/originals/russia/authorities/`, record paths to `data/records/`. The availability date is the
first local records build date for these source bytes in Moscow. It does not assert a publisher release date.
An unchanged digest preserves that date. Check both file digests before reusing a release.

The extraction workers have read-only checkout access. A separate job verifies the files again against
the same revision and publishes the named paths together. Inspect rejected inputs in the workflow summary.
A rejected release does not replace an earlier accepted group. Missing originals never trigger deletion.

## Manual economic workbooks

[Build economic marts](.github/workflows/build-economic-marts.yml) is the independent third stage.
Choose **Run workflow** on public `main`. The [publisher](scripts/build_economic_marts.py)
reads committed CSVs offline and runs the two Stratbox scenarios on one snapshot.
The four workbooks replace the current files directly in [wiki](data/wiki/). See the base
[coverage and provenance manifest](data/_registry/economic-marts/). With `available`, missing
observations remain blank. With `complete`, any coverage gap blocks publication.
Neither option runs acquisition, records extraction or a timer.

[Merge macro appendix](.github/workflows/merge-macro-appendix.yml) is a separate manual
step. Run it after the base build to add the manually supplied appendix to the national
workbook. It uses only these two XLSX files, preserves the base dates and leaves the
three regional books unchanged. The next base build replaces the merged workbook.

## Where to start

Choose a source and the [form of evidence](data/) you need.

- [Corporate disclosures index](data/_registry/corporate-disclosures.md) — latest reporting and strategy links.
- [Originals](data/originals/) — selected untouched publisher files.
- [Readable publications](data/readables/) — [Russia](data/readables/russia/) and [world](data/readables/world/).
- [Source records](data/records/) — observations by [public authority](data/records/russia/authorities/) and [corporate reporting family](data/records/russia/corporate-disclosures/).
- [Wiki](data/wiki/) — selected generated outputs, separate from the source corpus.

For older links, see the [address changes](data/#historical-citations).

## Corpus map

This map lists populated material classes and documented source routes.

### Russia

- [Corporate disclosures](data/readables/russia/corporate-disclosures/)
  - [Financial reporting](data/readables/russia/corporate-disclosures/financial-reporting/) — IFRS, Russian Accounting Standards reporting, and Bank of Russia regulatory bank-reporting bridges.
  - [Annual reports](data/readables/russia/corporate-disclosures/annual-reports/).
  - [Operating disclosures](data/readables/russia/corporate-disclosures/operational/).
  - [Issuer reports](data/readables/russia/corporate-disclosures/issuer-reports/).
  - [Strategies](data/readables/russia/corporate-disclosures/strategies/) — standalone corporate strategy, development-plan, guidance, outlook, and forecast publications, grouped by publication year.
- [Authorities](data/readables/russia/authorities/)
  - [Bank of Russia](data/readables/russia/authorities/cbr/)
    - [Medium-Term Forecast](data/readables/russia/authorities/cbr/medium-term-forecast/).
    - [Banking Sector Dynamics](data/readables/russia/authorities/cbr/banking-sector-dynamics/) — monthly information-analytical publications on the development of Russia’s banking sector.
  - [Ministry of Economic Development](data/readables/russia/authorities/ministry-of-economic-development/)
    - [Socio-Economic Development Forecast](data/readables/russia/authorities/ministry-of-economic-development/socio-economic-development-forecast/).
  - [Rosstat](data/readables/russia/authorities/rosstat/)
    - [Social and Economic Situation of Russia](data/readables/russia/authorities/rosstat/socioeconomic-russia/).
- [Surveys](data/readables/russia/surveys/)
  - [DOM.RF Analytics](data/readables/russia/surveys/dom-rf-analytics/)
    - [Largest Mortgage Banks Results](data/readables/russia/surveys/dom-rf-analytics/largest-mortgage-banks-results/).
  - [Moscow Exchange](data/readables/russia/surveys/moex-exchange/) — index reviews, cumulative trading-volume data, bond-market secondary trading, market-wide trading results, and retail investor activity.
  - [SPB Exchange](data/readables/russia/surveys/spb-exchange/) — trading results.

### World

- [Corporate disclosures](data/readables/world/corporate-disclosures/)
  - [Financial reporting](data/readables/world/corporate-disclosures/financial-reporting/) — non-Russian corporate financial statements and admitted financial-reporting filings, including SEC representations where applicable.
  - [Annual reports](data/readables/world/corporate-disclosures/annual-reports/) — broad annual and integrated corporate reports.
  - [Strategies](data/readables/world/corporate-disclosures/strategies/) — standalone corporate strategy, development-plan, guidance, outlook, and forecast publications, grouped by publication year.
- [Authorities](data/readables/world/authorities/) — publications from non-Russian and international public authorities, central banks, statistical agencies, regulators, and similar public bodies.
- [Surveys](data/readables/world/surveys/)
  - [Anthropic](data/readables/world/surveys/usa-anthropic/).
  - [Stanford](data/readables/world/surveys/usa-stanford/) — admitted public-source publications from Stanford University and its units.
  - [McKinsey](data/readables/world/surveys/usa-mckinsey/) — admitted public publications from McKinsey & Company preserved as source objects of that publisher.
  - [ICCO](data/readables/world/surveys/icco/) — primary public publications of the International Cocoa Organization.

## Native Rosstat source archives

- [Short-Term Economic Indicators](data/originals/russia/authorities/rosstat/short-term-indicators/) — source XLSX workbooks.
- [Population of the Russian Federation by Municipalities](data/originals/russia/authorities/rosstat/population-municipalities/) — annual Rosstat statistical bulletins and standalone municipal population tables.
- [Social and Economic Situation of Russia's Regions](data/originals/russia/authorities/rosstat/socioeconomic-regions/) — original Rosstat regional statistical bulletin archives.

## Source observations

- [Bank-by-region offices](data/records/russia/authorities/cbr/service-network/bank-offices.md) and [monthly territorial offices](data/records/russia/authorities/cbr/service-network/territorial-offices.md) — distinct Bank of Russia source-extracted series.
- [Legal-entity population](data/records/russia/authorities/fns/1yur/) — FNS Form 1-YUR registered legal entities.
- [SME register population](data/records/russia/authorities/fns/sme/) — FNS legal-entity and entrepreneur regional counts.
- [IFRS extracts](data/records/russia/corporate-disclosures/financial-reporting/ifrs/) — paired main and additional observations by reporting period and entity.

## Scope

Retain the publisher's words, numbers, definitions and qualifications. Each series has its own contract. A native file may already be readable, and a direct capture may have no local source copy. A shared column name does not establish comparability across series.

A remote bridge defines how to retrieve a high-volume primary dataset. It preserves the identity of the source and distinguishes reported values, suppression, source unavailability and retrieval failures.

Operational monitoring may read the series directly. Keep calculations, interpretation and cross-series harmonization outside the evidence layers. Downstream systems own integrated databases and analytical marts. Selected public outputs may be published separately with their inputs and methods.

When an original primary publication is no longer publicly accessible, an explicitly documented third-party preservation proxy may be retained to preserve the historical record. Such a proxy must retain its actual provenance and must not be represented as the unavailable primary-source original.

## Data verification notice

> [!WARNING]
> Tabularium is a source-faithful research corpus and may contain transcription, extraction, parsing, conversion, or source-level errors. Do not rely on the repository as the sole source for material decisions. Verify important information against the original primary source.

## Licensing

Original Tabularium contributions are dedicated to the public domain under CC0 1.0 Universal to the extent that contributors hold the relevant rights.

Third-party source materials and source-derived content preserved or represented in this repository are excluded from that dedication and remain subject to the rights, legal status, and terms applicable to their original sources.

See [LICENSE](LICENSE) for the canonical CC0 1.0 Universal legal text and [NOTICE.md](NOTICE.md) for the scope of that dedication, treatment of third-party materials, provenance, and source-fidelity limitations.
