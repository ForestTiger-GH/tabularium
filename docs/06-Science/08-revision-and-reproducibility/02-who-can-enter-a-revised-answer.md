# A correction can change a list without touching anyone on it

An answer naming ten institutions depends on institutions the reader never sees. Anyone outside the list who can cross the threshold, enter the eligible population or win a tie can displace an existing member. Checking only the ten names protects the arithmetic on those names while leaving the selection untested.

The figures here describe a comparison of thirty December 2026 office captures and controlled changes made to copies. The changes are sensitivity tests. They say how a selection responds to a possible input change, without estimating how often such changes occur.

## Contents

1. Recover the exact comparison behind a statement about growth.
2. See why a tie rule affects both ranking and page boundaries.
3. Test every single-unit change under a fixed membership assumption.
4. Decide when a narrow recalculation is sufficient.

## 1. Which list is being reopened?

Consider the question “Which credit institutions increased their total number of offices since 16 December?” A possible reading compares the latest available capture with that starting date. Each day the meaning of “latest” can move. A saved answer needs a fixed end date.

| End capture | Increase for registration 1000 | Interpretation |
| --- | ---: | --- |
| 29 December 2026 | 15 | The earlier comparison |
| 30 December 2026 | 12 | A refreshed comparison with the same starting date |

It would be misleading to describe this difference as a correction to 29 December. A new endpoint changes the question. On 31 December another registration, 2766, leaves the positive list for that start date.

To compare totals, add the reported regional rows for each registration separately on each date, respecting the represented territory and hierarchy. A calculation confined to regional keys present on both dates measures change in a matched set. In these captures the two approaches produced different lists of increases for **355 of 435** pairs of dates. For registration 1810 from 16 to 30 December, the change was +3 on the separate totals and −1 on common keys. Extending an absent row with an assumed zero can also manufacture a change.

A list of banks alone needs additional evidence about legal classification at the relevant date. A previously verified subset of names cannot classify a new entrant. A positive change for a credit institution can still be established when the narrower classification is unknown.

## 2. A page boundary can turn a tie into an omission

From 22 to 24 December the four positive differences are all +1. Sort by descending change. Two conventions for breaking ties give different lists.

| Comparison of registration identifiers | First | Second | Third | Fourth |
| --- | ---: | ---: | ---: | ---: |
| Character by character | 2438 | 2807 | 3467 | 963 |
| By numeric magnitude | 963 | 2438 | 2807 | 3467 |

Suppose the first page contains the first three names under text ordering. Its continuation asks for names after 3467. If the second reader silently switches to numeric ordering, there are none. Registration 963 disappears. The reader can lose a name even though both sorts are internally consistent and every underlying amount is unchanged.

Across all 435 pairs of captures, the two orderings differed in 16 lists and changed no initial top-ten membership. That agreement is fragile. For 1 to 25 December, increase the later total for registration 760 from four to five in a copy. Numeric ordering now displaces 3467. Text ordering leaves it in the first ten. The numerical comparison is an experiment with a ranking convention. The registration remains an identifier.

A rule returning everyone tied for tenth can exceed ten names. A rule returning exactly ten eligible names needs a deterministic tie order when enough qualify. In 84 comparisons at least eleven institutions increased and the tenth and eleventh changes were equal.

## 3. What one more office can do

The thirty captures each contain the same 358 registrations after territorial aggregation. There are 30 × 29 / 2 = 435 distinct earlier and later date pairs. For each pair and each registration, add one to the later total in a copy, restore it, then subtract one and restore it again. The lower totals remain nonnegative. Rank positive increases in descending order, using numeric registration order for ties.

| Effect on the changed registration | Add one | Subtract one |
| --- | ---: | ---: |
| Enters the positive list | 147,458 | 0 |
| Leaves the positive list | 0 | 2,070 |
| Remains positive with a different value | 2,676 | 606 |
| Remains outside the list | 5,596 | 153,054 |
| Total trials in this direction | 155,730 | 155,730 |

The asymmetry follows from the strict positive cutoff. Every zero difference can become +1. A reduction can remove only a previous +1. Across the 147,458 zero-to-positive cases, switching between the two tie conventions gave different first-ten membership in **6,564** cases.

A second question asks whether anything displayed in the first ten changes, including the amount beside a retained name. Under numeric tie ordering, 140,410 increases and 2,527 reductions changed that view. These counts overlap the categories above. A count of winners, a ranked list, its displayed values and a sentence naming the largest gain have different dependencies.

## 4. When a narrow recalculation is enough

Under the experiment's fixed keys, only one registration's later total changes. Replace its old contribution in the full positive list, test its eligibility again even if it was absent, and sort again. The result agreed with recomputing all 358 differences in **311,460 of 311,460** trials. This works because every other score and admission condition is fixed. Keeping only ten previous winners would lose the next eligible name when a winner drops out.

That reasoning fails when a source adds an institution, a region changes composition, a comparison window moves, a legal classification changes or the source starts reporting a different total. A previously absent registration still needs a supported starting amount. An unknown starting value is insufficient grounds for an increase.

Three questions help bound a recalculation.

1. **Who could now qualify?** Include newly discovered members, rejected candidates and previously unresolved cases. A statement that no institution qualified depends on the entire search scope.
2. **Which comparisons could move?** Check both dates, hidden earlier operands, weights, definitions, ranking and any jointly estimated parameters. A price correction can affect an entire adjusted series.
3. **Which readers depend on the result?** An unchanged figure can acquire a different caveat. A moved row can break a saved citation. A notice quoting the previous leader can need review even if the total count is unchanged.

A complete recomputation costs more, especially across many pairs of dates. Storing totals per date permits many comparisons without storing every pair. It still leaves a need for the regional evidence behind each total. When the population or method itself changes and the affected set cannot be bounded, checking the whole affected family is the stronger test.
