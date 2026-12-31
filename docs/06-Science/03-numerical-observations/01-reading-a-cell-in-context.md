# What does a cell actually report?

The same stored token, 29, gives a reported zero in one cell and twenty-nine in another. Both cells occur on one sheet of a lending publication. Their types settle the difference. Their headings settle which loans they describe. A reader who recovers the digits alone can get the wrong amount and still point to the right cell.

The examples here establish what can be recovered from particular workbooks and readable reports. They also show what remains unknown after an apparently successful conversion. A recovery test is meaningful only for the properties it actually checks.

## Contents

1. **Position and meaning** — Recover a number and the qualifications that apply to it.
2. **Types and boundaries** — Decode two different 29s and find a missing column.
3. **Local exceptions** — Follow units, notes and signs when a general rule fails.
4. **Absence and zero** — Identify where information ran out and what can still be inferred.

## 1. Position and meaning

A numerical observation is a reading of a particular occurrence. **Occurrence** means a place in a specified edition where the publisher expresses something. **Reading** includes what the number measures, who or what it covers, when, in which units and subject to which qualifications. Two occurrences can express the same value. A single cell can express both a total and a component of a wider group. These roles affect what it is safe to add.

Consider the all-currency total in a Russian lending workbook dated 1 November 2026. A national amount of **7,975,516 million roubles** refers to October issuance to resident legal entities and individual entrepreneurs, across all activities. The economic month comes from the heading. The reporting date is a different fact. The corresponding position in the issue dated 1 October gives 7,663,124 million for September. Searching by the word October without deciding its role can change an answer by 312,392 million.

| Evidence | What it settles in the November issue |
| --- | --- |
| Workbook and sheet | The lending family and edition identify the publication. The selected sheet combines currencies. The two component sheets use the same positions. |
| Title and time heading | The borrowers, unit and economic interval belong to the table. Treating the first of November as the observation instant would turn a monthly flow into an apparent balance. |
| Row and column | The national row and the all-activities heading select the total. Another column in that row gives 123,273 million for agriculture, hunting and related services. |
| Annotation | The foreign-currency component includes precious metals. Its label matters to any proposed split. |
| Arithmetic check | The two displayed components add to 7,975,515 million. The one-million gap is compatible with rounding. The printed figures alone do not identify its cause. |

A position works as an address inside a particular edition. From January through June 2026 the national all-currency observation came after the other two currency sheets in the converted records. Starting with the July flow in the issue dated 1 August 2026, it came first. Taking the first data record every time gives 68,054,369 million instead of 70,540,714 million through October. All ten mistaken or correct choices share the intended country, activity, denomination, measure and interval. The omitted dimension is currency **scope**, distinct from the unit in which an amount is expressed.

## 2. Types and boundaries

A workbook can store a number as a number or as text. It can store identical text once in a table of shared strings and put the index of the string in each referring cell. The type tells the reader when to follow that reference. On the rouble sheet of the 1 February 2026 lending issue, three cells give a simple discrimination test.

| Cell | Stored token | Reading under the recorded type |
| --- | --- | --- |
| D6 | 29 | The shared entry at index 29 contains the text zero. The amount is 0. |
| G6 | 0 | This is numeric zero. |
| Z11 | 29 | This is a number. The amount is 29 million roubles. |

A reader treating all tokens as numbers fails at D6. Replacing every 29 with zero fails at Z11. A lookup can faithfully return the token at D6 even after losing everything needed to interpret it. A useful test follows the sheet reference, cell type and dictionary of that exact workbook. A second reader given the first reader's decoded values shares the most important possible error.

Exponents can defeat a shortcut even after the right type is known. A token of `1.09869e6` denotes 1,098,690. Reading just the leading integer would yield 1. The amount is integral because the exact decimal value is integral. Digit extraction cannot decide that property. Similarly a code spelled `01000` can lose identity if treated as a number.

**A second failure occurs before decoding.** In eleven debt issues labelled April 2025 and June 2025 through March 2026, two overdue-debt sheets each declared their last column to be Z. The rows physically continued into AA. Reading only the declared area omitted 22 × 96 = 2,112 cells. In the April issue the affected first amounts were zero and 25,453. The missing zero matters even where a sum stays unchanged.

An examination of the physical cells across 94 issuance and 83 debt workbooks found 703,872 and 1,243,008 populated positions in the respective tested areas. Reading beyond the short declarations resolved the discrepancy with the extracts. Across both groups 222,822 shared-string indices of 29 represented zero. Those figures concern the tested rectangles. They establish neither a universal table size nor the accuracy of every economic classification.

