# RESE-023. A free public explorer and an evidence-based Tabularius agent

**Evaluation date** 30 December 2026 · **Scope** Public data access, release monitoring, React, MCP, ReAct · **Status** Research proposal with local experiments

Start with a React application on GitHub Pages. Give each data selection a stable address, each displayed value a route to its source and each monitoring check with changes a single public issue of Tabularius. A browser can search and plot prepared data directly. Keep the optional Cloudflare Worker for remote tools and conversation. This lets a reader open a chart from a bulletin even when model capacity runs out. The first release needs neither a running database nor an inference account.

A local experiment exercised two publishers in one interface, including the path from an update to a regional series. A second experiment checked message sizes and tool execution with scripted choices. These results establish feasibility for the tested slices. Public deployment, model quality, Telegram delivery and end-to-end availability remain untested. This study proposes a product design. It leaves the corpus contract and operating services unchanged.

## Contents

1. **The smallest useful public product** follows a reader from a question to a verifiable number.
2. **One interface across publishers** defines the controls, chart rules and evidence view.
3. **Static publication from records and universe** explains what to build once and what to fetch on demand.
4. **Measurements on real series** reports browser tests, data sizes and the limits of the experiment.
5. **Hosting within free allowances** compares GitHub and Cloudflare and specifies a publication sequence.
6. **One bulletin per check** defines event identity, grouping, delivery, recovery and links.
7. **Tabularius as an agent** separates the React interface, MCP tools and a bounded ReAct loop.
8. **Inference without a paid plan** estimates capacity and gives fallbacks for several deployment modes.
9. **Delivery order and acceptance tests** identifies the first release and the decisions that can wait.
10. **External sources** maps each technical claim to the relevant specification or provider documentation.

## 1. The smallest useful public product

### 1.1. Give the reader an answer before asking for configuration

The opening screen should already show a useful series, its latest covered period, unit, source and recent bulletins. For the pilot, show outstanding loans to resident legal entities and individual entrepreneurs, all currency scopes combined as published by the Bank of Russia, Russian Federation. A single click changes the measure to overdue debt or issuance. A reader arriving from a link lands on that selection directly. A person looking for a new release enters through the adjacent Tabularius feed.

Consider the question “How much was issued for agriculture in October?” The catalog should show the exact published scope of agriculture, hunting and related services. Choosing the national row gives **123,273 million RUB for October 2026** in the tested edition. A click reveals the workbook dated 1 November, the total sheet and cell `S4`. The chart uses October. Displaying November as the month of lending would answer a different question. A comparable balance at 1 November has a point-in-time date. This is the reason to build a single selection and evidence component before expanding coverage.

### 1.2. Five surfaces share the same selection

| Code | Surface | What the reader can do |
|---|---|---|
| HOME | Home | Search, see a working chart immediately, read the last few checks with updates and open a recent selection kept on the device. |
| FIND | Catalog | Filter by publisher, subject, frequency, period covered, geography, unit, evidence type and availability of a working series. |
| VIEW | Indicator | Change dimensions and dates, toggle table and chart, inspect a point, export the selection or copy a link. |
| NEWS | Tabularius | Open one check, its individual changes, sources, recorded editions and any compatible charts. Browse older checks by year and month. |
| ASK | Optional assistant | Ask about this selection, see the meaning of a field, check a claim or open a returned view. The reader chooses whether to apply a proposed change. |

Prioritize a Russian-language interface with short display names. Show original labels on demand. Retain publisher names and exact identifiers even when a label is translated. On a narrow screen place the chart first, with a direct jump to updates. Give a bulletin link priority over the default chart. The permanent link, table and CSV cover most collaboration needs without accounts or server storage.

## 2. One interface across publishers

### 2.1. A series card and a small set of typed views

Use React with TypeScript and a Vite production build. React runs in the browser after the static files arrive. Node is a build dependency. A dedicated application server, server rendering and a permanent JS process are unnecessary for these interactions [S01–S02]. Keep the first plot as SVG, attach an accessible description, keyboard point selection and a full data table. Follow the useful FRED convention of placing units, frequency, source and notes near the series. W3C guidance motivates a detailed textual alternative to a chart [S03–S04].

| Code | Source family | Controls specific to this selection | Default view and guardrail |
|---|---|---|---|
| BAL | Bank of Russia debt | Balance or overdue balance, currency scope, industry, territory | Line by stock date. A published total is a separate choice. |
| FLOW | Bank of Russia issuance | Month, currency scope, industry, territory | Columns by covered month. Show the distinct reporting date. Disable the overdue switch. |
| SME | FNS SME register | Territory, legal status and size group, or the published total for that territory | Line by exact register date. Ask for a territory when leaving a national selection. |
| LEG | FNS Form 1-YUR | Published territorial level, field, legal kind, source epoch | Native row and field. Mark taxonomy changes and gaps. Keep reported national and district totals distinct from regional rows. |
| NET | Bank offices | Bank, territory, office kind, capture or official reference date | Sorted cross-section for one date, history for one bank. Distinguish bank-by-region captures from official territorial totals. |
| IFRS | Corporate reporting | Entity, consolidated perimeter, period type, statement, taxonomy and edition | Evidence table first. Show source passage and note. Plot only comparable observations. |
| DOC | Release without parsed observations | Publisher, issue, release type and available representations | Publication card with source links. Offer a chart when a verified mapping exists. |

The pilot covers BAL, FLOW and SME in part. The other rows describe extension tests. In particular, a legal entity and its parent group may share a brand. Require a selection of perimeter. A quarterly flow, a nine-month cumulative flow and a balance at quarter end remain separate.

### 2.2. What the interface must preserve

