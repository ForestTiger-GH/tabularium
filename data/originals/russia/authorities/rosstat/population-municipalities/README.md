# Population of the Russian Federation by Municipalities

Keep both Rosstat series in this directory. The reference date is 1 January of the year in the filename. Publication and retrieval dates may differ.

| Series | Repository filename |
|---|---|
| [Annual statistical bulletin](https://rosstat.gov.ru/compendium/document/13282) | `BUL_MO_YYYY.zip` or `BUL_MO_YYYY.xlsx` |
| [Standalone table under operational information](https://rosstat.gov.ru/folder/12781) | `Сhisl_MO_01-01-YYYY.xlsx` |

Match the prefix exactly. The first letter of `Сhisl_MO_` is Cyrillic capital Es (`U+0421`), followed by ASCII `hisl_MO_`. Both series can cover the same date. Keep each release even when the municipal table matches.

The 2019–2021 ZIP files were repacked from Rosstat RAR archives. The contributor reports that the enclosed files were unchanged. Preserve existing archives as stored and retain future releases in their original format. Standardize only the outer filename. Keep revised editions distinguishable.

These originals need no duplicate in `readables/`. For extraction into `records/`, identify the series and edition. Check the table headings and notes for territorial boundaries, codes and census basis. Table numbers and layouts vary by year.
