# Economic workbooks for Russia

Open a release by closing month, snapshot prefix and Stratbox revision prefix. Each folder
contains one national workbook and three regional workbooks (month, quarter, year). Use the
contents page, then the yellow home link in A1. Row 6 holds dates and row 7 starts the data.
The first six rows remain visible. A new snapshot or code revision produces a new folder.

## Reading the numbers

The calendar starts with the December 2019 comparison and ends at the most recently closed
Moscow month. Quarter and year columns end at complete calendar boundaries. The closing month
is the end of the grid. Actual publication dates and available history vary by indicator.

- National rows follow the same order in every frequency. Rosstat intervals are taken directly
  from the latest retained release reporting that observation, with earlier revisions recorded.
  Budget revenues, expenditures and signed balances are reported from January through each
  period end in billions of roubles. Monthly and quarterly budget columns are cumulative.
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
