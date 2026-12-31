# What must a record preserve?

A reader moves a table, opens a single cell and finds 29. If 29 is an index into a list of strings, its amount could be zero. If it contains a number, replacing 29 with zero could destroy the only correct reading.

This candidate target for Tabularium defines what evidence a curator, reviewer or program can rely on, from a complete publication to one detached observation. Existing preservation rules limit the eligible routes. Compact representation is a target choice. The examples describe tests of the promised reading, without certifying a particular conversion or live source.

## Contents

1. **The surviving evidence.** Distinguish an original, a readable edition, a dated extract, a remote form and a historical proxy.
2. **The literal and its meaning.** Establish the occurrence, typed value, local context and reason for a missing reading.
3. **The detached table.** Test what a compact record preserves after a move, a revision or a partial selection.

## 1. The surviving evidence

| Commitment | Evidence owed to a reader |
| --- | --- |
| Duty-201 | For retained publisher material, the curator preserves selected originals unchanged and native machine-readable publications in their native form. A readable transcription of a PDF must cover the complete publication in Markdown, with page correspondence, structure, wording, tables, signs, figures, notes and uncertainties. Identify conversion and any losses separately. A broken or partial reading cannot claim full fidelity. In a conflict, the identified publisher edition governs what it said. |
| Duty-202 | For a remote official source, give the reader the canonical request basis and provenance for the exact subject, date, form, version and detail. For an actual attempt, distinguish route, time, outcome and the content retained. A documented route or earlier success alone supports no present amount or exact replay. For a historical proxy, preserve the surviving publisher, intermediary chain, extent and reason for substitution. Limit quotation and attribution to the evidence available. |
| Duty-203 | For an authorised direct record without an archived original, the user gets the specific series, release or capture, source identity, retained fields, exclusions, evidence of acquisition, reading method and revision. Identify any missing source properties. Keep each family exception within its approved scope. A dated extract can establish a reported field while leaving the original layout, formula or surrounding text unverifiable. |

For a Bank of Russia form, distinguish the identifier used to find the institution from its reporting registration. Form 0409101 needs the side, account and opening or closing field. Form 0409102 needs the financial result symbol, section and interval. For capital in 0409123 and prudential indicators in 0409135, the applicable version determines the codes and scope of disclosure. A leading zero or a Cyrillic letter may be decisive. A failed request establishes a failure of that attempt. A dated disclosure restriction can establish suppression. An issuer's own public disclosure can supply a separate answer without filling the regulator's return.

A historical intermediary might attribute two different growth rates to an exchange in a headline and in the body. Preserve both passages. If the official publication is no longer publicly accessible, the intermediary can still be quoted within the permitted scope. The exchange's precise original words and the reason for the difference can remain unknown.

**Where an extract is sufficient.** The daily institution and monthly territorial office records have different date bases and headings. A cached territorial value cannot reconstruct an unretained workbook. The Russian small and medium enterprise register profile retains regional counts of registered subjects, with legal entities and individual entrepreneurs distinguished. The profile does not supply a published national row. In the separate Form 1-YUR legal-entity stock profile from January 2012, only three constructs qualify where reported. They concern entities whose activity has not been registered as ceased, entities in bankruptcy proceedings and cessations by bankruptcy liquidation. Retain the published row order, aggregates and composite territories. A field alias needs its dated, reviewed correspondence and omissions. A sum of old classes cannot supply a missing reported category.

## 2. The literal and its meaning

An **occurrence** is the particular place where something appears in one edition. A **literal** is what appears there. The reading of a literal may depend on several other places. Evidence for the reading includes those places, even if a short answer displays just one amount.

| Commitment | What a reviewer can establish |
| --- | --- |
| Duty-204 | For any extracted value or passage, identify the publisher, issue or capture, edition, member, representation, extraction method and version. Locate the exact occurrence and its supporting context in that material. Preserve the order and actual locator of the source evidence, including archive member, sheet, row and column, page or speaker turn as applicable. A moved citation can stand on verified identity. A matching value elsewhere cannot repair a false citation. |
| Duty-205 | For a numerical reading, distinguish the original token and type, displayed form, decoded value and precision, including sign, scale, currency and unit. Bind each property to its actual heading, definition, classification, period, subject, perimeter, status and local exceptions. Preserve the source's formula and cached result distinctly where present. Keep fresh calculations and changes of unit outside the source reading. Withhold an interpretation that depends on a lost or conflicting qualification. |
| Duty-206 | For a missing or doubtful reading, show the user what was inspected, the literal marker if any and what its meaning rests on. Distinguish zero, blank, explicit null, absent field, inapplicability, nondisclosure, suppression, unavailable source, failed retrieval, unread material, extraction omission and dispute. Leave unknown meaning open. A reported zero requires an explicit value or an applicable source convention. A search miss cannot establish falsehood. |

For example, the stored token 29 can select a shared string spelling zero while a numeric 29 on the same sheet remains twenty-nine. The printed value, underlying token and type answer different questions. A formula, its saved result and a fresh evaluation can also disagree. A footnote marker attached to a value can indicate preliminary status without changing the amount. An unlabelled subtotal retains its position even if a nearby row supplies a tempting name.

For a tagged filing, the occurrence includes its entity, time context, dimensions, unit, taxonomy and local extensions, sign, transformation, precision and missing-value indication. Equal amounts can concern different segments. A web page containing only navigation, a missing part of an archive or a summary feed without the segment cannot warrant the absent detail.

**Test a blank.** A reviewer sees three amounts under a shared heading and an empty fourth position. The total equals the three visible amounts. This still leaves the fourth position empty. An explicit convention could settle its meaning. A note stating that the category does not apply would settle a different meaning. An arithmetic deduction, even if conclusive, is a separate result.

## 3. The detached table

| Commitment | Requirement for compact or partial use |
| --- | --- |
| Duty-207 | A reader of a compact table must recognise the source layout and varying dimensions without repetitive administrative detail. Shared context may travel once for the scope where it holds. After transfer, renaming or selection, restore or resolve the exact edition, order, labels, types, definitions, dictionary versions, local overrides and evidence required by the promised use. An unresolved dependency limits the result to what survives. Exact file recovery requires byte equality with the identified file. |

Consider a sheet with two rows called “Total”, one for all currencies and one for foreign currency. The last visible column is Z. A hidden column AA contains a zero and a footnote that changes the second total to a preliminary figure. A merged heading applies to both rows. A faithful compact selection of the second total keeps its currency scope, applicable heading and preliminary status, even if it leaves out the first row. If the marker survives without the note, the reader gets a qualified literal. A claim to the complete table also fails if AA is missing.

Moving the table and changing only the shared definition of the second row invalidates its former interpretation. Reconstructing the exact exchange table would still say nothing about omitted artwork in the native publication. A claim to exact recovery must name which object was recovered.
