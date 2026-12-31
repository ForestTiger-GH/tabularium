# How to calculate a quarter, test an alert and pool ratios

Subtracting 130 from 260 gives 130. To call it a second-quarter flow, establish that June's cumulative 260 includes that particular 130 for January through March. An earlier version of June's total may support a different answer even when its printed value is identical.

In the target, the analyst specifies the economic method and its limits. A qualified processor applies the selected branch. The numerical examples below test those decisions. They supply no exchange rates or default accounting conventions for actual use.

## Contents

1. **Keep the original precision.** Record the method and test an exact change of scale.
2. **Construct the period.** Select the applicable stock, average, flow or change.
3. **Test a strict threshold.** Distinguish a negative decision from an unavailable one.
4. **Convert and pool.** Trace currency weights and compare issuer and analyst methods.

## 1. Keep the original precision

For every calculation bind the selection, purpose, output unit, method and version. Identify inputs by role and exact occurrence, including the calendar, relevant notes, decisions on comparability, optional branches and mandatory checks. Record the formula, conditions for taking each branch, order of operations, material intermediate values, assumptions, exclusions, rounding rule and test precision. Preserve any issuer adjustment as an attributed reading. Give a reconstruction or a new adjustment its own identity and status.

Read the signed amount and its local unit before applying a common scale. Carry exact decimal digits through a change of scale. For a common view in millions, 19,715,935 thousand becomes 19,715.935 million. Multiply back by 1,000 and verify the original amount. Retain the source token, scale and precision separately so that trailing zeros also survive. A line in roubles per share on a page in billions stays in its own unit. Reject a conflicting or unknown scale before arithmetic.

## 2. Construct the period

| Allocation | Decision and responsibility | Inputs and handoff | Test and limit |
| --- | --- | --- | --- |
| ARC-TAB-A01-003008 | FIXED. The analyst selects the scale and time operation and tests eligibility before applying the formula. This protects both the measurement interval and the decision precision. | Duty-002, Duty-307, Duty-308. Take ARC-TAB-A01-003001 and the analyst's versioned rule. Require ARC-TAB-A01-004002 and ARC-TAB-A01-004001 with ARC-TAB-A01-004006 for automated work. Return each operand, bridge, scale, result and threshold status or the failed condition. | A revised opening amount needs evidence for the matching contribution in the close. A supported zero can enter subtraction. An absent field cannot. |

Bind the actual start, end, fiscal reset, elapsed time, inclusion of endpoints and comparator. Check whether a year contains an extra week or a shortened reporting period before treating two intervals as like for like. Give an issuer-reported quarter and a constructed quarter separate roles.

| Quantity | Operation | Reject or qualify when |
| --- | --- | --- |
| Stock | Take the balance at the stated instant. Subtract the opening balance from the closing balance for the net movement. | A close is missing. A net change alone cannot identify lending, repayment or revaluation. |
| Average | For exhaustive non-overlapping exposures, sum each balance times its duration and divide by total duration. Preserve any explicit alternative weighting. | A gap prevents full-period coverage. An endpoint mean requires a separate method. |
| Flow | Sum compatible, disjoint subintervals that exactly cover the request. Alternatively use the difference of cumulative closes on a proved common basis if allowed. | The intervals overlap or the rule expressly requires monthly inputs that are missing. |
| Rate or per-share amount | Recover eligible numerator and denominator for the requested interval, or quote the reported measure with its basis. | Subtracting two cumulative rates or earnings per share cannot establish the intervening rate or per-share amount. |
| Growth | Give signed change as end less start. On a positive base give percentage growth as 100 times change divided by start. | A zero base leaves ordinary growth undefined. A negative base needs an explicit interpretation. A move from 5% to 6% gives one percentage point and 20% relative growth. |

At a proved fiscal reset the first cumulative flow can cover the first interval on its own. For a later quarter, verify that both closes start at that reset and that the later release includes the selected earlier amount on the same definition and perimeter. Check revisions covering the earlier months. If June includes an extra 40 of new scope, an old-scope answer of 260 − 40 − 100 = 120 requires evidence for that separable 40 and for comparability of the remainder. A statement that scope grew cannot supply the amount.

For monthly growth from cumulative budget flows, recover September as well as October and November. Divide November less October by October less September, subtract one and multiply by 100 for a positive October flow. Changing September alone can change the answer. A ratio of the two cumulative levels answers another question.

## 3. Test a strict threshold

Prepare these expectations before comparing direct and prepared processing. Each row is an independent fictional case for April–June, a January reset and millions of roubles. Unless varied, assume exact compatible additive flows, proper source support and evidence of the matching earlier contribution. The test is strictly above 150.