1. **Identity.** Each adapter declares valid dimensions, defaults, combinations and native codes. A search alias can find candidates. Retain a selected region across families only with a reviewed mapping valid for that edition. Show unresolved dimensions as choices.
2. **Time.** Keep coverage interval, reference date, reporting date, publication instant, observation time and ingestion time separately when known. A missing time stays unknown. Display the timezone for checks. A file name alone cannot establish the economic period.
3. **Value.** Keep exact source tokens, decimal scale, status, unit and original wording. Round only presentation. For a count of zero draw a zero. For missing, undisclosed, inapplicable or unknown preserve the individual reason and draw a gap. Distinguish a missing row in an extract from a publisher assertion. A broken download gets a retry state. Do not retain the last selection's number beneath new filters.
4. **Comparison.** Start with one series. Permit overlays only after checking coverage, measure, methodology, currency, unit, perimeter, frequency and temporal basis. Label known breaks and stop the line at gaps. Use separate panels for divergent scopes. For stocks avoid summing time points. For cumulative flows avoid summing overlapping periods.
5. **Evidence.** A selected point opens its publisher, edition, exact record, source label, sheet and cell or row and field, extraction version, hashes where available and any limits. A mutable publisher URL is a route to the publisher. A pinned object is evidence for an edition. A remote-only capture gets its retrieval description and verified record.
6. **Calculations.** Show reported, derived and adjusted values as distinct series. A difference requires two identified observations and a formula. A growth rate additionally needs a valid denominator and an explicit comparison period. An unreviewed bridge stays disabled. Never silently fill a missing base with zero.

A period switch initially means “last 12 observations”, “last 36 observations” or “all”. Use calendar wording only for confirmed contiguous monthly coverage. Give production charts a real time axis for irregular observations. Display the latest covered period alongside a separate “last checked” time to avoid presenting an old observation as current.

### 2.3. Reproducible links and exports

Use a project-relative base and fragment routing for the app. A refresh then asks a static host for a file that actually exists [S02]. A readable public link can use the following proposed shape.

```text
/tabularium/#/series/issuance-0104a?subject=0105a_region_001&metric=agriculture_hunting_services&currency=total&from=2026-01&to=2026-10&at=2026-10
/tabularium/updates/2026/12/<check-id>/
```

Provide two distinct actions. **Follow series** resolves the latest compatible edition. **Cite observation** adds the release ID, immutable data revision, field locator and an evidence link. Persist a versioned selection including the active table or chart. If an old block has expired, display the pinned evidence and explain why an interactive replay is unavailable. Never redirect a citation silently to the latest value. Generate actual HTML files for bulletins so a link opens without JavaScript and can carry its own title, summary and preview metadata.

Export exactly the visible filters in stable chronological order. Include original token, status, unit, scale, period bounds, reference and reporting dates, subject, metric, release, revision, locator and a provenance link. Provide plain JSON for round trips and a separate spreadsheet-safe CSV mode for untrusted text. Describe any escaping. Keep an unmodified representation accessible.

## 3. Static publication from records and universe

### 3.1. Materialize a small selection of useful queries

Use the compact lookup concept in [RESE-022](RESE-022_Tabularium-Records-Universe-and-MCP_2026-12-30.md). A single builder can consume the existing family-specific records now and a selected, versioned Parquet universe later. For the latter, run DuckDB during publication. The output is a reproducible view for readers and machines. It has no authority to alter input values.

```mermaid
flowchart TD
  R["Source-specific records"] --> B["Build and verify selections"]
  R --> U["Optional Parquet universe"]
  U --> B
  B --> C["Versioned catalog and blocks"]
  E["Committed changes"] --> D["One check bulletin"]
  D --> H["Static HTML and feed"]
  D --> T["Telegram summary"]
  C --> W["React explorer"]
  H --> W
  C --> Q["Read-only tool functions"]
  D --> Q
  Q --> M["Remote MCP"]
  Q --> A["Tabularius agent"]
  A --> L["Selection and evidence links"]
  L --> W
```

An adapter resolves native rows into a shared **view**. Full evidence stays with the relevant source. When both input routes exist, designate one authority per family and edition. Compare tokens, statuses, dimensions, dates, locators and row counts before switching. Publish any integrated or recalculated universe series under separate identifiers with methods and evidence edges.

| Code | Published object | Contents | Fetch policy |
|---|---|---|---|
| ROOT | `current.json` | Schema version, build ID, input revision, catalog digest, feed pointer and supported app versions | Small entry point. Resolve once per session and offer a refresh on change. |
| CAT | Catalog and dictionaries | IDs, display names, synonyms, units, coverage, valid dimensions, defaults and lookup routes | Load core names first. Load a large subject dictionary on family selection. |
| BLK | One metric and cut over a bounded period and subject set | Ordered dates and subject references, literal value arrays, explicit status exceptions and digest | Fetch only the requested block. Cache by content digest. |
| SRC | Edition metadata | Publisher link, edition keys, source revision, hashes, extraction mapping, label exceptions and locator rules | Retrieve on inspection or citation. A changed row layout requires a new mapping. |
| UPD | Recent checks and individual dossiers | Public event IDs, scope, counts, links, version and correction relationships | Fetch a short index first, then a single issue or month. Offer Atom using the same stable IDs. |

Use shared dictionaries for strings repeated across rows. Separate status metadata keeps two identical empty tokens with different meanings distinguishable. Numeric rendering may use a floating-point copy. Calculation and export use exact tokens and reviewed decimal rules. Prefer ordinary JSON for small lookups. Keep the first view independent of Range support, database initialization and on-demand parsing of large CSV files.

### 3.2. Search without a server

Begin with normalized matching of words, codes, abbreviations and curated synonyms in a small catalog. Normalize case, whitespace and common spelling variants in the index only. Rank exact codes and full names above partial matches. Display publisher, unit, period type and scope before selection. A search for debt should return a small list of balances, overdue balances and other distinct candidates. Text matches never establish economic equivalence.

If the dictionary grows, partition it by language and family and add a compact prefix index. Cache adjacent blocks only after a deliberate request. Avoid a file per cell or per bank-date pair. Start with a target of 50–250 KiB per common uncompressed block, then measure latency, parse time and memory. Split oversized blocks by time or stable subject group. Merge very small blocks used together. Track both bytes and file count.

