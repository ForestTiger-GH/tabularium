# Observe an attachment and decide whether a tax release changed

One watch position ends in a saved observation, even if the answer is that the source could not be checked. The watch operator can stage a new file without declaring an economic revision. A tax editor can accept a dated table without sending a message.

LLD-TAB-A01-000005 · Target design. [Direct dependencies](01-dependencies.md#l5).

## Contents

1. **Close a watch position.** Choose an attachment and compare transitions.
2. **Admit dated registers.** Distinguish two official calendars and a scoped backfill.

## 1. Close a watch position

**R01.** Given check ID, planned slot and frozen registry, enumerate enabled sources before network access. Each entry supplies publisher, listing or direct locator, expected media, attachment rule, permitted final hosts, coverage window, timezone, baseline and optional alternate. Bind the latest accepted source state before fetching. Validate public HTTPS destinations at each hop and reject credentials, unexpected hosts and private destinations. Allow at most three redirects, two read attempts within the job and 20 seconds per request. A profile-authorised alternate after a 403 is a distinct recorded attempt.

For a listing, require exactly one matching attachment for the intended role and period. Bound HTML to 10 MiB, workbook to 100 MiB, expanded size to 500 MiB and members to 4,000. Reject link members, traversal, encrypted, corrupt or duplicate entries and a workbook missing its content relationships. Recheck counts while reading. Save completion time, final reference, byte count and hash. A login page with status 200 is a failure. No failure advances last good state.

| Prior and input | Durable observation | Editorial meaning |
| --- | --- | --- |
| No baseline, valid A | baseline A with first observation time | Silent unless the mandate expressly publishes an initial inventory. |
| A followed by A | Checked position, same content reference | No issue item. Never claim nothing changed between checks. |
| A then B then A | Two ordered transition records with separate source occurrence IDs | Two changes even though content returns. |
| B with only package metadata changed | Different bytes, same compared field projection | Carrier change only. A changed note requires a new interpretation check. |
| Unavailable or competing matches | Failed or ambiguous position | Retain prior success with its date. Do not invent a revision. |

Persist each terminal result keyed by check and source in the authorised journal. A public assignment can commit its publishable observation and limitations as a permanent check receipt. Group independent members in bounded batches. Confirm only rows present in an accepted batch. A crash before that leaves their positions outstanding. Use confidential custody for protected material or withhold the check if its required evidence cannot be saved. Advance a source checkpoint only against the observed predecessor and a later admissible observation time. For a late result preserve its historical occurrence, hold unordered ties for reconciliation and never reverse the last good state on arrival order. Public summaries consume only approved sanitised results. The watch never sends.

**V01.** For 44 enabled watchers, 42 unchanged, one altered and one ambiguous give 44 results, one change and incomplete coverage. Simulate a crash after the changed receipt. Resume outstanding positions, reuse that receipt once and inspect the same previous checkpoint.

## 2. Admit dated registers

**R02.** For SME revisit the newest two official dates plus gaps in the newest eight listed dates. For 1-YUR combine previous and current year listings, including January on a preceding page. Revisit the newest three plus gaps in the newest nine. Deduplicate by official date and issuance role. Conflict on different candidates for a single role requires adjudication. Compare the entire expected calendar separately. A backfill names one through fifteen listed dates inclusive and never assumes that unlisted dates did not exist.

| Regime | Extraction and rejection |
| --- | --- |
| SME | Read the dated regional level only. Preserve text codes with leading zeros, printed names and source counts. Verify applicable category sums against counts, distinct regions, scope and nonnegative integers. Exclude districts and totals from the output grain. Compare over the union of keys. Hold a drop below nine tenths of prior row count, even if sums still reconcile. |
| 1-YUR | Resolve archive member, sheet, year and field epoch from the full header and published codes. Retain national, composite, district and regional roles in order. Never sum their overlap. Bind each field to physical origin, measure kind and inclusion decision. Hold an unrecognised header or missing required geography. Preserve reported internal disagreement as a flagged observation. |

Under `data/records/russia/authorities/fns/` use for example `sme/2026/2026-12-10_SME-REG.csv` and `1yur/2026/2026-12-01_1-YUR.csv`. The SME register starts on 1 August 2016. From September 2016 its official reference day is the tenth in this profile. Keep the initial exception outside the recurring tenth-day alignment. A later month-end placement is an explicit alignment, never a rewrite. A historical kind 1040 or 1050 counting registration records cannot silently supply an entity count. Retain the exclusion and do not rerun an old semantic migration. A changed order with identical qualified fields is a representation event. Compare by dated semantic keys before issuing an economic correction.

For each complete change adopt the dated current member, event and field binding together. Preserve previous bytes at their exact commit. Read historic path aliases only on access. Reject a digest mismatch before replacement. Reconcile results separately across dates. Return accepted, unchanged, held and missed counts, plus the receipt IDs used for the bulletin. An interrupted or uncertain commit reopens by key.

For the 178 historical legal-entity mappings identify the exact issue and its field evidence, then compare the retained and excluded source fields to a disjoint complete partition. Do not select solely by header width. There are seven historical width patterns, including a four-column June 2019 case. The July 2015 unavailable stock remains a known gap. A shared header spans 93 rows in January 2023 and 97 in February. Re-evaluate the territorial roster. The later December 2026 issue has its own 111 bindings outside the historic map. Reject a reused metric code if the effective definition changed.

**V02.** With 100 earlier SME rows hold 89, investigate an omitted region even at 90 and never infer zero for it. For 1-YUR remove a leading zero and require mapping review. Reorder identical rows and expect no new economic observation. A prior CSV remains recoverable before and after the successor.
