# From source evidence to harmonised data in Tabularium

**Research 002 · 30 December 2026 · Corporate disclosures, statistical series, semantic search, revisions and Universe admission**

How can a reader tell whether an apparent change in a bank's results came from the business, a change in reporting or a different selection of evidence? Sber reported a decrease in funds placed with banks of **RUB 871.0 billion** for the first half of 2025. A year later the comparative for that period appeared as **885.2 billion**. The report explains all 14.2 billion. A database keyed by bank, indicator and period can give either answer and lose the explanation. **Keep the reported occurrences, the decision that makes them comparable for a particular question, and the answer that used that decision separately addressable.**

This study recommends one search across independent collections, a direct route from source records to readers and products, and optional, narrowly scoped Universe editions. In a local trial, a compact table restored every byte of 74,880 source records. Two separate implementations agreed on 960 selected facts including their evidence. A SQL join doubled the reported national issuance amount. An internally valid package answered the wrong month. These results establish specific tests for proposed designs. They do not authorize a migration, a public database, an accounting judgement or a change to the corpus contract.

## Contents

1. **Three questions behind one number** — Choose the evidence required for lookup, comparison and replay.
2. **The smallest useful evidence model** — Identify a statement, its supporting places and the decisions made about it.
3. **What the two bank extracts actually support** — Resolve earnings per share, a classification dispute and a missing value.
4. **How a later report changes an answer** — Trace a restatement, an accounting exception and the execution of a promise.
5. **How to preserve explanations, charts and estimates** — Retain who said what, with what force and for which period.
6. **Why an October loan is easy to count twice** — Verify spreadsheet cells, currency scopes and interval boundaries.
7. **What an office count, a zero and an inaccessible form establish** — Test geographic identities, missing fields and conditional results.
8. **Finding evidence in two languages** — Compare exact matches, full text, latent semantics, controlled terms and explicit links.
9. **Which facts qualify for Universe** — Separate complete meaning, coverage and permission to perform an operation.
10. **Reopening a corrected quarter** — Reproduce both calculations and distinguish changes to evidence from changes to values.
11. **What compact storage buys** — Compare five layouts, their correction costs and equivalent query results.
12. **Reproducing the two fact sets** — Verify the experiment independently and inject failures that totals miss.
13. **What to publish and how to ask** — Specify placement, authority and four requests for Tabularius.
14. **Which decisions to take first** — Set a first trial, rejection rules and conditions for changing course.
15. **External evidence** — Identify the publisher statements and technical specifications supporting particular claims.

## 1. Three questions behind one number

### 1.1 Ask what must remain true if the answer is opened again

A reader can reasonably ask “What did the group disclose?”, “How much did it change on the later basis?” or “Why did our earlier note use a different number?” The first question needs an occurrence. The second needs two occurrences and a rule about their relationship. The third needs the actual earlier selection. More recent information cannot establish which inputs someone used.

| Code | Question | Smallest sufficient result | What would invalidate it |
|---|---|---|---|
| Q1 | What did the January workbook contain? | Issue, representation, sheet, cell, native token, decoded quantity and headers | A later file has the same title and another payload |
| Q2 | What did management attribute the change to? | Attributed passage, relevant qualification, period, scope and modality | The nearest named speaker belongs to another paragraph |
| Q3 | May I compare two amounts? | Identified operands, common target, permitted operation and evidence for each required relation | A later comparative uses a different perimeter |
| Q4 | What did I know at 11:00? | Cutoff policy, available revisions, actual selection if retained, exclusions, rule and output | Substituting today's restatement or equating first local processing with publication |
| Q5 | Can I reproduce the published edition? | Frozen scope, exact members, evidence and decision references, deterministic export and release authority | Same sum with one member replaced, or correct data from the wrong issue |

A direct answer to Q1 remains useful even when Q3 fails. The proposed search result should make the next supported action explicit. For example, an analyst may open a bank's disclosed ratio, see its PRC GAAP qualification and request related passages while an IFRS-only ranking remains unavailable.

### 1.2 Preserve the two working routes

**Observed.** Tabularium distinguishes selected retained originals, source-faithful readable publications, source-specific records, generated navigation and separate products. A publisher can be represented by a documented remote retrieval contract. A native readable publication can be the first retained artifact. A monthly table and a daily capture can have different preservation contracts. The economic records builder checks selected input and output identities. Its recorded availability follows local building and can survive a new build from the same source bytes. The workbook builder selects records directly and applies an availability cutoff. Neither observation establishes the time at which the issuer first made a figure public.

**Proposal.** Keep two independently usable numerical routes. On the first, open an identified source table, select native observations and, when needed, run an explicit product calculation with its own audit. On the second, apply approved harmonisation, prove membership and issue a defined set of facts. Search can point into either route and into text. A direct workbook can display a reported Russian total even when cross-region addition is prohibited. A cross-country comparison must meet its stated economic conditions even if it runs entirely in memory.

The distinction resolves a practical tension. A common long table makes calculations convenient but can repeat a workbook identifier thousands of times. A compact matrix removes repetition but leaves the economic relationships undecided. A text collection may answer a management question completely without contributing any statistical fact. These are three useful outcomes for one search interface.

### 1.3 Evidence boundary of the experiments

Public examples use the Tabularium revision `53cd4bf2e8d91119bd3a3348d736b16942efc7df`. Git blob identifiers below fix specific representations. Lines count from one, including blank lines. CSV row numbers count parsed logical records with the header as row one unless explicitly called a source row. Retained Markdown establishes what can be recovered from that representation. Publisher documents and independent copies are distinguished in Section 15. A blob identifies bytes, never the date on which a publisher made them available.

The implementation checks used the public Stratbox core obtained on 30 December 2026. Runtime examples identify the entry route and supplied inputs. The maintained account of quarterly conversion describes a direct operation, while the proposed selected-quarter procedure requires stronger proof of the common prefix and precision. This distinction matters in Section 10. Its test results and measured behaviour appear separately from target proposals. Local checks covered 81 selected Tabularium tests for path resolution, tax semantics, the two office collectors and the economic records builder, and 24 Stratbox integration and transition tests. All selected tests passed. These checks cover neither an entire application nor a production release. The experiments below ran in temporary storage, with no production database.

## 2. The smallest useful evidence model

### 2.1 Give a thing an identity when another decision can depend on it

Retain a publication once. Use a coordinate until a consumer needs to cite, qualify, revise, combine or dispute an assertion independently. This avoids assigning a durable object to every word and allows one cell to support several readings. The following are logical responsibilities. A small source can implement most of them with a few columns, a release descriptor and a list of exceptions.

| Code | Object and identity | Minimum payload | Cardinality or boundary |
|---|---|---|---|
| I | Publication act and issue | Publisher, reporting entity, family, source issue key, variant, language, release role, date with precision | A report and an independently worded results release can belong to one event and express separate claims |
| V | Publisher content revision | I, revision evidence, effective and availability assertions, replacement scope, predecessor if known | Same URL can carry several revisions. Identical payloads can serve several issues |
| R | Retained representation | V or provisional capture, digest, media type, parent identity if retained, transformation and reader, coverage and known losses | One V may have a workbook, native text or transcription. Where V is unknown keep that uncertainty |
| L | Local evidence coordinate | R plus cell, text span or graphic region, headers, nearby qualifiers and a way to verify the location | Usually an inline value. Promote a reused table or paragraph to a shared anchor |
| O | Source assertion occurrence | One or more L, source construct or predicate, subject, value or object, status, scope, time, modality, speaker and extraction identity | Multiple assertions may share L. One assertion may require several L |
| B | Mapping or calculation decision | Purpose, versioned rule, ordered operands and roles, evidence for conditions, validity, rounding, result or refusal | A difference has an opening and closing operand. A comparison may have no numerical output |
| F | Qualified fact within a target | Target definition and coordinate, exact quantity or permitted absence, origin, parent O or B, decision and alternatives considered | One qualified fact may have several agreeing contributors |
| E | Issued logical edition | Purpose, frozen contract and scope, coverage, facts and supporting decisions, prior edition, issuer, release status and restrictions | Many physical renditions can represent one E |
| A | Saved answer or analytical claim | Question, fixed selected identities, policy, evidence closure, result, display, author, limitations, cutoff and delivery reference if any | A changed interpretation can create another A even when the arithmetic is unchanged |

The model borrows the distinction among entities, activities and agents from provenance practice [E1], the idea of complementary text selectors [E2], and the use of dimensional facts and explicit duplicate policy [E3, E4]. These specifications supply useful terms. The economic validity of a mapping remains a domain decision.

### 2.2 Resolve both directions

The relationships below specify the minimal joins for replay. Read a saved answer towards its sources to verify it. Follow the same edges in reverse to locate answers exposed to a change. Keep the two uses separate in the interface.

| Code | Directed relationship | What the inverse finds |
|---|---|---|
| L1 | `A selects E.F` or `A cites O / B` | Claims relying on a member, a native occurrence or a decision |
| L2 | `E includes F`, `F qualified_by B`, `B uses (role, O or prior B)` | Editions affected by a source, dictionary, assertion or method |
| L3 | `O supported_by L`, `L within R`, `R represents V`, `V belongs_to I` | Every reading of a corrected passage or cell |
| L4 | `O qualified_by O`, `O attributed_to speaker`, `O refers_to event` | Other assertions exposed when a qualification, role or event changes |
| L5 | `V revises V`, `R reinterprets R`, `B replaces B`, `E supersedes E` | Which kind of change occurred and which history still opens |
| L6 | `A depends_on selection rule, eligible set and exclusions` | New entrants or lost candidates that can change rankings, totals and claims of absence |

Computations must have an acyclic dependency order with operand roles. Citations, translations and related events can form cycles. Traverse them with a visited set, a purpose and a limit. A translation link permits navigation. It conveys no authority to adopt a different accounting policy.

### 2.3 Preserve the distinction between an address and an identity

Use the publisher's stable issue identifier when available. Otherwise allocate one scoped identifier with evidence for publisher, entity, source family, date and variant. Preserve aliases. A path is a resolver hint. A digest verifies bytes. A capture event records when and how bytes were observed. None of the three can replace the others.

An occurrence key can be minted from a representation identity, structural coordinate, source role and extraction revision. Keep a second, explicitly reviewed continuity relation between occurrences. Resolving a moved file to identical bytes reuses the occurrence. A reparse that assigns another unit creates a new interpretation of the same location. A publisher correction creates a new V. An uncertain match gets a candidate edge and a stated reason. Recycling a formerly valid identifier for a different meaning silently corrupts old citations.

For portable checking, define exactly which strings, types, ordering, null conventions, timezones and decimal encodings a digest covers. Carry the expected digest independently of the object being checked. Bind a logical edition to its coverage and proof, and its physical rendition to byte hashes. Reordering dictionary codes may affect only a rendition. Replacing a methodological definition while retaining all numeric values requires new qualification.

### 2.4 Inherit one property at a time

Resolve the effective context along issue, section, table, column or row group, cell and specifically attached notes. Store the winning source for each property. A table may supply currency, a column an interval, the row a per-share denominator and an attached note the accounting basis. Narrow explicit language can override a compatible default. A contradiction between two equally applicable explicit statements is a conflict. An ambiguous footnote attachment requires review. Neither nearest text nor the last nonempty cell wins by default.

For each required field record `explicit`, `inherited`, `overridden`, `inapplicable` or `unresolved` with its evidence. Preserve negation, units, effective dates, denominators and qualifiers with the selected block during chunking. Do not propagate a local exception into neighbouring rows. A single cell is sufficient only when the result can still resolve all of its required context.


## 3. What the two bank extracts actually support

### 3.1 One number, two places and two roles

**Verified example A.** Sber Group's condensed consolidated interim statements for the six months ended 30 June 2026 use IFRS and show unaudited period columns. The issuer announced results on 29 July [P1]. The main extract leaves publication date empty. That later corroboration should have its own source. A blank in one extraction says nothing conclusive about the existence of an announcement.

In representation `19671fcac13e8c54f2a201316d9d1fcd6be86692`, page 6, lines 236–239 establish the four columns and general unit. The first is H1 2026, the second H1 2025, the third Q2 2026 and the fourth Q2 2025. The same arrangement recurs in note 11 on page 43. The following cross-check uses the retained text and the financial statement copy [P2].

| Code | Source line and role | H1 2026 | H1 2025 | Q2 2026 | Q2 2025 | Corroboration or limit |
|---|---|---:|---:|---:|---:|---|
| A1 | 287, group profit, RUB billion | 1,019.1 | 859.0 | 511.2 | 422.9 | Main row 222 carries H1 2026 |
| A2 | 290 and 2701, owners of the bank, RUB billion | 1,020.1 | 858.6 | 511.6 | 422.6 | Main row 223. Non-controlling interests are separate |
| A3 | 2702–2703, preference dividend deduction, RUB billion | (36.3) | (33.6) | (36.3) | (33.6) | Preserve the deduction sign and the period |
| A4 | 2704–2705, profit attributable to ordinary shareholders, RUB billion | 983.8 | 825.0 | 475.3 | 389.0 | This is the reported numerator for the basic measure |
| A5 | 2706–2707, weighted average outstanding ordinary shares, billions | 21.4 | 21.4 | 21.4 | 21.4 | Basic denominator in companion row 1513 for H1 2026 |
| A6 | 292–294 and 2708–2710, basic and diluted earnings per ordinary share, RUB per share | 46.05 | 38.59 | 22.25 | 18.20 | Companion rows 1493–1496 follow **H1, Q2, prior H1, prior Q2** |

