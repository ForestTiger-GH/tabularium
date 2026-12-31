# Reading a local issue, a registry link and a remote contract

## Current evidence and scope

Work 06 under METHOD, Tabularium `85e784eefc91d3703603f3041578b2556fb11891`. Question for theme selection and verification cases C01, C02, C05 and C09 — what can a reader recover from each entry point, including failures? Read the governing root and workspace instructions, data and readables rules, all controls in these two branches, arrivals rules, registry generator, caller and tests. The inspection stops at the tracked representation, contract or reproduced local effect. No intake, provider request, embedded code execution, publishing, Action or deployment. The result describes current evidence only.

The operative FOUNDATION and Work 06 distinguish a prescribed route, an observed artifact, a locally tested behavior and a historically published effect. Applying MADAR truth, lineage and recovery criteria ruled out inferring release or runtime from a successful file check. The Analysis comparison and measurement practices, the knowledge-role check and Guidance 125–126, 129, 135–136 prompted two rival tests — can an unchanged index conceal loss, and does an indexed release necessarily supply a usable statement? The candidate practices help test evidence. They confer no authority over the source.

Resolve each 12-digit prefix below to the full blob and path under `data/readables` in this revision by recursive Git tree enumeration. Reverse by path. The Russia and World branches have 842 and 50 files including 42 and 14 README or AGENTS controls respectively. The shared README adds one. All 836 remaining files verified against Git blob hashes and distinct here. Four are remote descriptors, 832 local artifacts. Different paths, captures or issues would still require event comparison if bytes agreed.

At `2151ff0c3587a4f2bd70d98978b304a6f7cdc524` map the old `scrolls` root to `data/readables`, and the components `bank-of-russia` and `social-economic-position-russia` to `cbr` and `socioeconomic-russia` respectively. Of 888 earlier paths 881 match by content and seven changed controls survive. Five additions are two READMEs for operational reports and Anthropic plus three late issues below. No earlier payload lost by this comparison. For a historical citation recover the recorded revision and artifact before following a rename. Updating a link to a new edition changes the evidence.

## What enters the corpus

The source family and release determine placement. An already readable publication can enter directly. A transcription must preserve the publisher's content and page boundaries where available. Keeping an unchanged original separately is conditional. A bridge describes remote access. None of these facts guarantees a downstream record. Check entity, perimeter, date role, type, provenance, coverage, legibility, duplicates and related artifacts before admission. A conflicting identity needs resolution at intake. NOTICE supplies no blanket rights to republish third-party material.

At `.madar-workspace/_arrivals` the eleven HU OTP files remain outside these figures. Names and opening text indicate five year-end 2025 candidates (annual, separate financials, regulatory disclosure, results and call), three each for March and June 2026 (separate financials, results and call). The June separate statement line 76 shows 22,429,636 total assets. The June results lines 40 and 1159 show 46,666,664 in a different presentation. Verify entity, consolidated scope, columns and basis before any use. The June call is dated 5 August. A common period and brand cannot merge those events or connect them automatically to a Russian bank report. This comparison assigns no admission status beyond their actual location.

## What the corporate registry selects

Trace `scripts/generate_corporate_disclosures_registry.py` at this cut. The path constants come from `scripts/corpus_paths.py`. The generator does its own checks without calling the general layout validator.

- Lines 19–194 restrict roots, reject missing or redirected inputs and linked paths, skip controls and the bank bridges, and use Markdown or HTML. Russian names carry entity, year, Cyrillic month marker and month 1–12, then full kind. World names carry country code, entity, valid calendar date and full kind. The parser cannot confirm the country's identity, whether the day denotes filing or period end, the source text, unit or scope.
- Lines 196–314 allow strategy publication precision of year, month or day, check its directory year and reject duplicate logical identities. Lines 315–386 choose latest per entity and full reporting kind, grouping coincident periods for display. Strategies retain their history ordered by publication year. A heading can combine several publications.
- Lines 388–524 enforce five nonempty reporting families. World annual reports and both strategy routes have controls without locally indexed publications. An allowed empty route still needs its required directory. Operational disclosures are outside this projection. The generator constructs the result before direct text writing. The check compares projected text.

