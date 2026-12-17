# Bank of Russia service network

Select files by year and full suffix. Both series can have the same date.

| Contract | Address | Date |
|---|---|---|
| [Bank by region](bank-offices.md) | `YYYY/YYYY-MM-DD_OFFICES.csv` | Capture day at UTC+03 for automated snapshots. Earlier dates follow the supplied archive labels. |
| [Territorial aggregates](territorial-offices.md) | `YYYY/YYYY-MM-01_OFFICES-REG.csv` | Official monthly reference date |

Retain each observation even when another date has identical bytes. Keep the series separate. Neither an alignment of dates nor a calculation across the two belongs in source records.
