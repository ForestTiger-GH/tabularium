# Can the old answer still be checked?

A copy of a report can be enough to quote a sentence and too little to verify it. The opposite loss is possible too. A retained calculation can reproduce 160 after the wording originally delivered to the reader has disappeared.

This article examines which claims remain supportable after an interruption. A small archive example shows why individually intact copies may fail to give a coherent account of a correction.

## Contents

1. Separate reading, evidence, computation and delivery.
2. Recover a corrected report from four histories.
3. Identify which additional copy would help.
4. Distinguish a coherent recovery from a real publication or receipt.

## 1. What does the reader need back?

| Reader's question | What can answer it | What can still be missing |
| --- | --- | --- |
| What did the earlier edition say? | The identified text or rendition with its qualifications | Operands, calculation environment and independent proof of correctness |
| Can I inspect the evidence? | The selected versions, passages, locations, units, scope and interpretation | Exact wording used in the public explanation |
| Why was another institution absent? | Expected membership, actual candidates, cutoffs, rules and exclusion evidence | A public copy of every excluded document |
| Can I recompute it? | Eligible inputs, assumptions, exact method, resources and sufficient execution conditions | Proof that this calculation was ever released |
| Can I reproduce the exact file? | Retained bytes or a demonstrated process that reproduces those bytes, with an identity check | A warrant for the economics of its contents |
| Did the intended audience receive it? | Evidence specific to that issue, destination and action | Proof that a recipient read or relied upon it |

A digest supports comparison with an available candidate. It cannot fill a missing attachment or reproduce a lost sentence. A new copy at the same address may be helpful if it can be verified against the earlier evidence. An address alone does not establish historical identity.

Permissions constrain each use separately. A reviewer may be able to inspect a retained document that a public reader can no longer download. A reproducible calculation can also depend on resources that can no longer be distributed. A recovery claim therefore has an audience, a purpose and a date.

## 2. Four histories of one correction

Consider a fictional quarter. The morning report gives 160 from 260 less 100. The correction gives 130 from 260 less 130. The later June evidence confirms which March basis the 260 includes. Suppose the four histories below are held independently.

| History | Entry one | Entry two |
| --- | --- | --- |
| March evidence M | Original March amount of 100 | Revised amount of 130, explicitly referring to the original issued report |
| June evidence J | June amount of 260 with the original March basis | June amount of 260 confirmed on the revised basis |
| Calculations A | First calculation of 160 | Second calculation of 130 |
| Reports R | Original text explaining 160 | Correction explaining 130 |

In this example each archive may hold a copy ending at entry one, a copy ending at entry two, both or neither. A later copy includes the earlier record in that history. Each copy can be used only as a whole. A custodian cannot necessarily certify a shorter history on demand. Omitting a history gives length zero. All retained copies are assumed intact and permitted together.

For joint recovery, every report needs its corresponding calculation. Each calculation needs both pieces of evidence on its own basis. The second March entry also needs the first report because it refers back to it. This last link is a feature of this example. Other archives may have different dependencies.

Write the chosen lengths as **(m, j, a, r)**. A coherent choice satisfies

- **r ≤ a ≤ min(m, j)** because every issued result needs its calculation and every calculation needs both inputs.
- **If m = 2, then r ≥ 1** because the March correction refers to the first report.

Each nonzero length must actually be available. Having a copy ending at two does not by itself make one a selectable endpoint.

### 2.1 The latest copy of each can fail

Suppose March is available only through entry two, June through one or two, calculations through one or two and reports only through one. The choice (2, 2, 2, 1) is coherent. It can explain the corrected calculation and the original report. It cannot establish the corrected wording.

Now remove the copy of the first report. The later March history loses a prerequisite. Even though the archive still contains all four numerical inputs, it cannot support this **joint** reconstruction. If a separate copy of the first March history becomes available, (1, 1, 1, 0) supports the first calculation. It still cannot recover the words.

For an example where every history has a copy, let the four latest lengths be (2, 1, 2, 2). The correction to June's basis is missing. If earlier calculation and report copies exist, (2, 1, 1, 1) is coherent and preserves the earlier answer. Choosing the most recent copy independently for each role would have suggested a stronger answer than the evidence allows.

### 2.2 How large is the difference?

There are eight possible copies. Each is present or absent, giving 256 inventories. For each, consider all 81 combinations of four lengths from zero to two. Discard a choice if any selected positive endpoint is missing. Apply the two conditions above.

| Test | Inventories passing |
| --- | ---: |
| A copy ending at the corrected report exists | 128 |
| Some coherent choice includes the original report | 52 |
| Some coherent choice includes the corrected calculation | 24 |
| Some coherent choice includes the corrected report | 16 |

The last count is easy to check by hand. The second report requires all four second copies. Each first copy can independently be present or absent, leaving 2⁴ = 16 inventories. For the corrected calculation the second copies of M, J and A are necessary. Their three first copies are optional. A report history must be present in one of three nonempty combinations because of the March reference. That gives 8 × 3 = 24.

The 112 inventories with a corrected report copy but insufficient joint evidence can still support narrower uses. These counts describe the assumptions in the example. They are not incident rates.

## 3. Which extra copy would help?

Start with the exact result requested and follow its prerequisites. If the necessary entry is available only inside a later copy, include the additional obligations of that copy. Repeat until every necessary entry is supported or one cannot be supplied. A single impossible requirement defeats the joint claim. Finding one successful path proves little when another input is still required.

For the example with (2, 1, 2, 2), an additional verified second June copy restores the corrected report. Buying another copy of the same calculation does nothing. If both the second March and June copies were absent, neither purchase alone could restore it. A common archive supplying both may cost less than two separate recoveries.

A different question asks for the largest coherent history available. Under the example's conditions, combine two coherent selections by taking the larger length in each history. Each selected entry came from at least one of the two, along with all its prerequisites. Each chosen length was available. Repeating this argument gives a greatest coherent selection. Equivalently, start at all the longest copies. For any entry with a missing prerequisite, reduce its history to the longest available choice before that entry. No coherent smaller selection could retain the offending entry. Repeating the reduction therefore preserves every feasible alternative until the greatest one remains.

This reasoning depends on cumulative histories and permission to combine copies. A later copy that overwrites earlier values can destroy historical evidence. Two grants that permit separate inspection yet prohibit combining the material can leave two incomparable choices. Conversely, certified extraction of shorter histories can restore a choice previously unavailable. An actual backup test needs those conditions, plus time to obtain and verify the copies. Availability after a deadline may be insufficient for the intended task.

## 4. A coherent history may never have been visible

A joint selection demonstrates compatible dependencies. It need not describe the exact state that coexisted on a server at any particular instant. Evidence of an issued edition or a verified simultaneous snapshot is a separate matter.

Consider a reader who opens the amount through a “current” reference, then opens the note through the same reference after a correction. The amount may be 160 while the note explains 130. A response can also mix two editions that both show 130, one from 260 less 130 and another from 230 less 100. Comparing the displayed amount would miss that substitution. Fixing the edition at the first read and resolving every part within it prevents this particular error. An absent note remains a failed or limited read.

An interruption can happen after publication but before the operator receives confirmation. Restoring an older local copy does not establish that no reader saw the new one. Before deciding whether an action needs repeating, the relevant evidence is the last verified effect at the intended destination. If that evidence is gone, the answer can remain uncertain even when the old calculation is perfectly reproducible.