DuckDB-Wasm can run SQL in the browser [S05]. Offer it later as a separately loaded advanced workspace if actual cross-sections require many block reads. Test remote byte ranges, content encoding, CORS, memory and mobile devices on the chosen host first. Retain the simple view. Neither a full universe download nor a public arbitrary-SQL endpoint belongs in the default path.

### 3.3. Publish a consistent edition

Build from a pinned, clean source revision. Verify uniqueness of observation keys and all checksums available for each input. Emit a manifest of data digests, adapter versions, coverage counts and unresolved issues. Check all object references locally. Deliver a complete static tree with immutable object names and a short-lived root pointer. Include the previous active release while space permits. Reuse unchanged objects. A deployment replaces its serving tree, so retained files must appear in the new artifact too.

A client reading a stale pointer should retry the manifest once on a missing object or failed digest. Switch editions as a unit. Show a recoverable error for an unavailable pinned selection. Preserve the last good site on build failure. Keep generated blocks in the publication artifact. The corpus stores the authoritative inputs, source-specific evidence and any separately approved durable public journal. This avoids accumulating the same projections in Git at every check.

## 4. Measurements on real series

### 4.1. What the local trial covered

The experiment used the [RESE-022 pilot](Tabularium-Records-MCP-Pilot.zip) and FNS SME records at revision `9972a5c`. The two official landing pages serve as reader-facing entry points [S06–S07]. The counts and numbers below are local measurements of the pinned extracts. They do not describe the publishers' live coverage.

| Code | Input | Verified scope |
|---|---|---|
| P01 | Full industry lookup pilot | 234 value blocks plus two indexes, 1,946,880 cells and 10,965,731 uncompressed bytes. |
| P02 | Explorer selection from P01 | Twelve digest-checked blocks. Total currency scope, three measures and four industry columns for 96 source positions including published aggregates. Debt and overdue debt cover 83 dates from January 2020 through November 2026. Issuance covers 94 months from January 2019 through October 2026. |
| P03 | FNS SME | 125 dated CSVs from 1 August 2016 through 10 December 2026, checked against event digests. Seven fields, 89 distinct territory codes and 10,814 actual territory-date rows. The rectangular display has 311 absent pairs. |
| P04 | Feed | Four example issues using public evidence for 10, 18, 23 and 25 December. The grouping is a reconstruction. Private Telegram history was outside the experiment. |

The browser offered 19 measure-and-category choices before geography. A value from a total sheet retained its exact cell. An early regional name in the workbook could be recovered even when the selection used a later display label. The FNS data have no published national row in this extract. The application asks for a region. A national sum would require a separate calculation and coverage review.

### 4.2. What crossed the network

The production build ran under the local project subpath `/tabularium/`. Measurements sum file sizes for the observed requests. The compressed column sums each file compressed individually using Python gzip. HTTP headers, real hosting compression, connection setup and browser caches are outside this calculation.

| Code | Payload | Files | Raw bytes | Estimated gzip bytes |
|---|---|---:|---:|---:|
| W01 | Initial HTML, JS, CSS, catalog, recent feed and one debt block | 6 | 365,070 | 110,255 |
| W02 | Complete browser trial, including all 19 data blocks | 24 | 1,516,635 | 480,415 |
| W03 | Standalone offline demonstration with embedded dependencies and data | 1 | 1,517,963 | Local file |

The first debt block alone occupied 72,871 bytes. Choosing another territory in that block reused the downloaded matrix. Ten thousand identical cold starts would represent about **3.65 GB** uncompressed before further interactions. This is a scenario for sizing. It excludes later queries, crawlers, downloads and other readers such as a remote MCP service. The 1.52 MB trial omits most source families. It cannot establish the size of the future universe.

### 4.3. What passed and what remains open

Local Chromium tests ran at 1,340 and 390 CSS pixels over HTTP, and at 390 pixels from a standalone file. Checks covered the initial national balance of 92,279,481 million RUB on 1 November 2026, the October issuance example, 94 table rows, a historical label, the six-file issue, a feed-to-SME transition, region selection and a missing observation. For territory `01`, the 125-row CSV kept the first and last tokens `16094` and `19296`. The selected series survived reload. Search, a simulated missing block, rejection of an unknown selection and page width were also checked. All generated evidence paths for the selected records and retained CBR workbooks resolved in the pinned tree. A separate read of the original November workbooks confirmed the national row, unit and raw values at total-sheet cells `B4` (balance) and `S4` (issuance).

This prototype uses an equal step per monthly edition, a line chart for all measures, a short fragment syntax and a simplified CSV. Each tested calendar has one edition per month, with varying exact dates. The production design adds flow columns, scalable catalogs, full status metadata, citation URLs, date-aware spacing, accessibility testing and validated cross-family comparisons. No time-to-interactive or device performance claim follows from a viewport test.

## 5. Hosting within free allowances

### 5.1. Choose the simplest independent reading path

For an informational public project, use the standard GitHub Pages project address with base `/tabularium/` and no purchased domain [S08]. Serve code, fonts if any, data, search indexes and feed from that origin. Keep optional agent calls behind a deliberate user action. A visitor can read even if the agent or a third-party CDN is unavailable.

| Code | Option | Free conditions and limits checked for this study | Decision |
|---|---|---|---|
| H01 | GitHub Pages with a custom build | Public repository on GitHub Free. Published site up to 1 GB, source repository recommended up to 1 GB, soft 100 GB/month transfer, 10-minute deployment timeout. The soft ten builds/hour restriction exempts custom Actions builds [S08–S09]. | First choice. Publish only verified outputs. Track repository size and Pages artifact size separately. |
| H02 | Cloudflare Pages | Static requests that avoid Functions are free and unlimited. Free plan includes 500 builds/month, 20,000 site files and 25 MiB per asset [S10–S11]. | Alternative when traffic justifies a move. Five builds a day for 31 days would use 155 builds before previews and retries. |
| H03 | Cloudflare Workers Static Assets | Static requests free and unlimited. Workers Free permits 20,000 files per version and 25 MiB per file. Script execution uses the dynamic allowance [S12–S13]. | Useful beside MCP if data access through Pages becomes a bottleneck. Route only the required dynamic paths through code. |
| H04 | Worker for MCP or chat | On Workers Free, 100,000 dynamic requests per day, 10 ms CPU per HTTP request and 128 MB per isolate. Inference has separate limits [S13, S24]. | Restrict requests and measure CPU in the actual deployment. A small static site has no dependency on this service. |

