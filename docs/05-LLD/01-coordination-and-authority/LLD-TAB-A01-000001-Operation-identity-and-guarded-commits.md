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
| effect | One of check, acquire, adopt, correct, withdraw, expose, notify, submit, recover. Key the journal by scope, occurrence, effect and logical destination. Split independent destinations. |
| attempt | Fresh execution ID for each try. A status lookup has no attempt side effect. |
| expected | Exact Git predecessor, previous logical edition or explicit initial state, and revision of applicable policy. |
| candidate | Ordered members with role, target path, length and digest, coverage, method receipts, limits and supporting decisions. |
| grant | Issuer, delegate, action, scope, exact candidate or authorised predicate, allowed paths, start inclusive, expiry exclusive, revocation generation and evidence. |

Fingerprint the immutable request excluding attempt and transport times. Use a single canonical serialization with keys sorted by Unicode scalar sequence, compact separators, decimal integers, literal non-ASCII, JSON escaping only quotes, backslash and required controls (lowercase four-digit Unicode escapes for controls). Preserve array order and exact text. Hash raw source bytes separately. Compare the full canonical request on a key match. Reject a different body even if the digest matches.

Resolve the owner and delegate from the trusted, versioned agreement. Check actual identity independently of claimed metadata. Require affirmative decisions for inspection, retention, derivative use, publication and onward transfer as applicable. Denial wins over a general grant. UNRESOLVED_BLOCKING applies to missing or conflicting authority until that owner resolves it. Recheck at the irreversible boundary. An already committed result can be reported under current read rights even if its grant has since expired.

**V01.** A curator may review report F but has no distribution grant. Request adoption for public release. Expect denied or explicitly pending authority, no new public paths and no send. Change only the delegate on the same operation key and detect conflict.

## 2. Make the result durable

**R02.** A job starts from an empty disk. Load the reviewed public agreement by ID and revision from `data/_registry/agreements/<id>/<revision>.json`. Bind the first eligible slot, public evidence policy, decision predicates, authorities, outlet profiles and allowed paths. Retain the policy with the history. The journal operator is a protected job role on a standard GitHub-hosted runner. There is no separate server or resident database.

**Choose one history before admission.**

| Act | Authoritative fact and location |
| --- | --- |
| Public check | A permitted terminal observation, explicit gap or authorised non-repeatable acquisition decision under `data/_registry/checks/<year>/<check>/<batch>.json`. A later correction adds a linked event. For exclusive acquisition use a distinct permanent attempt decision before contact and an outcome afterwards. A private proposal is never a check result. |
| Public adoption | Exact material and decision under `data/wiki/editions/<edition>/decision.json` or the protected source series event, respecting any existing binding. Publish all required roles in one transition. |
| Public exposure or public broadcast | An approved, permanent attempt authorisation and subsequent observations under `data/wiki/editions/<edition>/effects/<effectId>/<ordinal>.json`. Use a public outlet identity and publishable evidence only. A workflow log cannot replace this record. |
| Confidential review, consent or individual delivery | Only an approved passive private GitHub repository with Actions disabled, under `journal/<family>/<key>/<ordinal>.json`. Keep confidential materials there only if the retention terms allow Git history. Do not copy its paths, names or event keys to public files. |

These are target paths. Use the existing public main branch. Resolve each path segment from a reviewed mapping of ASCII IDs or a four-digit year. Use six-digit increasing ordinals from 000001 and reject exhaustion. Bind one logical key to one history for its lifetime. Map a public outlet only when the whole association can be open. A different store cannot supply a missing negative lookup. If even the job name or timing can disclose protected information, keep that task out of public automation. A lost private history stops those operations. It never vetoes the ordinary public check.

The operator reads the authoritative tip with its full relevant ancestry. Require a verified starting point, no reset, deletion, unreviewed alternate writer or history replacement, and an enabled non-forced update path. If current rules cannot enforce the required trust boundary, stop before a new effect. Build an index of the immutable events by logical key. Reject duplicate ordinals, conflicting bodies, missing predecessors or impossible transitions. An index or compacted snapshot is usable only with a validated history boundary and all subsequent events. Discard local indexes after the job.

**Commit a Git fact.** Validate proposed paths, modes, membership, digests and authority before transmitting any bytes. An unattached Git object on a public host can already disclose data. Exclude traversal, links, case collisions, unknown deletions and any unreviewed material. Preserve all unrelated paths. Each decision carries the operation key, public or authorised request, expected parent, policy, occurrence, members, limitations, supersession, authority reference and any downstream obligations. It cannot contain its own future commit hash.

```text
read actual tip H and resolve prior key in its history
if present: verify canonical request and return outcome or conflict
require matching expected parent H and valid policy through transition
if no new decision, observation or obligation: return unchanged
build exact tree and one child K with sole parent H
advance main to K without force
query history by key, parent, actual paths and contents at the transition
```

