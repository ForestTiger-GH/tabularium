# Which territory, institution and date?

One December office table gives **527 additional offices** for Tyumen. Another gives **192** under the same name. The first count includes two autonomous territories that the second grouping keeps separate. Their 238 and 97 offices account for the difference exactly. Matching the text would have joined the wrong populations.

The observations below concern Russian office and tax series over specified dates. They show how an apparent increase can become a decrease, how a field can change meaning without changing code, and why a missing row cannot usually be read as zero. They establish what the retained tables support. An opening date, legal classification or change of economic activity needs its own evidence.

## Contents

1. **Territorial composition** — Compare the daily office capture with the monthly territorial table.
2. **Institution totals** — See which institutions disappear from a comparison of common rows.
3. **Changing tax fields** — Follow an alias across classifications, gaps and reported zeros.
4. **Changing populations and clocks** — Separate territorial expansion, register dates and analytical calendars.

## 1. Territorial composition

For an automated daily office capture the date describes observation of a page in the UTC+03 time zone. Earlier supplied dates may have only the status of archive labels. The monthly table has an official first-of-month reference date and groups offices by territory. The date 1 December 2026 appears on both. It does not show that the underlying registers were measured simultaneously.

Summing the numeric entries in the daily table gives 358 head offices, 362 branches and 20,460 additional offices. All three match the national monthly row. Together they account for 21,180 units. The monthly table also reports 37 representative and 463 mobile offices. These 500 units explain the difference in the category totals. The monthly table cannot say which institutions operate the mobile offices. The daily table identifies institutions but lacks the mobile category. Neither contains the required intersection.

Of 89 daily area labels, 78 have a literal monthly match. Two of those matches fail for the additional-office count.

| Territory | Daily grouping | Monthly inclusive | Components that explain the monthly count |
| --- | ---: | ---: | --- |
| Arkhangelsk | 148 | 161 | 148 outside Nenets and 13 in Nenets |
| Tyumen | 192 | 527 | 192 outside the autonomous territories, 238 in Khanty-Mansi and 97 in Yamalo-Nenets |

Summing every subnational monthly row gives 21,148 additional offices. The excess over 20,460 is 688, exactly 161 + 527. Both inclusive totals were counted again alongside their constituents. The arithmetic diagnoses the overlap. It leaves the eleven unmatched labels unresolved.

Category history also matters. Of 90 monthly tables from July 2019 through December 2026, the earlier eleven-column layout gave way to four variants with eight columns. April 2022 and October 2023 each have a heading pattern confined to that month. Equal width cannot establish continuity. The territorial extracts preserve cached cell values where formulas were involved. Without the original workbook, the extract alone cannot establish the surrounding notes, visual layout or the result of a fresh calculation.

A useful geographical comparison distinguishes a name change with unchanged boundaries, an inclusive parent, an exclusive remainder and a new or split territory. A split inside an interval can require separate subperiods or a stated allocation assumption. A map also needs a dated boundary, geographic resolution, coordinate reference and projection. Placing a point on a map cannot establish the legal status or opening of an office.

## 2. Institution totals

Consider the 16 and 30 December 2026 daily captures. Both contain 358 registration numbers and 89 area labels. The institution–area pairs change. To compare the published footprint at each date, add the reported row totals for each institution over its own rows at that date and then compare. Restricting to rows present on both dates instead measures the change over continuing pairs.

| Registration | All observed rows at each date | Continuing rows only | Reason for divergence |
| --- | --- | --- | --- |
| 1810 | 139 to 142, up 3 | 139 to 138, down 1 | Four later rows of one each appear in Voronezh, Nizhny Novgorod, Bashkortostan and Krasnodar. |
| 1329 | 24 to 24, unchanged | 23 to 24, up 1 | An earlier Amur row of one is absent later. |

Across all institutions the first question gives 13 increases and a net decline of 110 units. The continuing-row question gives eight increases, missing six of the first list and adding one. Neither test establishes when a local office opened or closed. A lost row supplies no reported local zero. If an institution is missing altogether at one endpoint, its eligibility, coverage and any successor relationship need separate evidence before a difference can be claimed.

**Changing the category changes the question again.** Registration 2673 rises from 49 to 53 additional offices while its total units fall from 55 to 54. For additional offices on the same territories, only 170 institutions have all the relevant cells numeric. Seven increase. Another 175 have blanks but the same territory sets. Assume exact totals over three disjoint, exhaustive, nonnegative categories. In each relevant row the disclosed components already exhaust the total. The blanks are then bounded at zero by inference. Including these cases gives 345 conditional comparisons and still seven increases. The 13 institutions with changed area sets remain outside that comparison. Agreement of the two positive lists does not validate the assumptions.