Independent reproduction split names at the first two Russian or first three World separators, retained the full kind, validated dates and checked key uniqueness. Within each region, entity and kind select the maximum period. Resolve every Markdown destination relative to `data/_registry/corporate-disclosures.md` (blob `f727cd30221698fae1d9755a04aa11b622eae756`). The two multisets match exactly for the eligible extensions. Counts concern artifacts, not report events.

| Family | Present | Eligible | Linked | Distinguishing roles in the inputs |
|---|---:|---:|---:|---|
| Russia IFRS | 306 | 304 | 63 | 215 statements, 64 decks, 25 releases (12 Markdown, 11 HTML, 2 MHTML), 1 call, 1 strategy event |
| Russia national accounts | 88 | 88 | 25 | 83 financial statements and 5 separate explanations |
| Russia annual | 108 | 108 | 49 | 83 annual, 18 ESG, 5 presentations, 2 annual ESG attachments |
| Russia issuer | 106 | 106 | 34 | Separate issuer reporting class |
| World financial | 11 | 11 | 5 | 6 IFRS H-share documents and 5 Pillar 3 disclosures |
| Total | 619 | 617 | 176 | 45 Russian keys and one Chinese key, with 441 eligible earlier files outside latest |

On an isolated copy using Python 3.12.16 the four tests in `tests/test_corporate_disclosures_registry.py` passed, as did the actual generator check. Further controls used only disposable copies.

| Change to the copy | Observed outcome | Limit on use |
|---|---|---|
| Remove 2024 Ak Bars annual `64175da58c64` between `ed81bf7334f9` and `5adbade51ba3`. Replace the selected 2025 text at its existing path. | Check passes after each. | Neither continuity nor content is checked. |
| Insert a fictional December 2025 DOM.RF call behind the September 2026 one. Move it to December 2026. Remove it. | Pass, stale, pass. | An earlier arrival can matter to an old question without moving latest. A new qualifying member can change selection without changing any old file. |
| Change only the GPB MHTML suffix to HTML. | Stale. | Discovery follows extension even if bytes cannot support that reading route. |
| Duplicate an identity in another directory, supply World 2026-02-29 or put a 2026 strategy in 2025. | Each rejected. Prior registry remained available after the invalid report tests. | A validation failure does not certify durability during interrupted writes. |
| Two fictional 2025 strategies of the same kind dated year only and January. | Both listed. | Date precision survives. Verify whether they represent distinct events separately. |

The dispatch-only caller `.github/workflows/update-corporate-disclosures-registry.yml` gates on a public repository, checks out default branch history, generates, checks and stages the registry alone, then conditionally commits and pushes. The direct file write lacks atomic replacement. An interrupted write or uncertain push requires checking the actual branch and previous Git object before any authorised retry. `4c1ca66995f0acc929dd3db11e66c160b6edd061` is a historical bot-attributed update at the old location under an earlier caller. `b2b43cc` refreshed after a bank rename. The present path appears at `d3bbeca`. No current workflow execution or end-user delivery follows from this history.

## Two opposite visibility failures

Counting all extensions on the same corporate set would yield 178 links. GPB `b0735571c3f4` and MTS Bank `253019bea77b` each contain two HTML parts in a MIME snapshot. In each, the first HTML location matches the snapshot header and its content identifies nine-month 2026 results. The release dates are 26 and 19 November respectively, the container dates 30 November. The extra HTML part supplies no second result. The releases are missing beside the corresponding registry entries at lines 47 and 69. Retain the container and inspect the specific part without loading resources.