The main extract is `2c8a6a5e946408d61e63f4edb2789c272934d0ae` and the companion is `9850de4351e713410d2e78be890580b014dccefa`. The references to the report, main template and first pass match their resolved blobs. The main capture of profit does not specify the EPS unit. The companion's basic EPS row and its structured metadata point to note 11. The separate diluted slots at rows 1497–1500 are empty. Lines 2687–2694 explain why the programme effect was immaterial and both measures were equal for this interim reporting. Keep one joint disclosure with two supported roles, plus both presentation locations. The two locations do not give independent votes for a number.

**Forward path for 46.05.** Sber's H1 issue → retained text with column headings, EPS row and note → one reported joint assertion with the literal `46,05` and unit RUB per ordinary share → approved role selection using the note → “Sber reported basic and diluted EPS of RUB 46.05 for H1 2026.” **Reverse check.** Start at the diluted claim. Require the equality qualification, confirm the first half-year column in the note, match the statement and compare companion row 1493. Ending the search at the empty row 1497 would miss the disclosure. Ending it at row 1493 alone would lack authority to assign the diluted role.

**Arithmetic control.** The displayed values give 1,020.1 − 36.3 = 983.8. Yet 983.8 / 21.4 is approximately 45.972. Under an illustrative nearest-tenth rounding assumption for both inputs, the ratio can range from about 45.862 to 46.082. This is a feasibility calculation. It neither recovers hidden precision nor establishes the issuer's rounding procedure. Keep the disclosed 46.05. A tolerance should be derived from the operand precision and rule, never from the desire to pass the check.

### 3.2 Measure how far that equality can travel

**Experiment.** Across 120 paired entity-period extracts, compare the first three columns with both templates, resolve the report citation from the main extract, verify its blob and compare the two main pins in the companion. All 120 pairs passed these checks. Parse UTF-8 with optional BOM, semicolon delimiters and quoted fields, allowing 30 million characters per field. For each companion pair rows `1493+i` and `1497+i` for `i = 0,1,2,3`. For two populated slots compare finite decimal quantities after interpreting decimal punctuation and parentheses.

| Code | Observed slot pattern | Four period roles, 480 pairs | Current year to date, 120 pairs |
|---|---|---:|---:|
| A7 | Both empty | 300 | 62 |
| A8 | Only basic populated | 128 | 40 |
| A9 | Only diluted populated | 0 | 0 |
| A10 | Both populated and equal | 13 | 5 |
| A11 | Both populated and different | 39 | 13 |

In Sovcombank's 2024 consolidated financial statements, lines 680–682 and note 34, lines 6160–6165 of `80d6968aa16cf7af0a92a261f7822941fe2cc6cd`, the values are RUB 3.52 and 3.30 [P3]. A global equality rule would fail even on populated cells. Conversely, an empty second slot does not prove a separate diluted value exists. The 39 differences describe the 52 jointly populated period roles. They do not estimate the error rate among the 128 one-sided pairs. Comparatives recur across releases and the sample is selected.

### 3.3 Separate a classification dispute from a missing extraction

Sber main row 964 carries −52.9 under changes in equity. Page 10, lines 507–509, shows cash purchases of treasury shares of (52.9) and cash proceeds of 51.1. Page 8, lines 383–384, shows a net equity effect of (2.1). Even the cash difference of −1.8 billion does not identify that net equity line. The companion's review row 7 questions the classification. Preserve the cash observation, withhold a generic equity binding and refer the definition of the target row for review. A user asking for the cash purchase can still obtain it.

A genuine omission occurs in VTB's H1 2026 group statements, page 5, lines 285–286 of `8bd0c159897241906ce567344b6fe28481a15858`. Net gain on disposal of fixed and intangible assets excluding goodwill is 0.9 for Q2 and 0.3 for H1, in RUB billion. The quarter comes first. The main disposal field at row 192 is blank. The companion flags it at row 7. Its structured row 2179 includes the quarter and two comparative 2.9 values for the relevant line, but lacks that H1 0.3. A similarly worded loss in a different activity block cannot complete the series. The pins are `e7d8b20eb7ab0b4db9d023938e2e5cb59d6720d5` and `95632721bbb3533040ffff3968858711102f530e`.

Use the following correction procedure under separate editorial authority.

1. **Identify the missing obligation.** Match the exact source line, period, activity block, exclusions and unit. Search structured entries as well as dedicated slots. A publication may be complete while its extraction is partial.
2. **Preserve the earlier decision.** Store a non-numeric review finding with the location and reason in the designated review channel. A source lookup can cite the original line immediately with a warning about extract coverage.
3. **Resolve the field's scope.** If the target requires something broader, decline the proposed binding and retain the specific disclosure. If it matches, correct the first extraction as a new revision and reassess the companion against its new pin.
4. **Recheck dependent uses.** Invalidate affected selections and missingness statements. A formula that excluded the entity may change even if none of its old operands changed. The issuer's report revision remains fixed.

## 4. How a later report changes an answer

### 4.1 A reclassification has a measurable effect on the comparison

Sber's H1 2025 cash flow statement, line 442 of `adc0dc7e49bd16c7429ff1c270359eb8f229e551`, gives 871.0 billion for the net decrease in amounts due from banks. The next H1 report explains a change in presentation of margin calls, then gives the previous amount, the effect and the adjusted comparator in note 3, lines 734–752. The cash flow statement repeats the new comparator at line 451 [P2].

| Code | H1 2025 cash flow line, RUB billion | Previously shown | Issuer's effect | Issuer's adjusted comparative |
|---|---|---:|---:|---:|
| R1 | Amounts due from banks | 871.0 | +14.2 | 885.2 |
| R2 | Other assets | −53.1 | −14.2 | −67.3 |
| R3 | Amounts due to banks | −2,194.1 | −15.2 | −2,209.3 |
| R4 | Corporate customer funds | 10.9 | +1.9 | 12.8 |
| R5 | Other liabilities | 21.6 | +13.3 | 34.9 |

The five effects sum to zero. A test limited to their combined cash movement is blind to every reclassification in the table. The first line is 230.4 in H1 2026. A difference on the H1 2026 comparative presentation is **230.4 − 885.2 = −654.8**. An analyst contrasting first-disclosed numbers would obtain **230.4 − 871.0 = −640.6**. Both calculations are reproducible. Only the former uses the revised presentation on both sides. A decline in a positive cash flow contribution is also distinct from a decline in the asset balance.

**Reverse path for −654.8.** The signed comparison points to the exact subtraction and the issuer-comparable policy. Both operands resolve to page 9, line 451. The older operand also requires note 3 and its prior-presentation link to the H1 2025 statement. Following those links forward restores the five reported effects, the chosen pair and the claim. Removing the note leaves the displayed comparative readable but breaks the explanation of the 14.2 difference. Preserve `origin=issuer_reported` and `presentation=reclassified_comparative` on 885.2. Reserve `origin=analyst_derived` for the subtraction.

### 4.2 A ratio can violate the default of its own document

**Verified example B.** Agricultural Bank of China's H-share Q1 2026 announcement, dated 29 April, identifies the group's IFRS reporting basis at line 19 of `1ec935e0e108702d499a967640f53396718eb6eb`. Printed page 7, section IV(I), line 178, assigns the cost-to-income ratio **24.01%** to PRC GAAP. The adjacent fall of **1.57 percentage points** is a distinct change assertion. Section V, line 224, limits the statement of equivalence to net profit and shareholders' equity [P4].

A document search for an IFRS announcement should find it. A ratio search should show the local basis before selection. An IFRS-only ratio comparison must decline this candidate. A statement that two other measures agree does not authorize the ratio. Dividing the neighbouring expense and revenue numbers, 53,966 / 206,345, gives about 26.15%. That arithmetic cannot establish the numerator specified by a different accounting definition.

The interim report `e3f72f4910f867d8b60de3f163cc5f302086ee43` supplies a second check. Line 484 gives 26.34%, footnote 7 at lines 528–530 specifies operating and administrative expenses divided by operating income under CASs, and the glossary at lines 175–177 connects CASs with PRC GAAP [P5]. The H1 and Q1 periods overlap. Their 2.33 percentage-point difference describes two published windows. It cannot give a stand-alone Q2 ratio. A request for Q2 requires compatible numerator and denominator amounts for both cumulative periods, with a matching basis, precision and scope. Even a matching basis label leaves that burden.

**A deceptive search hit.** The 26.15% computed above does occur as a published cost-to-income ratio. It is the H1 **County Area Banking Business** figure, lines 3292–3300 of the interim report [P5]. The numerical match is exact to the displayed precision. Both the period and the perimeter are wrong for Q1 group corroboration. It was also the top full-text hit for the unqualified English ratio query in Section 8. This is a practical reason to verify a retrieved figure even when it agrees with an independent calculation.

### 4.3 One event can acquire evidence in stages

At line 214 the quarterly announcement reports approval on 23 April of the 2025 final ordinary dividend, a future payment of RMB 1.300 per ten shares inclusive of tax, RMB 45,498 million total, and a register condition for 12 May. At line 216 it separately reports a March distribution on preference shares. Search restricted to the word “distributed” could select the wrong class.

The interim report, lines 5341–5345 and 6708–6711, states that the final ordinary dividend was distributed during the period ended 30 June. It gives RMB 0.1300 per ordinary share [P5]. Division of 1.300 by ten supplies an exact unit bridge. Agreement of class, financial year, final instalment, approval date, tax basis and total supports the event match. The arithmetic alone cannot prove payment. Record the observed approval, announced obligation, register condition and later reported execution separately. Do not assign 12 May as the payment date. A further proposed interim dividend of RMB 1.297 per ten shares at line 5347 belongs to another event.

This is a reason to keep a small event graph outside the time-series store. A reader can answer “Which announced distributions have subsequent evidence of performance?” with no harmonised statistical table. Absence of the later report would mean unverified execution within coverage.

### 4.4 An adjustment requires a named method

OTP Group's first-half 2026 results show HUF 580,303 million under a treatment allocating special items across the year and HUF 482,738 million as consolidated adjusted profit after tax. Consolidated profit also reads 482,738 million [P6]. A Boolean adjusted flag would merge two different methods. A value-based deduplicator would merge two distinct reporting roles. Preserve the three source labels, method text, HUF million and group perimeter. The difference of 97,565 million is an analyst's contrast between measures. Attributing the entire difference to one economic driver requires a reconciliation.

A common currency adds another decision. A comparison in RUB must bind currency pair direction, rate source and vintage, applicable date or averaging convention, scale, rounding and the treatment of non-trading days. A period flow and a balance at one instant may require different conventions. A ratio may be dimensionless and still depend on accounting definitions. Do not admit a currency conversion as a substitute for an accounting bridge.


## 5. How to preserve explanations, charts and estimates

### 5.1 An attribution is a claim about a statement

Sber's 28 October 2026 results release, representation `b52b9ac1a236e9e3e3abbe393074049a46d0e5e4`, page 5, line 216, reports a quarterly decline of 3.2% in the SME loan portfolio and attributes it to a review of the SME register. It also reports growth of 5.1% since year start and a level of RUB 7.7 trillion. Footnote 11 at line 250 describes the annual review by the tax service [P7]. Four distinct questions can start from this sentence.

| Code | Source assertion | What an answer must preserve |
|---|---|---|
| X1 | Reported change of −3.2% | SME portfolio, Q3 2026 against the preceding quarter, relative change |
| X2 | Reported change of +5.1% | Year-to-date comparison with another base |
| X3 | Reported level of 7.7 | Trillion RUB, period end, portfolio as defined by the bank |
| X4 | Register review cited as the reason | The bank as speaker, affected assertion X1, time, explanatory modality, source footnote and limit on inference |

**Forward path for a text conclusion.** Dated issuer release → page 5 sentence and footnote → X4 linked to X1 → rule permitting faithful indirect speech with attribution and context → “Sber attributed the quarterly decline in its SME portfolio to the register review.” **Reverse check.** Select the attributed clause, follow X4 to the quarterly percentage, verify the footnote and inspect who is speaking. The earlier executive quotation at lines 22–26 is separate. Its reference to the contribution of secured retail lending to portfolio quality is attributable to the named executive. It cannot transfer his personal attribution to page 5.

A causal estimate would need borrower-level overlaps or a documented reconciliation at constant classification, entry and exit, lending, repayments, write-offs and other changes. A public count of registered SMEs cannot decompose this bank's loan balances. Keep the explanation searchable even when that calculation is impossible. A question asking why **profit** changed cannot be answered by relabelling a portfolio explanation.

### 5.2 Give plans, figures and graphics different coordinates