The unpacked corpus and the published site are different quantities. Do not copy the checkout to a web root. Enforce an allowlist of public outputs, retain notices, and review redistribution rights for each family. Link to evidence when duplication lacks a clear basis. GitHub restricts commercial hosting and commercial SaaS use of Pages [S09]. Reassess the choice before a commercial launch.

Cloudflare documents connectivity interruptions affecting users on Russian networks, including an observed limit of roughly 16 KB per connection in affected cases [S14]. That can break even a single script in this pilot. It does not establish failure on every network or prove that Pages is reachable everywhere. Test the actual project URL and assistant route separately from intended desktop, mobile and institutional networks. Supply a downloadable offline selection where appropriate. Avoid a mandatory Cloudflare script, challenge, font or API on the public reading path.

### 5.2. Build from the successful revision

1. **Configure once.** Select the GitHub Actions source for Pages. Keep production on the public default branch. Configure Vite's project base, local dependencies and a lockfile. No custom domain or distribution branch is required [S02, S15].
2. **Trigger intentionally.** Have the coordinator call the site build after the relevant commits are durable. For human edits use filtered paths or an explicit manual publication. An ordinary push made with `GITHUB_TOKEN` will generally fail to start another push workflow. Branch-based Pages builds have the same trap [S16–S17]. A reusable workflow or a dependent job avoids that dependency.
3. **Choose exactly one revision.** The triggering SHA can predate the checks' own commits. Fetch the committed revision explicitly and confirm ancestry of the selected inputs. Serialize deployments, recheck freshness and prevent an older run replacing a newer site. Skip publication when neither data nor public content changed. An acknowledgment alone has no effect on the site.
4. **Build with minimal access.** Use a standard hosted runner in the public repository. Read only the required files. Give the build read access to contents. Separate the deployment job with `pages: write`, `id-token: write` and the `github-pages` environment. Use the supported Pages configuration, artifact upload and deployment actions pinned to reviewed revisions [S15]. Keep credentials out of build output.
5. **Verify and release.** Validate links, block digests, the current pointer and the rendered detail page. After deployment, probe the expected release and bulletin identifiers before sending a site link. A failed publication retains the previous site. Preserve a deterministic rebuild path to the last good edition.

Standard GitHub-hosted compute for public repositories is free under the documented conditions. Larger runners and additional storage have different billing rules [S18]. Use the shortest practical artifact retention, bound caches and avoid accumulating archives. Keep private repository workflows outside this design. Start with warnings at 500 MB of published files, 50 GB/month of estimated transfer or 12,000 assets. These are engineering review points. Recheck provider terms and available usage data before enabling any paid capacity.

## 6. One bulletin per check

### 6.1. Define the unit of publication

The publication monitor has five intended daily slots at 04:00, 08:48, 13:36, 18:24 and 23:12 Moscow time. A normal scheduled run covers the XLSX watcher, FNS SME and FNS Form 1-YUR in sequence. The queue retains one active and at most one waiting run. Scheduling is best effort [S19]. Group by **actual logical check**, never just by day, time window or publisher. Independent office captures remain outside this group until a coordinator explicitly includes them.

The XLSX watcher tracks 41 Bank of Russia files and three Ministry of Finance attachments. It presently sends each change before advancing its stored checkpoint. The two FNS jobs commit observation files and publication events first and acknowledge individual sends later. This difference is crucial. A final step that merely concatenates logs would still allow the old senders to post and would lose information on failures.

Create one structured bulletin first. Use it for the homepage card, full HTML page, machine-readable feed, Telegram message and agent tools. Publish only approved facts about releases. Do not scrape a private conversation or expose chat identifiers, tokens, delivery receipts, raw exception traces or user questions. The existing last-seen hashes cannot reconstruct a complete message archive.

| Code | Event | What can be asserted | What stays unresolved |
|---|---|---|---|
| BYTE | Validated file digest changed | File contents changed since the previous successful checkpoint | Period, changed cells and economic significance until parsed and compared |
| NEW | FNS `PUBLISHED_NEW` with committed evidence | New captured release for a stated reference date | First public availability time unless supplied by the publisher |
| REV | FNS `PUBLISHED_UPDATED` | A previously captured release has a new verified representation | Reasons and affected indicators unless the comparison identifies them |
| DIFF | Validated field comparison | Specific keys, old and new values, statuses, editions and method | Causality or interpretation |
| OPS | Baseline, correction of an imported baseline, schema migration, dry run, test or `NOTIFIED` | Operational event retained in its own history | Excluded from the ordinary public news count |
| ERR | Unavailable source, validation failure or missing job | Coverage is partial or unknown | An unchanged source cannot be inferred |

### 6.2. Commit observations and changes before delivery

**Identity.** For a scheduled run, derive `check_id` from repository identity and `github.run_id`. Keep `run_attempt` as attempt metadata [S20]. For a manual run record its actual scope and an equivalent stable ID. A retry of a finalized check reuses the saved issue. A deliberate fresh scan gets a new identity. A failed, unfinished check can resume uncommitted parts under the same plan. If its observation window can no longer be reconstructed, close it as partial and open a fresh check.

**Durable input.** Declare expected producers at start. Each producer writes a small, sanitized result with its check ID, status and accepted event IDs alongside the successful checkpoint or evidence change. For unchanged scans use a transient success result. A missing result during recovery is unknown. A failed source never advances its checkpoint. Introduce a versioned observed checkpoint for the XLSX watcher at cutover. Its old checkpoint records a different delivery condition. Do not silently reinterpret that field.

