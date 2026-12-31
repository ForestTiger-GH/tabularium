# The cost of losing a check

Deleting a small publisher workbook can save less space than compressing its extracts and can remove the only way to examine the original cell. The value of keeping an item depends partly on what other evidence it makes usable.

The storage figures below describe limited experiments. The time examples use invented allowances to expose trade-offs. Neither is a productivity standard.

## Contents

1. **Storage comparisons** separate transfer size, history and the ability to check a value.
2. **A fixed time allowance** compares new coverage with repair and continued observation.
3. **Inspection risk** explains why a clean sample can coexist with important errors.

## 1. Storage comparisons

Two November 2026 bank lending workbooks occupied 51,191 and 95,703 bytes. Together they cost less than 150,000 bytes. They preserve information needed to compare source cells with extracted readings, including whether a particular token is a number or an index into a table of text.

In a four-table experiment covering October and November issue labels for lending and debt, repeated headings, dates, geography and annotations were factored into separate resources. Reconstruction included order, exceptions and references and recovered each input table byte for byte.

| Comparison | Original tables | Factored representation |
| --- | ---: | ---: |
| Uncompressed bytes | 49,614,181 | 710,145 |
| Compressed bytes at the same compression setting | 970,546 | 129,882 |

The apparent advantage falls from about 70 times to about 7.5 times. Removing an exception table broke recovery. Updating only its digest could not restore agreement with the source table. A small encoding therefore also carries the cost of a working reader, immutable dictionaries, checks for incomplete transfers and tests after layout changes. Recovering a transcription exactly still leaves its agreement with the publisher open.

Historical storage raises a different question. In a separate trial, 29 dated office tables occupied 9,132,239 bytes as files. There were 19 distinct contents. A packed history of all 29 successive additions occupied 143,592 bytes including revision and directory objects, excluding the index and working copy. These figures depend on the input, ordering and compression procedure. They do not predict the cost of retaining already compressed archives or the bandwidth needed for an individual download.

## 2. A fixed time allowance

Suppose four hours are available for editorial work. One possible allocation spends 30 minutes on a perishable capture, 60 on disputed readings and a missing release, 50 on foreign filings, 40 on a non-bank comparison, 40 on screening ten issuers and 20 on independent reopening. This protects both continued coverage and discovery. Redirecting the 130 minutes for foreign filings, the non-bank comparison and screening to older bank reports may be preferable when an immediate comparison needs them. Spending the same 130 minutes screening ten issuers at thirteen minutes each improves discovery while leaving the comparison open.

A separate scenario illustrates how sensitive capacity is to grouping.

| Assumed task | Minutes |
| --- | ---: |
| Screen ten issuers at four minutes each | 40 |
| Review ten staged packages at 25 minutes each | 250 |
| Check twelve workbook receipts at three minutes each | 36 |
| Verify thirty selected positions at one minute each | 30 |
| Investigate six exceptions at eight minutes each | 48 |
| Reopen two cases at eight minutes each | 16 |
| Total | 420 |

With the other tasks held at 170 minutes, a 240-minute allowance leaves room for two packages and 20 minutes in reserve. At 50 minutes per package only one fits. If the same 300 series supplied by twelve workbooks arrived in 300 independent releases, checking receipts alone at the assumed rate would take 900 minutes.

A credible cost comparison distinguishes setup, repeated discovery, failed acquisition, permission checks, conversion, active review, disagreements, corrections, sampling, recurring updates and recovery. Shared work counts once only where it actually serves both uses. Waiting for a download changes elapsed time without necessarily consuming active review time. A measured reading of preselected passages omits the cost of finding them. Timing successful approvals alone hides the cost of unresolved cases.

A collection concentrated on easy issuers can look productive while systematically excluding new regimes. A small exploration allowance can reveal that bias. Conversely, one missing historical comparator may unlock a whole series. Its value rises if the only permitted retrieval route is about to disappear. A useful comparison names the questions that each alternative leaves unanswered.

Even the order of review can matter. Consider a report of 418,875 bytes, an extract of 291,269 and a companion of 3,685,101. Suppose a reader divides the remaining byte allowance equally among remaining files on each visit. It needs room for one extra byte to detect an overrun. A successful read costs the actual size. A skipped file costs nothing and gets no second visit.

With the companion last, 4,395,246 bytes suffice. The smaller files consume 710,144 and leave exactly 3,685,102 for the companion. With the companion first, its share must reach that size on the first of three visits, requiring 11,055,306 bytes. One byte below either threshold the smaller files still pass and the companion fails. These are real file sizes under an invented rule. Reporting only the allowance would conceal which evidence the reader actually checked.

## 3. Inspection risk

Consider 100 distinct units, exactly five faulty, with a uniform random sample of ten **without replacement** and perfect detection on inspection. There are 95 safe first choices out of 100. After a safe choice, there are 94 out of 99. Multiplying the ten successive fractions through 86 out of 91 gives about 58.4 percent probability of missing every fault. The chance of detecting at least one is only 41.6 percent.

More generally, with N units, K faulty and n inspected, the miss probability is the number of ways to choose n from the N − K clean units divided by the number of ways to choose n from all N. For five faults among 100, a sample of 45 gives a miss probability of about 4.62 percent. For three faults among 300, 188 inspections leave about 5.12 percent and 189 bring it to about 4.98 percent.

This calculation assumes a complete sampling frame and known fault count for the scenario. It does not estimate an unknown error rate from a clean inspection. A shared faulty decoder can defeat the perfect-detection assumption on every inspected row.

Full checks of inexpensive invariants, inspection of every new regime, targeted tests of costly mistakes and random sampling of the remaining population serve different purposes. A targeted sample can be excellent at finding a displaced footnote and poor at estimating prevalence. When one failed case exposes a shared period heading, every reading under that heading becomes suspect, including readings outside the original sample.