The corresponding presentation, `b1cfe29f4b1a68a6403e31f46012418ded568c4e`, slide 8, contains a chart and guidance [P8]. Lines 221–231 associate the net interest margin series with Q2 at 6.69% and Q3 at 6.65%. The derived difference is −0.04 percentage points, or −4 basis points. The release independently supplies a place to check the issuer's description at line 135. They are two presentations by the same issuer. Count one business result under an explicit agreement rule.

Lines 233–237 compare **approximately 6.2%** on 29 July with **above 6.2%** on 28 October for the 2026 average. Removing the operators makes the two statements identical. Preserve the comparator, numeric threshold, period, point of communication and status. The October presentation establishes how the issuer described its prior guidance in October. Establishing precisely what was available in July additionally requires the July communication. Achieving 6.65% in Q3 does not settle the annual average.

For charts, retain page, panel, series, legend mapping, axis, units, point or interval, accompanying labels and any underlying data reference. A bounded image region or plot coordinate suffices unless the mark supports a separately reused assertion. Read an explicit label as reported. Treat a value inferred from pixel position as an estimate with calibration, resolution and uncertainty. If axes are ambiguous or a line obscures a point, preserve the chart reference and decline an exact amount. This study checked transcribed labels and the issuer's presentation text. It did not estimate values from pixels.

A strategic objective follows the same discipline. For a synthetic target of more than 100 outlets by end-2028, store the issuer, announcement date, definition of an outlet, threshold operator, horizon, geography, scenario and withdrawal evidence. A count of 100 fails the strict threshold. A revised outlet definition can prevent an assessment altogether. Keep target, later result and the rule assessing fulfilment separate. The filing's primary publication class need not change because it contains a target.

### 5.3 A global commodity estimate has more than one year

**Verified example F.** ICCO's releases in February, May and August 2026 describe the **2024/25** world cocoa balance [P9]. Read the season in the relevant paragraph. The volume label can refer to 2025/26.

| Code | Retained HTML blob and locator | Estimated 2024/25 surplus, tonnes | What changed |
|---|---|---:|---|
| C1 | `6bcb63412ec7a448e2084edf21f4060529c8e9bc`, February, second body paragraph | 75,000 | Starting estimate in this comparison |
| C2 | `079e0c17697f714c288e26bfda05422236bda85a`, May, second body paragraph | 48,000 | −27,000 versus February |
| C3 | `4f03af1cd2c9471323bfd392d3c1fd4aac36edcc`, August, surplus bullet following the 2024/25 heading | 37,000 | −11,000 versus May |

The changes are calculations across estimates of one season. There is no 38,000-tonne fall in output implied by the three surplus estimates. The August text withholds 2025/26 production and grindings. It also carries a May dateline alongside an August information reference. Keep issue identity, literal date and uncertainty separately. An ordered issue comparison can proceed. A historical claim that the 37,000 estimate was available in May must fail without independent release evidence. A value for the prior season cannot fill a withheld current-season field.

## 6. Why an October loan is easy to count twice

### 6.1 Resolve the measured period before matching the issuer's date

**Verified example D.** The Bank of Russia publishes distinct loan issuance and debt series for resident legal entities and individual entrepreneurs by activity and selected uses [P10]. For the experiment select ten 0104A issues dated 1 February through 1 November 2026 and the two 0105A issues dated 1 October and 1 November. Verify both SHA-256 digests per issue against the economic table index. Its local availability for these inputs is 23 December. A reader can reproduce these named editions without claiming that the collector knew their contents on the reporting date.

Read each sheet's title, date header and physical cells B4 through AA99 with the openpyxl read-only dimensions reset [E6]. Resolve the worksheet name and address from the evidence reference, check the workbook digest, compare each decoded value using decimal arithmetic and consume the coordinate once. There were **74,880 issuance and 29,952 debt observations**. All 104,832 matched in those rectangles, with no remaining numeric positions. This tests extraction of amounts. It does not certify every explanatory note or every historic workbook layout.

| Code | Question | Issue and coordinate | Reported RUB million |
|---|---|---|---:|
| D1 | September issuance, all currencies | 0104A, 1 October, total sheet, B4 | 7,663,124 |
| D2 | October issuance, all currencies | 0104A, 1 November, total sheet, B4 | 7,975,516 |
| D3 | October issuance, ruble scope | Same issue, ruble sheet, B4 | 7,566,268 |
| D4 | October issuance, foreign scope | Same issue, foreign sheet, B4 | 409,247 |
| D5 | Debt on 1 October, all currencies | 0105A, 1 October, total debt sheet, B4 | 91,110,656 |
| D6 | Debt on 1 November, all currencies | 0105A, 1 November, total debt sheet, B4 | 92,279,481 |
| D7 | Overdue component on 1 November | 0105A, 1 November, total overdue sheet, B4 | 3,333,905 |

**Forward path for 7,975,516.** Workbook `7cea66b173adb5627ab7ecf7210a1f0b8c9342ab` → cell B4 with the total sheet's A1, A2, A4 and B3 headers → logical record 2 of `6ee46c2a24b736c451e23587b6a2e36bff09f8ca` → exact identification of the national interval, all activities and published total currency scope → October issuance of RUB 7,975,516 million. The economic interval is 1–31 October. An optional exact conversion gives RUB 7,975.516 billion. The conversion belongs to the answer or its qualified parent.

**Reverse check.** From the result, take the edition member or source reference, resolve `reference_period=2026-10`, `measure=new_loans`, `currency_scope=total` and the national total metric. Verify the record digest, the embedded source digest and the workbook cell with its context. Choosing the filename's October would select D1, understating D2 by **312,392 million**. The stock change D6 − D5 is **1,168,825 million**. Subtracting it from D2 gives **6,806,691 million**. Calling that amount repayments would require a complete balance bridge covering valuation, write-offs, transfers, coverage and other flows.

### 6.2 Execute a join that gives the wrong answer

Load the two November issues into relations with a separate dimension for the measure inside the dimensions field. For both input relations expose reporting date as issue date, the decoded integer value as amount and the currency member as currency scope. The following is the tested join expressed with descriptive aliases. Both input rows and the output are valid SQL data.

```sql
SELECT count(*) AS pairs, sum(i.amount) AS issued, sum(d.amount) AS outstanding
FROM issuance i JOIN balances d
  USING (issue_date, subject, metric, currency_scope)
WHERE issue_date = '2026-11-01'
  AND subject = '0105a_region_001' AND metric = 'total'
  AND currency_scope = 'total'
```

The join returned **2 pairs, 15,951,032 issued and 95,613,386 outstanding**. One issuance matched both debt and overdue debt. The overdue component already belongs to total debt. Requiring the denominator's measure to be ordinary debt restores a single pair. A further decision is needed before relating an interval flow to an instant stock. For a stock comparison choose two stocks. For an issuance comparison choose two equal-duration conventions. A rate involving a stock must define opening, closing or average exposure and any annualisation. A one-to-one join checks cardinality only.

The published currency total exceeds D3 + D4 by one million. Across 24,960 subject–activity–month triples, total less the two components was −1 in 276 cases, zero in 24,410 and +1 in 274. The residuals are compatible with rounded presentation under plausible rules. They do not prove which rounding procedure the publisher used. Keep the published total and the residual evidence. Rebuilding the total from parts changes 550 reported values.

### 6.3 The same raw token can mean zero or twenty-nine

A second pass read the underlying worksheet XML and shared strings directly [E5]. For each issue, select the sheets in workbook order, resolve their package members, and use each cell's type before interpreting the value element. The 74,880 issuance records all matched their raw value elements. The following three cells are on the ruble sheet of the 1 February issue for January 2026.

| Code | Cell | Stored token | Interpretation | Record value |
|---|---|---|---|---:|
| D8 | D6 | `29` | Shared-string index 29, whose text is `0` | 0 |
| D9 | G6 | `0` | Numeric zero | 0 |
| D10 | Z11 | `29` | Numeric twenty-nine | 29 |

Of 33,908 decoded zeros, **8,493** used shared-string index 29. Another **89** cells used 29 as a number. Neither treating all raw tokens as numbers nor globally replacing 29 with zero works. The raw and value strings differed on 8,516 rows, including 23 other lexical cases. The token `1.09869e6` in the total sheet's E4 decoded to `1.09869E+6`. In the tested SQLite build a direct integer cast of the latter produced 1. Its exact value is 1,098,690 [E7]. Decode first, check integrality and range, then select an integer representation if justified.

The record can preserve a decoded number without retaining the type as a dedicated column when the workbook remains resolvable. A portable explanation of **why** it decoded that way needs the workbook or a verified type and shared-string reference. Byte recovery of the CSV alone cannot recreate workbook formatting. In the ten total sheets five territorial labels per issue had four leading spaces absent from the record label, at subject ordinals 25, 26, 70, 71 and 72. The checked adapter accepts that exact indentation difference and retains the original location. A general whitespace-stripping rule could erase evidence of nesting elsewhere.

### 6.4 Never identify a series by a sheet or row ordinal alone

For the first six economic months the all-currency B4 row is logical CSV record 4,994. From the July observation, issued on 1 August, it is record 2. Selecting the first data row in each file gives 68,054,369 million across the ten periods. Selecting the national all-currency total by identity gives 70,540,714 million. The silent shortfall is **2,486,345 million**. Every wrong row still has the right country, denomination, activity, measure and interval.

Retain physical order for reconstruction and use explicit sheet meaning for selection. A lookup cache keyed only by subject, metric and date will additionally merge three currency scopes and, in the debt family, two different measures. Check uniqueness at the exact requested grain before making a total available.


## 7. What an office count, a zero and an inaccessible form establish

### 7.1 Equal national numbers can hide incompatible geography

**Verified example C.** On 1 December 2026 the Bank of Russia bank-by-region capture `9776738ad25b5291502632a75b13138e49d18750` has 2,194 rows for 358 registration numbers. The monthly territorial representation `ab169f7d2fa54c70b29b3eeedcbcebed3a55bfb0` has 92 data rows. The daily date identifies a capture. The monthly date identifies an official reference instant. The live pages describe the two publication families [P11]. The historical comparison relies on the retained representations. A reader cannot recover the entire original web page or worksheet from these CSVs.

Sum the numeric tokens of the three shared categories in the daily capture. They give 358 head offices, 362 branches and 20,460 additional offices, the three values on the monthly national row. In the daily table the total for these categories is 21,180. The monthly row also has 37 representative and 463 mobile offices. These counts cannot be assigned to banks from that table. The daily registration number 1481 in Moscow appears at physical source row 323 with 391 additional offices and 394 units across the three categories.

| Code | Comparison of additional offices | Daily grouping | Monthly rows | What the numbers establish |
|---|---|---:|---|---|
| G1 | Arkhangelsk | 148 | 27–29 give 161 including Nenets, 13 in Nenets and 148 excluding it | The literal area name selects the inclusive monthly perimeter |
| G2 | Tyumen | 192 | 72–75 give 527 inclusive, 238 in Khanty-Mansi, 97 in Yamalo-Nenets and 192 exclusive | The two autonomous territories account for the difference |
| G3 | National check | 20,460 | Summing every territorial row except Russia gives 21,148 | The 688 surplus equals 161 + 527. Both inclusive totals were counted again |

Of 78 shared literal territory labels, two gave different numeric sums for additional offices. A near-perfect join rate cannot warrant a geography dictionary. Preserve inclusive and exclusive rows, effective boundaries and the relationship between them. To compose a region from components require disjointness and coverage for that date. A renamed territory with unchanged boundaries may permit a reviewed identity. A split mid-interval requires native subperiods or an explicitly qualified allocation. No proportional reconstruction belongs in records.

### 7.2 How many banks can be compared without filling a blank?

The sample contains 29 daily captures between 1 and 30 December 2026. The capture for 2 December is absent. There are 19 distinct payloads. Captures on 18–21 December have identical bytes. Share storage if desired, but retain four dated observations of availability. A missing capture cannot be backfilled by copying either neighbour.

**Paired experiment.** Select 16 December `a2c1f7b37447ed7b6a3a6f72d4e3504d927153cb` and 30 December `0eb821e9e68dcd4564e49e53a593aeb7b56f2e14`. Verify uniqueness of bank registration number and territory label, compare each bank's set of territory labels, then the bank names and the additional-office tokens. The comparison concerns the rows observed at the two captures. It does not prove a branch opening date or continuous presence.

| Code | Policy or exclusion | Banks | Increase | Unchanged | Decrease |
|---|---|---:|---:|---:|---:|
| G4 | Same territory set, consistent name, all additional-office cells numeric | 170 | 7 | 149 | 14 |
| G5 | Same territory set, at least one blank, conditionally resolved by the row constraint below | 175 | 0 | 174 | 1 |
| G6 | Changed territory set, withheld from this comparison | 13 | Unknown | Unknown | Unknown |
| G7 | Conditional coverage G4 plus G5 | 345 | 7 | 323 | 15 |

For G5 assume the daily row total covers exactly three exhaustive, disjoint, nonnegative categories. Subtract the sum of disclosed numeric components from the published row total. The residual was zero for every checked row on all three dates, including 225 blank additional-office cells on each date. Under the assumption every missing component in such a row is bounded above and below by zero. The **derived bound** belongs to a separate method. A blank token stays blank. If categories overlap, an unknown fourth component exists, the total is suppressed or the equality fails, withhold the inference. Even a positive residual with two blanks generally leaves multiple feasible allocations.

