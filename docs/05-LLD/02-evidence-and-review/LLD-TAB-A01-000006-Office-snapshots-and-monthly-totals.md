# Reconcile daily office captures and monthly territorial reports

A daily response supports a bank-by-territory reading on its capture day. A monthly workbook supports a different question on a publisher reference date. Preserve both even if a simple national total appears close.

LLD-TAB-A01-000006 · Target design. [Direct dependencies](01-dependencies.md#l6).

## Contents

1. **Capture the daily table.** Fix the date after the complete response.
2. **Recover missing months.** Use the workbook date and preserve its aggregation level.
3. **Reconcile registration 1810.** Preserve the sign change when membership changes.

## 1. Capture the daily table

**R01.** Use the due position and authorised public source. Accept one complete HTML response with a 10 MiB size cap and a 20-second request deadline, then convert the recorded completion instant to UTC+03. Preserve source title, locator, digest and any stated update separately. Verify a unique table with the agreed context and heading sequence. Expand row and column spans into a checked rectangular header. Section rows set district context. Consume each data row once with a strictly increasing positive physical row number, at most 30,000 rows. Reject overlapping spans, an unexplained new indicator, missing registration or duplicate registration and territory within one accepted snapshot.

The current narrow mapping has source row, section, territory, institution, registration, headquarters, branches, additional offices and published total. The wider mapping also has credit and cash, operating and cash-office categories before total. Preserve text, punctuation, blanks, dashes and zero. Read total by verified heading. Use the reported total for the count and check any independently justified component sum separately. The file key is the full `YYYY-MM-DD_OFFICES.csv` under the capture year. The logical row key is occurrence, registration as text and original area label with context retained. Do not infer institutional status from a heading.

Validate in a fresh reader. If absent, propose one addition. For the same date and content close the attempt without a second file. For different content retain a competing receipt and seek a revision decision. Recheck actual published identity and bytes after a write. The later daily presence check validates the intended slot and archive separately.

**V01.** A response completed at 21:01 UTC on the 16th belongs to the 17th. The 16th remains unfilled. Replay with another digest on the 17th and inspect an unchanged accepted path plus a conflict. An equal response on the 18th is a new occurrence.

## 2. Recover missing months

**R02.** Enumerate official dated links and expected months independently. For each first-of-month choose a unique applicable archive member. Compare the listing against the entire retained date set. Classify newer, earlier missing, possible replacement or unchanged under the available evidence. A routine pass takes new and missed listed positions in date order up to twelve. Queue the rest with their actual dates. Explicit history can revisit a dated issue. Existing files are validated before any comparison. An unavailable historical file remains a gap.

Check the selected worksheet's title and reference date, read actual physical rows, propagate district context and preserve national and district totals separately from territories. Read cached formula results only with their coordinates and retain the formula evidence when available. Resolve the last district boundary against its subtotal. Hold an ambiguous boundary, an unverified required cache or inconsistent date. Keep the published mobile column. Never allocate it to institutions. Use `YYYY-MM-01_OFFICES-REG.csv` with that year and the corresponding source manifest. Apply the protected-date decision and post-write check of the daily route under the distinct monthly key.

Match a full heading tuple under the effective dictionary. In the 90-month July 2019 through December 2026 evidence there are five regimes by header, one eleven-column and four eight-column variants. April 2022 and October 2023 each have a distinctive single-month form. Match their identifiers and category meanings independently. Reject an unknown tuple even if the row count, width and national total pass. A disappeared category is not zero.

**V02.** With January and March present, a February listing yields a February candidate even if March is greatest. Remove a required formula cache and withhold that table. Asking which bank owns the mobile offices returns insufficient joint evidence.

## 3. Reconcile registration 1810

**R03.** For 16 and 31 December 2026 select the daily suffix and exact registration. Check the per-day row key and sum the last published total over each day's own labels. The counts are 139 on 27 labels and 142 on 31. Join on registration and literal territory for the common-label calculation. The difference there is minus one. Added labels contribute four and departures zero. Report plus three for the original question, alongside the membership decomposition and limits on equivalence of geography.

Now simulate one newly admitted registration with two units on the later date only. Rediscover the roster for a question covering all registrations. Its later total moves from 20,952 to 20,954 under otherwise unchanged inputs. A fixed earlier answer stays at 20,952. Registration 1810 remains at 142. A count requiring two observed dates excludes the entrant with an explicit reason.

**V03.** Verify the three distinct cohorts from rows and keys. An inner join presented as the full change fails even though its arithmetic is correct. A refresh limited to the old registration set also fails.