**Deduplication.** Reuse the original FNS publication ID and verify its CSV digest. For files identify a transition by source ID, preceding checkpoint revision, old digest and new digest. This distinguishes a legitimate A → B → A → B sequence from a retry. Link later parsed data to the earlier file change only when the mapping is established. Use a single item with multiple evidence links for the same verified release in a check. Retain the distinct identities of its underlying files. Never merge by title or a similar date.

**Coordinator.** Collect committed receipts even after a producer failure. Resolve each committed result back to its revision. Build a deterministic, ordered set by publisher, family and release. Save the frozen public issue and a digest of its member IDs before attempting any delivery. A proposed public journal can retain one small record per nonempty check, segmented by year and month, with immutable detail IDs. Keep this publication separate from raw evidence and operational logs. Regenerate the short feed, Atom and pages from it. Leave unchanged scans quiet. Show a separate freshness warning for incomplete coverage. A failed-only run uses an operator alert and a coverage indicator, with no fabricated news.

A minimal public example for the SME release follows. The ID is illustrative. The event, timestamps and digest are from the capture. The publication timestamp remains unknown.

```json
{
  "schema": 1,
  "check_id": "example-20261210-sme",
  "scope": ["fns-sme"],
  "coverage": "illustrative",
  "items": [{
    "id": "fns-sme-0e179046f2444e2b8e",
    "kind": "new_release",
    "publisher": "FNS",
    "family": "sme",
    "observed_at": "2026-12-10T05:48:46Z",
    "published_at": null,
    "reference_date": "2026-12-10",
    "territory_rows": 89,
    "record_sha256": "f00c8a091290b0f6cd55ba3e8b3390279318f472fd5141eafd84bb2d9c6b4213",
    "source": "https://rmsp.nalog.ru/statistics.html",
    "selection": {"family": "sme", "field": "total", "subject": null}
  }]
}
```

In production also store the committed evidence revision, verified path or retrieval contract, event version, timestamps, producer coverage and unresolved errors by public category. Resolve legacy FNS paths only on read and validate hashes. Preserve the historical event journal. Link the public FNS statistics page to readers and retain the POST retrieval details in provenance.

### 6.3. Show the complete check in one place

A useful reconstruction from checkpoint `6a92448` is the following. Times reflect detection on 18 December 2026, around 19:29 Moscow time. The six changed resources were recorded together. This text illustrates a proposed presentation, without claiming that the original bot sent these words.

> **Tabularius · 18 December · 19:29 MSK**  
> **Bank of Russia · six files changed**  
> Monetary aggregates, central bank survey, balance sheet of other depository corporations, survey of other depository corporations, banking system survey and its annex.  
> File changes verified. Changes to individual observations have yet to be established.  
> **Open all six sources** · **View check**

In Telegram make each short title a publisher link. The primary button opens the full HTML issue and a secondary button opens the most relevant available selection or the evidence index. On the site, show three to five recent cards, one per check, with expandable groups and a chronological archive. Include individual links to the publisher, Tabularium evidence, and a view only when the series is available. Label an older chart with its actual data date if ingestion is pending. A byte change alone never earns a “values revised” badge.

**Message length.** Telegram permits 1–4,096 characters in `sendMessage` after entity parsing [S21]. Render from escaped data and approved HTTPS targets. Count the parsed text, budget for localized wording and validate markup and links separately. A local stress test used English registry titles, linked bullets, publisher headings and a short footer. Lengths use UTF-16 code units after stripping the generated tags and decoding entities. These are offline formatting tests.

| Code | Test input | Full text length | Result |
|---|---|---:|---|
| D01 | Six real changed files | 272 | Fits with individual source links. |
| D02 | All 44 monitored titles plus one example for each FNS stream | 1,785 | Fits. This synthetic case is neither a maximum nor an observed 46-item run. |
| D03 | 300 synthetic release labels | 15,126 | Grouped version uses 135 units. The complete issue retains all 300 entries. |

A second pass used trial Russian short labels, publisher groups, the check time, an explicit caution about revisions and a footer. The six-file version used **355** units and the synthetic 46-item version used **1,536**. Those labels still require editorial review. The calculation measures visible text only. It cannot certify Telegram acceptance or link quality.

Target 3,800 units internally. First remove explanations, then use approved short labels. If necessary show counts by group, flag partial coverage and include one link to the complete, frozen list. No silent omissions or automatic chain of messages. If every title must travel inside Telegram even for an oversized issue, an alternative is **one document message** with a short caption and the complete HTML or text attachment uploaded directly [S22]. Choose one representation per issue. Test the final Russian layout before cutover.

### 6.4. Recover safely without flooding Telegram

1. **One sender.** Run the coordinator in shadow mode over fixtures first. At cutover establish a boundary for already acknowledged events and account for outstanding ones. Disable per-file and per-FNS delivery together. A single sender owns each destination and check. Preserve the existing FNS event IDs and append compatible acknowledgments for covered events after confirmed delivery.
2. **One durable intent.** Save a private delivery record keyed by check and destination, with payload digest, member IDs, state, attempt, next retry and eventual message ID. A serialized writer or a small private SQLite-backed Durable Object can coordinate claims [S27]. No bot credentials, chat IDs or user content go into public Git. Public issue generation remains independent of this optional store.
3. **Link availability.** Probe the specific issue and edition before sending. If Pages lags, retry publication. After a declared timeout a verified, pinned, sanitized public issue on GitHub can serve as fallback, provided that artifact exists. Otherwise keep delivery pending. Never send a known broken URL.
4. **Failure handling.** A definite rejection can be retried after correction or the documented `retry_after` delay [S23]. A timeout after sending can mean acceptance. Record `delivery_unknown` and reconcile before resending. If the returned message ID is durable, finish missing acknowledgments without sending again. Telegram acceptance followed by a crash prevents an unconditional exactly-once guarantee.
5. **Corrections.** Reuse the published check ID, preserve a correction record and edit the existing post when supported [S23]. A genuinely new source revision belongs to its own observing check. A pending old issue stays attached to its original check. Merging it into today's updates misstates discovery time.

## 7. Tabularius as an agent

### 7.1. React, ReAct and MCP solve different problems