The seven positive changes in the strict group were registration numbers **1000 (+12), 2673 (+4), 2807 (+3), 1885, 2438, 2772 and 3300 (+1 each)**. VTB, 1000, moved from 1,926 to 1,938 across 89 matching territories. Sber, 1481, moved from 9,510 to 9,417. These are counts of additional offices in a specific comparable set. The equality of the two positive lists is a sensitivity result. It cannot certify the excluded banks. A broader “all banks” claim must keep open the possibility of additional increases.

### 7.3 A tax form can be absent, narrow or explicitly zero

**Verified example E.** Read the first geographic data row, Russia, across 179 retained Form 1-YUR tables. Validate the first 178 canonical CSV digests using the dated mapping `c865438f60a3ab8d0fef3d843136323ee9a1f6ed`, which runs through 1 November 2026. Resolve the 1 December issue through the subsequent publication event `fns-1yur-01cc1844bb65fe7a0287`. Its CSV digest matches `29ef507fc2da899b017d19485f511c9272d2b5103ab8b163d5a164b522fb84c7`. Looking only in the historical mapping would miss a valid subsequent observation. The publisher's dated listing corroborates that issue [P12].

| Code | Field or period | Observation | Permitted interpretation |
|---|---|---|---|
| M1 | `le_bankruptcy_proceedings__additional_liability_company` | 108 absent headers, 27 numeric zeros, 44 other numeric entries | A zero-fill importer would manufacture 108 zeros and show 135 in total |
| M2 | 1 January 2012, `ab655697a05bd7728841b39675a927122e363f8b` | 24 columns, no comparable bankruptcy-proceedings field in the retained profile | Answer “no admitted source field for this issue.” Do not infer the economic state |
| M3 | 1 December 2026, logical row 2 | Source alias `c08_1131` has 0. The all-kinds proceedings count is 34,476 | Retain the published category zero separately from the population total |
| M4 | 1 June 2019 | Four columns, compared with 68 in May and July | A dated restriction is required even within the same taxonomy epoch |
| M5 | 1 July 2015 | No retained issue in this history | Keep an uncovered date. Do not construct a row or assume the publisher never produced one |

Non-ceased entities in 2012 use a different underlying total code from the 2026 total. The alias supplies source identity under the dated classification. It cannot guarantee that the rules for the two populations are constant. A total of non-ceased entities also cannot establish the number economically active. Source codes, geography labels, positions and perimeters matter when aggregate rows have empty codes. The digest check establishes local replay of selected records. It does not reproduce the original unretained archive.

### 7.4 A remote contract can be replayed as a request even when its answer cannot

The Bank of Russia's Form 0409101 bridge, blob `9526660c0267704f927fb74624f8ec162a35ab7c`, describes retrieval. In a live check, a direct request initially failed through the reading service. Following the institution's reporting index to the same date succeeded [P13]. For Sberbank, registration number 1481, 1 December 2026, account **106, asset side**, columns 6 and 21 showed opening and closing totals of 599,754,509 and 624,436,547 **thousand RUB**. A failed request did not establish a publisher outage. A successful alternative did not establish that undated future retrieval will return identical bytes.

Retain the institution resolution, reporting date, side, account as text, column, unit, disclosure regime, retrieval time and result status. Include the permitted response or a fixed evidence extract and digest if historical replay matters. The bridge alone cannot reproduce those cells offline. If all allowed routes fail, return `retrieval_unavailable`. A confirmed disclosure restriction is a separate outcome. An available earlier response can answer a labelled historical question. It cannot answer an unqualified request for fresh data.

### 7.5 Keep absences on the axis that failed

| Code | Axis and example | Result and action |
|---|---|---|
| N1 | Value, explicit numeric zero | Retain zero, source type and text. Permit arithmetic under the measure rule |
| N2 | Representation, visibly blank or dash | Preserve the token and local legend. Meaning stays unknown unless established |
| N3 | Applicability, source says irrelevant | Record inapplicability with evidence. Exclude from the denominator only by rule |
| N4 | Disclosure, deliberately withheld or explicitly undisclosed | Record the named scope and marker. No value. Preserve restrictions across channels |
| N5 | Collection, expected issue or field absent | Report the missing obligation. Distinguish an unavailable issue from a classification omission |
| N6 | Extraction, observed in source but missed in a pass | Cite the source and flag an extraction gap. Revise the extraction independently |
| N7 | Meaning, unresolved assertion or unknown truth | No positive or negative claim. A Boolean false requires affirmative evidence of falsity |
| N8 | Mapping, no valid counterpart | Native observation remains readable. Refuse the requested correspondence |
| N9 | Competition, incompatible values on one claimed coordinate | Keep candidates, withhold a winner until precedence or reconciliation is justified |
| N10 | Access, unavailable or unauthorized | Scope the response to permitted evidence. No inference about the hidden population |

A single nullable number cannot distinguish these states. Use a typed status for the occurrence and separate results for coverage, retrieval, mapping and the requested action. An explicit source suppression may itself qualify as an absence fact. Failure to download a file cannot.

## 8. Finding evidence in two languages

### 8.1 A catalogue finds a document. Which part can support the answer?

Start with publication identity, source series, languages, dates, coverage and available operations. Maintain separate fields for publisher jurisdiction, reporting entity, document family, reporting basis and economies covered. A Chinese H-share announcement and its prudential disclosure can be neighbours without being interchangeable. An entity alias should respect parent versus subsidiary, changes of name and effective dates. Keep bank registration numbers and legal registrations in their respective namespaces.

Expose short evidence results with the matched terms, local context, actual role, score where applicable and reasons a requested use is unavailable. An exact series query can bypass text retrieval. A cross-language query needs concepts or a tested multilingual retrieval method. Neither can supply a missing proof of equivalence.

### 8.2 A small retrieval experiment with difficult neighbours

Use five representations in this order, identified above. Sber H1 statements (S), Sber Q3 release (R), Sber Q3 slides (P), Agricultural Bank of China Q1 announcement (A) and H1 report (H). Keep each physical line with at least 30 characters after trimming and a nonempty normalized form. Apply Unicode NFKC, case folding and space-join runs of alphanumeric characters excluding underscore. This gave 2,629, 202, 440, 287 and 7,490 lines respectively, **11,048 candidates**. Short headings remain available when expanding evidence even if they do not enter the index.

Eight known-location tasks used a source-language phrase and a translation. The target is a **particular** disclosure. Other semantically related passages are useful candidates but do not score as hits. The table gives English glosses, acceptable one-based line numbers and a lossless recipe for the Russian probes in Section 12.

| Code | English probe | Target | Context required to use it |
|---|---|---|---|
| S1 | basic and diluted earnings per ordinary share | S 292–294 or 2708–2710 | Joint row and equality note |
| S2 | margin calls reclassification | S 734–740 | Note, comparative table, current and earlier statements |
| S3 | SME register revision | R 216 | Attributed quarterly change and footnote 11 |
| S4 | average net interest margin | P 237 | Guidance heading, dates and operators |
| S5 | cost to income ratio | A 178 | Local PRC basis and scope of equivalence |
| S6 | final cash dividends | A 214 | Approval and future ordinary distribution |
| S7 | distributed during the period | H 5341–5343 or 6711 | Class, year, approval and distribution language |
| S8 | operating and administrative expenses | H 528–530 | Footnote 7, ratio row and CAS glossary |

Run three unassisted rankings. Count a hit when one of the first three results is an accepted line. Exact search uses normalized substring and source order. SQLite FTS5 uses the default tokenizer, quoted tokens joined by OR, ascending default rank then row ID [E8]. Latent semantic analysis fits default word TF-IDF on the same strings, followed by randomized truncated SVD with 96 components, five iterations and seed 42. Normalize document and query projections, rank by descending cosine with stable ties, and discard scores at or below 0.000001 [E9]. The vocabulary had 8,709 terms.

| Code | Method | Source language, hits out of 8 | Translation, hits out of 8 |
|---|---|---:|---:|
| S9 | Exact phrase, source order | 7 | 0 |
| S10 | FTS5 over all five documents | 6 | 0 |
| S11 | Latent semantic analysis on this collection | 2 | 0 |
| S12 | FTS5 restricted to the specified document before taking three | 7 | Unmeasured without aliases |
| S13 | Fixed bilingual phrase pairs and known document, then FTS5 | Same source queries as S12 | 7 |

Reversing candidate order reduced exact-search hits from seven to six. The apparent strength of a phrase copied from a known report is fragile. FTS5 returned the county business figure first for S5 and a later dividend announcement for S6. Even after limiting to the correct document, the long paragraph at A 214 lost the top-three contest. All eight cross-language misses occurred even though the desired passages were present. S13 supplies both a perfect phrase translation for these prompts and the document identity. It is an upper-bound exercise for this particular dictionary and route. No external embedding model, user trial or held-out accuracy estimate is implied.

### 8.3 Test the dependency links separately from retrieval

A second prototype encoded the eight answer requirements as 20 named roles and 20 links to source spans in SQLite. For each answer join its required roles to their locators and compare the resulting set to the independently fixed list in the last column above. Two roles can point to the same line, as approval and future payment do in S6. Initially all eight had their required links. Successively remove the EPS note, SME footnote, guidance headers, Q1 equivalence restriction, distribution evidence and ratio formula. The count of incomplete answer paths rose from zero to six. The text index was unchanged.

This is a test of dependency completeness with manually supplied links. It does not measure automatic relationship extraction or whether a human reviewer chose sufficient evidence. A row join can check completeness for one hop. Recursive traversal is useful for correction impact, successor events and multi-step derivations. Use typed link tables with reverse indexes first. A graph engine earns its maintenance cost only if representative variable-depth questions demonstrably exceed the memory or latency budget after ordinary indexing.

Use a separate discovery score and eligibility result. An exact locator can resolve a wrong issue. A plausible semantic match can support the opposite claim. Rerank for the requested issuer, reporting role, period, basis, modality and language. Return a candidate with matched and missing properties, expand its decisive context, then verify the selected role. An uncertain alias can request clarification. It must never silently become a mapping.


## 9. Which facts qualify for Universe

### 9.1 Define the target before looking at the result

**Recommendation.** Universe should contain only fully harmonised facts for a declared purpose. A narrow, explicit target can be complete. An open-ended pool of partially mapped source rows cannot be made complete by calling it an edition. A staging database may keep native occurrences, errors and candidate links beside a fact table. A facts query must address a qualified relation in a specific edition.

Harmonisation begins after a parser has returned a native table. It may run immediately in memory or later from records. Bind a source layout to native meanings, then bind those meanings to a target with its own definitions. Reordering source columns should require a reading change. An unchanged column whose population has shifted requires a new interpretation. Saving a file between the two decisions is optional.

| Code | Admission obligation | Positive evidence | Failure and fallback |
|---|---|---|---|
| U1 | Source and representation | Issue, variant, reader, revision, valid digest, resolvable coordinates and sufficient context | Return the deepest verified locator. Hold the fact if the required step cannot be verified |
| U2 | Construct and operation | Exact definition, unit dimension, stock, interval, cumulative, ratio, count or index, permitted operations | Keep distinct candidates for ambiguous labels. Do not sum ratios or repeated snapshots |
| U3 | Subject and scope | Entity, group versus legal bank, population, geography, boundary epoch, ownership or consolidation, activity, currency scope and all required breakdowns | Refuse an unmapped subject, overlapping sum or implicit total |
| U4 | Time | Instant or inclusive interval, reset, calendar, frequency, observation versus reporting date, information cutoff and time precision | Refuse incomplete windows and unjustified date shifts |
| U5 | Quantity | Literal and decoded quantity, currency, multiplier, denominator, sign, precision, bounds and approved conversion | Refuse unknown scale, overflow, ambiguous sign, unsupported rounding or guessed currency |
| U6 | Method and vintage | Definition, accounting basis, methodology, dated taxonomies, status, measurement role, comparative presentation and source priority | Restrict the use or request a reviewed bridge. Keep legitimate alternative methods separate |
| U7 | Parentage and authority | Reported, publisher-adjusted, analyst-derived, estimated, reconstructed or forecast, exact parents and rule, acceptable evidence for this use | Preserve a qualified claim outside the target or record a refusal |
| U8 | Membership and joint controls | Expected key set defined before acceptance, unique winners, required alternatives, valid residuals, contributor evidence and explicit exclusions | Block the affected unit. Issue a smaller scope only under a separately approved request |
| U9 | Use and issuance | Named issuer, permitted audience and evidence projection, verification, release receipt and valid predecessor | Keep the local candidate private or unpublished pending authority |

Let `P(C,x)` be the required properties and their prerequisites for candidate x under contract C. Evaluate every property against the entire measured interval. Let `K(C)` be the independently specified required coordinates, including only absences explicitly admissible for this purpose. For open populations, the basis can be a verified complete issue and an explicit membership rule. Inventing a full Cartesian product would create spurious obligations.

