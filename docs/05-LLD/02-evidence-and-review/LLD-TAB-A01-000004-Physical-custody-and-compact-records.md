# Keep a compact record attached to its source

The preservation curator takes an admitted receipt and returns a placement manifest. An analyst can then lift a small table out of its directory, check the exact field and find the publisher's words. Keep the evidence boundary visible even where the only retained material is a direct observation.

LLD-TAB-A01-000004 · Target design. [Direct dependencies](01-dependencies.md#l4).

## Contents

1. **Place an issue once.** Choose the physical carrier and the attached context.
2. **Read the actual field.** Preserve layout, exceptions and ambiguous states.
3. **Resolve a citation.** Limit the answer to what survives.

## 1. Place an issue once

**R01.** Key an issue by publisher, series, publisher release identifier or evidenced issuing act, territorial or reporting scope, language and reference interval. Assign a permanent occurrence ID even without a publisher number. Give a same-issue replacement a new revision with an explicit relation to the previous one. Separate a later retrieval, a re-extraction, a new edition and an amended observation. Record UTC completion, publisher time with offset and precision if known, public availability evidence and the actual observation date. Unknown time stays unknown.

| Input role | Placement rule |
| --- | --- |
| primary | Publisher material or direct response supplying the assertion. External is a logical locator with publisher, request parameters, access terms and time. Retain original bytes selectively for recovery, difficult decoding or proof where permitted. |
| intermediate | A converted representation or extracted table used by the next step. Preserve parent references and transformation. An already readable native file can itself be primary. |
| supporting | Exact family agreement, dictionary, template, calendar and units. These may qualify a reading but cannot supply an unreported number. |
| evidence | Response or member digest, physical locator, note and verification witness for an identified claim. Disclose only the permitted scope. |
| diagnostic | Timings, mismatches and failed worker details. Isolate from public data and never count as observations. |

Accept external to originals, readables or records directly. Originals can feed readables or records. Readables can feed records. Records can feed a scoped Universe or wiki, and Universe can feed wiki. Permit same-role revisions with parentage. A catalogue is a projection. Never route a calculated wiki figure back as publisher evidence. Assign input roles on every edge independently.

Use `data/<role>/<country>/<family>` for custody with the established publisher subroute and year where frequent. For example retain `data/originals/russia/authorities/rosstat/short-term-indicators/2026-09.xlsx` unchanged. The daily table can go straight to `data/records/russia/authorities/cbr/service-network/2026/2026-12-31_OFFICES.csv`. A native public text belongs once under readables if already suitable. A world corporate readable uses `world/corporate-disclosures/financial-reporting/2025/CN_AGRICULTURAL-BANK-OF-CHINA_2025-06-30_INTERIM_IFRS_HSHARE.md` under that role. Country prefix follows the reporting entity. Preserve separate sets of accounts, languages, calls and presentations even on one day.

Keep versioned family schema and field maps beside the series and one issue manifest per revision in its `events/<occurrence>/<revision>.json` where no existing event contract applies. The manifest binds agreement, public provenance, evidence tier, all required members, omissions, exact schema and dictionary IDs, path, digest and byte length per member. Store changed current names only through the guarded admission with ancestry. Use immutable native event records where they already exist. Rebuild `data/_registry/` from accepted members. Keep working databases and caches outside Git.

**V01.** Receive the same payload twice on different due dates. Compare one physical content identity and two occurrence records. Move a member and check old and new addresses, mode, size and digest. A missing companion fails the complete issue even with matching bytes elsewhere.

## 2. Read the actual field

**R02.** Read native formats by the bound schema, retaining original bytes when required. For packages enumerate members and physical sheets, relationships, hidden rows and columns, shared strings, merged headings, value and formula caches. Reconcile actual populated bounds with declared dimensions. A missing cache is an unevaluated expression. Never execute embedded content. For a representation retain physical page or sheet, printed identifier, table, row and column, enclosing headings, footnote span and representation offset. Record conflicts between the form and its transcription. A remote-only form records request, response evidence and limits. Offline loss of that response removes source reinspection.

For new compact exchange use UTF-8 without signature, comma, LF, double quotes with doubled inner quotes, one header, required width and no implicit null conversion. Preserve native released codecs under their own version. Carry publisher order. The following teaching table is one observation per physical field occurrence. Its manifest supplies series, issue, release, entity group, source page, reporting perimeter, calendar, effective dictionary, unit and scale, numeric punctuation and row-to-source map once. Keep a wide native table when column identities and scope resolve equally well.

```csv
row,subject,field,period,token,status,exception
14,b7,flow,2026M03,100,value,
15,b7,flow,2026M06,260,value,
16,b8,flow,2026M03,0,value,
17,b8,flow,2026M06,,blank,
18,b9,flow,2026M03,-,unknown,x2
```

Here flow means cumulative since January in millions. x2 names a specific footnote on the dash. Resolve context in order from family defaults to issue, table and exact field exception. Require one effective entry per property at a level and an explicit override reason. Hold missing, incompatible or duplicate definitions. Do not reinterpret a heading change as a scale conversion. Retain token, reported decimals and interpreted decimal separately. The observation key includes occurrence, revision, representation, physical field and semantic role. Equal values in different positions remain distinct. Identical replay at the same key is inert. Different content there requires a new revision or a conflict finding.

| State | Consequence |
| --- | --- |
| value | Decode only under the declared grammar. Zero remains present. Boolean false is a typed value only for a boolean field. |
| blank | An actual empty cell. Infer no reason without a separate witness. |
| unknown, withheld, not_applicable | Respect respectively unresolved meaning, explicit nondisclosure and an evidenced exclusion. Keep any literal marker. |
| invalid | Decoding or validation failed. Preserve the affected locator and diagnostic. |
| no_issue, not_observed | Position-level evidence of nonpublication or missing observation. Neither supplies a cell. |

Export the table with its exact manifest, referenced context and exceptions. Decode and compare every key, width, row order, literal, status and locator to the independent source projection. Use a second pass starting at the expected source positions. A bare table may be read literally. No portable economic interpretation without the necessary context.

**V02.** Detach the sample under a new name. Rejoin row 18 only through x2. Remove x2 and require an unresolved field. Parse a twelve-field row under a nine-field header and reject before transposition. A self-consistent shortened serialization cannot pass the original-field comparison.

## 3. Resolve a citation

**R03.** Given edition, observation and requested capability, read the immutable decision and its exact representation. Resolve aliases under their effective version only, check member identity and source coordinate, then compare the cited token and note. A derived result additionally needs its ordered parents and method. Confirm rights again for the intended audience. Return the material, a supported narrower tier such as retained transcription only, or an explicit missing component. Stop at a missing parent or a repeated parent on the active path. Keep a visited set keyed by edition and member to share already verified subtrees. Never request a mutable URL to mend a historical digest.

For a public bank form bind a request such as `{"institution":"bank17","form":"0409102","symbol":"01000","date":"2026-06-01","need":"reported"}`. Resolve the legal registration and the separate bank registration from the applicable authority index. Reject competing or absent bindings before lookup. For forms 0409101 and 0409102 start with the form presentation. For 0409123 and 0409135 start with the institution entry. Use an admitted official service response or dated bulk DBF with its format description for extra detail only where disclosure permits. Require a bounded read, a matching institution, date and form in the response and a unique requested field.

| Form | Field check and failure |
| --- | --- |
| 0409101 | Resolve account, side, effective grouping and opening, movement or balance column. A closing balance cannot replace withheld turnover. |
| 0409102 | Preserve part, section, exact leading-zero symbol and cumulative window. A derived quarter cannot be emitted as reported. |
| 0409123 | Match the effective capital definition and exact code such as 000. Missing components remain missing. |
| 0409135 | Match the section and original indicator characters. Section 3 H27 before February 2026 is outside this example regime. |

Return reported only with a located value. Distinguish evidenced suppression, documented nonavailability, failed retrieval and unresolved absence. An old proxy identifies its own supplier and date. A changed response cannot satisfy a retained-response request.

**V03.** For a bank form with only a request and no surviving response, a numerical primary-evidence request must fail. An independently retained historical extract can still be displayed under its own qualification. Replacing the evidence with today's successful response must fail the historical match.
