# What travels with a detached table?

A cell lookup in a lending table returns 29. The amount is zero. Another lookup in the same sheet also returns 29. This time the amount is twenty-nine. Both searches located the correct cell. They recovered the token stored there, which can have two different meanings.

A compact table can preserve the evidence needed to tell them apart. The decisive question is what a recipient can reconstruct after a change of name, location or reader. The results below distinguish a test on a particular family of workbooks from claims about other layouts or the economics of a new storage system.

## Contents

1. Choose what has to survive a move, from a quotation to a complete file.
2. Reconstruct a rectangular credit table and check its exceptions.
3. Test the fast path against a reader that understands the source.
4. Compare the costs of keeping, changing and reading the same material.

## 1. What must a recipient recover?

An exchange table often repeats publisher, issue, perimeter, unit and date on thousands of rows. A bare matrix may lose all five when renamed. There is a middle course. Keep a fact once at the smallest scope over which it holds, preserve the recognizable source layout and attach the exceptions to the places where they apply. A table description can hold a common currency and scale. The rows still need their own labels and any exceptional units, such as currency per share. A value constant in a single issue can vary in the next.

| Reading | Evidence needed after transfer | What can still fail |
| --- | --- | --- |
| A search hit | A term, its candidate occurrence and a working route to it | The occurrence may be a comparator or appear in an unrelated note. |
| A reported observation | The exact source edition and member, location, original text or token and type, row and column ancestry, units, interval, status and applicable notes | A changed dictionary may give a plausible second interpretation. |
| An equivalent table | An outside expectation for the members, ordered fields, types and allowed transformations, including distinctions among absent, blank and explicit values | Every row may look right while a required row is missing. |
| The exact exchange file | All original fields, order, lexical forms, encoding, escaping, record boundaries and line endings | An equivalent decimal spelling changes bytes. |
| The native publication | Its own preserved content, including relevant companion parts and rendering dependencies | Exact recovery of the exchange file cannot recreate omitted formatting, formulas or artwork. |

Consider a moved interim statement. On page 5 of Gazprombank's unaudited consolidated results to June 2026, the effective-interest income row spans two lines. It gives 998,928 for six months and 486,194 for three, in millions of rubles. A comparative and a change column intervene. The passage survived renaming and relocation unchanged. Removing the heading leaves both amounts while obscuring the windows and the common unit. A successful search for the numbers would miss that loss.

A portable extract can include a descriptor or resolve one by exact version. A recipient working offline needs the relevant dictionary, calendar, qualifications and decoding resources within reach under the terms of access. A live vocabulary or a directory name is a poor substitute. A subset sent on its own needs its share of the context restored. A full table can stay compact even where the detached record has to grow.

## 2. Can a compact grid recover the exchange exactly?

In one retained trial, 94 monthly lending issues each supplied three sheets. Another 83 debt issues supplied six each. On each sheet 96 territorial positions crossed 26 columns of activities or totals. The resulting 1,946,880 cells allow a precise test of a particular encoding.

1. Keep ordered fields, original measure names and order, subject codes, kinds, parents and default properties in shared dictionaries. Keep issue-specific dates, original names, source identity and sheet meanings with the edition.
2. For each physical row preserve the sheet, row number, actual territory label and 26 tokens in order. A dictionary's usual spelling cannot supply every original label. Nine label variants occurred in the lending sample.
3. Store the exceptional value, status or annotation at the exact sheet, row and column. Distinguish an empty replacement from no replacement. A repeated note can be held once if every attachment and its source reference can be recovered.
4. Expand rows 4–99 and columns B–AA in source order. Restore the exact references. Apply every exception once. Reject duplicates, unused exceptions, unmatched dictionary members or an unrecognised layout. Compare against the independently retained record files, down to UTF-8 bytes with the original quoting and line endings.

The trial recovered all 177 record files, 2,150,199,191 bytes, from 25,916,227 bytes of uncompressed compact editions and dictionaries. There were 228,630 value overrides and 57,402 annotations. Of these, 1,434 applied at the same coordinates, giving 284,598 distinct detail rows. The sample contained no status override. A claim about restoring a newly suppressed cell needs a further test.

