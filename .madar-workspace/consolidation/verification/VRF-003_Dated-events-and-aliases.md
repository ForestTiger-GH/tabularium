# Dated events, classification and earlier editions

Work 06 producer checks at T for coverage/RSL-005, using the source groups in coverage/SRC-001. The decisive comparison was the publication at the event commit against the stated digest, followed by a separate latest-state check. A current-only comparison would misclassify legitimate earlier editions.

## Recover the published tables, then test notification

Follow the two Monitor event journals in chronological Git order under the former _mw prefix before the move at 3b55606. Compare every revision to the full previous line prefix, carry over the same lines under the new path and hash the CSV at the original path in the commit adding each non-acknowledgment line. Resolve the last event per date via migrated_flake_paths, compare exact current sets both ways and hash every current file. Prior digest references agree where given.

| Series | Journal changes before move | Events and checks | Current consequence |
| --- | ---: | --- | --- |
| 1-YUR | 35 | 429 lines. 169 imports, 60 historical corrections, 178 migrations, 10 new issues, one update. All 418 historical CSV hashes agreed. | 179 current hashes agree. 11 subsequent acknowledgments refer uniquely to the 11 publish events. |
| SME | 3 | 126 lines. 124 imports and one new issue. All 125 historical CSV hashes agreed. | 125 current hashes agree. One subsequent acknowledgment for one publish event. |

For December 2026 compare 400ec99 to 931c713 for 1-YUR and de7f991 to ff22046 for SME. A publication is already visible between the two commits. No unacknowledged publication remains in either journal at T. This establishes recorded states only. A timeout after actual acceptance can leave no acknowledgment. An acknowledgment cannot prove human receipt or absence of duplicates. Baselines, historical corrections and field migrations are outside this notification denominator.

**A changed extraction with the same source member.** For 1 November 2026 read the first two publication events for this date. Both give member SHA-256 `ba416ba136450ae5af484efa73fa0ea424bb3a314cd3de7fa5ded50b6a6c7228`. The first records a supplied workbook instead of a downloaded archive. Compare the indicated CSV immediately before and at 626bdba. The 88 previous code and name pairs retain every numeric token. Nine new uncoded aggregate rows, national and district, bring the count to 97. The changed-regions field is nine. This is a changed represented perimeter, with no evidence of nine economic movements. At 17d877c the same date changes encoding again. Keep the three identities distinct.

## Prove what the alias change preserved

At `17d877cc8271d3583c0f5f04a1530f8f1a0ca740` and its parent, open each historic path in Tax field-provenance.json. Check the two CSV digests and each migration event's manifest hash. Partition all original measure headers into retained and excluded fields, require disjoint full membership, map the retained fields in actual output order and compare every row including both literal geographic fields. No migration utility was run.

- 178 editions, 16,999 rows, 11,001 dated field bindings retained and 510 omitted. Across 1,049,839 retained value positions all tokens agree. There are 262,299 literal zeros and no empty retained numeric field in this selection. This cannot turn an omitted field into zero.
- Epochs A, B, C1, C2 and C3 contain 16, 69, 23, 24 and 46 dates. Different header sets can share one epoch. December 2026 is beyond the migration. Its publication event supplies 111 bindings. Missing from this frozen map does not mean missing from the archive.
- Earlier, 60 historical corrections removed kind 1040 on 16 dates or 1050 on 44. The recorded reason distinguishes registration records from legal entities. A rejected field is different from a zero, an unknown indicator that halts mapping or a new construct requiring a bridge. For example historical 1023 excluding additional-liability entities cannot on its own establish the modern inclusive 1130. Adding another kind would be a calculation.

## Audit the comparison, not just the arithmetic

Use Audit qa_observations.json and README with Implementation audit_fns_1yur_series, plot_fns_1yur_boundaries and fns_1yur_semantics. These six plot outputs are readings of a shared 178-date history through November. The segmentation breaks on missing months, unavailable measures, changes of method or field and the national geography boundary. Recomputed both operands and rounded three-decimal percentages for all 16 listed monthly shocks and four listed declines. For code 50 choose Moscow Oblast alone by name. For the national row select its name among the several uncoded totals. This checks the listed pairs, not every possible ranking or plotted pixel.

- February to March 2019. The reported bankruptcy cessation stock moves from 249,949 to 227,557 with a change of field from c11_1010 to c12_1000. The arithmetic decline cannot identify reversals of past cessations.
- January to February 2023. Reported national stock moves from 3,197,542 to 3,227,373. Added rows 90, 93, 94 and 95 contain 2,503, 17,794, 10,352 and 1,156. A diagnostic subtracting those rows gives 29,831 − 31,805 = −1,974. Keep the published change and the conditional calculation. The latter does not prove that all other boundaries or definitions remained constant.

## Recover an office header without altering history

The daily capture subjects starting at 2ed8dff give 51 distinct dates through T. Compare against VRF-002's interval. Neither the file set nor commit subjects prove the cause of the two gaps. For the territorial series inspect 37059f3, d756241 and ee88927 plus the separately recorded October 2026 formulas at 77c496e following b566d36. All 90 dates resolve. Sixty have nonempty formula maps with 442 recorded cell entries in total. Every referenced row occurs in the retained CSV. This does not recalculate formulas or restore the original package.

At `0ce9684e531223137d43455b4127c1af0a03702b` a numbered guide mistaken for headings was removed from seven tables, April and May 2022 and January, February, August, October and December 2023. Compared the byte suffix after the first LF to the parent for all seven. All agree. Mapped current files match the repaired versions. A nonconsecutive guide can be valid. A literal heading marker remains evidence even when a layout aid is removed.

## Offline test boundary

On a disposable copy of T, Python 3.12.16 with openpyxl 3.1.5 and xlrd 2.0.1, ran the three Monitor test modules and Check modules matching test_*fns*, test_capture_cbr* and test_migrated_flake_paths, excluding GitEffectTests. Denied socket connections, name resolution and child processes. The initial incomplete copy failed the IFRS route existence test. Restored the two referenced report and companion fixtures from T without modifying the test. The complete selection passed all 156 tests. The workflow pins xlrd 2.0.2. No claim of runner parity, push races, actual dispatch, remote retrieval or real delivery. Tests for pending retries, dry runs, incomplete roots and ambiguous links supplement the event comparisons. They are not independent review.
