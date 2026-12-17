# IFRS financial observations

This route stores selected, directly reported IFRS financial observations from public bank and financial-group disclosures. It is an extraction layer, not a harmonized financial model or a benchmark product. The supporting publications are retained in [IFRS reports](../../../../../readables/russia/corporate-disclosures/financial-reporting/ifrs/).

## Layout and CSV contract

- Use `YYYY/YYYYМMM/` with Cyrillic М and a two-digit month (03, 06, 09, 12). The main extract is `<YYYYМMM>_<ENTITY>.csv`. Its companion `<YYYYМMM>_<ENTITY>_B.csv` uses a Latin B and carries additional, non-overlapping observations and review notes. Use the reporting entity identifier from the disclosure. Keep a bank and its parent group separate, including Bank DOM.RF and DOM.RF, and T-Bank and T-Technologies.
- Use the common Russian-language vertical extraction template: `Раздел;Показатель;Уточнение;Банк`. CSV encoding is UTF-8 with BOM, semicolon delimiter and standard CSV quoting. Preserve the first three columns and their row order; populate only the fourth column. Do not publish an unfilled template as an observation artifact.
- Record the reporting entity, scope, accounting basis, reporting and comparative dates, publication date if known, source units and material exceptions in the report-information rows. Identify the supporting retained report and pin its exact Git blob SHA. Record source page/note and original wording for ambiguous items in the designated clarification rows.

## Matching the report and both passes

Use `template.csv` for the main pass and `extra_template.csv` for the additional pass. The templates are specifications. Exclude both from observation scans. Keep each pair together and verify the companion's embedded main-template and main-extract Git blob IDs. Do not silently change the first extract to address a second-pass finding.

Use the report path and Git blob recorded in the main extract. The report filename may use a single-digit month. For new citations use `data/readables/`. Resolve older report and extract paths with `current_ifrs_path` in [the path helper](../../../../../../scripts/migrated_flake_paths.py). Check the pinned blob before use. If it differs, retrieve the cited version from Git history. Do not rewrite an existing CSV to update a link.

## Extraction rules

- Copy only directly disclosed values, including publisher-reported totals and subtotals. Preserve the original scale, precision, economic sign and unit. Do not convert amounts to a common scale, calculate totals, differences, averages, ratios or annualized figures, or infer missing components.
- Keep point-in-time stocks, year-to-date flows, directly disclosed last-quarter flows, published average balances and comparative observations distinct. Comparative data belong to the release that reports them; do not silently replace earlier observations with restated figures.
- Respect the exact reporting scope, classifications and definitions. Do not merge amortized-cost and fair-value portfolios, gross and net balances, Stage 3 and NPL/arrears, or separate and consolidated reports. Do not split jointly disclosed categories or assume that a shared template label establishes comparability.
- A reported zero is not a blank, dash, withheld value, undisclosed item or unresolved observation. Preserve source-specific suppression symbols; leave a cell empty when an exact reported value cannot be extracted and document material missingness, non-applicability or uncertainty in the clarification rows. Do not fill gaps from estimates or internal data.
- Before accepting a completed extract, verify source identity, periods, units, row alignment and material coverage. Report gaps rather than claim complete extraction when the source or template is insufficient.

Cross-bank semantic mappings, calculations (including ROA, ROE, NIM, CIR, CoR and coverage ratios), adjustments and analytical products belong downstream, outside this evidence route.
