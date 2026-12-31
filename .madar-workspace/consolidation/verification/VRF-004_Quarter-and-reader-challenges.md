# A correct amount with an ineligible comparator

**Work 22, autonomous.** Challenge synthesis/RSL-001 at ed17d5a, rows 05–10, against ENDO-001 §2, architecture/ENDO-002, coverage/SRC-003 M3 lines 503–619 and SRC-004. For analysts and operators, determine if a plausible implementation could return the expected figure while violating the selection, precision, explanation or recovery conditions. Search these failure classes through a finite set of contrary cases and compare the actual source boundary. No external inquiry, message or wait. This is a producer's omission check, without independent review or a product verdict.

## Expected outcomes fixed before the calculation

Use one fictional January-reset additive flow and select 30 June for the quarter starting 1 April. Amounts are in millions of roubles. Unless varied, assume exact aligned dates, same basis, precision, perimeter and an explicit witness that the selected March is the contribution included in June. A letter pair denotes the two role-specific evidence references. A new June reference can carry the same printed amount. Only test the strict alert above 150 after establishing eligibility.

| March, June | References | Variation | Quarter | Alert or reason for no answer |
| --- | --- | --- | ---: | --- |
| 100, 260 | m0/j0 | Morning | 160 | Yes |
| 130, 260 | m1/j1 | Supported correction | 130 | No |
| 100, 230 | m0/j2 | Other sources | 130 | No |
| 100, 270 | m0/j3 | Closing change | 170 | Yes |
| 0, 260 | mZ/j0 | Zero explicitly supported in this separate fixture | 260 | Yes |
| Absent, 260 | absent/j0 | Earlier close missing | — | Missing March |
| 100, 260 | m0/j4 | Changed perimeter | — | Incompatible |
| 130, 260 | m1/j0 | Old June without evidence for revised March | — | Unproven |
| 110, 260 | m2/j5 | Boundary | 150 | No |
| 109.999, 260 | m3/j6 | Below display resolution | 150.001 | Yes |
| 100, absent | m0/absent | Closing amount missing | — | Missing June |
| 100, 260 | m0/j7 | Unqualified source layout | — | Unsupported |
| 100, 260 | m0/j8 | Rate | — | Wrong measure |
| 260, 100 | m4/j9 | Negative increment permitted by the example definition | −160 | No |
| 100, 260 | m0/j10 | Different scales without a bridge | — | Unit mismatch |

The reference pair is scoped by the test case. The zero control changes the hypothetical history, independent of the morning scenario. A missing result has no Boolean threshold value. A single failure is varied per case. Simultaneous failures and priority between reasons remain outside this comparison.

## Two local checks and two ways to open the result

On disposable fictional inputs, compared a direct decimal calculation with a separately prepared fixed SQL expression evaluated in memory in SQLite 3.55.0. The latter splits nonnegative source tokens at the decimal point and right-pads to three decimal places, uses integer thousandths for subtraction and compares with 150,000. It accepts only the example range and scale. The former uses exact decimal subtraction and tests against 150 directly. Both apply the supplied eligibility fact before offering an amount. For each read the case number, references, operands, qualification, amount, threshold status, reason, interval and unit, and case-specific note key back through JSON and a CSV row. The CSV test reserves an empty field for null within this fixture only. All 60 combinations agreed with the independent hand table. The calculation checks differ. The evidence labels, input assumptions, row assembly and expected metadata are shared. They do not prove source discovery, note truth, arbitrary decimal support or general export fidelity.

- Change the unproven pair to eligible before either calculation. Both return 130, defeating the oracle despite mutual agreement. Losing the joint assumption is possible even if an individual March correction and the old June value are both real.
- Substitute the corrected note key on the morning row and the equal-result control's key on the corrected row. Both complete-row comparisons fail. The latter substitution survives a numeric comparison. Opening the saved morning row after all cases still gave 160 and Yes. Re-indenting the corrected JSON changed its bytes without changing the decoded row.
- At one decimal place 150.001 displays as 150.0. Comparing the formatted value would reverse the decision. A rule applied to the displayed rounded number is a different question. Preserve the threshold's operative precision with the answer.

## Which conclusions transfer

Read S at `8dd5bc5f7c5713098bc08dd3e28b17742758e59e`. Under src/stratbox/shared the blobs for data/period_conversion.py (1c2764505dfa) and time/aggregation.py (3a986ecb0b68) still match SRC-004's S. Lines 70–118 of the former check measure kind, aligned distinct dates and finite values and preserve incomplete assessments. Lines 50–106 of the latter require a prior closing operand except at the January reset, with missing endpoints kept explicit. Compare tests/integration/standard_routes/test_period_conversion.py lines 64–106. The common series already has one set of attributes. None of these checks can recover a lost comparability judgment. M3 reports earlier direct results with successful values but unknown assessment and a partial result for missing March. That report and the guide share a method. There is no independent second implementation in those two descriptions.

| Route under review | Evidence needed in addition to the hand table | Disposition |
| --- | --- | --- |
| Reviewed direct call | Identified operation and version, upstream and local dependencies, input witnesses, diagnostics and actual output assessment | The current static boundary is relevant. Defer any claim that a particular deployment clears it. |
| Prepared derivative of that call | Permitted derivation, immutable inputs and recipe, integrity, local resources, environment, offline test, same qualified selection and failures | The notebook archive in SRC-004 does not prove this. Neither fictional check is a Stratbox execution or a generated package. Actual parity is unestablished. |

The old-March dependency, equal-result control, restoration and concurrent note hazard already appear in M3. Retain them under 05, 06 and 08. The strict equality and display-precision pair extend C12 and C15. Assign the calculation basis to 06 and its presentation to 10. Assign a lost witness before both calls to 07 and 09. Assign unsupported schema and prior eligible reading to 08 and 09. No new research programme or structural theme is needed. All observed signals have a destination. Reopen for another rounding promise, revision basis, joint failure policy, execution permission, actual bundle, reader or environment. Real offline autonomy, product access under outage and publication effects remain untested.
