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

**R01.** The target coordinator uses a saved agreement, calendar revision, day boundary, expected members, allowed scope and exact worker profile. The durable ledger outside Git records assignment, UTC due instant, civil position, applicable agreement revision, work kind, generation, check, source, status, last good receipt and safe continuation. Unique key is assignment, calendar revision, due instant and member. Manual new intent receives a separate key. A repeat with the original ID is an inquiry or resumption. A changed input under an old key conflicts.

Each tick on the default branch enumerates due instants since the last reconciled horizon through now, inclusive. Use the actual trigger schedule to select the applicable clocks. First installation starts at the approved start only. Reconcile all outstanding positions against existing receipts. Advance the enumerated horizon in the same transaction as inserts, never from the latest success alone. Take oldest first, at most 31 due windows per activation, keep the rest visible. A late observation binds its actual time. A missed daily capture with no historical evidence becomes an explicit unobserved day. Do not fetch today's page as yesterday's. A later authorised listing may recover a separate historical monthly issue.

Start a check with the complete expected roster. Join worker receipts by check, position, input manifest and attempt. Save failures, unchanged and baseline outcomes as well as successes. After a deadline close coverage explicitly, retaining unresolved items for review. Only adopted receipts may become inputs to downstream public work. **Check** opens the latest due scope or a new explicit inquiry. **Review changes** compares its saved output with the last accepted version. **Release** names the candidate and decision. A report instruction and continuing collection review have distinct saved modes.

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
| tab-release, release | Manual action inspect by default, adopt, correct, withdraw or bulletin. Required proposal or closed check ID. Grant defaults absent. At 07, 27 and 47 minutes past each hour inspect ready work under existing mandates. | inspect 10, compose 15 for a bulletin or verify 15 for another proposal, protected decide 10, reconcile 5. Inspect ends after validation. Decide requires exactly the selected successful branch plus approval. Reconcile an armed attempt even on a failed job. Preserve the journal witness. |
| tab-pages, pages | Manual edition required, expose false by default. Explicit true needs an exposure decision. | prepare 5, build 20, validate 10, upload 5, protected deploy 8, probe 5. End at validate for preview. Deploy needs successful upload, valid exact build manifest and fresh head. Probe actual result after any attempted deployment. |
| tab-send, delivery | Manual mode status by default or deliver. Intent ID required. At minutes 13 and 43 UTC inspect due approved deliveries only. | inspect 5, protected send 8 when explicitly eligible, reconcile 5 after any attempted send. Take at most 50 recipients per activation, leave remaining intents durable. Status cannot arm. |
| tab-verify, verify | Manual suite offline by default, archive, probe or model. Family all by default. At 04:23 UTC check offline archive integrity and gaps. | plan 5, validate 20 or authorised probe 12, report 5. No effect beyond diagnostic results. Probe requires explicit network approval. Model means isolated fixtures, with no paid call. |

All groups are repository-wide names prefixed with tabularium-. Use one running and one pending per group, cancel-in-progress false. A displaced pending trigger is not a durable queue entry. Compare all missing windows on the next reconciliation. Separate groups can collide. Every public change still goes through the same guarded writer. At most four parallel workers per matrix, 32 workers per batch. Partition larger plans without resetting the roster. Give the check its own deadline at the end of the declared job budgets plus ten minutes, record timeouts and exclude unconfirmed effects.

The coordinator records each continuation as (parent receipt, next operation, accepted cut, scope, generation). A protected dispatcher can request a workflow run with Actions write for that request only. Its control identity is distinct from a runner token. A refusal leaves a visible pending position for manual activation. Check requested run history after a lost reply. Even if two dispatch events arrive, the durable claim admits at most one active worker per generation. No continuation can depend on itself. Reject cycles by comparing the operation and receipt against its ancestry.

The default attended sequence is observe, review changes, adopt, refresh registry or compute from the adopted manifest, review product, adopt product, expose, inspect, deliver if separately authorised. A closed watch check can independently feed bulletin preparation after source outcomes have been reconciled. A new approved disclosure feeds catalogue refresh and next review. An economic original may feed records, then books and optionally the appendix through separate decisions. A release must never resubmit itself. Timer runs query all overdue entries of their own class. For each job class take at most 31 due windows and process only work fitting the remaining deadline. Requeue a never-started unit with its original identity. If the check deadline has passed, record late status separately and submit any resulting amendment for review.

**V02.** For records choose rebuild with a stale accepted input. Observe refusal before extract. Run an appendix and registry change against the same parent. The release guard admits one and requires a fresh decision for the other. Cancelling after upload cannot imply that the site changed.

## 3. Limit each execution environment

**R03.** The target runner profile is Ubuntu 24.04 x64 with Python 3.12. Bind the exact interpreter patch, OS image inventory, locale, system timezone UTC and timezone database in each approved runtime lock. Reject a drifted dependency before input access. Family calendars explicitly select Europe/Moscow where applicable. Use an isolated interpreter, UTF-8, no user site or persistent credentials. Package locks include all transitive artifacts and checksums. No installer is allowed to resolve changing versions on a production run.

