# Published outputs

Use this directory for selected public reports, tables, visualizations and other generated materials. Cite the source layers directly for reported values. A derived output cannot replace a source or supply a missing observation.

- Identify the purpose, scope, coverage, edition and publication date. Keep the members of each release together. The current economic workbooks use stable file names here. Older editions remain available through Git history.
- Record the input commit and source paths, methodology, code and reference versions, units, assumptions, exclusions and limitations. Distinguish reported, calculated, adjusted and estimated values.
- Document the expected files and checksums for multi-file releases. Mark incomplete coverage explicitly. Publish corrections as separately identifiable editions.
- Include only material cleared for public release under the [repository notice](../../NOTICE.md). Keep temporary exports, private information, runtime state and credentials out of Git.

## Economic workbooks for Russia

Open the national workbook or one of the three regional workbooks (monthly, quarterly,
annual) directly in this directory. Expand a green section in **Оглавление** to see
its indicators. **Последняя дата** counts reported zero as a value. A dash means no
values. Regional **Источник** links open the publisher's page.

1. [Build economic marts](../../.github/workflows/build-economic-marts.yml) replaces
   the four current books from committed records in one commit. A failed verification
   leaves the published set intact. The manual appendix input is separate.
2. Optionally run [Merge macro appendix](../../.github/workflows/merge-macro-appendix.yml)
   on public main after step 1. This offline step reads the current national workbook
   and `appendix_fix.xlsx`. It replaces only the national workbook. Running it again
   refreshes the same rows. Run it again after each new base build if these additional
   series are wanted. Both workflows are manual and share a concurrency group.

The [temporary row map](../../scripts/merge_macro_appendix.py) places price indices,
interest rates, bond yields and exchange rates in dedicated sections. Additional credit
and client funds measures retain their distinct perimeters. The SME sections stay last.
Use the arrows to switch frequency within a section. A date on an indicator row opens
the corresponding value. A missing series links to the indicator name.

### Appendix scope and limitations

The appendix is a manually supplied secondary compilation. Its publisher labels follow
the file. The join uses worksheet frequency and exact closing date on the base calendar
from 31 December 2019. On the annual sheet the date in row 5 must agree with the year in
row 6. Only overlapping dates enter the book. Gaps remain empty. Amounts, units, apparent
timing discrepancies and repeated values are retained as supplied. No currency ratios,
period conversions or inferred observations are calculated. The source includes monthly
cross-rate discrepancies and repeated short and long bond yields in quarterly rows.
Use the original appendix to review these series before interpretation.

The merge commit identifies the two input hashes and the published workbook hash.
The workflow retains its row map and per-sheet counts as an audit artifact for 14 days.
Base edition checksums and coverage apply before the optional merge. The four previous
folder-based editions remain in [Git history](https://github.com/ForestTiger-GH/tabularium/tree/11b8c649a140797b01e769c649662c19d1f7099e/data/wiki/economic-marts/russia).

### Navigation and layout

In the current layout the yellow button and cell link in B1 both return to the contents.
Column A is hidden on data sheets. Dates are in row 6. Regional values start at C7.
National section headings start in row 7 and values at E8. Rows 1–6 remain visible.
Below the 36 pt button, rows 2–6 use 18 pt and ordinary data rows use 16.5 pt.
Titles and labels keep their font sizes on every tab. Scroll right for long titles.
## Reading the base workbooks

The calendar starts with the December 2019 comparison and ends at the most recently closed
Moscow month. Quarter and year columns end at complete calendar boundaries. The closing month
is the end of the grid. Actual publication dates and available history vary by indicator.

- Monetary totals are shown in billions of roubles. The regional conversion from millions
  follows aggregation. The original source tables and evidence retain their native units.
  Wages are in roubles, and population, counts and physical quantities retain their own units.
  Percentages and indices have one decimal place. Other values display as whole numbers.
  Small amounts can display as zero. Select a cell to inspect the underlying number.
- National rows follow the same order in every frequency. Rosstat intervals are taken directly
  from the latest retained release reporting that observation, with earlier revisions recorded.
  Budget revenues, expenditures and signed balances are reported from January through each
  period end in billions of roubles. Monthly and quarterly budget columns are cumulative.
- The national workbook also includes indicators with a value for **Российская Федерация**
  in at least one regional period. Each matching cell is checked against the regional
  workbooks before publication, including recorded zeros and gaps. A missing country total
  stays blank. Industry indices retain their comparison bases. The two SME lending sections
  come last. The release manifest records the row order, coverage and exclusions.
- Regional sheets use the common geography and domain rules in the pinned Stratbox revision.
  Balances use reporting boundaries. Flows require the component months. Production indices
  retain their respective bases. Opening annual population uses regional bulletin figures,
  with the operational release when the bulletin is absent. Other population perimeters,
  averages and the service network lie outside this catalogue.
- Only committed records supply the base books. Indexed CSVs have their stored SHA-256 checked. Direct
  regional FNS tables use the 1-YUR and SME calendars and are attested on the checkout date.
  Earlier 2019 issues can support derived intervals. No publisher downloads or imputation.
- Report links on regional contents pages identify the publisher's section. Units appear
  alongside the indicator. A blank is distinct from a reported zero. Some cells have no
  applicable period or territory. Multiple reported perimeters may satisfy a single planned
  slot. Populated cell counts and planned coverage can therefore differ.

## Verification

The [base edition JSON](../_registry/economic-marts/) identifies the input commit, record
paths relative to `data/records`, digests, code revision, cutoff, selection and exclusions,
per-sheet coverage, missing reasons and workbook checksums. Inspect `complete` before use.
The [manual workflow](../../.github/workflows/build-economic-marts.yml) retains detailed
revision, observation and gap evidence as an Actions artifact for 14 days. The renderer verifies
the XML against the projection. An independent reader reopens every workbook before publication.
Damaged or rejected input, inconsistent counts and failed navigation checks stop the release.
