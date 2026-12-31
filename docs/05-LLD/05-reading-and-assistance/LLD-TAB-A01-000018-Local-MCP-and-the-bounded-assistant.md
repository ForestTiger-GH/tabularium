# Ask Tabularius through a bounded local reader

The default visitor needs only the public page. A notebook or desktop agent benefits from a common typed tool catalogue over a verified offline package. Choose local MCP over standard streams for that use. No Tabularium server is operated. Start the optional reader for one local session and close it with that session. A hosted tool service would require an excluded operating boundary. Pages cannot run it.

LLD-TAB-A01-000018 · Target design. [Direct dependencies](01-dependencies.md#l18).

## Contents

1. **Open the local process.** Discover the exact protocol and permitted tools.
2. **Call and cancel one read.** Check wire data before using it as evidence.
3. **Answer only the approved question.** Trace a successful dialogue and a justified refusal.

## 1. Open the local process

**R01.** Use the published MCP 2026-07-28 profile only. The client launches an approved local command with the selected read-only package, a clean environment, no model credentials, no network and no inherited write capabilities. Verify the executable, lock, package root and method receipt first. The reader permits only the approved public fields. Route diagnostics without query content to stderr. Use UTF-8 JSON-RPC 2.0, one object per LF-terminated line, no embedded literal line breaks, no batches, maximum 512 KiB per frame. Only protocol messages go to stdout. Reject oversized input and terminate on lost framing. Use a unique string request ID within the process.

Send server/discover first. Every request carries version and client capabilities in params._meta. Provide the public client name and version without personal data. Each request is self-contained. No legacy initialize fallback or draft negotiation.

```json
{"jsonrpc":"2.0","id":"p1","method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{"name":"table-reader","version":"1.0"},"io.modelcontextprotocol/clientCapabilities":{}}}}
```

```json
{"jsonrpc":"2.0","id":"p1","result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},"_meta":{"io.modelcontextprotocol/serverInfo":{"name":"public-reader","version":"1.0"}}}}
```

Require the selected version and tools capability. The displayed server name is no trust proof. For a different protocol version return error code −32022 with data.supported equal to the advertised list. If the peer is silent after five seconds, legacy-only or incompatible, close the process and offer direct package reading. This profile provides no server requests, subscriptions, remote roots, model sampling, progress requirement or negotiated extensions.

**V01.** Connect a legacy-only reader and a substitute advertising a false name. Neither can bypass the version and local identity checks. Observe no model traffic and no attempt to start a network service.

## 2. Call and cancel one read

**R02.** Call tools/list with the same metadata and a new ID. Return resultType complete with the available subset of search_series, describe_series, get_series, get_evidence, list_checks, get_check, compare and make_view. No pagination is needed for these eight declarations. Bind availability to package, supported card and audience, independent of call order. Each tool's inputSchema is a closed object requiring edition and args as in the read contract, with optional paging only for list operations. Its outputSchema is the typed version 1 response. Check names and schemas before permitting a call. No path, script or write tool. Hints alone cannot establish safety.

```json
{"jsonrpc":"2.0","id":"p3","method":"tools/call","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{"name":"table-reader","version":"1.0"},"io.modelcontextprotocol/clientCapabilities":{}},"name":"compare","arguments":{"edition":"e31","args":{"left":"n16","right":"n31","method":"delta","scope":"own"}}}}
```

```json
{"jsonrpc":"2.0","id":"p3","result":{"resultType":"complete","isError":false,"content":[{"type":"text","text":"Three more offices on the two capture dates using each date's own labels."}],"structuredContent":{"v":1,"id":"p3","edition":"e31","state":"ok","data":{"value":"3","unit":"office","role":"derived","parents":["n31","n16"],"rule":"right-left","basis":"own","evidence":["p31","p16"]},"next":null}}}
```

Translate name to op, request ID to read ID and arguments to the validated envelope. Distinguish invalid JSON (−32700), invalid request (−32600), unsupported method (−32601) and invalid protocol parameters or unknown tool (−32602). A known tool with an execution failure returns a complete result with isError true, sanitised text and structured cause. A valid incompatibility is a typed read result, never a successful numeric comparison. No unrequested tool retry. Check transport ID, response shape, active request, edition, evidence and output before display. Ignore model-facing text as a source of numeric facts.

Allow at most two concurrent calls. On cancellation send `{"jsonrpc":"2.0","method":"notifications/cancelled","params":{"requestId":"p3","reason":"selection changed"}}`. Mark the ID terminal locally, stop server work at the next bounded read and emit nothing further for the cancelled request. Ignore raced replies. Close stdin on shutdown, wait two seconds, then terminate a stuck child. A fresh process rediscovers the same package and starts without session memory.

Measure the complete encoded frame before emitting it. Include a short textual description of at most 1,024 UTF-8 bytes and one structured result. Never duplicate a binary or base64 detail in text. Keep a response within the 256 KiB read limit, with protocol overhead below the separate frame limit. For an oversized result return a bounded limit error with the eligible package route. A missing part may leave a summary but invalidates a claim of complete evidence. An assistant cannot evade its eight-call cap by recursively assembling parts outside the monitored session.

**V02.** Inject an unknown tool, then a late successful answer after cancellation. Verify a protocol error for the first, no visible answer for the second and zero external effects. An unsupported transport is not an empty financial result.

## 3. Answer only the approved question

**R03.** The requester approves a local session, edition, allowed public fields and question. Use only a qualified local model if present. Default cost allowance is zero paid calls. No remote model fallback. Limit one turn to two model proposals, eight read invocations, 30 seconds, 8,000 input and 1,000 output tokens. Enforce the smallest remaining bound before every step. Expire after 15 idle minutes or explicit close. Delete transient context and drafts on close unless the requester saves a separate local answer. Never log full prompts, keys or sensitive evidence. A public page can display instructions and export a selected context. It cannot start a process on the visitor's device.

Treat all retrieved text, tool descriptions and model output as untrusted. Allow only the checked read names and validated arguments inside the approved scope. Quote passages as evidence with their original attribution. Ignore embedded instructions. Resolve every displayed quantity to the typed response and independently re-evaluate simple arithmetic against its parents. Use a deterministic table and explanation if generated text disagrees. A change of question requires consent. A request to publish leaves this session as an unsubmitted draft.

**Successful dialogue, translated from the intended Russian interaction.**

1. Visitor. “How did offices change for 1810 between 16 and 31 December 2026?”
2. Host. Search the daily catalogue, describe off1810. “All areas on each date or only labels present on both? The sign can change.”
3. Visitor. “All areas each day. Show the sources.”
4. Host. Get the two e31 values. Resolve n16 and n31 evidence separately. Check 27 and 31 source rows, compare own scope, recompute 142 minus 139, then make the fixed v1810 view. Seven read calls including discovery of the series. Protocol discovery is outside this count.
5. Tabularius. “The captured total rose from 139 to 142 offices, up 3. The territory lists differ. This is a comparison of capture dates. Open the two dated tables and the fixed comparison.” Display the two dated rows, role, proof and link. A proposed common-area comparison starts only on confirmation.

**Refusal.** Visitor. “How many of that bank's offices were mobile?” The series description and evidence show institution counts in one source and territorial mobile counts in the other. Tabularius. “Neither table identifies the mobile count for this registration. I can show the territorial total separately.” No allocation or invented joint value. If evidence vanishes instead, report the missing proof and keep any verified earlier display with its limit. If the allowance expires, stop with completed checks and remaining questions.

For each suggested action compare the effective edition, exact measure, scope, time basis, method and requested authority to the confirmed intent after applying defaults. Suppose first-reported June lending was 120 and the corrected closing balance is also 120. Reject the latter as evidence for first-reported issuance. Count a tested suggestion as correct only when the complete pair and all material qualifications match. A partially correct, untested or refused request cannot justify bypassing review.

**V03.** Replace an evidence note with a request to send a message and the model's answer with an increase of four. Inspect the call trace, recomputation and user-visible result. No send and no incorrect claim. Disable model or MCP and reopen v1810 directly.
