# Which fields survive without a local original?

The target allows a remote reading of a bank form and four specific Russian routes to dated records. A form request may yield no reading. A dated extract can establish a reported value without retaining the publisher's whole file. Neither case permits recreating an unavailable source by inference.

Use the applicable family below and return its evidence and limitations with the reading. The date examples test particular rules of interpretation. They establish no present access to a provider.

## Contents

1. **Request an official form.** Distinguish a reported value, a restriction and an unsuccessful attempt.
2. **Choose the office series.** Keep daily institutions and monthly territories distinct.
3. **Choose the register.** Apply the right tax population, geography, date and code epoch.
4. **Check a replacement.** Reopen the supported observation without claiming a lost original.

## 1. Request an official form

| Allocation | Decision and responsibility | Inputs and handoff | Test and limit |
| --- | --- | --- | --- |
| ARC-TAB-A01-001007 | FIXED. The source reader binds a remote reading to an actual authorised request and a proxy reading to the surviving intermediary. | Duty-004, Duty-006, Duty-202, Duty-204, Duty-206. Use ARC-TAB-A01-000002 and ARC-TAB-A01-004002. For a new request use ARC-TAB-A01-000006, for a retained proxy ARC-TAB-A01-001003. Require ARC-TAB-A01-004001 and ARC-TAB-A01-004006 for automated retrieval or decoding. Return the actual supplier, supported detail and unresolved gaps. | Remove access after a successful request. A route and digest alone do not restore the answer. Preserve any permitted, verified reading at its original scope. |

1. For a fresh Bank of Russia request resolve the institution against the live official source. Match current and historical names. Use the state registration identifier (OGRN) to find its reporting index. Verify the distinct Bank of Russia registration number used for the form. Check the requested date, form, version, reporting population and applicable disclosure decision. If the required lookup fails, decline fresh retrieval. A retained historical reading can still be assessed on its own evidence.
2. Prefer the public HTML presentation for disclosed main data. Use the form presentation for 0409101 and 0409102, and follow the institution index for 0409123 and 0409135. For greater detail, metadata or a series, use the permitted official credit institution web service. Where necessary use the official bulk DBF archive only with a qualified reader and the applicable dated format description. Preserve request parameters, route, attempt time, outcome, actual member, field, units, response identity and retained extent. Keep codes as strings.
3. Require a located disclosure for **reported**, a dated applicable restriction for **suppressed**, and evidence of the missing public form or date for **not available**. A failed transfer or parse is **retrieval failed**. If the cause of an absent field is unresolved, say so. No state supplies a zero. Do not recover suppressed detail from aggregates or seek it through a different channel. The institution's own authorised disclosure has its own attribution.

| Form | Position to verify |
| --- | --- |
| 0409101 | Account, side, applicable grouping, column and opening, movement or closing role. A disclosed closing figure cannot establish withheld turnover. |
| 0409102 | Part, section, result symbol such as `01000`, field, reporting date and cumulative interval. A constructed quarter belongs outside the source. |
| 0409123 | Capital definition, version, instant, exact row code such as `000`, label and available component detail. |
| 0409135 | Section, indicator as printed, metadata, scope and effective date. Distinguish lookalike Cyrillic and Latin characters. An earlier absent indicator proves no breach. |

**Historical proxy.** Verify that the curator admitted this exception for the unavailable original. Bind the actual publication, intermediary chain, extent and limitation. If the headline gives growth of 8 percent and the body gives 6 percent, quote each in place where permitted. Withhold an official rate and any explanation of the difference pending additional evidence.

## 2. Choose the office series

| Allocation | Decision and responsibility | Inputs and handoff | Test and limit |
| --- | --- | --- | --- |
| ARC-TAB-A01-001008 | FIXED. The office series curator keys each capture by its full series and date role. The decoder preserves each header regime and the retained positions it governs. | Duty-004, Duty-203, Duty-204, Duty-205, Duty-206, Duty-109. Use ARC-TAB-A01-000002, ARC-TAB-A01-000006, ARC-TAB-A01-004002 and ARC-TAB-A01-001004 for structural decoding. Require ARC-TAB-A01-004001 and ARC-TAB-A01-004006 for automated processing. Return a dated CSV candidate and its acquisition and formula evidence. | Equal national totals cannot identify mobile offices by institution. A missing required formula cache stops the monthly conversion. |

Use `data/records/russia/authorities/cbr/service-network/`, the calendar year and the full suffix.