**React** renders the chart, controls, messages and tool results. The browser trial establishes that this part can run as static files. **ReAct** describes an approach in which a model selects actions, receives observations and chooses what to do next [S28]. An application controls permissions, execution, evidence and stopping. **MCP** lets other clients call the same tools remotely, for example over Streamable HTTP [S29]. Hosting MCP alone supplies no language model.

A full first agent can decide which dataset answers a question, change course after a tool result, ask for a missing dimension, verify a number and produce a chart link. Its capabilities can remain read-only. Keep editorial publishing, source ingestion, workflow dispatch and repository credentials outside the model's authority.

### 7.2. One set of typed read operations

Use a small implementation shared by the browser where feasible, the Worker and the MCP adapter. Local tools read a selected manifest and validated blocks. Expose the remote interface at a separate endpoint. A co-located agent calls the functions directly, avoiding repeated network calls to its own MCP server. Maintain contract tests against the remote version.

| Code | Proposed operation | Constrained result |
|---|---|---|
| T01 | `search_series(query, filters)` | At most ten candidates, each with a stable ID, original label, unit, period type and scope. |
| T02 | `describe_series(id, edition)` | Available dimensions, required choices, known gaps, native codes and valid combinations. |
| T03 | `get_series(selection, edition)` | Bounded observations with exact tokens, status, unit, dates and opaque observation IDs. Return a cursor or a view link for larger results. |
| T04 | `get_evidence(observation_id)` | Verified edition, record, publisher, locator, transformations and limitations. Resolve only known IDs. |
| T05 | `list_checks(filters)` and `get_check(id)` | Sanitized items, kind, scope, coverage, revision and relevant links. |
| T06 | `compare(left, right, method)` | Allowlisted calculation, inputs and formula, or a structured incompatibility. Enable after bridge tests. |
| T07 | `make_view(selection, edition)` | A validated shareable link and an optional chart configuration drawn from approved fields. |

Start with fixed actions such as “show the source”, “open the last update”, “show the previous period” and “export this selection”. These need no model. Send just the selected IDs, requested date, scope and relevant tool output to optional inference. Keep large numeric matrices, whole filings and repeated workbook text out of prompts. A request to explain changes can use the bulletin even when no underlying observations have arrived.

### 7.3. A bounded agent loop with observable outcomes

For a first experiment allow at most three model calls, four tool calls, two data blocks and one evidence lookup per simple answer. The evidence lookup counts towards the four tools. A final template can render verified observations without a fourth inference. Cap model input and output across the whole run, charge retries against the same budget, and give the caller a cancel action. Use typed responses so that an unavailable field, incompatible comparison, ambiguity and a network failure have distinct outcomes.

```text
pin the current edition and validate the user's selection
if the command has a deterministic handler, execute and render it
reserve capacity for this signed-in user's bounded request
while model, time and tool budgets remain
    ask for a typed action, clarification or answer with evidence IDs
    if clarification is needed, return choices and the active selection
    if an answer is proposed, verify every fact and resolve every citation
    reject unknown tools, unapproved arguments and repeated calls
    execute the permitted read against the pinned edition
    retain a compact result and an audit record of the tool call
return verified facts, an openable selection or a precise limitation
```

Construct factual answer fields from tool results. The deterministic renderer owns numbers, dates, status labels and links. If a proposed claim references an unknown observation or changes a unit, omit it and show the verified evidence. Show the reader which tools ran, what edition they used and which facts remain uncertain. Agent-generated narrative must visibly distinguish interpretation from source facts. Treat all downloaded text and stored documents as untrusted data. Disallow user-supplied network targets, arbitrary code execution, unrestricted SQL and outbound publication.

**Worked example.** For a question about October 2026 agricultural lending, locate the exact published industry and clarify the choice between debt and new loans if ambiguous. After the reader selects issuance, use the national row and the total currency cut. Fetch the source position, confirm October coverage and the 1 November reporting date, then return the number, unit and a link to that exact selection. A follow-up about a Bank of Russia file change checks the matching issue and reports whether a field difference was established. There is no basis to infer a revision from file bytes alone.

**Local control-flow test.** A scripted tool selector over the real pilot matrices recovered `123273` and `S4`. Six additional cases asked for clarification on an unavailable national SME row, preserved an absent territory-date pair, denied an attempted publish action, stopped a repeated action, rejected an unknown evidence ID and stopped at a reduced call limit. These seven checks exercise tool handling. They measure neither Russian language understanding nor autonomous model performance.

### 7.4. From a private assistant to a durable service

| Code | Mode | Runtime and consequence |
|---|---|---|
| A0 | Static explorer with commands | Browser only. No account, model, webhook or dynamic dependency for data access. |
| A1 | Existing assistant as MCP client | A compatible client supplies inference and dialogue. The public server answers bounded reads. Client usage remains subject to that client's terms. |
| A2 | Own private agent | A minimal Worker exposes authenticated chat or a Telegram webhook and calls Workers AI through a binding [S30]. Use allowlisted users, quotas and a private short-lived session. Start here for an independent Tabularius. |
| A3 | Durable tasks | Cloudflare Agents SDK documents a Pi harness for a tool loop that resumes with a Durable Object [S31]. Consider it for longer sessions, interruption recovery or scheduled work after measuring resource usage. |
| A4 | Personal subscriptions | Store a saved selection and trigger it from verified events. A deterministic matcher sends a grouped personal result only to an opted-in destination. Optional explanation runs once per public issue when useful. |

For a public site with a private assistant, initially offer a link into an approved chat or a compatible MCP client. An anonymous browser cannot protect a shared API token. If opening web chat later, authenticate on the server, enforce user and global quotas, validate allowed origins and restrict payload sizes. CORS alone provides no user identity.

The existing outbound bulletin needs no inbound Telegram webhook. For dialogue, use a separate test bot or a deliberately coordinated receiver. Verify the webhook secret header, restrict chat and user IDs, deduplicate `update_id` and acknowledge after durable acceptance. Reply only to the authorized requester. Store tokens as service secrets [S32–S33]. Never turn an inbound prompt into a public broadcast. Bound retention and allow session deletion. A private question stays out of the public issue journal.