In the other direction VTB `cd21935104b4`, indexed at line 41 for nine months 2026, has a news title and navigation. The inspected static text lacks a usable release and the Cyrillic IFRS, nine-month and scale cues sought. Scripts refer outward. The stored page cannot substantiate the expected value in this reading mode. Rendering elsewhere, original availability and reason for the gap remain unknown. A statement or deck cannot silently supply the release. All eleven IFRS HTML titles were examined. Six Rosneft titles give a period while four Sovcomflot news titles need body inspection, as in `3cd027d3bc5e` with 2025 adjusted loss and a 13 March 2026 date.

For all 687 Markdown payloads flag a line starting after whitespace with a pipe and containing another pipe (P), a line starting after whitespace with three backticks (F), a case-insensitive HTML table opening (H) and any tab (T). Exact combinations yield P 321, F 205, PF 33, PH 29, none 28, FT 22, H 19, PHT 13, T 10, PT 4, PFT 2, FH 1. The none group includes tilde fences (`69750e0b5633`). In 43 openings no simple page comment matching an English page or Russian page marker appeared in the first 10,000 characters. These are inspection queues. They establish neither missing pages nor correct cell alignment. Preserve physical and printed page labels separately.

## Corporate reading tests

- Russian OTP `e1205a673c85` lines 13–14 and 373 covers the bank and subsidiary at 30 June, total assets 876,117,802 thousand RUB. `213b937cdf2c` lines 7–23 and 41 covers institution 2766 on form 0409806 at 1 July, 858,129,737. A shared filename month cannot justify shifting the date or attributing a residual to a subsidiary.
- Bank DOM.RF `b75ac40deb52` and DOM.RF `263b129caa45` each report consolidated September figures. Establish their actual scope separately and retain the bank's disclosure limits at lines 421–425. The 29 October call `0bdc6ca67403` lines 11–21, 40 and 178–188 needs speaker, question and forecast context alongside deck `bfa3f90684fa` and release `153b6fb437eb`. The MTS Bank Strategy Day `6dcfefd6601b` cover and lines 306–311 mix nine-month performance with 2027–29 targets in the IFRS route. Searching only strategy folders misses this event.
- Alfa `d61a986b8d5c` line 3 identifies an ESG appendix. Its flat annual route places it alongside the report. Resolve their relationship explicitly when applying the general shared-issue rule. Ak Bars issuer `ab701f542f9b` has its own issuer code and half-year scope. A matching issuer and date do not identify an annual attachment.
- Six operational files cover MD Medical 2025, first quarter and first half 2026 in release and presentation pairs. The half-year release `f1795ef93e62` opens with quarter figures and distinguishes total from like-for-like revenue. Its lines 20 and 41 give 1,390,197 quarter and 2,692,178 half-year outpatient visits, also in presentation `ae2a97a8e374` lines 152 and 155. Check the release chronology at lines 46–61 before assigning acquisitions or expansion to the period.
- The World financial instances all concern Agricultural Bank of China. June 2026 Pillar 3 `2b201f5161d6`, §3.3 CC2, PDF 14/38, lines 591–629 and 685–686, distinguishes accounting assets 51,058,873 from regulatory assets 50,828,042 million RMB. Loans agree at 27,819,229. Inspect insurance and commercial exclusions. Interim `e3f72f4910f8` line 419 matches the accounting total. Lines 1675–1680 address profit and equity under IFRS and Chinese standards. Neither equality generalises to all fields or both perimeters. Examples of other jurisdictions in guidance are still untested here.

## Four bank forms without a local mirror

Resolve each `bridge.yaml` with its paired README and AGENTS under `russia/corporate-disclosures/financial-reporting/ras-banks/form-*`. All four codes match their paths, all declare no mirror and every priority entry resolves to an access or discovery entry. No call to CreditOrgInfo or Data102Form was found in the inspected scripts, tests and workflows. A declared fallback does not demonstrate retrieval.