| Case | March and June evidence | Expected quarter and decision |
| --- | --- | --- |
| T1 | Morning 100 and 260 | 160, yes |
| T2 | Revised 130 and 260 with confirming June evidence | 130, no |
| T3 | Original 100 and a different 230 | 130, no, with different parents |
| T4 | Original 100 and a revised compatible 270 | 170, yes |
| T5 | Explicit zero and 260 | 260, yes |
| T6 | 110 and 260 exact | 150, no |
| T7 | 109.999 and 260 exact | 150.001, yes, even if displayed as 150.0 |
| T8 | 260 and 100 where a negative increment is permitted | −160, no |
| T9 | Missing March and 260 | No opening amount, undecided |
| T10 | 100 and missing June | No closing amount, undecided |
| T11 | 100 and 260 across an unbridged perimeter change | Incompatible scope, undecided |
| T12 | Revised 130 and old 260 without the matching evidence | Earlier contribution unproved, undecided |
| T13 | 100 and 260 from an unsupported closing layout | Unqualified reading, undecided |
| T14 | 100 and 260 as cumulative rates | Wrong quantity, undecided |
| T15 | 100 and 260 on different scales without a verified conversion | Unit mismatch, undecided |

Compare the selection, references, notes, exclusions and exact decision as well as the amount. Swap the notes of the two 130 answers. Reject both altered answers. Remove the check on the earlier contribution and both processing forms may agree on an unsupported 130. A strict comparison uses the unrounded result before display. An undecided case gives no negative verdict or authority to send a notice.

Now change the precision of the operands. If 110 and 260 were printed to the nearest million, the printed difference is exactly 150. The hidden pairs 109.6 and 260.4 or 110.4 and 259.6 are consistent with that display but give 150.8 and 149.2. Withhold an alert verdict on the hidden values. State which quantity was tested.

## 4. Convert and pool

| Allocation | Decision and responsibility | Inputs and handoff | Test and limit |
| --- | --- | --- | --- |
| ARC-TAB-A01-003009 | FIXED. The analyst selects a conversion basis for each amount, preserving the original currency and the complete rate evidence. Nominal units can change a result by a factor of a hundred. | Duty-307, Duty-309. Use ARC-TAB-A01-003001 for the amounts and applicable rate readings, ARC-TAB-A01-004002 and, for automation, ARC-TAB-A01-004001 with ARC-TAB-A01-004006. Return converted operands, effective dates and rate calculation or a labelled sensitivity. | A quote of 20 per hundred gives 0.2 per unit. Withhold the actual conversion if no qualifying quote exists. |
| ARC-TAB-A01-003010 | FIXED. The analyst keeps issuer, individual, weighted and pooled ratios distinct because the denominator determines the economic exposure. | Duty-305, Duty-307, Duty-310. Take ARC-TAB-A01-003001 and the specified method, ARC-TAB-A01-003008 for constructed periods and ARC-TAB-A01-003009 for conversions where required. Apply ARC-TAB-A01-004002 and, for automated use, ARC-TAB-A01-004001 with ARC-TAB-A01-004006. Return components, weights, exclusions and each supported result. | Move one firm's currency weight while holding its ratio fixed. If the pool cannot be justified, preserve the individual readings. |

Identify the actual currency and scale of each operand, quote source, edition, direction, nominal quantity, rate date, non-trading-day rule and rounding. Express both rates as the same reference currency per unit. Multiply the source amount by its rate and divide by the positive target rate. With hypothetical quotes of 20 roubles per 100 source units and 80 per target unit, 4,000 source units convert to 10 target units.

A closing balance can use the selected close. For a transaction-date flow convert each component on its applicable date before addition. An interval average needs the rate calendar and weights. A constant-rate comparison fixes a stated reference rate across periods. With unknown transaction timing, withhold the transaction-date result. An assumed average can support a separate scenario.

For each ratio give ownership, period, treatments of signs and exceptional denominators, annualisation and exclusions. Reject ordinary division by zero. A signed pool with negative equity can leave the range of individual returns. An interim rate multiplied by annual days over elapsed days requires that convention explicitly. A trailing year needs its actual periods.

- **ROE and ROA.** Match profit attributable to the selected owners with their average equity for return on equity. Use the specified profit and average assets for return on assets. A closing balance after an acquisition can misstate exposure.
- **Cost to income.** Identify the income before the relevant expenses, treatment of reserves and expense sign. Compare alternatives on their own denominators. An issuer's stated ratio can remain available when the components cannot reproduce it.
- **Cost of risk.** Match the signed charge or reversal with the specified average exposed portfolio. A closing allowance is a stock and cannot replace the period charge.

For comparable, disjoint annual readings of 2 on 10 and 9 on 30, the individual returns are 20% and 30%. Their equal mean is 25%. A weighted mean with weights 3 and 1 is (3 × 20 + 30) / 4 = 22.5%. Require all selected weights and a valid sum of weights. The ratio of sums with equal currency multipliers is 11/40 = 27.5%. Doubling the second multiplier on both its amounts gives 20/70, about 28.57%. Only the pool crosses 28% in this trial. A denominator-weighted mean reproduces the pool only with the same eligible members and compatible converted denominators.
