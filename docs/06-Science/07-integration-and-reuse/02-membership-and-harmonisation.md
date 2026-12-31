# When can a selection answer a question?

Replacing one territory's January amount with another territory's October amount can leave both the number of records and the sum unchanged. In a ten-month selection of lending data, the two amounts were exactly 12,009 million rubles. The decisive evidence is the missing combination of territory and month and the extra occurrence of another combination.

Full harmonisation means a common, verified interpretation across a declared set for specified uses. It can be established for a small domain while a larger one remains unresolved. Even a perfectly harmonised table can contain overlapping members that cannot be added.

## Contents

1. Distinguish the routes to a direct reading, a combined table and a harmonised edition.
2. Identify the conditions for admitting a member and completing a set.
3. Reconstruct the ten-month test and defeat three apparently successful checks.
4. See how a different population rule changes the answer about offices.

## 1. Which route fits the question?

A reader looking for the wording of a forecast can stop at an intelligible passage. Someone asking how much was lent in one published month can use a qualified table. Someone asking for a comparable series across publishers needs the relation that makes their observations comparable. Forcing all three requests through the same chain of conversions increases the number of places where evidence can be lost.

| Role | Contribution to an answer | Limit |
| --- | --- | --- |
| External source | Supplies a publication, response or direct observations. A bridge can describe the request and its parameters. | A surviving request cannot establish the response obtained on a past date. |
| Originals | Preserve selected unchanged material, including native machine-readable data and related members of a release. | A preserved container alone cannot explain a derived table. |
| Readables | Make a page, passage, figure or table accessible. A readable can support a quotation or further extraction. | Its coverage and fidelity depend on the conversion and the parts checked. |
| Records | Carry source-shaped observations, direct captures or faithful extractions. Qualified records can support a product directly. | Consistent field names can still refer to different definitions. |
| Universe | Identifies a fully harmonised set for a declared scope and edition, including the basis for resolving its membership. | Completeness for one scope cannot be transferred to another by changing a filter label. |
| Wiki | Presents a product such as a checking view, report or workbook, from qualified records or an identified harmonised edition. | A convenient display can omit precision, alternative readings or source qualifications. |

Reference dictionaries can serve several roles. A dated alias can identify an existing field. Changing the amount's scale, rebasing an index, moving a measurement date, imputing a missing value or treating a new classification as the old one adds an interpretation. A source may itself publish an adjusted series. Recording that disclosure and making an analyst's adjustment are different acts.

Common storage can reduce inconsistent joins and aid repeated queries. It can also hold incompatible candidates, unresolved mappings and diagnostics alongside admitted facts. What matters for reuse is the identifiable, admitted set and the reproducible rules and evidence behind it. These can be controlled independently of the physical location of a database. A direct route still needs its own selection checks.

## 2. What would count as complete?

First specify the request without inspecting which values are convenient. Include the population, calendar, information cutoff, requested precision, units, required breakdowns, method, edition or selection rule and the kinds of missingness that the answer can express. The proof then has four parts.

1. **Occurrence.** Locate the issue, member, version and position. Recover the native reading, its type and attached evidence. Distinguish the publication, a parser's intermediate cells, the result, reference resources and findings.
2. **Member.** Establish the subject, construct, quantity kind, perimeter, unit, interval, status, method and applicable definitions. A missing definition may still allow a literal answer. Conflicting readings can stay visible while the disputed mapping is withheld.
3. **Set.** Derive expected combinations from an independent roster or a bounded complete source and an inclusion rule. Include only meaningful intersections. Match expected to delivered keys and then delivered to expected, checking multiplicity. Several occurrences can support one resolved observation only with grounds for their relationship. A required key with two unresolved candidates still lacks a resolution.
4. **Use.** Check joint constraints such as disjoint territories, complete flow windows, compatible cumulative prefixes, measurement bases and denominators. A comparison of groups may have to exclude subsidiaries already consolidated in a parent. The sum of observed companies need not be the size of their market.

