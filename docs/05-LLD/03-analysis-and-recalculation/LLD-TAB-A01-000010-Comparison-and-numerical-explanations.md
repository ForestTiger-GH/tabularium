# Calculate a comparison and show why it holds

The assessor consumes a selection proof. It must be possible to distinguish a reported number, a numerical derivation, a bridge across regimes and an explanation of the change, even if they happen to have the same displayed value.

LLD-TAB-A01-000010 · Target design. [Direct dependencies](01-dependencies.md#l10).

## Contents

1. **Test eligibility before arithmetic.** Choose the period operation and precision.
2. **Convert and combine.** Expose rates, denominators and eliminations.
3. **Explain and test a change.** Preserve assumptions and the information available at the time.

## 1. Test eligibility before arithmetic

**R01.** Accept an operation ID and ordered operands with status, exact unit, scale, period bounds, vintage, definition, scope and source locations. Resolve required bridges before conversion. Missing, invalid, contradictory or insufficiently evidenced inputs produce typed refusals. Use exact signed coefficients and powers of ten. Keep ratios as rational pairs through aggregation. Bound input to 38 significant decimal digits and absolute scale 18 per token in this profile. Use arbitrary precision within a 4,096-digit intermediate limit. Refuse overflow. Round once at output, ties to even at requested scale, preserving the unrounded representation and any publisher rounding interval. For a strict threshold the whole supported interval must decide the comparison. Otherwise report indeterminate.

| Operation | Necessary condition and computation |
| --- | --- |
| closing stock | Match the instant and perimeter. A change equals closing less opening and may include revaluation or scope changes. Never sum balances over time. |
| period flow | Sum disjoint compatible intervals only when they cover the target once. For year to date with one reset, subtract a certified earlier prefix. Use the first prefix alone only if the requested period starts at reset. |
| average and index | Weight averages by the appropriate exposures or days under the stated convention. Chain compatible link factors by multiplication and rebase explicitly. A published level alone cannot supply its unreported weights. |
| growth | For comparable endpoints and a strictly positive applicable base use 100 times (new divided by old minus one). Match calendar period and seasonal treatment. Distinguish percent from a difference in percentage points. |

Worked contract for April through June. Require a common January start, complete prefixes, no reset, evidenced common first-quarter basis and the same scope. The following figures are fictional, in millions.

| Request | March | June | Decision |
| --- | ---: | ---: | --- |
| e1 | 100 | 260 | 160, above 150. |
| e2 with accepted revised basis | 130 | 260 | 130, below 150. e1 still opens as 160. |
| other parents | 100 | 230 | 130 with different evidence. |
| later June | 100 | 270 | 170. Reassess the threshold event. |
| zero | 0 | 260 | 260 only for a reported zero. |
| missing or incompatible | unknown or contested | 260 | Missing operand or unproved basis. No unconditional number. |

The result cites the chosen comparability witness, operation version, units, ordered parent IDs, source tokens, coverage, rounding and excluded alternatives. A reported quarterly value remains a separate observation. Compare it and explain discrepancies without overwriting either side.

**V01.** Run each row through direct and prepared forms and reopen the saved e1 package. Verify the inequality outcome, evidence and explanation. Equal 130 readings with interchanged parents must fail. An interval from 149.9 to 150.1 does not prove a strict exceedance.

## 2. Convert and combine

**R02.** Currency conversion uses a cited rate, quotation direction, nominal lot, effective date, permitted fixing and rate vintage. For 250 units and a quote of 90 reporting units per 100 foreign units multiply by 90 and divide by 100 to get 225. Invert only under an explicit reciprocal convention. A stock uses the nominated closing fixing. A flow needs the prescribed transaction or period basis. An unavailable holiday fixing needs an authorised dated fallback with age, otherwise withhold. Never relabel a publisher currency amount as reported in the converted unit.

For two institutions with supported amounts 1/2 and 9/90, the equal-weight mean of rates is 30 percent. The pooled rate is 10/92, approximately 10.87 percent. A weighted mean needs explicit weights and matching populations. Keep issuer-defined measures separate. Reject a zero or impermissible negative denominator and disclose exclusions before aggregation. If coverage changes, recompute weights. Test a reported ratio against its own definition before comparing one constructed independently.

For consolidation list account signs, scope, intercompany counterpart, conversion and adjustment reason. Subtract matched internal positions once at the designated side for each affected measure. For assets of 120 and 80 containing a verified internal asset of 15, combined assets after elimination are 185. Missing evidence of the counterpart prevents a consolidated claim even if a simple sum is available. Retain all components and a residual against a reported total.

**V02.** Replace the nominal lot with one or interchange the two ratio methods. Compare the exact rational result and method. A coincidentally rounded percentage is inadequate. A parent already including the subsidiary cannot be combined as a third institution.

## 3. Explain and test a change

**R03.** For a product pq compare p from 2 to 3 and q from 10 to 12. Price first attributes 10 to price and 6 to quantity. Quantity first attributes 4 to quantity and 12 to price. Averaging orders yields 11 and 5 under an explicit convention. Both paths reconcile the change of 16. Neither establishes causality. Report the method, order, interaction and any uncovered residual. Keep the speaker's explanation separately attributed.

For a forecast freeze predictor cut, forecast vintage, horizon, conditions, outcome policy, common evaluation dates, missing cases and benchmark before scoring. Compute mean absolute error as the sum of absolute forecast errors divided by the common usable count. With actuals 5 and 7, predictions 4 and 8 give 1. Predicting 5 twice also gives 1. Do not select a winner from a different sample or count a missing pair. For a regression state intercept policy, training window and out-of-sample baseline. Where the specified reference sum of squared deviations is positive, report one minus residual sum of squares divided by that reference, with sample and objective. Reject an undefined constant-baseline comparison. A better historical fit supplies no forward proof.

For seasonal treatment accept only a qualified adjustment card with fixed frequency, vintage window, transformation, calendar, intervention set, missing-value policy, minimum sample, endpoint rule, version and diagnostic thresholds. Validate continuity and the stated sample before the call. Retain the native series. Submit the full ordered vector and explicit imputation mask. Require a trace of the applied specification, converged status under its finite iteration cap, diagnostics meeting the card, and returned dates, factors and residuals. Reject absent, unqualified or non-converged treatment. For a multiplicative card require positive factors and reproduce each adjusted reading as original divided by its factor within declared precision. For example 120 divided by 1.2 gives 100. A returned 120 labelled successful with no factor evidence fails. A verified factor of one can legitimately leave the value unchanged. Compare revised endpoints under both vintages and never presume separate adjustments add to an adjusted total. Where no qualified card exists offer the unadjusted series only.

**V03.** Substitute a later revision for one actual. Preserve the earlier score and issue a separately labelled reassessment. A predictor published after origin or an unmet scenario condition disqualifies the claimed forecast test.