```text
eligible(x, C) = every member of P(C,x) has a valid proof
complete(E, C) = every member is eligible
                 and keys(E) equal K(C) with exactly one resolution per key
                 and all joint checks pass and exclusions are accounted for
issuable(E, C) = complete(E, C) and authority and disclosure checks pass
usable(E, operation) = required edition is pinned
                       and the relation between these operands is justified
```

An accepted national stock can still be ineligible for addition across months. Two individual flows can pass every property and still overlap. A zero denominator must block a ratio even when both input facts qualify. Require coverage and operation evidence at the point where they matter.

### 9.2 A concrete small edition with an enforceable boundary

**Experimental contract I10.** Compare reported monthly loan issuance for the source-defined Bank of Russia 0104A territorial positions from January through October 2026. Require the total activity column, total currency scope, resident legal entities and individual entrepreneurs, nominal RUB with multiplier 1,000,000, exact integer coefficients, interval flow, reported status and the ten pinned named issues. Adopt the published positions as the target geography for this purpose. No cross-publisher geography, sum across levels, constant real purchasing power or historical availability claim is admitted.

1. **Declare membership.** Expect subjects `0105a_region_001` through `0105a_region_096` for each of ten complete calendar months, exactly 960 members. The subject code retains the 0105a prefix used in the records under the published-region namespace. Inferring the workbook family from the prefix would select the wrong family. Each issue belongs to the first day of the following month.
2. **Prove identity.** Check the native period and A2 month header, A1 unit and population, total currency sheet, B3 total and B4–B99 values and labels. Keep the 96 source labels, kinds, parents and order under a pinned dictionary. Compare them across all ten issues. Require equality after the five explicit indentation exceptions in Section 6. Treat a new layout as unreviewed.
3. **Keep the narrow boundary.** The 96 positions comprise one national total, eight district totals, 82 rows classified as regions, three included autonomous areas and two exclusive parent areas. The 74,880 source records remain accessible. The other 73,920 rows fall outside I10 by design. They are neither rejected data nor missing facts.
4. **Issue only on success.** Test membership and all evidence links before naming the result. A missing October row blocks I10. A separate January–September request would have 864 required members. It cannot inherit the identity of I10. The experiment demonstrates technical qualification against the stated fixture. No issuer approved a public edition.

For I10, two versions of a method can coexist only with distinct method coordinates or separate editions. A genuinely equivalent second source can add a contributor after a documented equivalence decision. If two amounts compete at the identical qualified coordinate, use an explicit revision or precedence rule. Otherwise retain the conflict outside the accepted set. An average is a new method with different evidence.

A change to the proof of one territory can invalidate the cross-period series while leaving the ten direct source lookups intact. Freeze replacements as successors with a difference in membership, values, evidence, methods and permitted uses. Keep a withdrawn edition identifiable with its warning. Opening an earlier answer should never silently substitute the successor.

### 9.3 Test the boundary against the existing implementation

**Observed in code.** Stratbox can register a model and mappings, stage source observations, store a local SQLite snapshot and distinguish facts, observations, conflicts and restrictions. It checks declared measure signatures, dated mappings, certain qualifiers and optional expected coordinates. Direct record snapshots can also feed workbook scenarios. Several compact reader profiles support particular uses only. A compact file cannot be assumed to have a general Universe adapter.

**Executed.** In an isolated local space publish a one-row external CSV carrier for each trial, based on the November national issuance row. Use a single test target, a model for metric `total` and measure `monthly`, flow in RUB at scale 1,000,000, and a mapping from the national subject to `rf` valid from 1 January through 31 October. Ask for strict integration, at least one fact, and an expected key containing entity, measure, interval start, end, kind and perimeter. This exercises the generic external-row route. It does not evaluate all domain readers.

| Code | Change to the one-row input | Observed outcome | Consequence for I10 |
|---|---|---|---|
| U10 | Original period encoded as a JSON pair in one CSV field | Missing identity error on this route | Use an adapter to supply explicit interval endpoints. Preserve the native encoding |
| U11 | Expand start and end into separate fields | One fact, 7,975,516. The same value reopened from the saved snapshot | Opening the snapshot and reading the associated evidence worked |
| U12 | Supply the ruble row instead with the same model | One fact, 7,566,268, correctly marked with ruble scope | The expected key could not express the total currency requirement. Reject this candidate for I10 |
| U13 | Shorten the end to 30 October or change the scale to 1,000 | Each failed with unresolved inputs | Keep the strict checks and the independently expected interval |
| U14 | Replace the evidence locator with an unresolved synthetic string in a newly stored test input | One fact and one stored supporting observation remained readable | Check resolution to publisher evidence independently. A verified input file can contain an unusable citation |

Strict processing upheld the constraints supplied to it. Its expected key in this experiment has no currency-scope column. The difference is between verification of an input carrier, the meaning of the requested subset and the sufficiency of evidence. A caller can enforce a fuller key and verify upstream references before integration today. Adding an expected dimension key to a future contract is warranted when several callers repeatedly need that check.

## 10. Reopening a corrected quarter

### 10.1 Keep two chains even when June is unchanged

**Synthetic case.** All times are on one day in one declared clock. Assume complete comparable calendar-year cumulative amounts in million RUB and immediate observation at the stated publication times. In a real history, record source publication, first successful observation, admission and use separately. Selection as known to a particular analyst requires that analyst's information set.

| Code | Observation time | Physical capture | Content and operands | Qualified calculation and action |
|---|---|---|---|---|
| V1 | 09:00 | File A at the recurring address | Revision a, March 100 and June 260 | Admit both complete YTD windows for the example |
| V2 | 11:00 | Select A | `a.June=260` and `a.March=100` | `B1 = 260 − 100 = 160` for 1 April–30 June. Save A1 with the two operands |
| V3 | 15:00 | File B at the same address | Revision b, March 130 and June 260 | `B2 = 260 − 130 = 130`. The signed change relative to B1 is −30 |
| V4 | 16:00 | File C, different packaging | Verified content of b, same values, scope, status, method and notes | Log another capture. Reuse the qualified result with separate physical evidence |
| V5 | Concurrent failure | Independent publisher unreachable | No new evidence from that publisher | Keep the last confirmed state and a failed check. Withhold a result requiring fresh joint evidence |

The June-only test returns 260 in both cases. A filter that reads only April–June can exclude March entirely. Derive the operand set from the calculation before reading the output window. Reconcile dates to 31 March and 30 June inclusive, same reset and same population over the common prefix. If June redefines the first quarter and no compatible opening is known, subtracting two apparently valid totals is unjustified.

An unchanged June value can share its numerical payload. Each revision still needs its own assertion that June belongs with that March basis. A later patch affecting only March must declare how other members are inherited. A complete replacement that drops March must never silently inherit it. Repackaging is safe to collapse only after comparing the relevant semantics, including notes, unit, status, classification and coverage. If a reader cannot inspect a changed note, use `change_unclassified` and verify again.

### 10.2 Replay the arithmetic, the selection and the explanation

**Local execution.** A synthetic history selected the last eligible release before each cutoff and computed separate digests for a packaging tag and the economic body. The Stratbox timeseries aggregation operation then received the two monthly labels March and June, type `flow_ytd`, quarterly difference, and both requested output bounds set to 30 June. The run returned **160, 130, 130** at 11:00, 15:00 and 16:00. Reopening the 11:00 selection returned 160. The output detail recorded 30 June followed by 31 March. Its assessment remained unknown on the supplied unassessed series. Arithmetic success did not supply the missing independent assessment.

With March set to missing, the result was absent, the assessment partial and the missing date 31 March. With a reported March zero, the result was 260. Removing the morning issue from history left no eligible input at 11:00. A saved answer alone can then establish what the note said. A retained authorized extract with the two amounts and sufficient context can reproduce the arithmetic. A hash alone cannot recover the old amounts. If neither prior inputs nor answer are retained, the contemporary state cannot be reconstructed from the later workbook.

Save an answer with its question and policy, both operand citations, method, assertion of comparability, exact arithmetic and rendered words. Retain the selected edition and an explicit rule for optional refresh as separate objects. Offer three actions, **open what was used**, **repeat the same method with revised evidence** and **adopt a different method**. The first is historical, the second tests sensitivity and the third requires a new decision.

### 10.3 Which consumers actually need review?

Changes have at least four independent effects. Compare bytes, decoded assertions, supporting decisions and the truth conditions of the answer. Preserve a reason for each effect.

| Code | Change | Recheck | What can survive |
|---|---|---|---|
| V6 | March corrected | Q1, Q2, any ratios, forecasts and wording using those values | June YTD as an amount, subject to renewed membership proof |
| V7 | March and June both increase by 30 | Both operands, citations and any claim about unchanged inputs | The Q2 difference of 160 can survive after recomputation |
| V8 | A bilingual alias changes | Unresolved searches and saved dynamic selections | A fixed observation selected before the rename |
| V9 | One excluded bank becomes eligible | Denominator, ranking, completeness and absence claims | A fixed single-bank observation with no population dependency |
| V10 | A local accounting override changes with the number fixed | Target admission, benchmark and downstream language | A faithful statement of the older version, with a revision warning |
| V11 | A parser changes the sign with publisher bytes fixed | Dependent extractions, mapped facts and products | The underlying publication revision |

For a negative assertion or ranking, record the eligible population and exclusion rule as dependencies. Reverse traversal of the previous winners alone misses a new entrant. For small releases compare a selective update with a complete rebuild. Fall back to the full rebuild when a dependency cannot be enumerated or the two sets differ.

### 10.4 A forecast should survive a revision of the actual

Suppose an approved forecast was 150. Using forecast minus actual, the score against first-known Q2 is −10. The score against the corrected Q2 is +20. The sign reverses with no change in forecast quality assumptions or wording. Keep both evaluation vintages, the forecast's information cutoff, the actual selection and the scoring convention. A substitution after the forecast cutoff introduces hindsight.

For a new forecast round, start with the prior issued material and separately carry unresolved questions. Rebind concepts and dates when cells move. Approval, personal assignments and distribution permissions have their own validity. A revised actual can reopen a comparison or a sentence. It cannot confer approval on an edited forecast. An issued forecast may enter a separately qualified forecast relation with its scenario, issue and scope. Draft assumptions, discussion and private decisions stay outside the public factual edition.


## 11. What compact storage buys

### 11.1 Hold the source contract constant

**Local benchmark.** Use the same ten 0104A CSVs as I10, all three currency scopes and all 26 activity positions, in chronological issue order. Each has 96 geographic positions per sheet, 7,488 rows and 26 fields. That is **1,946,880 field positions** across 74,880 records, excluding headers. All layouts must recover the full CSV including field order, spelling, raw tokens, status, references, annotations and row order. This is a more demanding criterion than equality of the economic column. It is also narrower than reproducing the XLSX from the CSV.

| Code | Physical layout and reader | Reproduction choices |
|---|---|---|
| B1 | UTF-8 CSV per issue, Python | Direct binary copy for staging. Parse quoted multiline fields with newline handling enabled |
| B2 | Gzip CSV per issue, Python | Level 6, timestamp zero, same CSV reader after decompression |
| B3 | Matrix CSV, sparse differences, issue JSON and shared dictionaries | Use the checked compact codec described below. Keep all dictionaries, one matrix and one difference table per issue |
| B4 | One Parquet per issue, DuckDB for queries | PyArrow string columns, Zstandard level 3, dictionary encoding and statistics enabled. Preserve row sequence |
| B5 | SQLite row store | Integer primary key for order, all 26 fields as non-null text, 4,096-byte pages, one transaction. Unique index on subject, metric, dimensions and reference month. Second index on reference month and dimensions |

The compact codec tested here is fixed by archive blob `f5785c18e319b2d891fab763bbc9b850887bb677` and the SHA-256 of its Python matrix codec `7f9520b630887adeececfaf00b1576f16fc7bdd59052bcbb5da010a7c699fa2b`. Its scope is the reviewed workbook family. A reader can also reproduce the representation by following these steps.

1. Store the original column order and seven repeated properties, measure kind, perimeter, period kind, scale, subject namespace, unit and default value status. Retain the 26 ordered source activity names, metric keys, labels and orders. Store the 96 subject codes, kinds, labels, orders and parents separately. Share dictionaries by exact serialized content.
2. Keep the source digest, input name, input CSV digest, period representation, reference month and reporting date per issue. Resolve each named sheet to its dimension string and original title. Use compact UTF-8 JSON with insertion order, no ASCII escaping and no extra separator spaces.
3. For each consecutive group of 26 cells write sheet, physical row, original region label and the 26 raw tokens. Store exceptions by sheet, row and column for differences between token and value, non-default status or annotation. Encode a changed value as a JSON string so an empty literal remains distinguishable from no override. Intern repeated notes within an issue, replacing the exact workbook digest with a reversible placeholder.
4. Rebuild in original order from the dictionary and matrix. Resolve columns B through AA and rows 4–99. Apply exceptions exactly once. Restore digest references and annotations. Serialize using ordinary minimal CSV quoting and LF endings. Verify the byte count, digest and actual bytes independently. For a new layout, reject unexpected ordinals, widths, note placeholders or duplicate exceptions until handled explicitly.

