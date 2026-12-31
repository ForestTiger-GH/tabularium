# Read the same answer from a page, a notebook or a tool

The read kernel opens one verified public edition or a retained package. Its local operations are the common boundary for Explorer, Python and Tabularius. A portable answer carries enough context to identify its source, reproduce a permitted calculation and tell the reader when a stronger check is impossible.

LLD-TAB-A01-000016 · Target design. [Direct dependencies](01-dependencies.md#l16).

## Contents

1. **Open a typed request.** Validate identity, scope, limits and continuation.
2. **Use the seven operation families.** Match concrete arguments to observable results.
3. **Reopen or refresh.** Make the same question work under partial failure.

## 1. Open a typed request

**R01.** Use `read(manifest, request) -> response` in the same process. No site RPC is implied. Accept exactly v (integer 1), id (unique request ID), edition (immutable ID), op and args. IDs are ASCII keys beginning with a letter, up to 96 letters, digits, dot, underscore or hyphen. The trusted manifest resolves them. No raw SQL, paths, arbitrary URL or template code. Parse UTF-8 once with unique fields, finite bounded integers and string decimal values. Reject extras, missing or wrong-type fields and unsupported versions. Select the permitted public audience locally. Never accept access level or identity from caller text.

```json
{"v":1,"id":"r6","edition":"e31","op":"compare","args":{"left":"n16","right":"n31","method":"delta","scope":"own"}}
```

```json
{"v":1,"id":"r6","edition":"e31","state":"ok","data":{"value":"3","unit":"office","role":"derived","parents":["n31","n16"],"rule":"right-left","basis":"own","evidence":["p31","p16"]},"next":null}
```

First validate the schema and allowed operation, then resolve the exact manifest and access status, capability, dictionaries and coverage. Evaluate filters before paging. Resolve consequential ambiguity before calculating. Reply in the envelope above. Replace data on failure with an object containing code, implicated safe IDs, limitation and possible next action. Use state clarify, empty, partial, denied, incompatible, invalid, unavailable, cancelled or limit. Reserve empty for a complete searched domain. Distinguish missing evidence, unsupported schema, changed binding, lost block and missing operand by code. A partial response names omissions and forbids unsupported totals.

Requests are at most 16 KiB, responses at most 256 KiB. Bound a read to 16 selected blocks, 2 MiB raw, 10 seconds, 500 delivered rows and 20,000 inspected positions. Stop before the first excess. Page only complete rows. For an indivisible excess offer the independent package. Finite lists accept optional integer limit and cursor. Default limit is the smaller of 100 and operation maximum. Order by specified semantic keys then stable ID. A cursor is an opaque base64url encoding of canonical version, manifest digest, operation, normalised arguments excluding cursor, order, next offset and page size plus integrity digest. Recompute the allowable offset and filters. It is not a permission token. Reject modified context or stale edition. Require strictly advancing offsets, reject loops and return null on the last page.

Before selecting a block, bind the resolved question including measure, original or revised occurrence, interval, population, unit, method and every effective default. Display the binding when it changes the possible answer. An omitted consequential choice gives clarify even if the top search hit is convincing. Require the response's referenced selection descriptor to resolve to that binding. For a direct read verify its fields locally. For a tool read compare the decoded effective arguments and evidence to the same descriptor. An equal number or two high individual match rates cannot replace this joint test.

**V01.** Switch from e31 to e32 with a prior cursor. Expect invalid with stale_cursor and no rows. A catalogue hit in two different populations requires labelled alternatives. A missing shard is unavailable or partial even if no match was seen.

## 2. Use the seven operation families

**R02.** These are exact args and data fragments in the envelope above for a small e31 office example. Every listed key is required unless marked optional. Text, IDs, dates and exact numeric tokens are strings. Codes are case-sensitive. Arrays are ordered. Resolve observation IDs by edition, source occurrence and role. A series ID denotes stable meaning and changes when that meaning cannot be bridged. A view ID resolves to an admitted public selection descriptor. Distinct reading intents cannot change it.

| Job | Operation and args | Successful data |
| --- | --- | --- |
| T01 | search_series `{"query":"offices","filters":{"family":"daily"}}` | `[{"series":"off1810","label":"Bank offices","unit":"office","time":"capture","scope":"1810"}]` |
| T02 | describe_series `{"series":"off1810"}` | `{"dimensions":["area"],"required":["scope"],"scopes":["own","common"],"gaps":[],"codes":["1810"],"dictionary":"d1"}` |
| T03 | get_series `{"series":"off1810","dates":["2026-12-16","2026-12-31"],"scope":"own"}` | `[{"id":"n16","date":"2026-12-16","token":"139","unit":"office","status":"value","role":"derived","proof":"p16"},{"id":"n31","date":"2026-12-31","token":"142","unit":"office","status":"value","role":"derived","proof":"p31"}]` |
| T04 | get_evidence `{"id":"n31"}` | `{"proof":"p31","source":"cbr","issue":"day31","locator":"rows1810","field":"publishedTotal","method":"sum","members":31,"limit":"captureDate"}` |
| T05 list | list_checks `{"family":"daily","limit":1}` | `[{"check":"c31","state":"partial","issue":"i9"}]` |
| T05 detail | get_check `{"check":"c31"}` | `{"check":"c31","due":3,"changed":2,"failed":1,"issue":"i9","revision":1}` |
| T06 | compare `{"left":"n16","right":"n31","method":"delta","scope":"own"}` | The complete response in section 1. |
| T07 | make_view `{"view":"v1810","mode":"fixed"}` | `{"path":"/tabularium/#/answer/e31/v1810","edition":"e31","mode":"fixed"}` |

For T01 accept 1–120 Unicode scalars and an object of optional family, publisher, subject and language filters. Return at most ten candidates, preserving original labels and search reasons on expansion. The English label above represents the example dictionary. T02 gives admissible combinations and native identifiers. For T03 accept 1–366 distinct validated ISO dates in ascending order, scope from the descriptor and optional area ID. For monthly periods use the declared close. Keep each gap with a null token and precise reason. Return date, subject and role order. Never coerce a missing status into the literal zero.

Resolve T04 proof references to the edition's ordered locator list and source context, including notes, transformations and evidence limits. Evidence for derived totals includes all parents, never a single convenient example. The example rows1810 names that complete list. Distinguish a missing list from a restricted original. T05 lists up to 50 descending planned slots with check ID tie-break, optionally filtered by family. Its detail resolves to the sanitised issue and its history, never private dispatch state. T06 permits only a named admitted comparison. For delta subtract left from right. For common membership reconstruct both totals over the intersection first, with new parent IDs. For quarter require the certified cumulative comparison. No executable expressions.

T07 is pure. Fixed selects the named edition. Question mode returns a validated refresh route for the descriptor. For an ad hoc selection with no registered view offer a local package or an explicit refresh path only. Never imply that constructing a URL has stored an answer. Mapping every operation to an explicit edition closes the ambiguity of an observation-only lookup.

For T04 the optional nonnegative integer part selects exactly one item from an authorised detail descriptor. A first lookup without part returns the cited locator plus detail metadata when present. Example extra field `"detail":{"id":"d43","bytes":70000,"parts":2,"encoding":"utf-8","tier":"exact"}` identifies the verified descriptor by ID. With `{"id":"epsNote","part":1}` require that exact descriptor under the same edition. Return its ID, zero-based ordinal 1, offset 65536, raw length 4464, digest and base64 data from the verified wire object. Recompute the length, part digest and binding. A different edition, duplicate index with different bytes, missing part or out-of-range request fails. One part per response. Count every request against the session budget. A visitor can explicitly assemble the finite set outside a tool turn. Cap at 128 consecutive parts and 8 MiB decoded. Stop on failure, retain only previously verified parts by digest and resume against the identical descriptor. Recheck all parts and the assembled digest before offering an exact download. A mere summary cannot certify the detail.

**V02.** Feed T04 a valid n31 from another edition or remove its parent roster. Reject the unsupported primary proof. Compare common labels and expect minus one, not the result of subtracting the two own-scope totals. Verify ten-plus-one pagination and no duplicated hit at the boundary.

## 3. Reopen or refresh

**R03.** A saved package contains manifest and inventory digests, the exact request, normalised predicate, edition and method, ordered typed answer, status time, dictionary, coverage, evidence records, permitted member bytes and explicit references for anything absent. Use `answer.json` as the typed authority, `rows.csv` with field map for inspection and separate display-safe export where required. Check raw membership, length, digest, semantic order and status before trusting any projection. An entirely local package has a local ID. Do not send it to the site.

```csv
id,date,registration,token,unit,role,proof
n16,2026-12-16,1810,139,office,derived,p16
n31,2026-12-31,1810,142,office,derived,p31
```

For the question “How did the captured office count for 1810 change?” read each day's published total field and registration from the pinned CSV. Check literal labels and uniqueness. Sum the 27 and 31 matched rows. The site resolves v1810 through T03 then T06. A download user verifies the two proof lists and repeats 142 less 139. In a notebook pass the same parsed r6 object to `read(verified_manifest, r6)` and inspect data.value and evidence. Tabularius uses the same calls. The expected number is three with the two aggregates labelled derived. No model is necessary. A browser without an eligible runtime can still present the precomputed checked selection.

Reopen validates the old package without reselecting. Refresh resolves a permitted newer manifest, replays the saved predicate including potential entrants and returns a separate answer with a diff. On a missing source copy report the retained reading level. On loss of the proof list keep a verified numerical response only as previously issued and withhold revalidation. A lost model or MCP transport affects assistance only. No fallback may infer a missing operand.

**V03.** With network disabled compare e31 on page export and notebook by ordered IDs, status, value, units and proof. Replace p31 with an earlier revision. Reject reconstruction even if its displayed total also equals 142. Confirm a fresh view cannot replace the saved answer.
