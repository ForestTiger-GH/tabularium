# Admit a method and compare its two execution forms

Every processing algorithm in the target has a demonstrable Stratbox origin. The Tabularium assessor binds that origin to a narrowly tested job and its evidence. Editorial responsibility, authorisation and the final act of publication stay with their respective owners. The messages below belong to Tabularium. They imply no existing external API.

LLD-TAB-A01-000003 · Target design. [Direct dependencies](01-dependencies.md#l3).

## Contents

1. **Resolve the capability.** Decide whether this particular operation may run.
2. **Bind each family.** Test the substantive operation and its failure mode.
3. **Prepare and execute.** Choose a verified runtime without depending on development state.
4. **Compare before switching.** Detect common mistakes and contain regressions.

## 1. Resolve the capability

**R01.** Start with a frozen method card. Key it by job, operation version, input format and interval regime, output schema, resource set, adapter and form. Store the complete reviewed source revision and tree, build recipe and digest, runtime lock, licence decisions, applicable test set, expected warning classes and validity window. Version each component and bind their digests into the card. The job owner supplies a request and the assessor resolves an exact local card. No floating defaults or network discovery.

```json
{"op":"capability","v":1,"job":"calculate","method":"quarter.1","input":"flow.2","output":"answer.1","resources":["units.4","periods.2"],"form":"prepared","card":"q7"}
```

A positive test double returns `{"state":"eligible","card":"q7","profile":"flow.2","trace":"t6"}`. Compare the actual installed environment and every member against the card before trusting that answer. Require the exact permissions for this form and audience. Missing rights, resource or approved behaviour is UNRESOLVED_BLOCKING for this use. A denial such as `{"state":"blocked","reason":"missing_resource","member":"periods.2","trace":"t7"}` produces no value. A historical local method remains identifiable as local. It does not silently fulfil this contract.

Every call carries the selected card, bounded input manifest and operation ID. The response includes ordered output members or reason, evidence and explanation locators, effective versions and resources, warnings, exclusions, precision and run trace. Verify the actual read set against the allowed set. Retain a complete public-safe receipt for an authorised open computation. Its exact input set, card, output and limitations must be recoverable without the runner. If the receipt needs protection, use the approved confidential history and publish only a permitted method reference. No credentials in either manifest. Required private details with no suitable custody block that use.

**V01.** Make the substitute report eligible with the periods file deleted. Detect the missing member locally before execution. Inspect the blocked receipt and empty output. A working direct form cannot authorise the prepared one.

## 2. Bind each family

**R02.** Each row defines a version 1 Tabularium operation. The named owner selects the accepted input regime and reviews the output. The listed reference resources supplement the common card. Run the trial against each proposed form, including its negative branch. Existing evidence describes a starting scope only.

| Job | Owner, present evidence and input | Required output, resource and rejecting trial |
| --- | --- | --- |
| watch | Watch operator. Local listings and timers. Expected position plus response. | Dated event or gap under the calendar and attachment rule. Two plausible links must give ambiguity. |
| acquire | Collector. Selected economic originals have a shared route. Admission plus source locator. | Byte receipt with final locator and grant. Withhold an unexpected redirect or a login body. |
| offices | Series curator. Local daily HTML and monthly workbook. | Direct rows and timing under distinct header maps. Reject the monthly key as a daily observation. |
| tax | Tax editor. Local pipelines and partial shared import. Dated register or return. | Regional counts or full scoped return with epoch map. A missing metric cannot inherit a neighbour's value. |
| reports | Report curator. Retained publications and local paired extracts. | Readings, claims and objections under an exact profile. Joint EPS yields two roles with repeated evidence. An absent note limits review. |
| statistics | Economic curator. Shared readers plus version-specific adapters. Original and physical layout. | Rows, revision and gaps under sheet rules. Preserve September and its July revision or identify the failure. |
| align | Dictionary editor. Selected shared alignments. Dated identities and roles. | Bridge and complete or withheld population under mapping edition. Reject a name-only territory join. |
| search | Catalogue editor. Local latest inventory and bounded discovery. Roster and query. | Candidate set and omissions under bilingual terms. Recover a late call or report missing coverage. |
| calculate | Analyst. Selected shared period operations. Ordered qualified operands. | Typed result and proof under unit, interval and method tables. Block subtraction without compatible bases. |
| render | Product editor. Shared economic projections and separate local checks. Frozen selection. | Checked product or page blocks and concordance under a layout. Detect lost qualification even with matching totals. |
| overlay | National editor. Local appendix. Exact base and supplement. | Composed sheet with shifted addresses and comparison evidence under row map. Reject partial insertion. |
| impact | Release editor. Local event and delivery decisions. Previous and proposed memberships and transitions. | Affected questions, check items and proposed notices under materiality rules. Identify a new entrant and a reversal. No actual send. |
| assist | Access editor. Bounded reader trials. Public context and read intent. | Verified action plan or refusal under tool and budget policy. Deny a write embedded in evidence and preserve direct reading. |

Where a shared binding is missing, qualify the minimal listed operation against both trials before target use. Until then retain permitted source inspection, historical products and labelled existing procedures. Neither a model nor a local emergency script is an unrecorded alternative provider. Generic transport, storage and UI libraries may carry the result but may not supply a different economic rule.

**V02.** Request offices under a card admitting only a tax archive. A nonempty archive is insufficient. Verify refusal and confirm the tax job still works. For impact use an isolated destination and require zero network sends.

## 3. Prepare and execute

**R03.** BOUNDED_OPEN. The operator selects one eligible form for the approved environment. Direct uses an immutable read-only checkout of the reviewed tree, its matching adapter, locked interpreter, packages and resources. Verify entry and resource fingerprints, including private helpers actually used. Exclude ambient imports, user caches and the working development tree. Permit external retrieval only at an explicit acquisition boundary. Supply stored responses for equivalence trials.

For prepared execution, first verify rights to extract, build, retain and, separately, distribute. On two clean builders materialise the identical tree and recipe. Resolve the closed import and data set including lazy imports, templates, locale, font and timezone inputs, archive decoders, decimal policies and reference tables. Copy only approved files. Pin platform, interpreter and native wheels by digest. A script declares those prerequisites separately. A kit includes them where permitted. Fix paths, times, modes, member order and compression settings. Exclude machine-specific cache files. Compare deterministic manifests and payloads byte for byte with builder attestations outside the payload. Differences require investigation.

Install into an empty working directory without a checkout, package index, home cache or network. Verify member set and fingerprints before starting. Record every accessed file, attempted external request, output and exit. Fail on an undeclared resource, import or download. A prepared collector can decode a recorded response offline. Obtaining tomorrow's file still needs an authorised live connection. Retain the previous verified kit, direct tree, interpreter, rights and test vector separately from any update.

**V03.** Remove the working checkout, then an indirectly read geographic table. Prepared execution must survive the former and refuse the latter. An unlisted fallback directory, licence refusal or changed decimal policy fails admission even if the primary value survives.

## 4. Compare before switching

**R04.** Freeze an independent expected package before collecting either result. For example send `{"op":"run","v":1,"card":"q7","inputs":["m100","j260","compatible1"],"intent":"secondQuarter"}`. Require the following logical core from the substitute, plus the run envelope defined above.

```json
{"state":"ok","value":"160","unit":"million","role":"derived","parents":["j260","m100"],"method":"quarter.1","basis":"compatible1","explain":"June YTD less March YTD","missing":[]}
```

Replace the March reading with 130 and get 130 only with a new compatible witness. Without one require `{"state":"refused","reason":"unproved_basis","value":null}`. Verify key sets, order, scope, occurrence, units, scales, rounding intervals, missing states, errors, traces and explanation meaning against the frozen oracle and then each other. Permit only declared environment and run identifiers to vary. Reject both if both return 160 for corrected compatible inputs.

Test old and proposed cards on identical evidence in isolation. Promote by a new scoped decision only after every required trial. Never mutate old receipts. A failing update leaves the last eligible card selected. For an unseen layout, quarantine that family and regime even under the old card. Keep historical reading available with age and limitation. Re-enable only after new evidence, verified trials and renewed authority. Bound trials by the finite card matrix and per-job deadline. Incomplete trials confer no eligibility.

**V04.** Give the update an inverted sign and the old version a passing old format. Expect the prior selection to remain. Now add a new header outside both cards. Expect no fresh release there, unchanged independent jobs and a dated historical read.
