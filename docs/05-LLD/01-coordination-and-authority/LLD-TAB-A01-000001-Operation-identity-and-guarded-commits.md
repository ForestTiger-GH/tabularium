# Commit one reviewed change and resolve a lost reply

When an editor releases a correction the public decision and its exact materials have to agree even if the runner disappears. Use one guarded Git transition for that fact. A host deployment, submission or channel send has a different witness and cannot join that transaction.

LLD-TAB-A01-000001 · Target design. [Direct dependencies](01-dependencies.md#l1).

## Contents

1. **Name the act and check authority.** Separate occurrence, attempt, content and access.
2. **Make the result durable.** Choose a single winner across unrelated jobs.
3. **Inquire before retrying.** Reconstruct the last known state in a race.

## 1. Name the act and check authority

**R01.** The assignment or authorised manual caller supplies an operation envelope. Wire version 1 uses UTF-8 JSON, distinct keys, exact strings for decimals, integers within the exact 53-bit range, UTC instants with Z and separately typed civil dates. Reject unknown required versions, duplicate keys, invalid dates, floats and implicit local times. Issue opaque ASCII IDs beginning with a letter, followed by up to 95 letters, digits, dots, underscores or hyphens. Keep native identifiers as data. Full repository revisions and SHA-256 digests are typed fields, never abbreviated on the wire.

| Field | Admission and meaning |
| --- | --- |
| scope | Repository, family, agreement revision, purpose, audience and target. Resolve logical IDs against a trusted registry. |
| occurrence | Immutable intent ID attached to a due position or a confirmed manual action. Two check windows have distinct IDs. |
| effect | One of adopt, correct, withdraw, expose, notify, submit, recover. Key the journal by scope, occurrence, effect and logical destination. Split independent destinations. |
| attempt | Fresh execution ID for each try. A status lookup has no attempt side effect. |
| expected | Exact Git predecessor, previous logical edition or explicit initial state, and revision of applicable policy. |
| candidate | Ordered members with role, target path, length and digest, coverage, method receipts, limits and supporting decisions. |
| grant | Issuer, delegate, action, scope, exact candidate or authorised predicate, allowed paths, start inclusive, expiry exclusive, revocation generation and evidence. |

Fingerprint the immutable request excluding attempt and transport times. Use a single canonical serialization with keys sorted by Unicode scalar sequence, compact separators, decimal integers, literal non-ASCII, JSON escaping only quotes, backslash and required controls (lowercase four-digit Unicode escapes for controls). Preserve array order and exact text. Hash raw source bytes separately. Compare the full canonical request on a key match. Reject a different body even if the digest matches.

Resolve the owner and delegate from the trusted, versioned agreement. Check actual identity independently of claimed metadata. Require affirmative decisions for inspection, retention, derivative use, publication and onward transfer as applicable. Denial wins over a general grant. UNRESOLVED_BLOCKING applies to missing or conflicting authority until that owner resolves it. Recheck at the irreversible boundary. An already committed result can be reported under current read rights even if its grant has since expired.

**V01.** A curator may review report F but has no distribution grant. Request adoption for public release. Expect denied or explicitly pending authority, no new public paths and no send. Change only the delegate on the same operation key and detect conflict.

## 2. Make the result durable

**R02.** The protected journal operator keeps a restricted durable database outside the checkout with a unique effect key, request bytes, state, generation, owner, lease expiry, candidate and witness. Use one serialising writer and durable transactions. The target local profile uses SQLite on a dedicated persistent host with full synchronous durability and local locking. Hosted runners supply signed-in requests to that operator or transfer a verified bundle for attended processing. They cannot use an ephemeral database as the journal. If the authorised host is absent, retain the proposal and stop before the effect. Never copy private intent details into public history.

Claim by unique insert or generation-checked update in an immediate transaction. Use a five-minute lease renewable every minute during preparation. Expiry permits takeover only before arming. Commit prepared state and its candidate, then commit armed before external I/O. Fence old workers by generation at arming. A unique armed attempt stays exclusive until reconciled, even after expiry. Cancel before arming by a guarded state transition. Cancellation later becomes an inquiry.

For public adoption build a single-parent candidate from the exact predecessor. Validate actual paths against the grant and family, forbid traversal, link entries, unknown deletions and case collisions. Verify member digests and modes from the proposed tree. Include an immutable public decision under `data/wiki/editions/<edition>/decision.json` for a product, or the corresponding series event for a source. Include predecessor, public occurrence, manifest, scope, supersession, limitations and a non-sensitive authority reference. The decision names no future commit hash. The witness pairs it with the containing commit after the fact. Reuse an existing series event format through a verified binding.

```text
if known(key): compare_request_and_return_or_inquire()
require valid_grant and checked_candidate and head == expected
if unchanged_obligation_and_no_new_event: close_without_write()
prepare_single_parent_commit()
arm_once(key, generation, commit_id)
advance_main_only_if_parent_still_current()
read_back_ancestry_decision_tree_and_members()
persist_observation_or_hold()
```

Use a normal fast-forward update from that exact parent on a monotone protected branch. No merge, overwrite or automatic rebase. Serialize external submissions from the protected operator. Reject a rewritten ancestry. A losing proposal becomes stale. Even an unrelated head change requires a newly bound request and review of impact. The server's accepted transition is the public commit point. A local receipt can lag.

**V02.** Two writers propose at H0. Inspect parents, tree paths and decisions after both attempt publication. At most one direct child is adopted. An unreferenced object gives no issue. A dry run and unchanged observation leave the public head unchanged.

## 3. Inquire before retrying

**R03.** For an armed operation query authoritative history by candidate and public key. If the expected commit is reachable and the exact decision, path set and contents at that commit match, mark applied even when later replaced. Separately report current visibility and supersession. A reachable different body for the key is a conflict. An authoritative rejection with no applied predecessor and no possible in-flight attempt permits a new authorised attempt if still valid. A diverged head proves the old guarded transition can no longer land only after checking ancestry and all possible accepted outcomes. An absent response, stale replica or missing history leaves unknown. Require reconciliation by the effect owner and fresh retry authority. A channel with no conclusive inquiry stays on hold.

| Moment | Public history | Operations and reader |
| --- | --- | --- |
| Start | H0 supplies A | X and Y prepare different proposals against H0. The viewer has verified A. |
| Correction arrives | H0 | If the correction is adopted now as a successor, both earlier proposals lose. In the alternate ordering below it remains staged. |
| X succeeds, reply lost | H1 records B | X remains armed locally. Y cannot append its H0 child. A stays labelled until exposure is verified. |
| Late correction | H2 records A again | The editor rechecks the correction against H1 under a new occurrence. Its payload can reuse the earlier bytes. A pending B deployment loses its current-edition check. |
| Reconciliation | H0, H1, H2 all reachable | Read H1 to close X as applied and superseded. Close Y as stale. Check the actual site separately. Open H1 only as history under its rights. |

A timeout while exposing B can leave B visible even after H2. Report the observed B edition with a pending correction and hold competing exposure until the host outcome is established. Never relabel it H2. A verified H2 display follows a distinct exposure. Check at most three times with increasing waits of 2, 5 and 15 seconds per inquiry. Persist an inconclusive result for the operator. Exhaustion never confers retry rights.

**V03.** Interrupt just before arming, just after, after the remote commit and after the acknowledgement. Only the first permits ordinary takeover. In the H2 case the end count is two successor events, one accepted X, no Y issue and no second X. Inspect history rather than comparing A digests.