## 8. Inference without a paid plan

### 8.1. Separate operating budgets

Cloudflare lists 10,000 Neurons per day for Workers AI on Workers Free. The allocation resets at 00:00 UTC, or 03:00 Moscow time. Above the free allocation an upgrade would be required. Some models require a paid billing method even for access. Use only a verified free-eligible model, keep the deployment on Free and disable paid fallback or prepaid routing [S24]. Recheck rates and eligibility at launch. Separate model rate limits also apply [S25].

Both example models below have documented tool-calling support, with differences in response shape [S26]. The comparison uses the pricing table available at evaluation time. It assumes **6,000 total input and 600 total output tokens across one completed question**, including repeated instructions, tool schemas, history and results over up to three model calls. This is a workload assumption. A tool call with a large table could exceed it on its own.

```text
cost_per_question = (input_tokens * input_rate + output_tokens * output_rate) / 1,000,000
daily_questions = floor(available_neurons / cost_per_question)
```

| Code | Workers AI model | Input / output Neurons per million tokens | Neurons per question | At 10,000/day | At 8,000/day |
|---|---|---:|---:|---:|---:|
| M01 | `@cf/google/gemma-4-26b-a4b-it` | 9,091 / 27,273 | 70.9098 | 141 | 112 |
| M02 | `@cf/ibm-granite/granite-4.0-h-micro` | 1,542 / 10,158 | 15.3468 | 651 | 521 |

Use 8,000 as an internal daily ceiling to leave a 20% reserve. Doubling both token volumes reduces those figures to 56 and 260. At 20 questions per day the base scenario consumes approximately 1,418 Neurons for M01 or 307 for M02. No other account use, additional billable tokens, errors or retries are included. These arithmetic limits give a plausible private pilot. They cannot promise service to an unrestricted public audience.

Evaluate both models on identical Russian-language questions. Begin with 20 invited questions a day in total and increase only after observing cost and answer quality. Use per-user limits and reserve the maximum allowed next step atomically before inference. Reconcile against actual use. Rate-limit concurrent requests and stop on unexpected metering. Fail closed if budget storage is unavailable. The same account can serve several projects, so an application counter is an additional safeguard.

The Free Worker CPU budget is a separate constraint. Measure parsing, schema validation, tool dispatch, digest checks and rendering on a deployed Worker. For large inputs, verify at build time and serve prevalidated, bounded summaries. If a multi-step request exceeds the allowance, keep the agent in a compatible external client or move the interactive loop to a local application. Keep server authorization and budget enforcement on every hosted inference call. Durable Objects have separate compute, storage and request limits. The free backend uses SQLite [S27]. A durable agent example does not guarantee a free production deployment.

### 8.2. Alternatives and degraded operation

| Code | Route | Strength | Practical limitation |
|---|---|---|---|
| F01 | Static commands, search and templates | Zero model calls for charts, downloads, source verification and routine bulletins. | Supports defined tasks only. |
| F02 | MCP client with an existing model | Minimal hosted code and access to client-managed reasoning. | The client must support the connection. Inference allowances depend on its own plan. |
| F03 | Workers AI with a private Worker | Available independently of a personal computer within verified free limits. | Account quotas, service connectivity, model quality and CPU need validation. |
| F04 | Local Ollama tool loop | Tool-calling support on a local machine [S34]. Read the same blocks locally or via MCP. | Hardware, electricity, model licensing and uptime. Keep the local model endpoint private. |
| F05 | Opt-in WebLLM browser mode | Can run a supported model using WebGPU [S35]. No central inference quota. | Initial model download, device memory, supported browsers and an open tab. Unsuitable as the unattended Telegram service. |

**Degraded mode is a product feature.** On quota exhaustion, return a concise status and the matching series or source links. Show when the allocation normally resets. Keep the last selected chart, catalog, CSV and public bulletin working. Do not retry inference in a loop or silently switch to a paid endpoint. If the network cannot reach the Worker, the user should still get the static command menu. If Pages itself is unreachable, a downloaded snapshot can still answer covered questions and must show its edition date.

### 8.3. Where agency adds value first

Prioritize follow-ups that require several decisions. “Which releases changed since my last visit, and which of them already have a series?” joins the public check journal to the verified catalog. “Show SME dynamics for the same territory” tests whether a crosswalk exists. “Did the Bank of Russia revise the last value?” requires an edition comparison or a clear statement of insufficient evidence. Each response can open a view and disclose its inputs.

Routine checks should use **zero inference calls**. A deterministic renderer can produce the same count and hyperlinks every time. Later, a single optional editorial pass may write a short lead for an already validated bulletin. The system must verify all cited facts, preserve the complete membership list and fall back to the deterministic text on any discrepancy. Never delay publication while waiting for the model. The same approved lead can be reused on the site and in Telegram.

## 9. Delivery order and acceptance tests

### 9.1. Build vertical slices in the order readers benefit

| Code | Deliverable | Exit condition |
|---|---|---|
| R1 | React explorer on the public project subpath with two CBR families and FNS SME | Direct links reload, search and filters work on phone and desktop, exact values and gaps survive export, evidence resolves, no backend calls are necessary. |
| R2 | Shadow bulletin builder and static recent feed | Replay six changes, simultaneous publishers, no changes, one failed producer, a rerun and an oversized issue. Counts and member IDs reconcile. Old senders still own live delivery during shadow testing. |
| R3 | Single coordinated Telegram sender | Test in an authorized destination before cutover. Verify durable membership, delivery reconciliation, retries, corrections and complete links. Disable independent sends at the boundary. |
| R4 | Shared tools, MCP and a private agent | Check parity of values, units, periods, statuses and links for identical selections across all clients. Demonstrate fallback on budget exhaustion and network failure. |
| R5 | Bank offices, 1-YUR and selected IFRS facts | Pass adapter-specific date, perimeter, hierarchy and methodology tests. Retain the same user controls wherever the meaning permits. |
| R6 | Optional universe and longer-running agent | Migrate one family only after verified equivalence or explicit disclosure of transformations. Add durable sessions only for an observed need. |