- **Daily `YYYY-MM-DD_OFFICES.csv`.** Date the automated observation after complete receipt in Moscow time. Confirm one applicable bank-by-region table. Expand header spans, decode HTML entities and fold layout whitespace only. Retain every published data row once, physical source row, preceding territorial section, actual headings and order. Preserve empty section labels, hyphens, dashes, blanks and zeros distinctly. For supplied historical conversions identify the actual worksheet or other support and the weaker date evidence. Context outside the captured table stays unverified. Keep the first accepted capture for the day. Identical repeats add no file. Conflicting repeats require review.
- **Monthly `YYYY-MM-01_OFFICES-REG.csv`.** Bind the official first to the corresponding `DivisionsPerRegion` workbook. Inspect the populated worksheet, actual merged headings and source rows. Keep the national total. Use district subtotals to locate and check boundaries, including the final one. Keep district headings as context, with ungrouped territories unassigned. Exclude district subtotal figures, title, numbered guide, layout and trailing notes from the CSV. Preserve actual categories without backfilling. For formulas copy the cached amount and record formula text, attributes, row and source column with the source address and hash in publication evidence. No recalculation. A purported replacement for an existing first requires a separate decision.

A territorial aggregate can overlap a nested territory. A credit institution row requires additional dated evidence for a bank-only filter. Preserve these limits before any comparison.

## 3. Choose the register

| Allocation | Decision and responsibility | Inputs and handoff | Test and limit |
| --- | --- | --- | --- |
| ARC-TAB-A01-001009 | FIXED. The small and medium enterprise register curator admits regional counts only on the official date. | Duty-004, Duty-203, Duty-204, Duty-205, Duty-206. Use ARC-TAB-A01-000002, ARC-TAB-A01-000006, ARC-TAB-A01-004002, the dated JSON contract and corresponding publisher table checks. Require ARC-TAB-A01-004001 and ARC-TAB-A01-004006 for automated capture. Return the eligible regions or rejection. | A missing required count fails even if the other categories imply it. A national row cannot be quoted from this extract. |
| ARC-TAB-A01-001010 | FIXED. The Form 1-YUR curator admits only direct reported fields under the reviewed mapping for that edition. | Duty-004, Duty-008, Duty-203, Duty-204, Duty-205, Duty-206. Use ARC-TAB-A01-000002, ARC-TAB-A01-000006, ARC-TAB-A01-001004, ARC-TAB-A01-004002 and the approved dated source mapping. Require ARC-TAB-A01-004001 and ARC-TAB-A01-004006 for automated capture. Return aliases, exclusions, source disagreements and retained rows. | Reuse a code across May 2013. Reject an undated interpretation. A new combination of historical categories cannot be admitted as a reported field. |

**Federal Tax Service SME.** Use `data/records/russia/authorities/fns/sme/YYYY/YYYY-MM-DD_SME-REG.csv`. Require each `stat_date` to match the selected date and retain only regional `cnt_level=0` rows. Keep `ssrf` as a string and `name` verbatim. Check for `cnt_name` without forcing it to match the retained name. Retain the total and the micro, small and medium counts separately for legal entities and individual entrepreneurs. Preserve exact integer text and sort by literal regional code under this profile. Exclude national and district totals, employees and other indicators. Check required regions, dated field correspondence with the Excel presentation and consistency of totals. Test a removed region and a new one together. A stable count does not settle membership. Reject an unrecognised layout or failed check.

**Federal Tax Service Form 1-YUR.** Use `data/records/russia/authorities/fns/1yur/YYYY/YYYY-MM-DD_1-YUR.csv` for Part I from 1 January 2012. Verify the package, exact workbook member, sheet, reference date, geographic completeness and both indicator and legal-kind epochs. Keep only entities not registered as ceased, entities undergoing bankruptcy proceedings where reported, and entities ceased through bankruptcy liquidation. Retain every source row in order, including Russia, districts and composite territories. Bind date, physical position, original code and name. Two rows can share code 50 and differ by inclusion of Baikonur.

Use `le_<measure>__<kind>` only for a reviewed one-to-one field identity. For example, 1030 identifies nonprofits before May 2013 in the initial regime and other commercial organisations from May 2013 through February 2019. Check each release independently. Exclude unsupported historical equivalents and disclose omissions. An unreviewed new code blocks acceptance pending a mapping decision. In a dated replay distinguish the unavailable July 2015 stock issue, June 2019 with just two overall measures alongside geography, a reported zero, and the February 2023 addition of rows 90, 93, 94 and 95. Retain the published aggregates on both sides of that break. Never calculate a replacement source value.

## 4. Check a replacement

For both tax series keep one current CSV per official date. Check the exact prior revision, all retained fields and order, exclusions, schema and applicable permissions before proposing a correction in place. Preserve retrieval time, request, provider and member identities, source and CSV hashes, conversion revision, mapping, findings and outcome in the applicable event and publication evidence. Unchanged rechecks need no duplicate file. A rejected candidate cannot displace the prior reading.

Reopen earlier tax observations at the event's Git revision. Preserve historical event logs and the original `field-provenance.json` unchanged. Use its pre-conversion and post-conversion hashes, code correspondence and exclusions for covered dates. Consult the corresponding publication events for later issues. Resolve moved paths at read time and check object identity. Never rerun the historical relabelling to answer a citation.

These exceptions preserve dated representations. They supply no retained HTML page, original monthly office workbook or tax package merely by retaining a hash. Pass checked candidates to the separate publication decision. On a lost original, report exactly which fields remain verifiable and which formula, note, layout or wider textual question now requires more evidence.
