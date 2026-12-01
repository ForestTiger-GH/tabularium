# IFRS financial observations

This route stores selected, directly reported IFRS financial observations from public bank and financial-group disclosures. It is an extraction layer, not a harmonized financial model or a benchmark product. The supporting publications are retained in [corporate financial reporting](../../scrolls/russia/corporate-disclosures/financial-reporting/).

## Layout and CSV contract

- Partition by reporting release period, using `YYYYМMM` (Cyrillic М, zero-padded month: 03, 06, 09, 12). Use one CSV per reporting entity and release period, named `<ENTITY>_<YYYYМMM>.csv`, with the established corporate-disclosure entity identifier. Keep a bank and its parent group separate, including Bank DOM.RF and DOM.RF, and T-Bank and T-Technologies.
- Use the common Russian-language vertical extraction template: `Раздел;Показатель;Уточнение;Банк`. CSV encoding is UTF-8 with BOM, semicolon delimiter and standard CSV quoting. Preserve the first three columns and their row order; populate only the fourth column. Do not publish an unfilled template as an observation artifact.
- Record the reporting entity, scope, accounting basis, reporting and comparative dates, publication date if known, source units and material exceptions in the report-information rows. Identify the supporting retained report and pin its exact Git blob SHA. Record source page/note and original wording for ambiguous items in the designated clarification rows.

## Extraction rules

- Copy only directly disclosed values, including publisher-reported totals and subtotals. Preserve the original scale, precision, economic sign and unit. Do not convert amounts to a common scale, calculate totals, differences, averages, ratios or annualized figures, or infer missing components.
- Keep point-in-time stocks, year-to-date flows, directly disclosed last-quarter flows, published average balances and comparative observations distinct. Comparative data belong to the release that reports them; do not silently replace earlier observations with restated figures.
- Respect the exact reporting scope, classifications and definitions. Do not merge amortized-cost and fair-value portfolios, gross and net balances, Stage 3 and NPL/arrears, or separate and consolidated reports. Do not split jointly disclosed categories or assume that a shared template label establishes comparability.
- A reported zero is not a blank, dash, withheld value, undisclosed item or unresolved observation. Preserve source-specific suppression symbols; leave a cell empty when an exact reported value cannot be extracted and document material missingness, non-applicability or uncertainty in the clarification rows. Do not fill gaps from estimates or internal data.
- Before accepting a completed extract, verify source identity, periods, units, row alignment and material coverage. Report gaps rather than claim complete extraction when the source or template is insufficient.

Cross-bank semantic mappings, calculations (including ROA, ROE, NIM, CIR, CoR and coverage ratios), adjustments and analytical products belong downstream, outside this evidence route.