A disclosure-status question can be complete when a source explicitly marks a value as withheld. A numerical question about the same cell remains unanswered. A blank, a dash, documented inapplicability, a missing field or issue, an extraction failure, a rejected mapping, inaccessible evidence and unresolved disagreement all require different diagnoses. None alone establishes zero or falsehood. A complete answer to a narrower question needs a stated change of scope.

## 3. Can the same amounts hide a different population?

Take monthly loans to resident legal entities and individual entrepreneurs in the Bank of Russia's activity breakdown for January through October 2026. Ask for the published all-activity, all-currency flow in millions of rubles. Each month ends immediately before its issue date. The ten issues contain 74,880 records across three currency scopes and 26 columns.

Keep the 96 published territorial positions for each month. They comprise one country, eight district totals, 82 region rows, three included autonomous areas and two exclusive parent rows. This is a hierarchy. The national amount is read at the country position. Adding all 96 rows counts some activity several times.

For each issue the requested observations are B4–B99 on the total sheet. Check its population and units, the month, the total heading, row labels and corresponding evidence references. One national and 95 other positions over ten months give **960 required observations**, leaving 73,920 outside this selection. The issue dated 1 August moved the total sheet from third to first. Taking the first record regardless of currency returned 68,054,369 million instead of 70,540,714 across the ten national months. A positional shortcut silently lost 2,486,345 million.

Three additional tests expose different errors.

| Test | Apparent success | Discriminating check |
| --- | --- | --- |
| Replace January position 22 at B25 by a second October position 65 at B68 | The 960 count and arithmetic checksum survive because both amounts are 12,009. | Compare counts for each required key. One is missing and another occurs twice. |
| Change a locator, annotation or mapping without changing an amount | Even the complete set of keys and amounts can agree. | Compare named, typed fields and resolve evidence back to the source. |
| Leave currency scope out of the acceptance key | A trial accepted 7,566,268 million for October, correctly described as ruble lending. | The requested total was 7,975,516. The same trial rejected an early month end and a wrong scale, yet allowed an unusable citation. |

Two implementations compared all 18 selected fields for each of the 960 positions after aligning field names. One restored compact matrices and used an indexed table. The other filtered columnar files. Their agreement tests the encoding and selection paths. They shared a geography dictionary and the same interpretation. A common error in either would survive. Even a successful numeric comparison by tuple position initially obscured a naming mismatch.

An incorrect join illustrates a separate danger. October issuance of 7,975,516 matches both debt of 92,279,481 and its overdue component of 3,333,905 on 1 November if the join binds issue date, subject, activity and currency alone. It returns 15,951,032 issued and 95,613,386 outstanding. Restricting the measure restores a single pair. It still leaves the choice of opening, closing or average exposure for any ratio of flow to stock.

For a smaller question the three national flows for July, August and September yield 8,139,930 + 7,183,059 + 7,663,124 = **22,986,113 million rubles**. If October is lost, the three verified months can still support that calculation. The description “from a complete January–October edition” would fail.

## 4. Which offices increased?

Consider the daily captures of 16 and 30 December 2026. Across 358 common credit institutions, comparing each institution's published totals summed over its own territories on each date gives 13 increases. First intersecting the territory lists and then comparing totals leaves eight. It misses six of the original increases and adds one. For registration 1810 the result changes from +3 to −1. A territory disappearing from one date can be precisely the event of interest.

For the narrower question about additional offices under identical area membership, 170 institutions have matching sets and numeric components. Seven increased. Registration 2673 gained four additional offices yet lost one office overall. Another 175 have blanks. A zero can sometimes be deduced for a blank if disjoint, exhaustive, nonnegative components already account for the entire total. That is a conditional inference. Thirteen institutions changed area sets.

For 16–30 December a recorded classification check on just the thirteen positive candidates identified twelve banks and one settlement non-bank institution. It did not preserve a complete dated register. Extending the unfiltered comparison to 31 December also gives twelve positive institutions. These are different populations. Neither count is a denominator for all banks. Changing the endpoint, legal test or treatment of blank components changes which answer can be defended.

Membership therefore reaches beyond rows in the result. A new qualifying institution, a previously excluded territory or an expired classification may alter the answer even if every displayed observation is unchanged.