### 9.2. Hold the model to the same evidence standard as the interface

Prepare a small evaluation set before opening access. Use at least 40 fixed Russian questions spanning direct lookup, ambiguous measures, unavailable totals, mixed stock and flow dates, similarly named entities, missingness, revisions, historical names, hostile text in documents and budget failure. Save the expected selection, allowed action, evidence IDs and permitted answer type. Compare both models on the same release. Record validated answers, appropriate clarifications, unsupported assertions, latency, tool count, CPU and consumed Neurons.

Block release on any invented value, invalid citation, unauthorized action or substitution of a missing observation with zero in that set. Score useful completion separately so a model cannot pass by declining every request. Test the production host from intended networks. Repeat on model, schema and adapter changes. Maintain a switch that disables conversational inference without redeploying or disabling data access.

**Recommended first commitment.** Publish the two-publisher explorer and a public issue page from a frozen selection. Then consolidate the senders. With those pieces working, the agent already has the three things it needs most — stable identifiers, reliable tools and links that let a person check its work.

## 10. External sources

Provider conditions were evaluated for the free-plan decision on 30 December 2026. Recheck them when enabling a service. Product targets and experimental results are identified separately above.

| Code | Source | Claim supported |
|---|---|---|
| S01 | [React](https://react.dev/learn/build-a-react-app-from-scratch) | A client application can start with a build tool such as Vite. |
| S02 | [Vite static deployment](https://vite.dev/guide/static-deploy.html) | Build output and the base path for a GitHub project site. |
| S03 | [FRED sample series](https://fred.stlouisfed.org/series/GDPC1) | An example of series-level frequency, units, source and explanatory notes. |
| S04 | [W3C complex images](https://www.w3.org/WAI/tutorials/images/complex/) | An accessible chart needs an equivalent account of its information. |
| S05 | [DuckDB-Wasm](https://duckdb.org/docs/2.0/clients/wasm/overview) | Browser SQL, Parquet access and client memory constraints. |
| S06 | [Bank of Russia statistics](https://www.cbr.ru/statistics/bank_sector/sors/) | Publisher entry point for lending tables and coverage descriptions. |
| S07 | [FNS SME statistics](https://rmsp.nalog.ru/statistics.html) | Reader-facing register statistics and date selection. |
| S08 | [GitHub Pages overview](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) | Public repository eligibility and project-site URL convention. |
| S09 | [Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) | Published size, repository recommendation, bandwidth, timeout, build exception and usage restrictions. |
| S10 | [Cloudflare Pages limits](https://developers.cloudflare.com/pages/platform/limits/) | Build counts, assets per site and maximum asset size. |
| S11 | [Pages Functions pricing](https://developers.cloudflare.com/pages/functions/pricing/) | Static delivery and the separate dynamic quota. |
| S12 | [Workers Static Assets](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/) | Static request treatment and the effect of running code before asset delivery. |
| S13 | [Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | Free request, CPU, memory, file count and file size constraints. |
| S14 | [Cloudflare connectivity notice](https://developers.cloudflare.com/support/troubleshooting/general-troubleshooting/service-disruption/) | Observed transfer disruption affecting visitors on Russian networks. |
| S15 | [Custom Pages workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) | Build artifact, deployment permissions and environment. |
| S16 | [Publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) | Behavior of branch-based Pages publication after token-generated commits. |
| S17 | [Workflow triggers](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow) | Restrictions on downstream workflow runs triggered by the repository token. |
| S18 | [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) | Standard public hosted runners, larger runners and storage accounting. |
| S19 | [Actions schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) | Scheduled workflows may be delayed or dropped. |
| S20 | [Actions contexts](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts) | Run identity survives a rerun while the attempt number changes. |
| S21 | [Telegram sendMessage](https://core.telegram.org/bots/api#sendmessage) | Text length after entity parsing, formatting, reply markup and successful response. |
| S22 | [Telegram sendDocument](https://core.telegram.org/bots/api#senddocument) | One uploaded document can carry a separate caption. |
| S23 | [Telegram editMessageText](https://core.telegram.org/bots/api#editmessagetext) | Editing an existing post and [ResponseParameters](https://core.telegram.org/bots/api#responseparameters) for retry delays. |
| S24 | [Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/) | Daily allocation, reset, paid-only requirements and per-model Neuron rates used in the arithmetic. |
| S25 | [Workers AI limits](https://developers.cloudflare.com/workers-ai/platform/limits/) | Task and model request-rate limits apply alongside daily consumption. |
| S26 | [Workers AI function calling](https://developers.cloudflare.com/workers-ai/features/function-calling/) | Gemma and Granite tool support and response shapes. |
| S27 | [Durable Objects pricing](https://developers.cloudflare.com/durable-objects/platform/pricing/) | SQLite on Free and separate request, compute and storage quotas. |
| S28 | [Yao et al., ReAct](https://arxiv.org/abs/2210.03629) | Research basis for interleaving model decisions, actions and observations. |
| S29 | [MCP transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) | Remote tool connections over Streamable HTTP. |
| S30 | [Workers AI bindings](https://developers.cloudflare.com/workers-ai/configuration/bindings/) | Inference from a Worker using a configured binding. |
| S31 | [Cloudflare Agents](https://developers.cloudflare.com/agents/) | Pi harness, durable execution and recovery of a tool loop. |
| S32 | [Telegram webhooks](https://core.telegram.org/bots/api#setwebhook) | Secret-token header and [update identity](https://core.telegram.org/bots/api#update) for deduplication. |
| S33 | [Workers secrets](https://developers.cloudflare.com/workers/configuration/secrets/) | Service-secret storage for deployed Workers. |
| S34 | [Ollama tool calling](https://docs.ollama.com/capabilities/tool-calling) | Client execution and a local multi-turn tool loop. |
| S35 | [WebLLM](https://webllm.mlc.ai/) | Browser model execution with WebGPU. |