The index uses state registration identity distinct from the bank registration number. Verify the institution and its history, date role, form and effective disclosure rule. Follow the form-specific HTML route (direct for 101 and 102, through the institution for 123 and 135), SOAP service or dated bulk DBF as prescribed. Preserve the actual access route. The restrictions below describe repository snapshots referring to the 19 December 2025 decision. Current legal effect and endpoint responses were outside this test.

| Form | Retrieve with context | False reconstruction to prevent |
|---|---|---|
| 0409101 | Account, side, opening and closing values. Check 2026 grouping, selected columns 1, 6, 21 and exceptions 99996–99999. | A published aggregate cannot reveal withheld turnover or every constituent. |
| 0409102 | Part, section, symbol including leading zeroes such as 01000, columns 1, 2, 3, 6, issue date and cumulative window. | Only a separate compatible derivation can isolate a quarter. |
| 0409123 | Check the January through 1 December 2026 regime for codes 000, 102, 105 and 203. | A calculated estimate cannot restore withheld components as reported. |
| 0409135 | Retain section, metadata, indicator typography including Cyrillic versus Latin H, value and date. Section 3 H27 starts 1 February 2026. | An earlier blank cannot be treated as a measured zero or a breach. |

Route C09 by evidence. A reported value needs a located disclosure. Suppression needs the applicable dated restriction. Verified unavailability and failed retrieval of a known route are separate outcomes. Leave an unresolved cause unknown. Neither an alternative channel nor a separate bank publication can override a restriction or fill a missing regulator observation under the same attribution.

## Other publication calendars

These groups account for the remaining 207 local artifacts. Counts are exhaustive within the slice. Examples test different paths and exceptions, without claiming external completeness.

| Series | Local population | Reading constraint and recovery point |
|---|---|---|
| Bank of Russia | Four monthly banking-sector issues July–October 2026 in a flat route. 32 forecasts from 22 March 2019 through 24 July 2026, annual counts 4, 4, 4, 4, 5, 4, 4, 3. | A year-folder-only walk misses monthly issues. October `ba7a2e1aee5a` prints November and lines 135–142 discuss preliminary adjustment for securitisation. Keep uncertain chart labels unresolved. All forecast openings checked. Retain 15 September 2023 in a five-issue year. Compare oil and base assumptions in `89afee699600` with December and annual-average ranges in `5595793a33f7`. |
| Rosstat | Nine cumulative issues through September 2026. | `ce3bd933e30e` has an underscore in the filename and includes conversion material, embedded PNG content and UNKNOWN markers. Inspect opening lines and line 249. No PDF verification. Ministry May 2026 guidance alone supplies no corresponding payload. |
| Mortgage survey | 23 months December 2024 through October 2026. | `b27391cffeaf` departs from numeric year-month naming. Lines 1–17 print November. Do not assign ambiguous 16/8 percent chart labels to the explicit 81.7 thousand and 324.6 billion figures at lines 42–57 without the visual key. |
| Moscow Exchange | Four quarterly index reviews December 2025 through September 2026, 74 retail HTML files by 2020–26 directory (7, 12, 11, 12, 12, 12, 8), one cumulative workbook. | `0ae10eb1ec83` announced 4 September, effective 18 September. First visible publication dates in retail pages span April 2020–September 2026 with no July, October or December 2020 or March 2022. These are local publication-month gaps. January recaps sit under the preceding year. `5f9a0218476a` on 10 January 2023 distinguishes 22.9 million people and over 38.3 million accounts. No separate general trading-results or secondary bond payload found here. |
| SPB Exchange | 35 HTML files. Month directories 2022, 2023, 2025, 2026 contain 4, 8, 12, 8. Annual files cover 2022, 2024, 2025. | Thirteen older pages including the 2022 annual use proxies (Interfax 6, Smart-Lab 3, Finam 1, Boomin 1, Investfunds 2). Check underlying attribution such as RBC `5ddeec1067db` and PRIME `fa533855e00a`. Interfax `c5c00909f24d` on 3 November 2022 covers October foreign securities. Finam `d926cc073b39` has 27.6 percent in the headline and 27.9 percent in the foreign securities paragraph for October 2023. Preserve both until scope and original are checked. The other 22 exchange-style pages include domestic trading `78581f96cf63`. Currency and perimeter preclude automatic splicing. |
| ICCO | Eleven market pages January–November 2025 and seven quarterly pages February 2025–August 2026. | `4f03af1cd2c9` identifies August issue 3 of volume LII, crop year 2025/26 and early August information. A 29 May dateline conflicts with the 31 August publication metadata. Retain both pending corroboration. Production and grindings limits also recur in August 2025. A bulletin announcement cannot replace missing tables. |
| World studies and surveys | Stanford and McKinsey each 2024–26, one Anthropic paper. | Stanford `fd4fdf6c1571` lines 855–857 flags CSET methodology through 2022. McKinsey `47db7066b4b4` lines 1311–1316, `250302101834` line 815 and `924d5fa7d066` line 922 use samples of 1,363, 1,993 and 1,719. A sample is no population count of firms. Anthropic `f0a45334ada2` prints September 2026 at line 9. Lines 7 and 63 identify 2026-02 as the working paper number. Lines 11–13 describe model scenarios for 2026–30. |

