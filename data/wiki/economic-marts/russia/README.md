# Economic workbooks for Russia

Open a release by closing month, snapshot prefix and Stratbox revision prefix. Each folder
contains one national workbook and three regional workbooks (month, quarter, year). Use the
first tab **Оглавление** and expand the green sections with the outline controls.
**Последняя дата** is the last populated period, including numeric zero and calculated
periods. A dash indicates a series with no values. Click a date or **Нет данных** in
the national index to reach the indicator in the corresponding frequency. National
sections are expanded on the data tabs. Regional **Источник** links open publisher pages.

In the current layout the yellow button and cell link in B1 both return to the contents.
Column A is hidden on data sheets. Dates are in row 6. Regional values start at C7.
National section headings start in row 7 and values at E8. Rows 1–6 remain visible.
Below the 36 pt button, rows 2–6 use 18 pt and ordinary data rows use 16.5 pt.
Titles and labels keep their font sizes on every tab. Scroll right for long titles.
Earlier releases retain their original layout. A new snapshot or code revision produces
a new folder.

## Reading the numbers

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
- Only committed records are inputs. Indexed CSVs have their stored SHA-256 checked. Direct
  regional FNS tables use the 1-YUR and SME calendars and are attested on the checkout date.
  Earlier 2019 issues can support derived intervals. No publisher downloads or imputation.
- Report links on regional contents pages identify the publisher's section. Units appear
  alongside the indicator. A blank is distinct from a reported zero. Some cells have no
  applicable period or territory. Multiple reported perimeters may satisfy a single planned
  slot. Populated cell counts and planned coverage can therefore differ.

## Verification

The [matching JSON](../../../_registry/economic-marts/) identifies the input commit, record
paths relative to `data/records`, digests, code revision, cutoff, selection and exclusions,
per-sheet coverage, missing reasons and workbook checksums. Inspect `complete` before use.
The [manual workflow](../../../../.github/workflows/build-economic-marts.yml) retains detailed
revision, observation and gap evidence as an Actions artifact for 14 days. The renderer verifies
the XML against the projection. An independent reader reopens every workbook before publication.
Damaged or rejected input, inconsistent counts and failed navigation checks stop the release.