**Changing the classification changes the denominator.** Of the 13 increases in total units through 30 December, a limited dated classification treated twelve as banks and one as a non-bank. This supports replay of that selection. It provides no complete denominator for banks and no authority to classify a new entrant. Moving the end to 31 December removes registration 2766 from the positive list. The twelve remaining credit institutions are a different selection from the twelve banks. A fixed illustrative roster of twelve institutions overlaps the 16–31 December increases in only one registration, 1000.

The December series has 30 captures and 20 distinct payloads. The second day is missing. Identical captures on 18–21 December represent four observation opportunities. Across 435 earlier–later date pairs, restricting to common institution–area rows changes positive membership in 355 pairs. The repeated dates and payloads make these comparisons dependent. They reveal a failure of a shortcut within this series, without estimating the probability of failure elsewhere.

## 3. Changing tax fields

In the legal-entity registration series, Form 1-YUR, a source code is meaningful under the form in force on that date. A dated alias can identify what a historical field reported. It cannot by itself make a continuous time series.

| Change | Evidence | Consequence |
| --- | --- | --- |
| Reused code | In April 2013 kind 1024 identifies joint-stock companies. In May it identifies additional-liability companies. | Keeping the code as the sole key joins two different populations. |
| Renumbering | Nonprofits move from 1030 to 1040. In May 1030 concerns other commercial entities. | Matching the construct can require a new code. |
| Changed inclusion | The later 1023 excluding additional-liability companies differs from an inclusive limited-liability category. | Even a justified sum of separate classes would be a calculation. |
| Changed field | The national stock of cessations through bankruptcy liquidation falls from 249,949 in February 2019 to 227,557 in March across a field change. | The difference cannot establish that previously recorded cessations were reversed. |

The status dimension can change separately from the kind of entity. The source distinguishes entities whose activity has not ceased, entities in bankruptcy proceedings and those whose activity ceased after bankruptcy liquidation. A code identifying the third status changed in March 2019, February 2021 and February 2023. An “other” category can also gain or lose members when new classes appear. A common residual label offers little assurance across these breaks.

A check of 178 dated mappings through November 2026 preserved all 1,049,839 retained value tokens. It also identified 510 field omissions counted across dates. Exact copying of mapped fields says nothing about the values of omitted ones. In another instance a later extraction of the same November publication included nine additional aggregate rows. The larger extraction alone provides no evidence of a change in activity.

For **additional-liability companies in bankruptcy proceedings**, the first national row across 179 retained issues contains 27 reported zeros and 44 other reported values. In 108 issues the heading is absent. Treating every absent field as zero would change 27 observations of zero into 135. The following cases have different evidential meanings.

- January 2012 has no such field. July 2015 has no retained issue. Searching the latter for a field cannot settle its existence.
- June 2019 has only two measures alongside the geographic fields. The subcategory sheets lack complete territorial coverage. The restricted table therefore cannot settle every regional question.
- December 2026 explicitly reports zero for this category within an all-kinds total of 34,476. That issue came after the historical mapping exercise. Looking only in the earlier mapping would lose a genuine observation.

## 4. Changing populations and clocks

The number of legal entities whose activity has not ceased rises nationally from 3,197,542 in January 2023 to 3,227,373 in February, an increase of **29,831**. Both tables have 101 columns. The row count rises from 93 to 97. Four newly represented codes, 90, 93, 94 and 95, contribute 2,503, 17,794, 10,352 and 1,156 respectively. Together they contribute 31,805.

Subtracting those four geographical amounts from the change gives **−1,974**. This is a sensitivity calculation. Interpreting it as a like-for-like decline requires a stable remainder, consistent definitions and no further restructuring. The published increase stands on its own coverage. Neither count measures all economically active businesses. Even a familiar territorial code can have alternative scopes. Code 50 can describe Moscow Oblast alone or include Baikonur. Several national and district totals have blank codes.

The small and medium enterprise register supplies another clock. Its first retained monthly observation is dated 1 August 2016. The next 124 through December 2026 are dated the tenth. A reporting calendar may align 10 November and 10 December 2026 with 1 December and 1 January 2027. That convention cannot move the observations themselves, establish the publication date, or automatically cover the first August observation.

Each of the November and December tables has 89 regional rows and seven numerical fields, including categories for legal entities and individual entrepreneurs. Neither supplies a national row. Across 623 matching positions by code, name and field, separating zero bases before relative comparison gives 247 increases, 187 declines, 179 ties and ten zero bases. Leaving codes 29 and 72 unresolved because of competing geographic interpretations gives 240 increases, 185 declines, 174 ties, ten zero bases and fourteen unresolved positions. This tests the effect of one exclusion. It does not validate all other boundaries.

A register stock, a count of entrants, a legal-entity status and a bank's lending to small businesses have different populations and units. A change to a register can help investigate a lender's explanation of a portfolio movement. It cannot quantify the effect without the lender's borrower membership, exposure and classification at the relevant dates.
