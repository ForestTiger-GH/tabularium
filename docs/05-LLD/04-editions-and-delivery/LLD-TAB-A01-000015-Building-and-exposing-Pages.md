# Build and verify a static Pages edition

Publish a finite set of independently readable files from an accepted revision. A static client can answer bounded questions without a server or a model. Build-time access to the corpus is broader than anything the public artifact is allowed to expose.

LLD-TAB-A01-000015 · Target design. [Direct dependencies](01-dependencies.md#l15).

## Contents

1. **Select the public material.** Build a checked root and bounded immutable blocks.
2. **Budget the edition.** Separate an estimate from the release gate.
3. **Observe the live result.** Prevent mixed generations and resolve rollback.

## 1. Select the public material

**R01.** Use a Vite production build at project base `/tabularium/` and a typed TypeScript client. Generate the useful starting HTML and a plain catalogue and issue fallback before mounting React. React owns linked filters, keyboard selection and the chart after activation. A plain generated site alone cannot support all those interactions without custom state handling. An always-on renderer adds a service dependency for no required read. No runtime Node, database or inference is hosted by Pages. Validate incoming JSON at runtime even when compiled types agree.

Start in an empty output directory. Take the approved manifest, public catalogue, dictionaries, small series blocks, evidence summaries, allowed downloads and bulletin history at the same cut. Verify rights, field allowlist, role, stable ID, order and digest for every file. Exclude source checkout, docs sources, build inputs, maps containing private paths, raw archives, operational diagnostics, restricted originals, internal journals, credentials, personal drafts, tool binaries and the full Universe. Keep large files in their approved immutable release or corpus location. Offer digest, size, scope, limitations and a separate verified download. A missing external file cannot be silently replaced by latest.

| Public path relative to the project | Contents |
| --- | --- |
| index.html, assets with immutable names | A dated selection or explicit gap, accessible HTML, styles, scripts and compatible schema versions. |
| current.json | Edition ID, manifest location, SHA-256, issue time, client range and last verified status time. Resolve once per refresh. |
| e/{edition}/manifest.json | Immutable contract, previous reference, status policy, ordered block directory and expected counts. |
| b/{digest}.json | Content-addressed UTF-8 catalogue, dictionary, series, evidence and issue pages. Sharing bytes never shares an event. |
| history/{edition}.json | Historical root digest and permitted recovery or restriction route for an edition outside the hot set. |
| plain/{edition}/ | Static pages with ordinary links for the headline, evidence and bulletin, including a no-script path. |

Logical manifest example. The h keys below denote full verified lowercase 64-digit hex digests in materialised data. Reject symbolic digests in a build.

```json
{"v":1,"edition":"e3","parent":"e2","client":[1,1],"issued":"2026-12-31T12:15:00Z","catalog":[["a","m","h1"],["m","~","h2"]],"dictionary":"h3","series":[["off1810","2026-12","2027-01","h4",31]],"evidence":"h5","checks":"h6","previousStatus":"h7"}
```

All ranges are half-open in binary key order over the declared key domain. The example catalogue uses lowercase initial routing keys. For bilingual lookup build an additional normalised token directory with explicit entries for every other initial, including codes and Russian keys. Read the directory before searching. Split series by month range or explicit secondary row key if a block would exceed 128 KiB raw. Cap catalogue leaves at 100 candidates and 128 KiB. Route directories recursively at the same limit, at most four levels. Reject overlap, unaddressed keys, missing child or an unsplittable required control record. Retain full notes as separately checked detail.

For an approved large disclosure generate a bounded evidence descriptor in the projection. Bind edition, observation, original field digest, permitted detail digest, length, encoding, redaction status, locator and count of parts. An exact whole-field claim requires identity of the two digests and complete permission. If only a subset is permitted, give it its own labelled reference and never expose a restricted source hash. For each permitted detail of up to 8 MiB split its exact UTF-8 bytes at successive offsets of 65,536 bytes, padding nothing. Store each part as a base64 string in a content-addressed JSON object with ordinal, offset, raw length and SHA-256 of raw bytes. Verify the digest of the wire object as well. A descriptor holds the ordered part digests, at most 128. Each wire object is below 128 KiB. Rejoin bytes before decoding any divided character, compare the complete digest and then parse. Do not interpret one fragment as a complete field.

A larger or restricted detail can use only a separately admitted immutable download or the explicit unavailable tier. If required for the selected evidence level and neither is possible, hold that selection. Exclude its unsupported claim from a separately approved smaller site. Never degrade the claim inside an existing approved selection. A short catalogue item can still name the limitation. Reuse detail blocks by digest only under the current permissions. Protect the cold path by fetching no detail parts until requested.

**V01.** Request off1810 in December. Select h4 and compare its edition binding, length, digest, member identity and 31 expected positions including gaps. Remove a dictionary or include an unapproved source file. Reject the entire build before upload.

## 2. Budget the edition

**R02.** Use a 700 MB raw site cap, single regular-file tar below 900 MB and deployment objective eight minutes for the December 2026 profile. Keep the source repository and the published site separate. A 1 GB published ceiling and ten-minute deployment cutoff still apply even where the upload carrier permits more. Never use a linked file to meet a budget. Limit a cold useful result to twelve requests and 400 kB raw, including styles and scripts. Measure bytes over the actual emitted file set and request chain, then repeat with the cache disabled.

A planning example with 4,000 series of 240 points, 398 additional office blocks, 2,000 issues, a current edition and three older ones sharing most blocks can fit near 111 MB raw before full presentation and evidence overhead. Reserve another 150 MB for references, accessible pages and indexes. This is a capacity estimate. Unique long notes or dense repeated history can exceed it. Keep current and three verified previous roots hot when they fit. Move older contracted editions to separately verified archival packages with durable pointers before removing hot blocks. If a promise cannot be met, stop the promotion.

At 100,000 visits each transferring 0.4 MB initially plus 0.25 MB detail, allow 65 GB per month before retries and downloads. A further 25 percent brings it to 81.25 GB. Track against the 100 GB monthly soft threshold. At a forecast above 80 GB reduce prefetch and optional payload, check hosting headroom and preserve explicit download choices. Never assume a paid upgrade. Keep builds within 20 minutes and measure deployment separately. If a host constraint changes, qualify the profile again.

**V02.** Count unique files across history including retained old shell assets. Four disjoint 200 MB slices fail the raw cap. A 9-minute deployment exceeds the local objective even if the host accepts it. Report actual visibility and investigate before another attempt.

## 3. Observe the live result

**R03.** The build job checks all links, hashes, schemas, case-folded paths, symlink absence, budgets and supported saved URLs in isolation. Transfer the one tar in gzip with its run, commit and exact inventory. The deploy job requires the build, the protected Pages environment, current approved parent, valid authority and exclusive exposure intent. Only the deploy job has Pages and identity-token write permissions. The deploy invocation binds the artifact ID and digest, approved workflow and content revision, environment, manifest, site and generation. Its journal step reserves the public exposure once against the unchanged approved parent. Verify the only new path is the authorisation for precisely this build. The reservation does not become a new content edition or trigger a rebuild. A superseded build is a no-op before arming. After arming resolve any outstanding host attempt before rollback or replacement.

Require a verified deployment client that issues at most one create request for the reservation. Disable automatic submission retries or withhold deployment if that behaviour is unverified. Keep the returned deployment ID and status route. Poll for status only, within the job budget. A lost reply with no resolvable host witness holds the reservation. A visible old page alone cannot rule out a late change. If the artifact expired before any attempt, generate and verify a new candidate from the retained authorised inputs.

Fetch the observed root independently with revalidation, verify the manifest, check every declared address against the artifact, and probe the served shell, first answer, bulletin links and changed detail blocks. Report the specific tested scope. A full delivery claim requires verification of all promised served members. Missing material leaves partial or unknown exposure and holds dependent notifications. A successful old response is not a successful promotion. If a later revision wins while deployment is in flight, record actual exposure separately from the desired head and schedule only a newly authorised successor.

At read time revalidate the mutable pointer for each new question. A fixed link selects its immutable root and current access status separately. Cache by schema, edition, role and digest. Verify bytes on use. A client outside the supported range offers a compatible plain page or verified archive. On missing or corrupt block retry once without cache against the identical digest. If still unavailable, report the exact gap. Preserve only a separately labelled prior view. Rollback re-exposes a verified authorised earlier bundle by a new decision, including the latest restriction status. It never rewrites an earlier root.

**V03.** Serve a new pointer while one block is old. Reject that block even if the ID exists. Kill deployment after upload. Inspect the host before declaring success. A former fixed URL opens its supported edition or an explicit archival or unavailable result, never a substituted current value.