Alternative readers can fail together if they share the same assumed rectangle. A fresh check starts with the actual worksheet members, physical rows and column positions, including cells outside the suggested range. A hidden column can still contain evidence. A merged heading may apply across several cells even when only its first location holds text. An empty continuation of that heading says nothing about the values below it. A stored formula, its cached result and a fresh evaluation can differ when a reference changes. Recalculation answers a new question.

## 3. Local exceptions

A report rarely declares every property beside every number. Each property has its own scope. An exception can replace the unit for one line while leaving the column period and reporting group intact. A note can change the denominator without changing the amount. When two explicit statements apply to the same property and conflict, proximity alone cannot choose between them.

**One note beyond the table.** A November 2026 federal budget balance appears as −4,721.1184670504517 billion roubles for the cumulative period. The source heading directs the reader to a note on preliminary status and tax-account treatment. A converted month heading and the exact amount alone lose both. Revenue less spending on the displayed inputs differs from the stated balance by just 0.0000000000003 billion. This tiny discrepancy offers no evidence for removing the preliminary status or replacing the balance. Losing the note matters more to the claim than recovering another decimal place.

**A date can leak across a page break.** A title inherited from the preceding page can give the entire next block the wrong period. A continued table needs supporting evidence such as repeated headers, continuation wording or the remaining part of a paired column. A physical line break in a quoted cell can make line number and logical row number diverge.

**One subtotal without a label.** In a September 2026 Russian OTP Bank table an intermediate 19,715,935 thousand roubles precedes an impairment deduction. The later net amount is 19,015,247 thousand. The blank label is a property of the earlier row. Dropping that row or borrowing the next label changes what survived. A common-scale display of 19,715.935 million or 19.715935 billion reverses exactly. Neither spelling was the original. Reversibility cannot create digits beyond the precision reported.

**One transcription, several risks.** In a page image, a pair of parentheses can supply a negative sign. A footnote marker can resemble an exponent. A continued table can switch units or repeat a heading on a new page. Preserving page order, printed and physical page numbers, line breaks, row ancestry, column spans, marginal signs and note attachments makes the reading open to challenge. Counting tokens would miss two amounts swapped within a page. An uncertain scan or a readable transcription without the image supports only the properties that can still be checked.

In a tagged filing, the same label can refer to a different entity, instant, duration, segment or unit. Context, taxonomy and extension, scale, sign, transformation, precision and missing-value markers contribute to the reading. An aggregate data feed may omit a segment. A text export may collapse a deliberate empty field, an omitted field and an explicit null. No choice of carrier settles the economic interpretation by itself.

## 4. Absence and zero

Ask **what was inspected and what was found there**. The answers below describe different facts and can coexist. An unread note can leave an observed dash unresolved.

| State | Evidence and remaining limit |
| --- | --- |
| Reported zero | A typed zero or an explicit source convention justifies zero for this position. It does not show that the underlying quantity was exactly zero before rounding. |
| Marker | A dash, minus sign or letter may have an explicit key. Without it, preserve the symbol and leave the interpretation open. Even lookalike letters can be different characters. |
| Blank | An inspected cell carries no displayed value. It may belong to a merged range, an unused slot or a category with no figure. |
| Absent field | The edition has no such column. A zero under that heading in a later edition cannot fill the earlier one. |
| Inapplicable | Evidence rules out the category in this scope. A nearby statement of inapplicability attaches only to the question it answers. |
| Withheld | The source states a disclosure restriction. A failed request or incomplete download cannot establish this. |
| Unexamined or unreadable | A missing issue, failed lookup, unvisited page or truncated field limits the inspection. The source's answer remains unknown. |
| Extraction omission | The right occurrence is present in the report but absent from the selected output. A matching amount elsewhere does not restore the occurrence. |
| Contested | A figure may be perfectly legible while the applicable definition, date or unit is disputed. Report the narrower reading where it holds. |

If a row total is 12 and visible components sum to 12, what can a blank contribute? With exact amounts, complete coverage, disjoint components and nonnegative values, every remaining component has to be zero. That is a deduction. The blank is still a blank. With signed adjustments, +3 and −3 would fit too. With rounding, even a small positive contribution might disappear. The same calculation can therefore support a bound, an estimate or no useful inference, depending on the missing premises.

A claim of source silence is stronger still. It depends on the issue, language variants, sections, notes and other locations searched, and on the ability to recognise the relevant disclosure there. A failed search of one conversion establishes a limit of the search. It cannot turn unknown into false.