For a new logical act use the act key. For its attempt and observation events look up both the act and the specific event key (act, ordinal, event kind). Require referenced earlier events in order. Never mistake a recorded attempt for its missing observation. Once a terminal outcome is confirmed, later inquiries are read-only unless separately recording new evidence.

Use a normal fast-forward update. On monotone history an intervening different child prevents this sibling from landing. This argument requires a single immediate child of H. A generic fast-forward of an arbitrary tree does not check the expected predecessor. Never merge, reset or automatically rebase. A stale proposal requires new impact review and a newly bound request. If the original effect is still possible, do not create a replacement. A standing policy may approve the fresh binding only under its exact predicate. A Git-only decision needs no intermediate commit to arm its own commit. Its accepted transition is its durable witness.

**Reserve an external attempt.** Use the same guarded append to record a one-use authorisation before contact. Require a reviewed request, current grant, original intent, eligible predecessor, no conflicting in-flight attempt for the outlet and an unused ordinal. Include run, attempt, job, a fresh invocation nonce, deadline, authorised payload and the preceding outcome. Store no token. The winner must have initiated that successful append in this live invocation and verified it as current. A duplicate request returns status only. An ambiguous append is an inquiry, never permission to act from a restarted worker.

Only that winning invocation may make one outbound call, with transport retries disabled. Check target, expiry, generation, cancellation and premises again immediately beforehand. Accept the new authorisation commit as the successor of the reviewed public parent only if its sole change is that authorisation. Hold a changed head or unprotectable condition. If the condition requires equality at the remote commit itself, require a destination that enforces it or decline. After contact add a separate observation with the same keys and receipt evidence. A race while appending evidence permits review of that evidence alone. Never repeat the original external action to fill a missing result.

A saved permission without a conclusive observation stays armed. A timeout, job termination, rerun or approval expiry cannot free it. A proven pre-call cancellation by the unique owner can close it unused. Otherwise require independent reconciliation. Keep one unresolved Pages attempt per site. For notices isolate each destination and unresolved predecessor. A further authorised attempt after a proven rejection gets a new ordinal under the original intent. A correction has its own identity.

**V02.** Two writers propose at H0. Inspect parents, tree paths and decisions after both attempt publication. At most one direct child is adopted. An unreferenced object gives no issue. A dry run and an exact replay of an already saved check leave the head unchanged. A new scheduled observation of identical bytes can commit one new dated check receipt without changing the product, publishing a bulletin or sending anything.

## 3. Inquire before retrying

**R03.** For a disputed Git operation query authoritative history by the expected parent and operation key. Recover the candidate from its decision and actual commit even after loss of every job file. If the expected commit is reachable and the exact decision, path set and contents at that commit match, mark applied even when later replaced. Separately report current visibility and supersession. A reachable different body for the key is a conflict. An authoritative rejection with no applied predecessor and no possible in-flight attempt permits a new authorised attempt if still valid. A diverged head proves the old guarded transition can no longer land only after checking ancestry and all possible accepted outcomes. An absent response, stale replica or missing history leaves unknown. Require reconciliation by the effect owner and fresh retry authority. A channel with no conclusive inquiry stays on hold.

| Moment | Public history | Operations and reader |
| --- | --- | --- |
| Start | H0 supplies A | X and Y prepare different proposals against H0. The viewer has verified A. |
| Correction arrives | H0 | If the correction is adopted now as a successor, both earlier proposals lose. In the alternate ordering below it remains staged. |
| X succeeds, reply lost | H1 records B | X has no local acknowledgement. Y cannot append its H0 child. A stays labelled until exposure is verified. |
| Late correction | H2 records A again | The editor rechecks the correction against H1 under a new occurrence. Its payload can reuse the earlier bytes. A pending B deployment loses its current-edition check. |
| Reconciliation | H0, H1, H2 all reachable | Read H1 to close X as applied and superseded. Close Y as stale. Check the actual site separately. Open H1 only as history under its rights. |

A timeout while exposing B can leave B visible even after H2. Report the observed B edition with a pending correction and hold competing exposure until the host outcome is established. Never relabel it H2. A verified H2 display follows a distinct exposure. Check at most three times with increasing waits of 2, 5 and 15 seconds per inquiry. Persist an inconclusive result for the operator. Exhaustion never confers retry rights.

**V03.** Interrupt immediately before and after a durable external reservation and immediately after a remote call. Allow ordinary takeover only after proving both that there is no reservation and that no contact could have occurred. In the separate Git-only case compare the actual success with a lost reply. In the H2 case the end count is two successor events, one accepted X, no Y issue and no second X. Inspect history rather than comparing A digests.