The measured layout stores **441,210 bytes** of matrices, **303,237** of differences, **96,973** of issue descriptors and **30,509** of shared dictionaries. Omitting the differences would discard, among other things, the explanation of the 8,493 zeros. A compact scheme that only saves a table of displayed numbers solves another problem.

### 11.2 Size and cost of retaining a correction

The machine used CPython 3.12.16 on Linux, AMD EPYC 9V74, a memory-backed temporary filesystem, SQLite 3.55.0, PyArrow 25.0.1, DuckDB 2.0.1 with one query thread, openpyxl 3.1.5, NumPy 2.3.5 and scikit-learn 1.8.0. The host was shared. Time with a monotonic performance counter. Report the median of three fresh sequential builds. The CSV entry is a copy baseline. The builders include reading and writing and the SQLite indexes. The separate replay column is a single reconstruction and readback pass over the ten issues including the reference comparison.

| Code | Stored files | Initial bytes | Median build ms | Replay ms | Bytes added to retain both editions by whole-file identity |
|---|---:|---:|---:|---:|---:|
| B1 CSV | 10 | 81,968,265 | 36.71 | 72.12 | 8,198,202 |
| B2 Gzip | 10 | 1,596,776 | 663.36 | 329.44 | 159,329 |
| B3 Compact | 35 | 871,929 | 2,017.08 | 2,855.12 | 54,151 |
| B4 Parquet | 10 | 638,009 | 3,752.03 | 3,045.06 | 62,915 |
| B5 SQLite | 1 | 112,967,680 | 3,902.89 | 2,965.07 | 112,967,680 |

B3 reduced the raw bytes by a factor of **94.0**. B4 reduced them by **128.5**. Compressing each of the 35 B3 files with gzip level 6 produced 157,082 bytes in an additional size-only trial. The two B5 indexes consume 9,691,136 and 6,037,504 bytes. B5 intentionally indexes the repeated source strings. Its size must not be extrapolated to a normalized fact database.

**Correction procedure.** In a synthetic copy of the 1 October issue, increase the September national total B4 from 7,663,124 to 7,663,125 and the ruble B4 from 7,170,822 to 7,170,823. Leave the foreign value unchanged. These two changes preserve the currency check. Repackage the workbook, reissue the two raw and decoded tokens and replace the old workbook digest in the records and embedded references. Check the three B4 values in the changed workbook. This is a storage perturbation of one period. It makes no claim to a fully reconciled publisher revision across geography or activity.

Rebuild each layout and reopen all ten files or groups again. All original and modified source CSVs recovered byte for byte. Compute incremental bytes as the sum of new files whose complete byte identities are absent from the previous set. This excludes the common publisher archive, runtime, file names in the filesystem, filesystem allocation, caches, Git packing and release infrastructure. It includes the layout's descriptors, internal indexes and data dictionaries. The successor totals for B1, B3 and B5 were unchanged in size. B2 grew by 26 bytes and B4 by two. Net size change is a poor estimate of how much has to be delivered or retained.

Only the compact matrix and issue descriptor changed. In a separate page comparison, 2,368 SQLite pages differed at the same offsets, or 9,699,328 bytes. That measures potential page reuse under this rebuild only. It is neither the cost of a transaction log nor an implemented incremental distribution protocol. A live local writer need not republish a monolithic database on every change.

### 11.3 A correction can affect every reference and a single selected value

All **7,488** evidence references changed in the September file. Embedded digest strings changed in **168** annotation fields. Only **two** raw tokens and two decoded amounts changed. Exactly **one** changed amount belongs to I10. Comparing only row hashes would schedule thousands of numerical changes. Comparing amounts only would leave every old locator attached to the wrong edition.

Keep a content identity for each reusable value block and a separate binding from the issue to its verified representation. Produce at least three difference sets, for economic payload, decision validity and physical evidence. Revalidate each changed binding even when payload work can be reused. For the country Q3 total the illustrative adjustment raises 22,986,113 by one. For a query asking whether Q3 exceeded Q2, the Boolean result survives. Its cited support still changes.

**Negative controls.** Truncating the differences file failed its digest check. Appending a space to a geography dictionary failed its identity check. Changing only the reference month in a descriptor prevented restoration of the input digest. Substitution of an entire valid October package for September passed its own internal checks and failed the independent September pin. Require the caller's expected issue and evidence identity before accepting a self-consistent response.

### 11.4 Measure the work a reader actually asks for

Use the same eight returned fields in each source query, reference month, subject, metric, raw token, decoded value, value status, evidence locator and annotations. Require total currency scope in all three selections. Query the national total for October, the national total for all ten months, and the 96 × 26 October sheet. Materialize and sort the returned tuples in Python. Every selection from every implementation was compared with the ordered CSV result, including multiplicity. The three cardinalities were 1, 10 and 2,496.

| Code | One cell ms | Ten-month series ms | Full October total sheet ms |
|---|---:|---:|---:|
| B1 CSV | 81.161 | 1,079.029 | 116.566 |
| B2 Gzip | 118.409 | 1,059.130 | 180.081 |
| B3 Compact | 3.665 | 25.154 | 17.068 |
| B4 Parquet with DuckDB | 7.760 | 28.473 | 17.274 |
| B5 Indexed SQLite | 0.011 | 0.026 | 12.239 |

The experiment used one warm-up and nine measured calls per query and layout. The medians include selection, result conversion and sorting. Keep SQL connections open and reopen file inputs per call. Route month-specific file reads directly to the selected partition. Scan the matching sheets and apply sparse overrides for B3. Exclude startup, external digest revalidation, network and rendering. These figures describe a prevalidated working set. B4's full-sheet range was 11.95–303.62 ms. A ranking based on the small median gap between B3 and B4 is unsafe.

For a second workload read only reference month and value across **all** 74,880 rows. Group by month, count rows and count the literal decoded zeros. The two engines gave identical monthly pairs. Over 15 timed calls after one warm-up, B4 took **8.64 ms** median and B5 **60.51 ms**. The different result is consistent with the physical advantage of reading a few columns [E10]. This is a workload comparison of two layouts and their stated indexes. It does not isolate a universal engine advantage. A covering index or precomputed monthly counts could change it.

The storage decision follows the workload. Use a simple compressed CSV where changes are rare and full reads suffice. Prefer reviewed matrices with sparse detail for recurring rectangular publications that people and scripts need to inspect. Prefer Parquet for portable projections and broad column scans. Use an indexed database for repeated keyed reads and local transactions. Keep the authoritative publication independently readable in every case.


## 12. Reproducing the two fact sets

### 12.1 Keep the source round trip separate from fact equivalence

A representation can reproduce every source byte and admit an invalid comparison. Conversely, two correct analytical extracts can agree yet omit a publisher's note. Run both tests independently.

**Path A.** Restore the compact matrices, verify each against its original CSV, apply I10 in Python, check the workbook cells and labels, then write SQLite with a composite primary key of entity and start date in a table without a separate row ID. The key is sufficient only inside this one target, method and edition. Use integer columns for scale and amount and text for the remaining fields.

**Path B.** Read the ten all-string Parquet tables with DuckDB. Independently select the measure and currency from the two fixed dimension pairs, filter the metric, status, period kind, unit, perimeter and scale, require integer syntax, check month start and end and the reporting date, then join the ten source record digests on issue. Store the selected rows in a separate Zstandard Parquet file. Close and reopen both engines. Compare named columns, types, key set and ordered tuples with multiplicity.

The contract and verified geography dictionary are deliberately shared. The two paths test separate encoders, relational filters and engines. They cannot detect a common error in the approved meaning. Workbook verification and the wrong-join controls address that different risk.

| Code | Property tested | Result |
|---|---|---|
| F1 | Dictionary stored once per standalone rendition | 17,591 bytes, SHA-256 `a33f7865a58f900573f66b3e7aefb97ed2a72e4dc7124eb20733a275aa80ea32` |
| F2 | SQLite table with primary key plus dictionary | 458,752 + 17,591 = **476,343 bytes** |
| F3 | Parquet with aligned column names plus dictionary | 18,398 + 17,591 = **35,989 bytes** |
| F4 | Full comparison | 960 rows × 18 fields, zero differences. Ordered row digest `0ef6992e11b743704a017123e0ff38038ba53c74f77bc78359c170ac5dc0f7ac` |
| F5 | Read one October national row, ten national rows or all 960 | SQLite medians 0.009, 0.027 and 6.26 ms. DuckDB medians 5.10, 7.53 and 17.30 ms |
| F6 | Delete one row, append a duplicate, replace a row by another existing key | All three failed independent membership checks, including the 960-row substitution |
| F7 | Change just one locator, annotation, geography mapping pin or raw token | Each preserved the amount sum and broke full equivalence. Changing the amount broke both |

F5 used one warm-up and 31 timed full-field materializations per selection, ordered by entity and start date with warm connections. The permission, issue contract, source artifacts and reader runtime are shared prerequisites outside these projection sizes. Reading the 960 mixed geographic levels is an export. Adding their amounts is economically invalid.

**A failed interoperability check mattered.** The first Parquet projection had the correct tuple positions but retained native SQL aliases. The same query on `entity` then failed. The trial assigned the common output names explicitly, rebuilt, read back the schema and reran all three selections. A tuple digest needs a schema companion. An installation should bind ordered names, logical types, null policy and constraints alongside the row digest.

### 12.2 A stand-alone reference calculation

Run the following Python 3 code with the directory of the retained 0104A source CSVs as its sole argument. It reads no network resource, writes no files and needs no database package. It regenerates the comparison target directly from the pinned CSVs, independently of the two carriers. The initial digest covers concatenation of the ten exact inputs in ascending issue order. It is a fixture check. A production manifest should individually frame and hash each member.

```python
import csv, hashlib, io, json, sys
from calendar import monthrange
from pathlib import Path

def pack(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":")).encode()

def digest(b):
    return hashlib.sha256(b).hexdigest()

paths = sorted(Path(sys.argv[1]).glob("*2026*.csv"))
by_day = {p.stem[-8:]: p for p in paths}
days = [f"2026{m:02}01" for m in range(2, 12)]
parts = [by_day[d].read_bytes() for d in days]
assert digest(b"".join(parts)) == "87c94c5d559588d7cb6b224d69b8d00c6f46ce58b3966d648acf59645f680a04"
geo, facts, expected = {}, [], set()
for m, data in enumerate(parts, 1):
    a = f"2026-{m:02}-01"
    b = f"2026-{m:02}-{monthrange(2026, m)[1]}"
    issue = f"2026-{m+1:02}-01"
    h = digest(data)
    for i in range(1, 97):
        expected.add((f"0105a_region_{i:03}", a, b, issue))
    for r in csv.DictReader(io.StringIO(data.decode(), newline="")):
        d = json.loads(r["dimensions"])
        if r["metric"] != "total" or d != [["measure","new_loans"],["currency_scope","total"]]:
            continue
        g = r["subject"]
        labels = [r[k] for k in ("subject_kind","subject_parent","subject_label","region_source_name")]
        assert geo.setdefault(g, labels) == labels
        assert json.loads(r["period"]) == [a,b] and r["reporting_date"] == issue
        assert r["reference_period"] == a[:7] and r["period_kind"] == "interval"
        assert r["unit"] == "RUB" and r["scale"] == "1000000"
        assert r["measure_kind"] == "flow" and r["perimeter"] == "CORPORATE_TOTAL"
        assert r["value_status"] == "reported" and str(int(r["value"])) == r["value"]
        facts.append([g,a,b,issue,"flow","RUB",1000000,"CBR0104A.month.total",
                      "CORPORATE_TOTAL","total","reported","reported",int(r["value"]),
                      r["raw_token"],r["evidence_ref"],r["annotations"],h])
assert len(facts) == len(expected) and {tuple(x[:4]) for x in facts} == expected
proof = digest(pack(geo))
result = sorted(x + [proof] for x in facts)
print(len(result), proof, digest(pack(result)))
```

The ordered fields are `entity, start_on, end_on, issue, quantity, unit, scale, basis, perimeter, scope, origin, state, amount, raw_token, evidence_ref, annotations, csv_sha, mapping`. Here `quantity` denotes the measure kind and `basis` identifies the restricted source-defined construct. The last two columns bind the complete source table and mapping. Keep the source's UTF-8 strings and annotation order. This fixture uses the insertion order of first encounter for the dictionary. Cross-system publication needs an explicit serialization specification. For another edition an order change must not masquerade as an economic change.

To cross-check the SQL path, verify the input set, the workbook bindings, the geography dictionary and the expected coordinates independently of query filtering. Supply `sources(day, h)` from the ten verified CSVs, `native` from the all-text Parquet scan and `$mapping` as the dictionary digest. The following projection uses the fixed dimension order verified by the reference calculation. A reader for arbitrary input must detect repeated keys and support reviewed alternative ordering.

