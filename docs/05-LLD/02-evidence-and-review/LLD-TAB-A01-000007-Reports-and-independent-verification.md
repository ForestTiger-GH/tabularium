# Process one report and resume a second reading

On **Process this report**, the curator selects a publication and an approved profile. The extractor reads the publication once for the main questions and again for additional observations. On **Continue collection review**, a different agent checks the accumulated evidence and later changes.

LLD-TAB-A01-000007 · Target design. [Direct dependencies](01-dependencies.md#l7).

## Contents

1. **Bind the assignment.** Turn a publication into a finite set of reviewable positions.
2. **Build the extraction pair.** Avoid duplicates without losing distinct reported roles.
3. **Record statements and outcomes.** Keep attributed claims separate from subsequent tests.
4. **Resume without self-review.** Fence parallel reviewers and preserve unfinished work.

## 1. Bind the assignment

**R01.** For example take `{"report":"sberH126","entity":"sberGroup","basis":"ifrs","period":"2026H1","profile":"bank.3","mode":"both"}`. Validate the actual period, reporting entity, accounting perimeter, language, release role and access before work. Select the exact admitted Markdown representation and any permitted original. Save member hashes, template pair, extraction conventions, model or manual reader, operation card and time allowance. Group and bank are separate. A missing original limits verification to the retained representation. A deck does not discharge an absent set of accounts.

Enumerate sections, pages, statements, note blocks, tables including continuations, narrative, charts and appendices in publication order. Give every position a stable member, physical locator and block digest. Independently enumerate expected profile slots. Each side needs a disposition, including excluded by profile, present, repeated, unreadable, disputed and searched without a match. Resolve page breaks and headings before reading numbers. Keep negative evidence bounded by the actual search. Compare two totals only after establishing additive definitions and any rounding intervals. Never force equality by changing a reported field.

**V01.** Replace the bank with its parent group while preserving date and title. Require a separate assignment. Remove the last note and verify incomplete coverage even if every populated slot still agrees.

## 2. Build the extraction pair

**R02.** For the Russian IFRS profile use the existing year and period directories and the exact period token with Cyrillic month marker U+041C. Under the IFRS records root use `<year>/<period>/<period>_<entity>.csv` and the Latin `_B.csv` companion. Use UTF-8 with signature, semicolon fields, doubled quote escaping and logical rows including embedded newlines. Refuse truncation. For the 1,295 and 2,193 row templates compare the first three columns and order exactly. Bind template revisions before assigning these row numbers. Fill only the fourth column. Fix the main report reference and object identity in rows 9 and 10. Companion rows 2 and 3 pin the main template and actual extraction. Keep the instruction row blank. Use the designated concerns field in row 7 for a suspect main reading. It never amends the main.

Match on reporting entity, role, period endpoints and interval kind, comparator vintage, accounting basis, measure, qualifiers and unit. Index each match to every supporting occurrence. A repeated value with the same meaning adds evidence. A Q1 cumulative slot does not automatically warrant a duplicate quarter. A single joint disclosure can support distinct meanings. Keep reported signs, inequalities and explanatory strings. Validate structured fields including the array of definitions at companion row 167. Prose there is a format exception and remains readable. Require an editorial finding for two incompatible tokens at one meaning.

For Sber Group first half 2026 the statement on page 6 and note on page 43 support **46.05 RUB per ordinary share**. Record basic and diluted roles with links to the joint occurrence and equality explanation. The statement columns read H1, prior H1, Q2, prior Q2. Companion rows 1493–1496 follow H1, Q2, prior H1, prior Q2 with 46.05, 22.25, 38.59 and 18.20. Empty separate diluted slots do not erase the joint reading. Rounded 983.8 divided by 21.4 cannot replace it. The teaching value 4.20 belongs to a different fictional report. Sovcombank 2024 gives 3.52 and 3.30 separately.

Keep the Sber H1 2025 cash-flow contribution originally reported as 871.0 billion RUB distinct from the later 885.2 comparator after reclassification. Select by the user's vintage. An aggregate reconciliation of offsetting adjustments cannot replace the original.

In companion rows 2177–2193 validate the structured disclosure list under its named category. Resolve an object by extraction revision, logical row and ordinal within that revision. Bind its extra dimensions, unit, interval, perimeter, valuation, sign, measure and qualification to evidence. Compare objects to the primary and fixed companion positions by meaning. Preserve a new dimension separately but suppress a second economic count for a repeated occurrence. Never carry the ordinal across a revised list without matching again.

The structured detail can be much larger than the fixed slots. Consume the approved template with a streaming logical CSV reader. Bound a field to 2,097,152 Unicode scalar values and 8 MiB of decoded UTF-8 before JSON parsing. Limit an issue extraction to 256 MiB, depth 32 and 100,000 structured objects per field. Enforce limits during reading and before construction. Reject unpaired surrogates, invalid escapes and duplicate object keys. Preserve embedded delimiters and line breaks. On excess retain the admitted input and record the offending logical row, measured bound and pending position. Do not clear the field or count the issue as fully reviewed. A separately qualified larger profile must repeat the whole affected reading.

For export carry the original field digest and the ordinal and byte span of each decoded object. The decoded field is the unescaped logical CSV string encoded in UTF-8 with no newline normalisation. Retain the source member bytes separately where promised. A narrow public projection can expose a locator and authorised detail without embedding the original field in a response.

**V02.** Swap Q2 and prior H1 while preserving four tokens. Detect it by interval and heading. Compare the two EPS roles with the two source locations. Changing main bytes invalidates companion admission until rechecked. Inspect both old pins after a correction.

## 3. Record statements and outcomes

**R03.** For each independently revisable assertion bind speaker or author, publisher, event, publication time, quotation or faithful extract, original language, modality, conditions, subject, horizon, basis, units, range and locator. Separate a manager's claim, an analyst question and a publisher correction. Version a translation as a representation. A strategy may be a target without being a forecast. A chart estimate needs panel, axes, calibration, uncertainty and an explicit estimate role. A survey result requires population, question, field dates, weights and wave. For an exchange decision preserve announcement separately from effectiveness.

Suppose a fictional director on 3 March expects 4–6 percent annual growth if a rate stays below 8 percent. A May update changes the range to 3–5. Store two claims, a supersession and the condition. At an April origin only the March claim is eligible. A later actual of 5.5 is inside the first range and outside the second only on the same construct, basis and realised condition. If the condition is unknown, withhold unconditional success. Never insert an actual into the original claim.

**V03.** Treat the analyst's suggested 7 as another speaker's question. A routine choosing the last number in the passage fails. Withhold an accuracy judgement on an unverified condition and retain both quoted ranges.

## 4. Resume without self-review

**R04.** The standing assignment records roster predicate, due windows, maximum blocks and minutes, permitted evidence and distinct verifier identity. Default one pass to 20 blocks or 15 minutes, whichever comes first. Select the next unverified block in issue and source order. Bind its assignment generation, expected predecessor and verifier. A block can be read twice on worker loss, but its result can be accepted only once against that generation. The second agent starts from source and expected profile without seeing the proposed answers. Record its independent reconstruction first. Keep interim readings in an approved confidential review history. With only a public repository, an independent reader can instead supply a separately approved public review result from an isolated session. If a necessary blind checkpoint cannot be protected, leave the review pending. Then compare both directions with main, companion and notes. Require a second principal and separate reading. If unavailable mark pending. An identical transcription shared by both limits confidence even on agreement.

Checkpoint after each block with input digests, covered source positions and slots, unmatched positions, competing evidence, verifier, remaining allowance and next frontier. Only the current generation can close the block. After interruption verify grant, resources, roster, profile, evidence and output before credit. Reissue unfinished work only after resolving earlier writes. Invalidate changed blocks, dependent readings, companion references and negative searches. A new report revision creates another instance. New members enter the next due pass. On exhaustion or revocation stop and show the outstanding set. The curator decides objections and proposes any successor through the release guard.

**V04.** Pause after page 6, before the equality note. Resume with page 43 changed. Keep the prior statement reading if unchanged, reopen the explanation and all uses requiring it and do not claim independent confirmation of the original PDF. On resumption verify the still-empty diluted positions against the note.
