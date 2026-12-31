# Select a population and rebuild only what may have changed

A selection is a dated decision about every position eligible to enter an answer. The analyst can make that decision directly over records. A Universe edition additionally promises full harmonisation across its stated domain.

LLD-TAB-A01-000009 · Target design. [Direct dependencies](01-dependencies.md#l9).

## Contents

1. **Freeze the question and its population.** Test rejected and absent positions before calculations.
2. **Materialise an exact Universe.** Keep a complete logical population with replaceable physical reads.
3. **Invalidate a question, including non-members.** Recompute the smallest justified scope without losing entrants.

## 1. Freeze the question and its population

**R01.** Normalise an approved question into roles, entity and territory predicates, measure, units, frequency, period bounds, vintage rule, information cutoff, operation, eligibility and coverage policy. Pin dictionary, calendar, agreements, releases and operation card. Expand the roster and calendar without consulting populated results. Independently enumerate observed memberships, including out-of-plan candidates. Partition positions into accepted, excluded with reason, missing, unresolved and extraneous. Reject competing identities, inconsistent revision ordering or missing mandatory evidence. Resolve announced, observed and accepted time separately. For an as-known answer require all necessary facts to have been available at the cutoff. For a revised answer select the authorised effective chain as of the new cutoff.

Match subject role and perimeter, definition, source regime and classification, unit and precision, population, dates, period type and comparator vintage. Require identity or an explicit authorised bridge with directions, coverage, residuals and limits for each difference. A mapping that labels a field is not a conversion. Keep each transformation as a new derived reading with original parents. Retain missing statuses even where a method expressly excludes them.

For two rosters S and T enumerate intersection, entrants and departures. Distinguish each-date scope from common membership and constant geography via a witnessed crosswalk. Count each person, entity or territory once at the intended grain. A concentration or ranking uses the declared denominator population and tie rule, never the displayed first page. Evaluate membership before ranking.

**V01.** From daily office records request all registrations on each capture. Adding an institution available only on the later date must alter that roster. A common-pair comparison excludes it explicitly. Refuse a claim that a changed territory with the same name stayed economically identical.

## 2. Materialise an exact Universe

**R02.** Define a domain as a finite contract over admitted members, field regimes, required combinations, typed missing states, geography and time. Example U1 covers two dated daily tables, all observed registrations and areas at each capture, published total in units and their original row references. It does not claim all theoretical bank-area pairs. Require independently verified source completeness for that domain, one governed mapping per required item, no uncovered positions, no conflicting duplicates and no unapproved extra members. Explicitly permitted missing statuses must have witnesses. A coverage hole cannot be recoded as a missing value. Refuse U1 if any required binding is lost.

Build outside the repository in `universe/<domain>/<edition>/family=<id>/year=<yyyy>/part-<ordinal>.parquet`. Keep an immutable manifest in the controlling edition. Version 1 uses strings for stable IDs, original token, exact decimal coefficient, source pointer and role, signed integer scale, date32 for civil boundaries, UTC microseconds with original precision and offset for known instants, enumerated status and nullable typed interpretation. Preserve leading zeros. Interpret coefficient times ten to the negative scale. Canonical sort by family, subject ID, measure ID, period end, start, occurrence and source ordinal with binary UTF-8 comparison for strings. Include the native row order separately. Partition by reference year, cap a shard at 65,536 rows and a row group at 8,192. Split oversize material before promotion. Bind each file, row count, min/max and exact dictionary in the manifest.

Build a separate sorted index from series and time bounds to partition, row group and row range. Verify the whole roster, declared order, semantic values, status and locators against direct records before switching the manifest. Use an admitted local Parquet reader with projected columns and explicit sort. DuckDB may query the pinned files read-only with installation, extension loading and network disabled after equivalence tests. No browser database is required. Produce bounded JSON blocks for the browser and CSV plus context for offline inspection. Require the same ordered answer including omissions and evidence. Schema changes create a parallel generation. Compare all changed mappings and a complete key difference before switching. Never mix row groups across manifests without explicit reuse by digest.

**V02.** Change a wide office header and leave column positions unchanged in the query. A native row comparison must fail. Remove one year partition and require an incomplete result even if the cached totals are equal. A smaller direct inquiry can still succeed under its own stated scope.

## 3. Invalidate a question, including non-members

**R03.** Keep reverse references from inputs, dictionary entries, calendars, methods, permissions and selection predicates to answer editions. Index the predicate's searched domain, including empty ranges, external obligations, exclusion conditions and unchosen prior candidates. A correction seeds a queue with changed or deleted IDs and old and new ranges. Enqueue direct users and every predicate intersecting either scope. If disjointness cannot be proved, reopen the full bounded domain. Compare fresh and former eligibility and data under their own cuts, then recompute aggregates, ranking thresholds, dependent intervals, charts, alerts and scheduled products. A change to a calendar can affect preceding alignments. A new denominator can affect every share.

Visit each question, edition and changed input generation once. Propagate differences to consumers until the finite queue empties. Reject a cyclic calculation graph and isolate the incomplete closure. With indexes the traversal is bounded by the reached vertices and relations plus predicate and recalculation work. Save the frontier on exhaustion. Publish successors only after the resulting dependencies and expected set have passed. Preserve the old answer. When a formatting change leaves meaning intact, revalidate the changed presentation and evidence pointers without inventing an economic correction.

**V03.** Insert a newly eligible bank that exceeds the old top-ten cutoff. Confirm an entrant, displacement, changed shares and a revised view even though every old bank's row is identical. A roster-specific saved answer keeps its original order.