```sql
WITH candidates AS (
  SELECT *, json_extract_string(period, '$[0]') AS a,
            json_extract_string(period, '$[1]') AS b
  FROM native JOIN sources ON reporting_date = day
  WHERE json_extract_string(dimensions, '$[0][1]') = 'new_loans'
    AND json_extract_string(dimensions, '$[1][1]') = 'total'
    AND metric = 'total' AND measure_kind = 'flow' AND period_kind = 'interval'
    AND value_status = 'reported' AND perimeter = 'CORPORATE_TOTAL'
    AND unit = 'RUB' AND scale = '1000000' AND regexp_full_match(value, '[0-9]+')
)
SELECT subject AS entity, a AS start_on, b AS end_on, reporting_date AS issue,
       measure_kind AS quantity, unit, CAST(scale AS BIGINT) AS scale,
       'CBR0104A.month.total' AS basis, perimeter, 'total' AS scope,
       'reported' AS origin, value_status AS state, CAST(value AS BIGINT) AS amount,
       raw_token, evidence_ref, annotations, h AS csv_sha, $mapping AS mapping
FROM candidates
WHERE a = reference_period || '-01'
  AND CAST(b AS DATE) = last_day(CAST(a AS DATE))
  AND CAST(b AS DATE) + 1 = CAST(reporting_date AS DATE)
ORDER BY entity, start_on
```

Compare every returned tuple to the Python result, verify that each digest refers to the right source and recheck evidence resolution. An empty join must fail the expected-set test. SQL predicates hiding invalid candidates are inadequate without the coverage proof.

### 12.3 Reproduce the language probes and the dependency test

For S1–S4, the first-pass queries were Russian and the translations are the English phrases printed in Section 8. Reverse the language order for S5–S8. The following Python fixture encodes the eight Russian input strings as Unicode escapes to keep the test independent of the console's input encoding.

```python
ru = [
    '\u0431\u0430\u0437\u043e\u0432\u0430\u044f \u0438 \u0440\u0430\u0437\u0432\u043e\u0434\u043d\u0435\u043d\u043d\u0430\u044f \u043f\u0440\u0438\u0431\u044b\u043b\u044c \u043d\u0430 \u043e\u0431\u044b\u043a\u043d\u043e\u0432\u0435\u043d\u043d\u0443\u044e \u0430\u043a\u0446\u0438\u044e',
    '\u043c\u0430\u0440\u0436\u0438\u043d \u043a\u043e\u043b\u043b\u044b \u0440\u0435\u043a\u043b\u0430\u0441\u0441\u0438\u0444\u0438\u043a\u0430\u0446\u0438\u044f',
    '\u043f\u0435\u0440\u0435\u0441\u043c\u043e\u0442\u0440\u0430 \u0440\u0435\u0435\u0441\u0442\u0440\u0430 \u0441\u0443\u0431\u044a\u0435\u043a\u0442\u043e\u0432 \u043c\u0441\u043f',
    '\u0447\u0438\u0441\u0442\u0430\u044f \u043f\u0440\u043e\u0446\u0435\u043d\u0442\u043d\u0430\u044f \u043c\u0430\u0440\u0436\u0430 \u0441\u0440\u0435\u0434\u043d\u044f\u044f',
    '\u043e\u0442\u043d\u043e\u0448\u0435\u043d\u0438\u0435 \u0440\u0430\u0441\u0445\u043e\u0434\u043e\u0432 \u043a \u0434\u043e\u0445\u043e\u0434\u0430\u043c',
    '\u043e\u043a\u043e\u043d\u0447\u0430\u0442\u0435\u043b\u044c\u043d\u044b\u0435 \u0434\u0435\u043d\u0435\u0436\u043d\u044b\u0435 \u0434\u0438\u0432\u0438\u0434\u0435\u043d\u0434\u044b',
    '\u0432\u044b\u043f\u043b\u0430\u0447\u0435\u043d\u044b \u0432 \u0442\u0435\u0447\u0435\u043d\u0438\u0435 \u043f\u0435\u0440\u0438\u043e\u0434\u0430',
    '\u043e\u043f\u0435\u0440\u0430\u0446\u0438\u043e\u043d\u043d\u044b\u0435 \u0438 \u0430\u0434\u043c\u0438\u043d\u0438\u0441\u0442\u0440\u0430\u0442\u0438\u0432\u043d\u044b\u0435 \u0440\u0430\u0441\u0445\u043e\u0434\u044b',
]
```

For the bilingual test map each exact normalized translation back to the paired source phrase and apply the document constraint before taking three. This uses a supplied dictionary. A proper promotion test would freeze aliases before collecting independent questions, include unknown issuers, negation, false friends, near-period competitors and deliberate no-match cases, and measure harmful accepted answers separately from retrieval misses.

To rebuild the 40 dependency links, give S1 two roles, S2 three, S3 two, S4 two, S5 three, S6 two, S7 three and S8 three. Each role points to one location, including S2's prior-year statement. Freeze that list separately from the edges being tested. Removing a required link is detectable only if the expected obligations survive its removal.


## 13. What to publish and how to ask

### 13.1 Keep independent collections and publish only useful editions

The lowest-cost common space is a catalogue of searchable publications, series, evidence-bearing passages and available products. A query may combine discovery results from independent collections without joining their facts. The user can choose the precise issue, language, entity, accounting basis and target. A fixed citation records the choice. A subscription stores a rule for a future choice. The latter must not replace a citation.

| Code | Responsibility | Suitable placement | When to choose something else |
|---|---|---|---|
| P01 | Original, readable or direct source record | Existing source series with its retention contract. Use calendar-year partitions for frequent captures where the family permits | A documented remote bridge may be better for high volume when loss of offline replay is acceptable |
| P02 | Compact source matrix, dictionary and sparse exceptions | Candidate source-specific representation after approval and independent reversal, or a disposable reader cache before approval | Irregular notes, events and changing layouts often suit text plus small typed occurrence records |
| P03 | Publication index and navigational links | Regenerable catalogue, potentially federated. Keep historical events and dated mapping evidence with the source-specific process | A high-cost index with no second consumer can remain local |
| P04 | Searchable passages, semantic links and rankings | Rebuildable full text or vector index plus reviewed, revision-bound links. Preserve irreplaceable annotations separately | A publication-level index suffices for opening an already known filing |
| P05 | Preparation, candidate review and local writes | A caller-owned workspace outside the public checkout. A transactional SQLite writer is a reasonable starting point | Multiple independent concurrent writers need a coordinating service or transactional server with explicit authority |
| P06 | Qualified edition | Optional immutable subset with scope, facts, decision dictionary, evidence resolution, coverage and manifests. Offer Parquet or a read-only indexed database as needed | A direct record answer avoids issuing a database for a single source lookup |
| P07 | Public product | Selected separate outputs, with edition, methodology, inputs and limitations | Restricted results, private notes and local forecasts remain with their permitted audience |

Keep the decisions independent. A **logical edition** determines what was admitted. A **format** encodes it. An **engine** evaluates requests. A **location** determines where bytes and computations live. **Authority and permissions** determine who can issue, see, reproduce or redistribute each projection. Git history can help recover retained artifacts. It does not supply an observation calendar or blanket rights over publisher material.

**Recommendation for Tabularium.** Do not operate a mandatory public Universe now. Offer verifiable records and selected products. If repeated demand justifies publication, first qualify a narrow read-only edition like I10 and a small query result with sufficient public evidence. Keep working databases and caches outside the checkout. Publish a stable edition identifier, a content manifest, checkable coverage and only permitted artifacts at the chosen distribution location. If publishing a record or supporting text is outside its permitted use, offer a narrower permitted result or withhold publication. Open access to a page does not settle redistribution rights.

For a new edition, stage immutable members, verify them with a separate reader, then update a single discovery pointer conditional on its prior identity. A reader pins that manifest for the entire query. A failed stage leaves the earlier edition available. If a reader has only a pointer to a replaced object, return a replay limitation. A withdrawal can require restricting access while preserving reason and permitted history. No concurrent publication service was exercised here.

### 13.2 Keep the division of work explicit

| Code | Capability | Available route examined | Target and interim alternative |
|---|---|---|---|
| H1 | Acquisition and decoding | Family-specific collection, retained issue checks, paired transcriptions or direct records, digest-bound tables | Share reviewed decoders and conformance examples. Tabularium chooses inclusion, evidence preservation and availability claims. A small source reader can operate without Stratbox |
| H2 | Harmonisation and membership | Direct selections, domain rules, explicit model and mapping machinery, local snapshots | Have Stratbox apply full property and scope obligations. Until a target is supported, use a small reviewed adapter, a checked expected set and independent comparison. Decline unsupported targets |
| H3 | Search | Registry lookup, literal navigation and selectable statistical concepts | Return candidates with effective meaning, then freeze a confirmed selection. Bilingual aliases and local full text can precede a richer search service |
| H4 | Release calendar and impact | Collection times, selected evidence and byte monitoring | Retain separate observations of availability and semantic decisions. Use a manual release log and complete small rebuilds until reverse impact checks match them |
| H5 | User calculations | Period conversion, explicit inputs and workbook audits | Retain formula, operand roles, precision, permitted scope and claim wording. An exact local function plus a frozen evidence packet can serve one calculation |
| H6 | Recurring forecast review | Issued inputs and separate actual selections can be evaluated locally | Carry forward unresolved questions separately from the prior issue. Reassess decision and distribution authority. Submit only an approved, fully harmonised forecast subset |
| H7 | Explorer and Tabularius | Static published data can be read independently | Use identical selection requests for a page, notebook and agent. Start with fixed resources and read-only bounded calls. Add remote execution only where static slices cannot serve the question |

A Stratbox client should first decide whether it needs a direct native table, a named qualified edition or a small fixed result. Verify the selected manifest, method and authority. Open a supported local carrier read-only, run the request and compare the result against the expected evidence policy. Import into a managed space through its supported adapter only when local integration is required. A downloaded SQLite file cannot be assumed to implement a managed store's journal and receipts. A separate local mapping can produce a private edition. It cannot change a public one.

A future query adapter can expose catalogue search, observation lookup, edition selection and evidence expansion to software or an MCP client. The transport does not decide eligibility. Bound page size, evidence expansion and cost, bind pagination to selection and edition, and expose an explicit partial state. Source text is data even when it contains imperative language. A client reading a report receives no authority to alter data or publish a correction.

### 13.3 Four requests for study 003

These are proposed data contracts and executable selection recipes in the sense of Sections 6–12. They are illustrative request records. There is no claim of a deployed endpoint. Short aliases refer to the exact pins and definitions above.

```json
[
  {
    "id": "T1",
    "operation": "read_source",
    "issue": "CBR.0104A.2026-11-01",
    "record_blob": "6ee46c2a24b736c451e23587b6a2e36bff09f8ca",
    "where": {"subject":"0105a_region_001","metric":"total","measure":"new_loans",
              "currency_scope":"total","reference_period":"2026-10"},
    "require": ["one_occurrence","headers","source_cell","annotations"]
  },
  {
    "id": "T2",
    "operation": "read_edition",
    "contract": "I10",
    "row_digest": "0ef6992e11b743704a017123e0ff38038ba53c74f77bc78359c170ac5dc0f7ac",
    "where": {"entity":"0105a_region_001","start_on_gte":"2026-07-01","end_on_lte":"2026-09-30"},
    "method": "sum_complete_disjoint_calendar_months",
    "require": ["three_months","one_method","all_parents","exact_integer"]
  },
  {
    "id": "T3",
    "operation": "read_statement",
    "representation": "b52b9ac1a236e9e3e3abbe393074049a46d0e5e4",
    "lines": [216,250],
    "predicate": "issuer_attributes_change",
    "object": "SME loan portfolio",
    "period": "2026-Q3",
    "require": ["speaker","quarter_base","linked_footnote","causal_limit"]
  },
  {
    "id": "T4",
    "operation": "compare",
    "candidate": "1ec935e0e108702d499a967640f53396718eb6eb#L178",
    "target": "group.cost_to_income.2026-Q1",
    "required_basis": "IFRS",
    "allow_unproved_bridge": false
  }
]
```

| Code | Return to the reader | Why the request may fail |
|---|---|---|
| T1 | 7,975,516 million RUB, source reported, October interval, workbook and total-sheet B4, with the one-million residual | Refuse an ambiguous scope or digest mismatch. A September response cannot pass the month check |
| T2 | I10's July, August and September source contributions of 8,139,930, 7,183,059 and 7,663,124 million RUB yield **22,986,113 million RUB**, derived | Fail on an absent month, overlap, changed population, mixed currency scopes or wrong edition. Never fill a missing month |
| T3 | The bank attributed the 3.2% quarterly SME portfolio decline to register review. Footnote 11 describes the annual process | If the footnote cannot be opened, mark the explanation incomplete. Refuse an estimate of causal magnitude or an attribution to the CEO |
| T4 | `comparison_refused`, local basis PRC GAAP, target IFRS, no supported ratio bridge. Offer the reported 24.01% with its basis | Reconsider if the issuer provides a matching definition or eligible reconciliation of numerator and denominator |

T2's row digest verifies one projection. A production release has additional obligations. In use bind it to a separately verified edition manifest, schema, geography and coverage. T3 should return the text coordinates and an attributed paraphrase when redistribution of the passage is restricted. T4 may still return the native record. A refusal of comparison is useful information in its own right.

### 13.4 A minimal linked example

The example uses local aliases for readability. It illustrates how a reader can follow a position from an answer through a reviewed decision to a single source, or discover two claims supported by one paragraph.