Read the single worksheet of `81b587096ebd` in formula and cached-value modes. Row 3 holds 212 months January 2009–August 2026 in C–HF, 70 quarters in HH–JY, 17 years in KA–KQ and January–August in KR. These windows overlap. All 6,645 formulas had caches. C7 sums C8:C9 and caches 355.72607287249 billion RUB. Availability of a cached result proves neither fresh recalculation nor agreement with another vintage.

## Checking the operational study against releases

Two Rosneft HTML releases, `b59044c3f1f8` and `031c672c5b0e`, locate hydrocarbon production of 63.1 and 124.6 million tonnes of oil equivalent for first quarter and first half 2026 in their opening figures. This supports the corrected release route in SRC-002 Operations. It gives no direct evidence of a matching field inside the financial statement.

The SPB shift predates the two-section comparison in that study. April `68813c2dd087` leads with 180.05 billion RUB in Russian securities and reports 1.17 billion in neoassets separately. May `dce81274ad67` leads with 184.33 billion combined. June `50076b10fcd1` reports a combined 290.24 billion while the displayed components 149.68 and 140.57 sum to 290.25. The notes specify the trade month independent of settlement and conversion of neoasset turnover at the central bank rate for the relevant trading session. Rounding could explain the 0.01 difference. No unrounded operands establish the cause. Retain the publisher's total, both components and the separate arithmetic check.

## Remaining checks

Use this result for selection, recovery and negative controls. The census, link comparison, syntax flags and sampled content checks do not certify every transcription, acquisition time, third-party access, economic interpretation or successful service. For changed content revisit the cited cells and related issues. For changed eligibility, mappings, calendars or coverage repeat the full family selection, including formerly absent entities, earlier arrivals and gaps. Preserve the previous issue and projection at their own revisions. Reopen unresolved attribution, chart alignment, conflicting dates, proxy scope and snapshot completeness with direct evidence before relying on them.

**Locator correction.** On comparing the Operations source with the Reading study at ae945fa, suspend its half-year release attribution to the deck. Reopened both distinct Git objects by path, title and the two visit counts. The current text restores release lines 20 and 41, with presentation lines 155 and 152 respectively. Neither supplies a second independent count. Use the corrected pairing in C01, C02 and C05. No other study depended on the transposed role.

**Date correction.** SYN-004 challenged the publication month used through 5e08469. The cover at f0a45334ada2 lines 7 and 9 and the suggested citation at line 63 identify a paper number and a separate printed month. Withdraw the inferred February date. September is a cover date only. No population count, filing, collection result or SYN-001 selection changed.
