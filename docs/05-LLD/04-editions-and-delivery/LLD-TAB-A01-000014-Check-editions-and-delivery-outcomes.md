# Issue one Tabularius bulletin and reconcile each delivery

Close a check from durable source outcomes. Let the reader open the entire result even when a short message is late or never arrives. One editorial issue can have several versions and several delivery outcomes.

LLD-TAB-A01-000014 · Target design. [Direct dependencies](01-dependencies.md#l14).

## Contents

1. **Close the check.** Separate a new event from an attempt or reversal.
2. **Publish the page before notifying.** Keep the full history and limit what a message promises.
3. **Reconcile the outbox.** Handle partial delivery and uncertain replies.

## 1. Close the check

**R01.** The coordinator passes a frozen watch scope and planned UTC slot, or a separately confirmed manual occurrence. The check ID identifies that occurrence across reruns. Persist the expected roster before launch, including the applicable tax dates, office or economic assignments. A versioned calendar and deterministic membership rule at the pinned revision suffice if they reconstruct every expected key. For a variable list require the exact saved membership before any dependent work. The bulletin editor reconciles saved results, never a worker's current directory. Each source position has one accepted terminal outcome under this generation. At the deadline close unfinished positions as unresolved. Late replies can cause an explicit amendment with a new revision. Do not silently add an unrelated run.

Define the event key as stream, previous transition, observed occurrence, kind and approved content reference. Preserve publisher issue, correction, receipt time, actual detection time and comparison basis separately. An attachment digest change permits a byte-change item only until verified field evidence supports a revision. A check reusing an existing event points to it without making news twice. Compare canonical ordered item IDs, explicit wording, coverage changes and the former editorial decision before proposing an amendment. A newly resolved failure updates check history. It warrants a bulletin correction only if a published statement, coverage qualification or approved item changes. Repeating an identical roster and text closes without another issue or notification. For an approved source progression A, B, A create transitions A to B and B to A under different checks. Deduplicate replays of each transition using its saved ID.

Sort accepted changes by class, publisher, family, effective date then event ID. Check each published statement against its supporting result. Account for all expected positions under changed, unchanged, baseline, failed or unresolved. If nothing reportable changed, publish no news. Keep the public check status where permitted, including outages. If changes are independently releasable, create one candidate for the entire check with partial coverage stated. Otherwise retain a held decision. Require exact review or an applicable standing approval for release.

**V01.** Three sources yield a new office capture, a byte-only change and a timeout. Require one issue with two differently qualified items and one failed source. Lose the runner after the first durable outcome. A successor must reuse it and show the remaining gap. A fourth identical observation of A after the return produces no new change.

## 2. Publish the page before notifying

**R02.** Assign issue ID once per check with news. Key each immutable edition by issue and revision. Publish the exact scope, observed interval, roster counts, sorted items with old and new references, previous edition, correction reason and outstanding failures. Revalidate counts and permitted links. The archive orders checks by planned slot, occurrence then revision, with separate observed and issued times. A corrected issue links to its predecessor and records the changed fields. A withdrawn one keeps only the permitted status.

Example header for the Russian page in English translation. **31 December · 05:48 UTC · two changes in three sources · one unavailable**. The first card opens the daily capture, its dated count and evidence. The second offers an attachment comparison with meaning pending. The third gives the failure and last known success. **Earlier versions** shows the unchanged original and the corrected version with their respective timestamps. Page the list at 50 items, carrying check identity and revision. A 237-item check spans five pages. Keep the full downloadable, ordered roster.

Only after observing the required page and link targets construct a delivery selection. Default notice has check date, counts, partial flag, at most three complete titles, a fixed issue link and correction identifier when relevant. For example **Two changes. One source unavailable. Office table captured. Attachment changed. Full check /tabularium/#/news/i9/1**. Resolve this path against the approved public origin. Never shorten the identity or link. Drop whole titles until the plain text fits 3,500 UTF-16 units and 3,500 Unicode scalars, below the 4,096-character provider ceiling in the December 2026 profile. Disable markup and previews. An oversized header or link blocks the notice. Do not split a promised atomic summary across messages.

**V02.** For 237 long titles verify that every item appears once on the page sequence but only one bounded summary is offered per audience. Remove page five or change a target revision. Keep the issued Git decision, hold the full-list notice and mark exposure incomplete.

## 3. Reconcile the outbox

**R03.** The protected send job resolves one intent per issue revision, destination, delivery role and identified payload. Include the applicable consent and grant, selected members, message digest, prior corrections and attempts. Keep actual addresses outside public material. The job claims and arms through the operation journal. Check cancellation, destination, exposure and permission immediately before the single send. For Telegram use sendMessage with an approved chat, plain text, previews disabled and no paid broadcast. One active sender per credential, at least four seconds between starts across all destinations, no more than fifteen per rolling minute. Stop after the allocated batch. Retain the remainder.

**Public example.** For public channel news, issue i9 revision 1, use the approved logical outlet feed7. The published policy authorises this specific public attempt and publication of its status. Resolve the actual channel only inside the protected environment and check it against the authorised binding version. Reserve ordinal 000001 against the exact issue, verified page, payload and outlet. The winning invocation contacts the channel once. Disable client retries on every send, including after a broken connection. Verify the response in memory. Persist only the permitted public witness, for example the verified public message reference and acceptance time at ordinal 000002. Never expose a chat ID, raw response, subscriber list, secret or private hash. If status cannot itself be public, select the confidential route before accepting the intent. If no qualifying witness survives, show unknown.

**Individual case.** For each private recipient require eligible protected storage for the full intent and checked reply. Use the same one-use rule entirely within that history. Resolve the separately approved public issue by its immutable reference before transfer. A public job receives no personal data as a dispatch argument. Select eligible destinations only inside the protected invocation. Keep them out of artifacts, command lines and public diagnostics. Refuse an ineligible environment even for a single recipient. Never move a pending send between histories to recover a missing response.

After a restart reconstruct the pacing window from permitted dispatch evidence. If the latest possible send time is uncertain, wait for the prior worker to terminate and at least a full minute before another eligible destination on that credential. This does not lift a hold on the uncertain intent. Allow for the stricter Git write budget when reserving each attempt.

| Observation | State and next permitted action |
| --- | --- |
| Valid acceptance bound to intended destination and returned message ID | Record accepted and timestamp. Human reading remains unknown. |
| Positive rejection without effect, including an explicit rate refusal | Save reason and any retry delay. A separately authorised attempt waits at least that delay and the pacing interval. Cap at three attempts for a conclusively rejected payload. |
| Timeout after arming, broken reply, crash before saving receipt or inconsistent response | Unknown. Query the actual service or obtain destination evidence by original reference. No timer-driven resend. Absent a reliable inquiry, remain on hold. |
| Cancelled before arming or revoked authority | Do not send. Recheck any attempt already armed separately. |

For a requested group of files keep a roster per destination and per member. Mark partial when some required members are confirmed and others are failed or unknown. Never report a complete group from an accepted header. A correction has its own intent, cites the earlier issue and does not assert earlier delivery. Permit it even for an audience with an unresolved predecessor only under a distinct informed decision explicitly allowing the independent correction. Otherwise hold that destination. Never erase an acceptance.

Evaluate the issue's required roles, the transfer group's minimum and each recipient's actual requirement separately. Freeze one predicate per claim as a conjunction of role clauses with enumerated permitted alternatives. Bind each alternative to edition, rendition, digest, destination and required receipt grade. Default to no substitution. A receipt can satisfy multiple clauses only where shared use is expressly allowed. For exclusive assignments find a covering matching of clauses to distinct eligible receipts. Order by fewest possibilities and then clause ID. Stop on a complete assignment or exhausted finite choices. Limit the profile to 32 clauses and 128 candidate receipts. Use augmenting paths for exclusive clauses. A conflicting mixed sharing policy needs a clarified roster before sending.

First test with verified accepted receipts alone. If covered, mark that claim satisfied. Otherwise repeat including pending and unknown attempts as possible witnesses. If only that succeeds, report unresolved with the exact missing proof. If neither succeeds, report unmet with deficient roles. Keep component failures visible even when a minimum passes. A timed-out component still cannot be resent by inference from this aggregate.

Example. The group requests national plus either monthly or quarterly, with an optional annual copy. The analyst specifically needs monthly. Confirm national and quarterly, lose the monthly reply and record an annual rejection. The group minimum passes, transfer details remain partial and the analyst's result is unresolved. A confirmed monthly rejection makes that specific result unmet. A monthly receipt for a different edition changes neither decision.

**V03.** Accept destination A, lose B's acknowledgement and reject C before transmission. Inspect one accepted, one unknown and one rejected state. Stop the sender, view status twice and confirm no further calls. Correct the public issue. A can get the approved correction. B stays held by default. No status is evidence of reading.
