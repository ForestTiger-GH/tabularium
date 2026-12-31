# What an extraction review can prove

In a set of 120 paired financial extracts, reviewers recorded 409 concerns. Of those, **280 concerned populated fields**. Reviewing only missing values would have skipped 51 of the 106 pairs with a concern. These are counts of recorded questions. They give no error rate and say nothing about defects that nobody noticed.

This evidence shows why a useful review distinguishes the report from its transcription, the first extraction from its companion, and a recorded objection from an adjudicated mistake. The measured results concern the identified sample of Russian IFRS reporting and separate, smaller trials. The resource and sampling examples below are conditional calculations.

## Contents

1. **Two passes and their limits** — See which controls a template can provide and where it loses evidence.
2. **Changed parents and changed reviews** — Determine whether a previous check still applies.
3. **Checking both directions** — Detect a false citation even when every arithmetic check succeeds.
4. **Review effort and confidence** — Compare complete structural checks, selective inspection and repeated review.

## 1. Two passes and their limits

A fixed template makes the same question easy to repeat across issuers. It can keep cumulative and discrete periods separate, locate revised comparisons in the later report and ask consistently for balances, flows, ratios and units. It is less effective at anticipating unusual notes, breakdowns, qualifications and negative statements. A report-specific extraction can preserve those details, at the cost of more difficult comparison and a less obvious denominator for completeness.

One working combination uses a main extraction for recurring measures and a companion for additional detail. The companion identifies the main and its template, records conventions and limitations, carries metadata for fixed values, flags concerns with the main and provides room for definitions and nested disclosures. A concern can explain a problem without changing the historical value. A second pass also has its own omissions and interpretation risks.

The following results cover 15 issuer identifiers at each of eight successive quarter ends from December 2024 to September 2026.

| Check | Result | What remains to establish |
| --- | --- | --- |
| Identity and layout | All 120 pairs matched their expected parents and template keys in order. Of 120 main files, 118 left the publication date blank. | The checked files fit together. A blank date says little about announcement or public availability. |
| Fixed detail | Each of 14,800 populated companion fields in the tested detail range had a corresponding metadata entry with source and unit, and every such entry resolved back. | A text location may still be wrong. An inequality or a letter in a field may carry a qualification. |
| Definitions | Of 120 definition fields, 106 were empty, 11 held structured lists and three held prose where lists were expected. | The three prose definitions included two different concentration denominators and an issuer's earnings adjustments. A parser rejecting prose cannot call those definitions absent. |
| Nested disclosures | Seventeen categories contained 250,678 objects. Twelve had an empty measure name, eight a null unit and six a null date or period. | These properties can overlap. A subtotal without a label, a textual coupon description and an undated count need different treatment. |
| Earnings per share | In 480 pairs of basic and diluted slots, 300 were both empty, 128 had only basic, 13 held equal values and 39 held unequal values. | The 39 differences cannot estimate errors in the 128. A joint disclosure can justify two roles from one source amount. |

An empty quarter field can also be deliberate. In a first-quarter report the cumulative and discrete windows may coincide, and an extraction convention can avoid copying one amount into both. A different fiscal start or a distinct published comparison can defeat that convention. A request for every numerical indicator needs a separate inventory of the relevant tables, notes, narrative figures, repeated roles and exclusions. Counting populated fields mixes measures with review metadata and treats a long list of disclosures as one value.

## 2. Changed parents and changed reviews

A finding is about a particular reading of a particular report. The following two changes run in opposite directions.

**Change the main, preserve the companion.** In a copy of the Sber half-year extraction for 2026, change group profit from 1,019.1 to 1,019.2 billion roubles. The column layout, template and filenames still fit. The companion identifies the earlier bytes. It can support review of the earlier extraction only. The report still gives 1,019.1. A moved file with unchanged content is a different case. Confirming the same object and report relationship can restore the old route without implying a new observation.

**Change the companion, preserve the main.** A September 2025 DOM.RF extraction carries 9,732 million roubles. A later companion flags a note total of 9,781, including another 49. The note distinguishes other bonds from bonds of Russian companies among securities pledged under repurchase agreements. The scope of the intended field determines which figure answers it. Looking up the review by the main alone can conceal the later concern. Reading only a standard explanation field may also miss a warning expressed under a different key.