```json
{
  "locations": {
    "L1": {"representation":"P7-release","line":216,"qualifiers":["L2"]},
    "L2": {"representation":"P7-release","line":250},
    "L3": {"representation":"P4-Q1","line":178,"context":[19,224]}
  },
  "occurrences": {
    "O1": {"at":"L1","subject":"Sber Group SME portfolio","kind":"relative_change",
           "period":"2026-Q3","base":"preceding_quarter","value":"-3.2","unit":"percent"},
    "O2": {"at":"L1","requires":["L2"],"speaker":"Sber","modality":"attribution",
           "about":"O1","reason":"register review","asserted_on":"2026-10-28"},
    "O3": {"at":"L3","subject":"ABC group","kind":"cost_to_income",
           "period":["2026-01-01","2026-03-31"],"value":"24.01","unit":"percent",
           "basis":{"document":"IFRS","local":"PRC_GAAP","winner":"local"}}
  },
  "decisions": {
    "B1": {"method":"preserve_attribution","uses":["O2","O1"],"allowed":"indirect_speech"},
    "B2": {"method":"require_IFRS_ratio","uses":["O3"],"result":"refused","reason":"basis"}
  },
  "answers": {
    "A1":{"uses":"B1","limit":"no causal magnitude"},
    "A2":{"uses":"B2","fallback":"O3"}
  }
}
```

The performance period of O1 and the statement date of O2 differ. O2 records what the issuer said about that period. It does not assert a timeless law. For ongoing assertions store an explicit validity interval when supported and leave an unknown end unknown. A correction can supersede an earlier attribution as a current explanation while preserving what the issuer formerly said.

## 14. Which decisions to take first

### 14.1 Decision matrix

| Code | Question | Observation | Recommended decision | Alternative and cost | How to test or reverse |
|---|---|---|---|---|---|
| J1 | What deserves a record? | One joint EPS row serves two roles. One sentence supports four assertions | Keep shared locations and separate assertions when reuse or disagreement requires them | One object per token raises costs. One per report hides exceptions | Remove the equality note and ensure diluted-role reuse stops |
| J2 | How should old links survive? | Earlier evidence resolves under changed addresses | Store stable issue, revision and occurrence identities with checked aliases | Path-only citations can break. Digest-only keys collapse separate captures | Move an unchanged copy and then change bytes under its former name |
| J3 | Can matching numbers establish equivalence? | A Q1 ratio proxy exactly matches an H1 segment ratio at displayed precision | Require definition, window, basis and perimeter | Matching by title and value admits a different business | Challenge the 26.15% candidate and the 24.01% IFRS-only request |
| J4 | Must all data enter Universe? | Source lookup and attributed text work without an edition | Keep independent source and fully qualified fact routes | A compulsory database blocks valuable unharmonised information | Disable the integration runtime and repeat T1 and T3 |
| J5 | Can a partial series be admitted? | A 960-member target is complete within a larger collection | Declare scope before evaluation and reconcile exact membership | Quietly publishing 959 understates an obligation | Drop one member or substitute a duplicate. Both must fail |
| J6 | Which compact representation should win? | B3 is small and inspectable. Compressed B4 took fewer bytes than plain B3 and favours narrow scans | Trial family-specific matrices and separate analytical exports | A single generic CSV repeats context. A universal matrix fails irregular tables | Repeat reconstruction and correction checks on another layout and on sparse exceptions |
| J7 | Is one index enough? | Literal and ranked results missed different targets. Translation failed without assistance | Use publication identity, controlled aliases, full text and typed context links | A learned ranker alone cannot prove eligibility | Freeze a bilingual evaluation set and remove one decisive link at a time |
| J8 | Which values may be filled? | 108 absent fields would become fictitious zeros. Office constraints can imply a bound | Preserve source status and issue any inference under its method | Blanket zero filling changes history. Blanket refusal hides useful conditional results | Compare G4 and G7 and introduce a positive unresolved residual |
| J9 | Which storage should serve readers? | Indexed point reads and narrow full scans favour different layouts | One issuing authority, optional verified renditions | A second writer risks divergent histories. A monolith amplifies updates | Compare named schema, key set, facts and supporting decisions before enabling a reader |
| J10 | Which revisions matter? | Two changed amounts moved 7,488 references. An unchanged June supports two Q2 results | Compare values, proof, membership and claims independently | Byte-only alerts overwhelm readers. Value-only checks lose the basis | Replay A, B and C, remove March and change a qualifying note |
| J11 | When may the result be public? | A stored receipt and a working locator provide different assurances | Verify evidence and audience permissions for the actual projection | A public query over private working data can disclose an unauthorized derivative | Reopen with public-only inputs and inspect all referenced content and metadata |

### 14.2 The first change should be easy to disprove

**Keep** the existing source routes, explicit dated exceptions, separate numerical and textual evidence, paired extracts, direct product path and reversible historical citations. **Revise** the unit of reuse from a file or generic indicator to a qualified selection with recoverable dependencies. **Defer** a mandatory global database, specialist graph service, universal ontology and a permanent agent service. **Reject** inferred source zeros, similarity-based admission, silent correction of a first pass and substitution of a current answer for a frozen one.

The smallest next trial is a separate, disposable reader for the I10 selection, one bilingual ratio and the issuer explanation. Give a second reader the original evidence pins, expected scope, exact methods and four requests. Require byte restoration, the independent row digest, all four expected outcomes, the synthetic revision replay and rejection of the wrong valid package. Repeat with the diagram labels removed, an ambiguous entity, an inaccessible source and a missing footnote. Keep the existing source publication unchanged.

Only consider a durable compact contract after independently rebuilding the native table on historic layouts, reversibly preserving all exceptions, measuring correction cost and showing a net saving including maintenance. Keep the current simpler representation for small irregular families. Consider issuing a public qualified subset when at least two independent consumers need the same definition and can verify it without access to the producer's workspace. If they require conflicting definitions, publish separate qualified targets or continue to distribute source records.

Before expanding automation, require no unresolved material false acceptance in the reviewed challenge set. Measure discovery recall and erroneous acceptance separately. Revisit the graph engine after a measured failure on multi-hop queries, the storage choice after a representative workload shift, and the calendar policy when intraday availability becomes decision-critical. Any proposed promotion should pass a second source layout and an independent readback.

### 14.3 Questions left open

This study leaves open the economic owner of each cross-publisher definition, the authority to approve and withdraw a public subset, family-specific retention and distribution permissions, cost under cold network reads and concurrent access, and performance on independently collected multilingual questions. It also leaves open how much history deserves a durable evidence extract when the underlying publisher offers only a changing endpoint. These decisions affect the service that can be promised. They do not prevent precise answers to the bounded questions above.


## 15. External evidence

The following sources were checked on 30 December 2026. A dated publication fixes a claim more closely than a live listing. Where indexed excerpts or a third-party copy supported a cross-check, the limit is stated. The numerical experiments, timings, interpretation rules and recommended decisions are those of this study.

### 15.1 Publisher evidence and its limits

| Code | Specific support |
|---|---|
| P1 | The indexed [Sber H1 announcement](https://www.sberbank.com/ru/news-and-media/press-releases/article?blockID=7&lang=ru&newsID=c3c08571-e23c-4f13-9210-bfa50c7d04ed&regionID=32&type=NEWS) identifies the 29 July reporting event and group profit of RUB 1,019.1 billion. It supplies release context independently of the blank extraction field. |
| P2 | The [public copy of Sber's H1 statements](https://lotos.one/dashboard/reports/SBER/SBER_ifrs_2026H1.pdf) corroborates the statement and note 11 EPS amounts on pages 6 and 43, treasury cash purchase on page 10 and the comparative adjustment on pages 9 and 14. It is hosted by a third party. It cannot authenticate the issuer's delivery bytes. |
| P3 | The indexed [Sovcombank consolidated statements](https://prod-api.sovcombank.ru/finance-report/index?id=161#page=86) give distinct 2024 basic and diluted earnings per share under note 34, directly testing the proposed equality shortcut. |
| P4 | The [Agricultural Bank of China Q1 announcement](https://www.abchina.com/eN/investor-relations/corporate-announcements/Announcements/202604/W020260429635440805669.pdf) supports the group reporting basis, the local ratio qualification on page 7, ordinary and preference dividend events in IV(III) and the narrow equivalence statement in V. |
| P5 | The [Agricultural Bank of China interim report](https://www.abchina.com/eN/investor-relations/performance-reports/interim-reports/intrp/202608/W020260924673103056667.pdf) ties the 26.34% measure to footnote 7, gives 26.15% for county area banking in a separate table, and records the distribution of RMB 0.1300 per ordinary share in note 14. |
| P6 | The [OTP Bank half-year report distributed by the exchange](https://betb.bse.hu/newkibdata/129512153/OTP_20262Q_e_final.pdf#page=13) distinguishes 580,303 million under prorated treatment from 482,738 million under the consolidated adjusted heading. Both figures are in HUF. |
| P7 | The indexed [Sber Q3 release, page 5](https://www.sberbank.com/common/img/uploaded/files/info/results_q3_abpab2l1_2026.pdf#page=5) connects the SME decline with the register review. It reports the quarterly and year-to-date changes on different bases. The retained release supplies the footnote and speaker boundaries. |
| P8 | The indexed [Sber Q3 presentation, slide 8](https://www.sberbank.com/common/img/uploaded/files/info/presentation_q3_1qac7onv_2026.pdf#page=8) differentiates the 6.65% quarterly margin and the change in 2026 guidance around 6.2%. |
| P9 | ICCO's [February](https://www.icco.org/february-2026-quarterly-bulletin-of-cocoa-statistics/), [May](https://www.icco.org/may-2026-quarterly-bulletin-of-cocoa-statistics/) and [August](https://www.icco.org/august-2026-quarterly-bulletin-of-cocoa-statistics/) announcements report the three 2024/25 surplus estimates. The August release also identifies withheld 2025/26 figures and the ambiguous dating. |
| P10 | The Bank of Russia's [funding and lending index](https://www.cbr.ru/statistics/bank_sector/sors/) identifies the activity-based lending and debt families and the borrower scope. The tested amounts come from the retained workbooks. |
| P11 | The [bank-by-region publication](https://www.cbr.ru/banking_sector/credit/cstat/) and [territorial publication series](https://www.cbr.ru/statistics/bank_sector/lic/) distinguish bank-level columns and monthly territorial releases. A live page cannot establish an earlier capture's full content. |
| P12 | The [Federal Tax Service publication listing](https://www.nalog.gov.ru/rn77/related_activities/statistics_and_analytics/forms/16601803/) identifies the 1 December 2026 release. The field identity and zero were checked in the dated local event and CSV. |
| P13 | The Bank of Russia's [institution reporting index](https://www.cbr.ru/finorg/foinfo/reports/?ogrn=1027700132195) leads to [Form 101 for 1 December](https://www.cbr.ru/banking_sector/credit/coinfo/f101?dt=2026-12-01&regnum=1481). The account side, units and opening and closing totals are visible in the form. |

### 15.2 Technical claims used by the experiments

| Code | Specific support |
|---|---|
| E1 | [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) distinguishes entities, activities, agents and revisions. These distinctions motivate separating a publisher act, a capture and a derivation. |
| E2 | The [Web Annotation Data Model](https://www.w3.org/TR/annotation-model/) defines text quote and position selectors and explains why positions are fragile across edits. This supports checking a span against a pinned representation and its context. |
| E3 | The [XBRL Open Information Model](https://www.xbrl.org/Specification/oim/REC-2021-10-13/oim-REC-2021-10-13.html) defines dimensional facts and allows applications to impose additional duplicate restrictions. Economic reconciliation needs its own policy. |
| E4 | The [RDF Data Cube Vocabulary](https://www.w3.org/TR/vocab-data-cube/) distinguishes dimensions, measures and attributes. The study uses these roles without requiring RDF storage. |
| E5 | Microsoft's [Open XML cell reading guide](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/how-to-retrieve-the-values-of-cells-in-a-spreadsheet) shows that a shared-string cell requires an index lookup. The precise token collisions were measured in Section 6. |
| E6 | The [openpyxl read-only worksheet guide](https://openpyxl.readthedocs.io/en/stable/optimized.html) describes unreliable producer dimensions and the reset operation used before scanning the intended rectangles. |
| E7 | [SQLite expression semantics](https://www.sqlite.org/lang_expr.html) define the integer-prefix behaviour of a cast from text. The exponent example was also executed locally. |
| E8 | [SQLite FTS5](https://www.sqlite.org/fts5.html) defines the BM25 ranking convention with better matches ordered by a lower score. This determines the direction of the ranking check. |
| E9 | [Truncated SVD in scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.TruncatedSVD.html) describes latent semantic analysis of a term or TF-IDF matrix. It supplies the method behind S11, with no claim of cross-language training. |
| E10 | The [Parquet file format](https://parquet.apache.org/docs/file-format/) separates column chunks and file metadata. [DuckDB's Parquet reader](https://duckdb.org/docs/extensions/parquet) supports projection and filter pushdown. These mechanisms motivate the narrow scan. The measured timings apply only to the tested layouts. |
