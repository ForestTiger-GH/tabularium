# Keep Explorer controls, points and citations together

On the target home page a visitor sees a dated answer, what it covers and a route to the source before opening any filters. Russian is the default presentation. The layouts below use English glosses. Issuer names and source text retain their original spelling.

LLD-TAB-A01-000017 · Target design. [Direct dependencies](01-dependencies.md#l17).

## Contents

1. **Open a route.** Restore exactly the requested selection or explain its absence.
2. **Use the same evidence on a small screen.** Preserve focus, wording and the steps to an original.
3. **Commit only an active result.** Prevent stale display and separate correction drafts.

## 1. Open a route

**R01.** Use the project root `/tabularium/` and a fragment router so a reload requests only the existing root document. Decode UTF-8 percent escapes once. Reject bad encoding, duplicate scalar parameters, path escapes, unknown keys, inconsistent fixed and refresh options, invalid dates or more than 2,048 URL bytes. Allow only public IDs. Save no credentials, drafts or chat in an address.

| Route after the hash | Initial action |
| --- | --- |
| / | Open the last verified headline and latest check with their times. Include catalogue, archive and assistant entry. |
| /catalog?q=offices&family=daily&lang=ru | Restore original query, language and family. Show labelled candidates and scope of search. |
| /series/off1810 | Show definition, frequency, original term, exclusions, source, applicable dates and defaults before selection. |
| /ask/off1810?from=2026-12-16&to=2026-12-31&scope=own | Resolve the current approved edition. For this two-date comparison use the two named endpoints. Keep scope explicit. |
| /answer/e31/v1810 | Open the approved fixed descriptor and evidence at e31. Refuse replacement filters. |
| /source/e31/day31?point=n31 | Open publisher, issue and the selected point's locators, notes and evidence availability. |
| /news, /news/i9/1 | Browse checks or recover the public issue at its exact revision. |
| /help/e31/v1810 | Explain the active public selection. Offer a local handoff for a permitted session. |

A registered refresh route is the canonical expansion of its descriptor. If only one date survives refresh show the gap. Separate **Refresh question** from browser reload. For a fixed route it creates a new history entry and retains the old address. Push a history entry on confirmed selection, replace transient input while typing and reconstruct on Back without committing fresh defaults. Use explicit close dates and the interface timezone. Locale affects rendering only. Show decimal comma and nonbreaking grouping in Russian and retain the original token in detail.

**V01.** Reload /answer/e31/v1810 after e32 has appeared. Compare the same membership, value and labels. Append scope=common to the fixed route and expect an explicit invalid address with an offered new comparison, never a silently different citation.

## 2. Use the same evidence on a small screen

**R02.** Use a single selection across responsive layouts. The visitor can move from the current question to the exact source without repeating filters.

| Screen | Desktop at 960 CSS pixels and above | Phone and narrower windows |
| --- | --- | --- |
| Home | Search above **1810 · 16–31 Dec 2026 · 139 to 142 · +3 offices**, coverage and last checked time. Alongside, two changes and one failed source. | One result card first, then **Compare**, **Source**, check status and search. Show date and unit before any plot. |
| Catalogue | Left filters, result list with publisher, original title, basis, date role and revision, right definition. | Filter button with active count. A labelled sheet restores previous choices on cancel. Each hit opens a separate definition. |
| Selection | Fixed header with edition and scope, dates and comparison choice, membership panel, SVG and full data table. Actions for evidence, typed download, citation and refresh. | Stack dates and scope above the result. Table first, chart switch, sticky actions clear of content. No hover-only value. |
| Evidence | Selected point, status, parents, field and exact source lines next to the retained representation and notes. | Open a full page with a return to the same point. Distinguish open original, retained reading and unavailable evidence. |
| Bulletin and help | Show complete check, revisions and dated source links. Context panel lists the exact data shared with assistance. | Separate detail and consent screens. Returning restores scroll and focus. No automatic transfer to a model. |

Use Russian messages for actions with English search aliases. For example the resource values below are escaped translation data. Preserve language tags and original reporting terms. Use a title, short text summary, data table with row and column headers, focusable controls and named chart points. Arrow keys move between points. Enter opens evidence, Escape returns to the initiating control. Provide visible focus, sufficient contrast, explicit text for gaps and direction and a live region for loading and errors. Keep targets at least 44 CSS pixels square. Avoid page-wide horizontal scroll at 320 pixels. A wide source table may scroll in its labelled region.

```json
{"compare":"\u0421\u0440\u0430\u0432\u043d\u0438\u0442\u044c","source":"\u0418\u0441\u0442\u043e\u0447\u043d\u0438\u043a","download":"\u0421\u043a\u0430\u0447\u0430\u0442\u044c"}
```

All representations share one ordered response. Use an exact decimal label and a separately scaled plotting coordinate. Draw gaps as discontinuities. Do not draw a line across incompatible regimes. A checkbox to compare common territories starts a new reading and displays the minus-one answer with the excluded labels. Download includes membership and context.

**V02.** Use keyboard only at 320 and 1,200 pixels. Activate the second point and return. Verify that focus, spoken value, source date, CSV and displayed selection identify n31. An inaccessible point, an unannounced status or a chart joining a missing month fails.

## 3. Commit only an active result

**R03.** On each intent increment a monotone view generation. Freeze request, edition, filters, language and representation. Cancel pending reads. Clear the active value, accessible summary, evidence, download and citation before displaying new labels. A prior card can remain in a separate labelled region. Publish a single immutable view snapshot only after validating identity, status and block integrity.

```text
June generation 7 ready
July generation 8 pending -> clear active output and disable export
June generation 7 completes late -> ignore for display
July generation 8 missing block -> unavailable with retry and dated prior card
Back to June generation 9 -> verify cached June under its own root
```

Apply the generation test on success, error, abort and final cleanup. Distinguish no eligible matches, insufficient evidence, incompatible observations, interrupted transfer, stale status and restricted access. Offer scope change only for relevant refusals. Do not plot zero for a gap. Retry the failed request with a fresh generation. A failed refresh leaves the fixed link unchanged.

**Suggest correction** creates a private draft with edition, observation, disputed reading, proposed interpretation, reason and cited evidence. Validate IDs, strip unapproved fields and show the exact destination and disclosed body. Without an authorised submission service offer private copy only. With it require fresh affirmative intent, disclosure rights and a guarded submission receipt. Never submit via a read tool. On timeout hold the original intent until reconciled. Acknowledgement does not amend data.

**V03.** Trigger July failure then a delayed June success and inspect visible and hidden accessibility trees, exported rows and URL. No June result may be active. A cancelled draft leaves no remote action.