A rectangular reader has a second blind spot. In 22 debt sheets the declared edge was Z, yet AA contained data. Stopping at the declared edge lost 22 × 96 = 2,112 cells. The two affected April 2025 columns began with zero and 25,453. Inspecting the actual cells exposed the omission. A new merged header, hidden column or note can likewise change what the reader needs. Exact reversal within the old shape cannot certify the extension.

## 3. What did the fast path retrieve?

In the ruble lending sheet issued on 1 February 2026 for January, D6 contains the shared-string index 29. At that index the string is zero. G6 contains a numeric zero. Z11 contains a numeric 29. A shortcut that turns every 29 into zero fails in the same sheet. Across the two families, inspecting the actual workbook types and string tables found 222,822 shared-string zeros and 2,458 genuine numeric 29s. Another 5,808 value overrides preserved numerical meaning with different spelling.

The experimental search blocks recovered the ordered tokens and positions throughout, yet omitted decoded values and annotations. Even displaying the correct unit beside a token would mislead a reader looking for the amount. The result is useful as a locator. A defensible amount needs the typed reading and any attached qualification. The same issue arises for a source exponent such as `1.09869e6`. A tested integer conversion of the equivalent text `1.09869E+6` yielded 1. Exact decimal interpretation gives 1,098,690 before the separate tests for integrality and range.

A successful round trip is only one direction of the test. A complete October package substituted for September may pass every internal check. Comparing the request with the input identity catches that substitution. Comparing the extracted value with the native typed cell catches the lookup failure. Comparing the resulting table with the expected exchange catches lost fields and quoting. These checks answer different questions even if all three use the same material.

## 4. Which savings remain when the job changes?

In a second trial, ten lending issues yielded 74,880 records with 26 fields each. The 1,946,880 positions here are **record fields**, coincidentally as numerous as the **source cells** in the larger experiment. The trials overlap in source material. They provide no independent confirmation of what the publisher meant.

The table reports local results for those ten issues. The correction changed two amounts. The extra bytes count whole files retained to keep both versions, with identical files shared. The keyed read returned eight fields including evidence and annotations.

| Representation | Initial bytes | Extra bytes for correction | One cell, median milliseconds |
| --- | ---: | ---: | ---: |
| Plain CSV | 81,968,265 | 8,198,202 | 81.161 |
| Compressed CSV | 1,596,776 | 159,329 | 118.409 |
| Matrix with exceptions | 871,929 | 54,151 | 3.665 |
| Parquet | 638,009 | 62,915 | 7.760 |
| Indexed SQLite | 112,967,680 | 112,967,680 | 0.011 |

One changed issue moved 7,488 evidence references and altered 168 annotation fields. Only one changed amount entered a selection of national and territorial totals. Rebinding citations and recalculating answers have different costs. Sharing file contents, storing a database transaction log and downloading a complete checkout would give different denominators. In another four-issue comparison a 69.9-fold raw size advantage shrank to 7.47-fold when both sides were compressed.

The keyed trial used a warm-up and nine timed calls, with open database connections and files reopened per call. Selection, conversion and sorting counted. Startup, external revalidation, network and rendering did not. For a different question, counting rows and literal zeros by month across all records using just two columns, the Parquet scan took 8.64 milliseconds against 60.51 for SQLite, medians of 15 calls. Another index could change that comparison.

Small files can reverse the space argument too. A wider measurement on 1,099 files recorded about 3.86 billion CSV bytes and 58.2 million Parquet bytes. A small, wide legal-entity register group grew from 4,605,174 to 6,994,875 bytes. Only 378 ledger entries carry both positive check flags. Size alone says nothing about equivalent content.

Occasional whole-table use can justify compressed text. Repeated grids favour shared context while variations remain sparse. A column scan and a keyed lookup reward different layouts. Combining small issues can amortise overhead and also enlarge the unit of replacement or failure. The comparisons leave cold access, concurrent service, long-term maintenance and the cost of a new exception open.