A review therefore has several possible objects. A suspected issuer error, a possible transcription error, a parser loss, an omission and a disputed mapping call for different evidence. A failed parse is testable against the retained text. A doubtful transcription may need the page image. An ambiguous definition may require the issuer's clarification. A changed period heading can affect every field that inherited it, including previously excluded candidates. A single mistyped entry need not compromise unrelated pages. Preserving the objection, evidence, decision and any later reading separately makes it possible to tell where the earlier conclusion stopped being usable.

## 3. Checking both directions

Start with the publication and ask which expected occurrences made it into the extract. Then start with each extracted claim and ask whether its stated location really supports it. The two questions expose different failures. A proposal that a field matches a common definition is a further claim, even when the value and position are both correct.

A trial on the 16-page first-quarter 2026 Agricultural Bank of China report distinguished document blocks, observations, statements, proposed mappings, concerns and checks. It classified all pages under a financial selection that excluded some shareholder detail. The trial recorded 326 numerical observations and 18 checks. Its internal references resolved, including forward references. All 18 recorded arithmetic and equality relations closed when read according to the roles in each expression. One expression lists the total before its components. A positional convention making the last item the result would change the test.

**From claim to source.** Of the 326 literal values, 317 appeared at the specified line. Nine pointed to headings or a table separator. Net operating cash of RMB 1,184,837 million appears with a prior negative 768,830 million and a deposit explanation on page 3. An extracted reference led to the separator above the row. The reason also pointed into the wrong page block. A successful equality check on net profit of 75,580 million could not detect an incorrect narrative location. A line containing the right digits elsewhere would still leave the address unverified.

**From source to claim.** In the selected statements on pages 11–16, comparing nonempty data cells after the row label by line and literal recovered all 248 occurrences. These included five dashes and two cells on each of three unlabelled rows. The same test on the summary page recovered 15 of 18. The missing change dash and two missing comparatives, 48,784,674 and 3,237,182 million, matter for that page even though the amounts recur in the statements. A number inventory can therefore pass while occurrence coverage fails.

A checking copy arranged in source order helps a reviewer see such losses. Preserving one page per identifiable source page, including empty selections, makes omissions easier to locate. Repeated headings, units and links to distant qualifications carry meaning. An overflow onto a new page weakens the page-placement claim. A document without recoverable pagination supports section or table correspondence instead. A checking copy containing only selected material cannot certify that the selection itself is complete.

## 4. Review effort and confidence

The most useful second reading challenges the point at which the first could fail. A reviewer can locate the amount and its note before seeing the proposed extraction. A different parser can inspect physical cells directly. Two agents reading the same erroneous transcription can agree completely and still miss an original minus sign. A review against readable text can flag suspected typos. It cannot certify conversion from an unavailable original.

Practical limits can change which evidence was inspected.

- **Field size.** In 109 of the 120 companions at least one field exceeded 131,072 characters. A reader stopping there can lose the remaining detail. A quoted field can span physical lines, so resuming at the next newline can also misidentify the row.
- **File budget.** In one half-year case the readable report, main and companion occupied 418,875, 291,269 and 3,685,101 bytes. Suppose a reader divides remaining bytes equally among remaining files, requires room for one extra byte to detect overrun and charges only the actual size on success. With the companion first, reading all three requires at least 3 × 3,685,102 = 11,055,306 bytes of allowance. With it last, 4,395,246 suffice. One byte below either threshold can leave the companion unread while the other two pass. The evidence inspected matters more than a count of successful reads.
- **Labour.** At a hypothetical five minutes per warning and two per flagged pair, the 409 warnings and 106 pairs alone take 2,257 minutes. Locating the material, checking unflagged controls, correcting, revisiting dependent answers and handling rejected work cost extra. This arithmetic gives no staffing estimate.

A random sample and a targeted challenge serve different purposes. Suppose exactly five of 100 units are faulty and inspection always detects a fault in an inspected unit. Ten uniformly selected units without replacement miss them all with probability (95/100) × (94/99) × … × (86/91). The chance of finding at least one is only about 41.6%. A deliberately selected difficult note can disprove a universal claim quickly, but it does not estimate prevalence. Repeating the same successful checks with the same blind spot adds little assurance.
