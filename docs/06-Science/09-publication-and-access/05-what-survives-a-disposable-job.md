# What survives when every worker disappears?

An automatic collection can stop between observations. A later worker needs enough surviving evidence to decide what is due, what already happened and which action could cause harm if repeated. Continuous availability and recoverable work are different properties.

## Contents

1. **Reconstruct the work.** Separate an expected time from a completed observation.
2. **Identify a durable action.** Explain the difference between competing successors and identical bytes.
3. **Find the limit of autonomy.** Distinguish a public decision from a private receipt.

## 1. Reconstruct the work

Suppose a programme expects eight positions a day. Each can have a success, a recorded failure or no saved observation. The last success is the eighth. It says nothing about a missing third observation. Enumerate the expected positions from the agreement first, then compare them with distinct observed positions. Replayed receipts add no coverage. A failed position is known and can require follow-up. It is different from a missing attempt.

In the 6,561 possible vectors of these three states, 6,050 have a gap before the last recorded outcome. This count follows by removing the consecutive recorded prefixes of length zero through eight, each of which allows two choices per recorded position. The sum of those counts is 511. The example is an exhaustive distinction, not a frequency estimate.

A replacement worker can discover the missed position. It cannot observe yesterday's mutable page unless a dated copy survived. A timer can wake a worker without guaranteeing it ever will. A scheduler cannot be its own independent witness while completely unavailable.

## 2. Identify a durable action

A workflow log is useful evidence of execution. A cache or transfer archive may vanish with its retention period or originating run. A second worker may have a different copy. To recover a commitment, use a record with an enforceable transition and an independently recognisable outcome.

Consider a history in which the current tip can only move to a descendant. Two workers each construct exactly one child of the same tip. Once the first child becomes current, its distinct sibling is no longer a descendant. The second change loses even when both workers originally saw the same version. This reasoning fails if history can be reset, if the losing writer merges automatically, or if a client accepts any matching filename as proof.

If a correction restores the old bytes, the original successful change still appears in the history. A later observer can recover its effect by checking the event, parent and complete committed contents. It cannot do so from the final bytes alone.

## 3. Find the limit of autonomy

A worker obtains the exclusive right to attempt a notification. It disappears just before contacting the channel. In another history it contacts the channel and disappears before saving the reply. The evidence left behind can be identical. A repeat can produce a duplicate in the second history. Suppressing every repeat can lose the message in the first. Reliable inquiry at the destination or a destination guarantee covering the exact act changes what can be concluded. A longer timeout does not.

A public receipt can support an intentionally public check. A recipient's identity, timing or membership may itself be private. A random label can still be linkable through the event and time. A protected store can separate the two accounts, but the stores can fail independently. A public release may therefore be established while delivery is unknown. A distinct backup of the issued material is needed to promise recovery during loss of the hosting platform itself.