| Job class | Rights, runtime and credential boundary |
| --- | --- |
| Ordinary plan, inspect, collect, watch, tax, office, review, verify, extract, build, composition and report | Git contents read only. No write secret. Pin checkout 7.0.1 and setup-python by reviewed commit. Transfer only verified run artifacts through the Actions artifact facility. Allow public network only on declared acquisition, dependency preparation or probe. No credentials in untrusted parsers. |
| Ledger-connected plan, join, inspect and reconcile | The trusted wrapper alone authenticates to the restricted operator by a job-limited ledger grant. A plan can reserve positions, a join can deposit proposals, an inspect can read, a reconciliation can report an observation. No Git write. Without the operator permit offline preview only. |
| Protected decide | Contents read on the runner. Only the external protected operator has repository contents write for the exact decision, with its own repository grant. The workflow conveys the decision reference through a release-scoped credential. No user-controlled script executes there. |
| Pages prepare, upload, deploy and probe | Prepare reads existing settings, never enables Pages. Upload receives only validated public bytes. Deploy alone has pages write and id-token write in github-pages, with a protected environment decision. Probe has public read and a status-only ledger grant. |
| Protected send | No repository write. Obtain only the approved channel destination and bot credential for this armed intent. No other material can consume the channel secret. A status job gets no send credential. |

Use prequalified, immutable action commits and a hash-verified offline runtime set. The runner lock must identify checkout, interpreter setup, general artifact upload and download by exact commit, with the validated runtime, integrity and retention policy for the whole combination. Select a tested environment before use. For economic work include the method-specific locks and archive decoders. The book profile includes XlsxWriter 3.2.5 and openpyxl 3.1.5. Fiscal and table support includes an exact pandas and NumPy pair in the card. Tax decoding includes xlrd 2.0.2. The overlay binds et-xmlfile 2.0.0. Validation uses Go 1.25 and actionlint 1.7.12. No current lock implies universal eligibility.

For Pages use Node 24, React 19, TypeScript 5 and Vite 7 with exact compatible patch versions and transitives fixed by an admitted immutable build lock. Pin setup-node 7.2.0, configure-pages 6.0.0, upload-pages-artifact 5.0.1 and deploy-pages 5.0.1 by reviewed commit. Missing or incompatible pins block the job. Limit scratch to 6 GiB per runner, 4 GiB working memory and ordinary worker transfer to 500 MiB per artifact. Split at complete member boundaries or refuse before promotion. Temporary bundles last one day. Copy necessary checks and receipts into durable custody before reporting success. Expiry never removes a release promise.

The restricted operator accepts authenticated submissions only from an approved principal bound to repository, protected workflow identity, event SHA, job, run, attempt and audience. Verify a short-lived, single-purpose credential at the operator. Require a request nonce and reject replay with changed bytes. For an identical request read status. Put a ledger wrapper in its own trusted execution step or isolated job with no parser subprocess, retained workspace, downloaded executable or exposed credentials. Treat all worker receipts as data. Use a protected environment for each credentialed effect. No privileged runner consumes a mutable job definition from an unreviewed revision. If the platform cannot enforce that separation, require attended handoff or hold the effect.

**V03.** Give a converter a response containing a credential request. Its environment contains no release, ledger or channel secret. A changed runtime lock fails before conversion. An unavailable operator leaves a candidate only. Inspect the explicit grant on the protected job rather than assuming a workflow-wide permission.

## 4. Pass a bounded script request

**R04.** Use one proposed Python command contract, shown as `python -I -m tabularium_jobs run --request in.json --result out.json` in a qualified installed environment. Arguments after the fixed verb are relative regular file names under the isolated run root. Reject traversal, links, extra switches and environment-supplied commands. No raw publisher text in the shell. Script names here denote operations inside the contract. The following is a complete preview request referencing immutable registered objects. Resolve these references in the runner's trusted input bundle. A missing reference fails before work.

```json
{"v":1,"run":"run8","attempt":"try1","op":"records","scope":"econ","input":"originalSet8","card":"statistics8","grant":"preview8","args":{"family":"national","mode":"update","worker":1}}
```

```json
{"v":1,"run":"run8","attempt":"try1","op":"records","state":"ok","accepted":["rows8"],"held":[],"manifest":"receipt8","diagnostic":"log8","effect":"none"}
```

Common order is schema and operation allowlist, trusted caller, exact assignment, input revision and digest, time and resource limits, method and grant, family validation, transformation, independent checks and result staging. Write a new immutable temporary bundle, verify all lengths, fields, coverage and paths, then atomically replace the local result descriptor. A receipt names the check, input and candidate roots, worker, card, output inventory, counts, limits and failure list. Never publish from the staging directory. The trusted wrapper reconciles the receipt with the durable ledger. The following examples supply args in the same envelope. Distinct listed operations select exactly one family contract.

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
| status, deliver, tab-send | `{"intent":"send5"}`. Only deliver can arm an approved intent. | Receipt or unknown. A timeout does not authorise resend. |
| validate, tab-verify | `{"suite":"offline","family":"all"}`. Reject probe without separate approval. | Diagnostic with covered routes. Invalid schema must fail. |
| reconcile, protected operator | `{"effect":"ex5"}`. Query the actual key and destination. | Applied, absent with proof, conflicting or unknown. No repeat side effect. |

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

A regular source run proposes only admitted series members, attached events and evidence under their approved data roots. Economic and registry adoption may additionally change the named regenerable index. A book transition permits only its four role paths and release receipts. An overlay permits only the national path and composition receipt. Bulletin and site decisions occupy their own edition manifests. A delivery changes only restricted delivery state. All public Git decisions use one expected-parent guard, reviewed exact path list and a skip-CI message. No workflow edit, arbitrary root or free-form destination is allowed.

**V05.** Stage a malicious extra path in an otherwise valid four-book proposal. The decide operation must reject it without moving main. Verify the proposed trigger set with a simulated data push, a private repository and a stale manual ref. None starts a privileged effect.
