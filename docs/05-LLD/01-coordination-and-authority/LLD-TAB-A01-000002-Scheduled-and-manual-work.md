# Run a check, review its changes and release a candidate

The target coordinator keeps one recoverable assignment across timers, manual actions and short-lived jobs. A runner can finish while a release is still held. Read the job graph for invocation, the operation table for the agreed script boundary and the effect journal for the externally visible outcome.

LLD-TAB-A01-000002 · Target design. [Direct dependencies](01-dependencies.md#l2).

## Contents

1. **Decide what is due.** Bind one saved instruction to every expected window.
2. **Run the bounded job graph.** Read the operational settings for every workflow.
3. **Limit each execution environment.** Separate data handling, grants and external effects.
4. **Pass a bounded script request.** Identify callers, arguments, effects and failure classes.
5. **Check the execution boundary.** Distinguish the existing routes from their target replacements.

## 1. Decide what is due

**R01.** The target coordinator uses a saved agreement, calendar revision, day boundary, expected members, allowed scope and exact worker profile. Each run reconstructs the ledger from the accepted Git history. Project assignment, UTC due instant, civil position, applicable agreement revision, work kind, generation, check, source, status, last good receipt and safe continuation. No external process maintains this view. Unique key is assignment, calendar revision, due instant and member. Manual new intent receives a separate key. A repeat with the original ID is an inquiry or resumption. A changed input under an old key conflicts.

Each tick on the default branch enumerates due instants since the last reconciled horizon through now, inclusive. Use the actual trigger schedule to select the applicable clocks. First installation starts at the approved start only. Reconcile all outstanding positions against existing receipts. Advance a saved coverage horizon only through a fully accounted prefix and only in the same commit as the evidence it summarises. If missing, enumerate from the agreement start. Keep unsettled positions in the scan. Take oldest first, at most 31 due windows per activation, keep the rest visible. A late observation binds its actual time. A missed daily capture with no historical evidence becomes an explicit unobserved day. Do not fetch today's page as yesterday's. A later authorised listing may recover a separate historical monthly issue.

Start a check with the complete expected roster. Join worker receipts by check, position, input manifest and attempt. Save failures, unchanged and baseline outcomes as well as successes. After a deadline close coverage explicitly, retaining unresolved items for review. Only adopted receipts may become inputs to downstream public work. **Check** opens the latest due scope or a new explicit inquiry. **Review changes** compares its saved output with the last accepted version. **Release** names the candidate and decision. A report instruction and continuing collection review have distinct saved modes.

For a public check, derive the ID deterministically from the agreement, calendar revision and UTC slot. Bind the expected source roster by digest of its canonical ordered keys from that exact agreement. For a manual occurrence require an approved durable intent ID before claiming resumability. Save terminal public facts in one or more immutable batches with version, check, roster digest, slot, actual observation time, members, evidence references, method, result status and next action under policy. An unresolved member can later receive a linked resolution. No public receipt may identify a private candidate. Do not write a working queue to main. An incomplete acquisition with no authorised saved result is a gap on restart.

Example decoded member of a public check, with IDs resolving inside the receipt.

```json
{"position":"daily31","slot":"2026-12-31T01:17:00Z","observed":"2026-12-31T01:18:12Z","outcome":"accepted","evidence":"capture31","method":"offices7","next":"evaluateBulletin"}
```

Check one receipt against one roster position, not one row against the entire check. Accept equal replay by identity once. Preserve a new observation as a new occurrence. A missed window remains unobserved, an attempted failure has its own outcome, a no-change receipt closes just that position. Private checkpoints use the confidential history. If the evidence cannot be saved, report that limitation and give no automatic credit.

The following seven technical workflow names describe proposed contracts. All cron expressions use UTC every calendar day. Business days and publication expectations are determined by the family calendar, never by inferring an issue from cron. Manual inputs are closed enumerations or validated IDs and ISO civil dates. A missing required ID holds the job. No push, pull request, completion trigger or data commit starts these routes. The coordinator can submit a new workflow_dispatch only under an authorised continuation with a fresh run ID and verified prerequisite receipt.

Keep due, reserved, assigned, observed and adopted distinct. A saved schedule reserves no physical observation. The planner credits only a named receipt meeting the applicable observation window and method. Reuse across positions is forbidden unless both mandates explicitly accept the identical observation in an overlapping interval. Record a separate discharge for each satisfied position. While earlier identities are unavailable, reserve for all uncovered positions or report insufficient guaranteed capacity. Never start a second possible effect to discover what the first did.

For instance four sources need two rounds. The first ends at turn four. The next has exactly four turns beginning with turn four. If two prior successes are known by name before turn three, observe the missing two on turns three and four, credit the overlap if permitted and complete the remaining three. If the names arrive only before turn four and any pair is possible, three distinct sources must already have been covered in turns one through three to guarantee success. Budget seven new observations or show the uncovered risk. With distinct sampling required, grant no shared credit.

**V01.** Drop the entire 01:17 trigger and deliver the 02:17 one late. Reconciliation still names the daily position. A later duplicate cannot create another source release. If no trigger arrives, manual Check reconstructs the same ledger. A queued task whose input has expired cannot publish.

## 2. Run the bounded job graph

**R02.** Use the approved public repository, protected default branch and verified event revision only. A job name followed by a number is its timeout in minutes. In each row read successive stages left to right. Each stage needs its predecessor's success unless explicitly a join. Parallel stages need the same preceding plan. For joins use always with cancellation checked, collect whichever outcomes exist and never infer success from a skipped job. A stopped join leaves its durable roster for reconciliation. No cross-workflow artifact name is a grant.

| Workflow and group | Event and manual inputs | Jobs, conditions and outputs |
| --- | --- | --- |
| tab-observe, observe | UTC 01:00, 05:48, 10:36, 15:24, 20:12 for watchers and tax. 01:17 daily offices, 02:17 monthly, 09:17 presence. Manual mode preview by default, check, baseline, verify or backfill. Family due by default or watch, daily, monthly, sme, legal. Optional from and to required together for backfill. | plan 5, selected parallel watch 35, tax 45 per family, daily 12, monthly 110 or presence 8, join 10. Run only the planned, authorised positions. Persist outcomes and scoped source proposals. Preview never advances a checkpoint. |
| tab-economy, economy | Manual stage originals by default, records, books or appendix. Mode defaults respectively preview, update, available, inspect. Alternatives collect or refresh, rebuild, complete, compose. Family all by default or one stage-valid selector. Start 2019-12, stop last closed Moscow month. Optional accepted input ID, mandatory after originals. | plan 10, exactly one selected work stage collect 180, extract 150 per worker, project 75 or overlay 15, join 20. Require the exact input revision for that stage. Deliver member receipts and a single scoped proposal. No automatic stage promotion. |
| tab-review, review | Manual mode registry by default, report, continue, audit or restore. Required scope ID. Optional profile defaults to approved scope profile. 03:37 UTC resumes authorised standing reviews only. | plan 5, selected registry 15, extract 30, verify 15, audit 20 or restore 30, join 10. For report, verify needs successful extraction and a separate verifier. Continue takes only pending blocks. Produce coverage and findings. No migration write. |
| tab-release, release | Manual action inspect by default, adopt, correct, withdraw or bulletin. Required proposal or closed check ID. Grant defaults absent. At 00:07, 06:07, 12:07 and 18:07 UTC reconcile due continuations and inspect ready releases. | inspect 10, compose 15 for a bulletin or verify 15 for another proposal, protected decide 10, reconcile 5. Inspect ends after validation. Decide requires exactly the selected successful branch plus approval. Reconcile an armed attempt even on a failed job. Preserve the journal witness. |
| tab-pages, pages | Manual edition required, expose false by default. Explicit true needs an exposure decision. | prepare 5, build 20, validate 10, upload 5, protected deploy 8, probe 5. End at validate for preview. Deploy needs successful upload, valid exact build manifest and fresh head. Probe actual result after any attempted deployment. |
| tab-send, delivery | Manual mode status by default or deliver. Intent ID required. At 00:43, 06:43, 12:43 and 18:43 UTC reconcile approved deliveries. | inspect 5, protected send 8 when explicitly eligible, reconcile 5 after any attempted send. Take at most five destinations per activation, leave remaining intents durable. Status cannot arm. |
| tab-verify, verify | Manual suite offline by default, archive, probe or model. Family all by default. At 04:23 UTC check offline archive integrity and gaps. | plan 5, validate 20 or authorised probe 12, report 5. No effect beyond diagnostic results. Probe requires explicit network approval. Model means isolated fixtures, with no paid call. |

All groups are repository-wide names prefixed with tabularium-. Use one running and one pending per group, cancel-in-progress false. The queue is single by default. A timer may be delayed or dropped, and the platform can disable schedules after 60 days of public repository inactivity under the December 2026 profile. A displaced pending trigger is not a durable queue entry. Compare all missing windows on the next reconciliation. Separate groups can collide. Every public change still goes through the same guarded writer. At most four parallel workers per matrix, 32 workers per batch. Partition larger plans without resetting the roster. Give the check its own deadline at the end of the declared job budgets plus ten minutes, record timeouts and exclude unconfirmed effects.

A protected receipt job follows any join producing approved check evidence. It needs that join, permits at most five minutes and writes through the journal. Under an applicable grant an observation and its series adoption can share the same commit. Otherwise record only permitted check facts. Recompute pending continuation keys from accepted receipts as (parent receipt, next operation, accepted cut, scope, generation). Subtract established completions and hold any unresolved effects. A short-lived orphan proposal may need regeneration from accepted inputs. Do not use it to reconstruct an unsaved transient observation.

When eligible, a separate dispatcher job after a durable receipt, decision, reconciliation or scheduled scan gets five minutes and Actions write for explicit workflow dispatch in this public repository. Use a reviewed workflow name, ref main, existing input fields and a continuation ID resolved against that history. Require the authorised next stage, expected input and current policy at the receiving job. On any route this extra input is optional and absent by default. Scheduled jobs derive their due IDs from the ledger. A scheduled inspection never upgrades a preview. The release scanner can dispatch eligible non-release continuations and process due release decisions directly under their standing grants. The sender scanner selects eligible intents. A refused dispatch remains due. A lost dispatch reply requires checking run history. The start of a workflow is no evidence that its work completed.

Bound dispatch to eight distinct pending keys per scan and eight stages per origin. Require increasing stage position within the approved acyclic route. A dispatch cannot revisit an ancestor key or act on its own journal receipt. Split a longer case at a newly reviewed assignment. Duplicate jobs can repeat harmless verification. For a constrained acquisition use a dedicated protected acquisition job in place of the ordinary fetch. It needs the plan, has the same source timeout, uses the journal with the applicable contents grant, can call only the authorised locator once and cannot interpret incoming files. Verify and parse in a different unprivileged job. If isolation or permitted transfer is unavailable, withhold it. Only one result can be accepted for a position and only a winning reservation can consume a non-repeatable act. If every timer stops, the curator checks enabled schedules, recent runs and the last confirmed outcomes, restores the trigger under separate authority and requests manual reconciliation. Do not write heartbeat commits to simulate activity.

The default sequence under standing or individual decisions is observe, review changes, adopt, refresh registry or compute from the adopted manifest, review product, adopt product, expose, inspect, deliver if separately authorised. A closed watch check can independently feed bulletin preparation after source outcomes have been reconciled. A new approved disclosure feeds catalogue refresh and next review. An economic original may feed records, then books and optionally the appendix through separate decisions. A release must never resubmit itself. Timer runs query all overdue entries of their own class. For each job class take at most 31 due windows and process only work fitting the remaining deadline. Requeue a never-started unit with its original identity. If the check deadline has passed, record late status separately and submit any resulting amendment for review.

**One complete morning.** The 01:17 UTC position on 31 December is due at H0. The ordinary office job has authority to read and to transfer these public rows for examination. The validated check and dated file pass a standing adoption rule. A protected job commits both at H1 with the expected roster and the obligation to evaluate the change. It exits. A new release job reconstructs H1, approves the changed check under its separate rule and commits bulletin i9 revision 1 at H2. Losing its dispatch reply does not reopen i9. A scanner can recover the outstanding exposure.

The site job fixes content at H2. A protected invocation reserves exposure at H3 and verifies the H2 content still governs. The served manifest and probes support a separate observation at H4. The sender reserves an approved public summary at H5. Suppose the channel replies but the process dies before saving H6. The next fresh runner sees H5 and no delivery outcome. It may inspect the original message and record evidence if conclusive. It cannot infer rejection or send again. No runner remains active between these steps.

A competing observation before H3 defeats the H2 parent condition. Review its impact and rebind before deploying. A different change after H3 can require a new exposure once the attempted one is settled. A fresh check of the same source bytes can close another due slot but cannot make the delivery observation for H5. These symbolic commits describe distinct decisions, subject to the time and write budgets below.

**V02.** For records choose rebuild with a stale accepted input. Observe refusal before extract. Run an appendix and registry change against the same parent. The release guard admits one and requires a fresh decision for the other. Cancelling after upload cannot imply that the site changed.

## 3. Limit each execution environment

**R03.** Use standard GitHub-hosted Ubuntu 24.04 x64 jobs in the public repository with Python 3.12. Deny private workflow execution, self-hosted runners and background services. Bind the exact interpreter patch, OS image inventory, locale, system timezone UTC and timezone database in each approved runtime lock. Reject a drifted dependency before input access. Family calendars explicitly select Europe/Moscow where applicable. Use an isolated interpreter, UTF-8, no user site or persistent credentials. Package locks include all transitive artifacts and checksums. No installer is allowed to resolve changing versions on a production run.

| Job class | Rights, runtime and credential boundary |
| --- | --- |
| Ordinary plan, inspect, collect, watch, tax, office, review, verify, extract, build, composition and report | Git contents read only. No write secret. Pin checkout 7.0.1 and setup-python by reviewed commit. Transfer only verified run artifacts through the Actions artifact facility. Allow public network only on declared acquisition, dependency preparation or probe. No credentials in untrusted parsers. Use checkout with persisted credentials disabled. |
| Read-only join, status and probe | Contents read. Actions read only where needed for exact run artifacts. Pages read only for an authorised deployment inquiry. No send, dispatch or state changes. |
| Protected receipt, decision or observation | A trusted journal job gets contents write for the public history only when required. An explicit grant and tree check restrict each actual write. A general contents token has no path-level guarantee. A receipt job cannot deploy or send. |
| Dispatcher | Actions write and contents read. No release or recipient secret. Resolve the authorised continuation from durable state. |
| Pages prepare, upload and deploy | Prepare reads existing settings and never enables Pages. Upload only permitted bytes. Only the protected deploy job has pages write and id-token write in github-pages. Its trusted journal step also needs contents write for the public attempt record. Check the exact release and artifact before arming. |
| Public broadcast | Protected send job with contents write for its public attempt record and environment access only to the approved channel credentials. No private recipient data. Use the same single guarded invocation for reservation and contact. |
| Confidential checkpoint or delivery | Public repository contents read only. A dedicated protected job acquires a short-lived GitHub App installation token scoped to the one approved passive store and necessary contents access. An individual delivery job alone receives the approved destination and channel credentials. No private workflow, background listener or cross-repository default token access. |

Use prequalified, immutable action commits and a hash-verified offline runtime set. The runner lock must identify checkout, interpreter setup, general artifact upload and download by exact commit, with the validated runtime, integrity and retention policy for the whole combination. Select a tested environment before use. For economic work include the method-specific locks and archive decoders. The book profile includes XlsxWriter 3.2.5 and openpyxl 3.1.5. Fiscal and table support includes an exact pandas and NumPy pair in the card. Tax decoding includes xlrd 2.0.2. The overlay binds et-xmlfile 2.0.0. Validation uses Go 1.25 and actionlint 1.7.12. No current lock implies universal eligibility.

For Pages use Node 24, React 19, TypeScript 5 and Vite 7 with exact compatible patch versions and transitives fixed by an admitted immutable build lock. Pin setup-node 7.2.0, configure-pages 6.0.0, upload-pages-artifact 5.0.1 and deploy-pages 5.0.1 by reviewed commit. Missing or incompatible pins block the job. Limit scratch to 6 GiB per runner, 4 GiB working memory and ordinary worker transfer to 500 MiB per artifact. Split at complete member boundaries or refuse before promotion. Temporary bundles last one day. Copy necessary checks and receipts into durable custody before reporting success. Expiry never removes a release promise.

Use job-specific permissions with other permissions disabled. Require the canonical public repository identity, an approved workflow and immutable action identities, an allowed event on main, a protected environment restricted to that branch, the original authorised actor and the current policy. Allow automatic jobs only within an existing bounded mandate. For an exception require a separate reviewed decision and use an approval gate with self-review disabled where applicable. A platform approval alone cannot satisfy multi-party content review. Deny untrusted refs, forks, unapproved definitions and old runs after a policy change. A rerun may retain its old event commit. It never inherits permission to consume a prior reservation.

For confidential storage require credential isolation, eligible retention and protected monotone history, with Actions disabled at the storage repository. Select a dedicated installation restricted to that store. Mint a token only in the approved job from its protected environment, restrict scope and lifetime, revoke after use and stop on error. Do not presume private branch protection is included in a given plan. If unavailable, withhold this branch. No such setup is needed for ordinary public operation.

Never execute a worker payload in a privileged job. In a combined reservation and outlet job use only trusted pinned steps, pass no contents credential to the outlet interface and permit a single call from the live winner. The job as a whole is a trust boundary. A step is not a security sandbox. If this privilege combination cannot be trusted, hold it. Verify every transferable byte is public before any artifact upload, cache, job output or log. For a new candidate require explicit public staging permission before upload, independent of its later adoption. Otherwise do not use that transfer. If no permitted route can convey the candidate to review, hold it. Keep sensitive observations inside a single trusted invocation with approved custody, or refuse. Do not leak credentials, recipient references, paths, response bodies or private metadata via error traces.

For the specified clocks the idle baseline is 18 scheduled starts per day. Use explicit dispatch for timely continuation. A missed dispatch can add six hours or more. An empty scan returns without a commit or another workflow. Cap this profile at two automated Git advances per rolling minute per repository, 120 content requests and 600 API requests per hour across its jobs. Assign non-overlapping per-job quotas from the approved timetable, including manual work. If shared consumption is uncertain, serialize the affected journal jobs, check actual remaining allowance and defer excess. Respect shorter provider limits and retry delays. Include both attempt and result writes before reserving work. Never issue an external call to consume a leftover quota.

**V03.** Give a converter a response containing a credential request. Its environment contains no release, ledger or channel secret. A changed runtime lock fails before conversion. An unavailable Git history leaves a candidate only. Inspect the explicit grant on the protected job rather than assuming a workflow-wide permission.

## 4. Pass a bounded script request

**R04.** Use one proposed Python command contract, shown as `python -I -m tabularium_jobs run --request in.json --result out.json` in a qualified installed environment. Arguments after the fixed verb are relative regular file names under the isolated run root. Reject traversal, links, extra switches and environment-supplied commands. No raw publisher text in the shell. Script names here denote operations inside the contract. The following is a complete preview request referencing immutable registered objects. Resolve these references in the runner's trusted input bundle. A missing reference fails before work.

```json
{"v":1,"run":"run8","attempt":"try1","op":"records","scope":"econ","input":"originalSet8","card":"statistics8","grant":"preview8","args":{"family":"national","mode":"update","worker":1}}
```

```json
{"v":1,"run":"run8","attempt":"try1","op":"records","state":"ok","accepted":["rows8"],"held":[],"manifest":"receipt8","diagnostic":"log8","effect":"none"}
```

Common order is schema and operation allowlist, trusted caller, exact assignment, input revision and digest, time and resource limits, method and grant, family validation, transformation, independent checks and result staging. Write a new immutable temporary bundle, verify all lengths, fields, coverage and paths, then atomically replace the local result descriptor. A receipt names the check, input and candidate roots, worker, card, output inventory, counts, limits and failure list. Never publish from the staging directory. The trusted wrapper reconciles the receipt with the durable ledger. A protected observation job after an externally attempted effect may append inquiry evidence under a separate grant. It has a five-minute limit and depends on completion of the probe or reconciliation, even when unsuccessful. The original reservation remains if it cannot record the outcome. The following examples supply args in the same envelope. Distinct listed operations select exactly one family contract.

| Operation and caller | Example args and special validation | Outcome and adverse test |
| --- | --- | --- |
| plan, any coordinator | `{"slot":"2026-12-31T01:17:00Z","family":"daily"}`. Validate UTC slot and calendar. | Roster with pending member IDs. A repeat yields existing positions. |
| watch, tab-observe | `{"source":"s7","mode":"check"}`. Scope must authorise an attachment or direct source. | One byte transition or status. Two attachments block. |
| tax, tab-observe | `{"family":"sme","mode":"backfill","from":"2026-11-10","to":"2026-12-10"}`. Validate inclusive official dates, family sme or legal and bounded count. | Dated files, field evidence and event proposals. A wrong epoch holds that issue. |
| daily, monthly, presence, tab-observe | `{"date":"2026-12-31","mode":"verify"}` for presence, check for collection. Monthly date must be a month start. | Candidate or dated check. Delay across midnight cannot repair a previous day. |
| originals, tab-economy | `{"family":"industries","mode":"preview","start":"2026-07","stop":"2026-09"}`. Closed months only. | Inventory or checked original bundle. An unknown carrier is held. |
| records, tab-economy | Example above. Worker integer 1–32 must match plan. | Ordered CSV and index proposals. An unplanned path rejects the worker. |
| books, appendix, tab-economy | `{"coverage":"available"}` or `{"mode":"compose","supplement":"sup9"}`. Resolve exact selection or base. | Four-role candidate or one new national composition. An incomplete overlay fails. |
| report, verify_report, tab-review | `{"report":"r9","profile":"bank.3","mode":"both"}` or `{"checkpoint":"ck7","blocks":20}`. Require a distinct verifier for the latter. | Extraction or objections and frontier. Wrong principal leaves review pending. |
| registry, audit, restore, tab-review | `{"scope":"world"}`, `{"series":"legal"}` or `{"edition":"e3","need":"fixed"}`. Check role and read grant. | Index proposal, diagnostic or isolated recovery. Missing role blocks completeness. |
| join, tab-observe, tab-economy or tab-review | `{"plan":"p7","receipts":["w1","w2"]}`. Unique worker IDs, exact coverage or explicit loss. | Sealed check including failures or a validated proposal. A missing economic worker bars adoption. |
| inspect, bulletin, decide, tab-release | `{"proposal":"b8"}`, `{"check":"c31"}` or `{"action":"correct","proposal":"b9"}`. Exact approval for a decision. | Difference, bulletin candidate or journal result. A stale parent never writes. |
| site, probe_site, tab-pages | `{"edition":"e3","expose":false}` or `{"exposure":"ex5"}`. Check compatible public root. | Artifact or observation of actual exposure. Old bytes fail the probe. |
| status, deliver, tab-send | `{"intent":"send5"}`. Only deliver can arm an approved notice. | Receipt or unknown. A timeout does not authorise resend. |
| validate, tab-verify | `{"suite":"offline","family":"all"}`. Reject probe without separate approval. | Diagnostic with covered routes. Invalid schema must fail. |
| reconcile, protected journal job | `{"effect":"ex5"}`. Query the actual key and destination. | Applied, absent with proof, conflicting or unknown. No repeat side effect. |

All IDs are bounded strings. Date ranges use calendar-valid ISO dates or year-months as specified. Lists contain distinct IDs, booleans are JSON booleans. Reject mixed modes. Enforce the approved schema of each operation. Default no remote effects. Return 0 for a verified success or explicit unchanged, 2 invalid request, 3 authority or capability refusal, 4 source unavailable, 5 validation conflict, 6 partial with a complete status ledger, 7 superseded, 8 unknown effect, 9 limit or cancellation and 10 internal failure. Reserve a receipt even on handled failure. A missing result means worker loss. Log code, run, scope, position, counts, elapsed time and diagnostic reference without raw secrets. Retry a read at most once within its budget. Resolve 7–8 against durable state and send 2, 3, 5 and 10 to their owners. No exit code alone proves a public effect.

**V04.** Mutate one valid result by changing worker or predecessor and repeat an old run. Compare the saved intent before accepting the descriptor. Verify no file outside the proposed roster and no extra journal event.

## 5. Check the execution boundary

**R05.** The following is a design fragment for the non-writing validation route. The runner is provisioned from the approved immutable runtime bundle before this fragment invokes the job. The trusted planner materialises in.json from the event and offline suite, validating the enumerated suite before invoking the runner.

```yaml
name: tab-verify
on:
  schedule:
    - cron: '23 4 * * *'
  workflow_dispatch:
    inputs:
      suite:
        type: choice
        options: [offline, archive, probe, model]
        default: offline
permissions:
  contents: read
concurrency:
  group: tabularium-verify
  cancel-in-progress: false
jobs:
  plan:
    if: github.ref == 'refs/heads/main' && !github.event.repository.private
    runs-on: ubuntu-24.04
    timeout-minutes: 5
    outputs:
      suite: ${{ steps.pick.outputs.suite }}
    steps:
      - id: pick
        env:
          REQUESTED: ${{ inputs.suite || 'archive' }}
        run: |
          case "$REQUESTED" in offline|archive|probe|model) ;; *) exit 2 ;; esac
          printf 'suite=%s\n' "$REQUESTED" >> "$GITHUB_OUTPUT"
  validate:
    needs: plan
    if: needs.plan.outputs.suite != 'probe'
    runs-on: ubuntu-24.04
    timeout-minutes: 20
    steps:
      - name: Validate a prepared request in the locked runtime
        run: python -I -m tabularium_jobs run --request in.json --result out.json
```

The example omits the verified bundle transfer, provisioning, permitted probe branch and diagnostic upload. Real jobs do not share files. Bind the transfer to run ID, attempt, producer, input and digest. A privileged successor must rebuild its control decisions from trusted code and independently validate the untrusted payload. Never execute commands from a proposed artifact.

| Existing path in the December 2026 profile | Target disposition |
| --- | --- |
| capture-cbr-offices, check-cbr-offices | Preserve actual response dating and a separate daily presence check under tab-observe. Extend gap reconciliation beyond today. |
| capture-cbr-offices-reg | Keep monthly discovery, archive verification, bounded backfill and dry preview. Add earlier-hole and replacement detection. |
| validate-cbr-offices | Move offline checks, syntax validation and isolated live probes to tab-verify. Remove the automatic live probe on a code change. |
| publication-monitor | Retain attachment checking, silent bootstrap, distinct tax readers and journal verification. Replace notification from a worker with one check issue and the isolated sender. Keep test messages simulated. |
| collect-economic-originals, build-economic-records, build-economic-marts, merge-macro-appendix | Keep four selectable stages under tab-economy. Require explicit receipt transfer and separate adoption. Split the base from the overlay even when a current filename is reused. |
| update-corporate-disclosures-registry | Keep generation and check under tab-review. Add the independently reconciled history. A new approved disclosure schedules a scoped refresh through its recorded continuation. |
| Standalone tools | Keep historic capture and backfill under explicit history grants. Use population reconstruction only against a compatible historical profile. Keep archive, layout, path, field-boundary and chart audits diagnostic. Leave completed canonical migration retired. Never reapply it during a routine verify. |

A regular source run proposes only admitted series members, attached events and evidence under their approved data roots. Economic and registry adoption may additionally change the named regenerable index. A book transition permits only its four role paths and release receipts. An overlay permits only the national path and composition receipt. Bulletin and site decisions occupy their own edition manifests. A delivery changes only its designated public broadcast or confidential transfer history. Public check receipts, approved exposure permissions and their outcome evidence have the dedicated journal paths. All public Git decisions use one expected-parent guard, reviewed exact path list and a skip-CI message. No workflow edit, arbitrary root or free-form destination is allowed.

**V05.** Stage a malicious extra path in an otherwise valid four-book proposal. The decide operation must reject it without moving main. Verify the proposed trigger set with a simulated data push, a private repository and a stale manual ref. None starts a privileged effect.
