# What can a faster read lose?

A query for one bank should not have to load an entire archive. The difficult part is deciding which information a shortcut may omit. Three tests distinguish lossless storage, a faithful answer and a view that is still current for its question.

## Contents

1. **Test the input boundary.** Catch a convincing but incomplete round trip.
2. **Budget the whole question.** Separate bytes retained, bytes transferred and work avoided.
3. **Bind results to the request.** Explain a race that survives even perfect file validation.

## 1. Test the input boundary

Imagine two layouts with nine and twelve fields. Both end with total. The longer layout inserts three kinds of office before it. A reader pairs fields by position and stops at the shortest row. It writes nine columns and reads nine back with perfect equality. For every wide row the apparent total is one kind of office and the real total is gone. For 25,593 such rows this loses 76,779 fields.

The test needed a witness from before the first transformation. Retain the issue, headings, width, row sequence, token and location independently. Compare the restored rows against that witness in both directions. If matching columns by name, also check repeated headings in their enclosing groups. A null padding an inapplicable column in a union has a different origin from a blank published cell.

A second question remains even after that test passes. Did the source use the same definition in both layouts? An identical heading can conceal a revised reporting population. The original totals may each be faithful and still fail a comparison.

## 2. Budget the whole question

Text rows make inspection simple. A compressed stream can be cheap to transfer yet require decoding all earlier rows. A columnar block can skip most fields if the selection and evidence addresses are known. With many tiny releases the repeated schema and index can outweigh the savings. A query engine helps only when its installation, memory, reader support and data access cost fit the question.

For a series with 240 points, a prepared block can avoid loading neighbouring series. The cost of the first useful answer includes the page, catalogue route, meanings, evidence summary and that block. Detail on demand saves bytes for the casual reader but still has a cost for a full audit. Count distinct retained blocks across versions and add every required manifest. Deduplicating equal blocks saves space. Deduplicating the events that named them destroys history.

Sorting by time can speed one series while scattering all observations for a single date. The faster index depends on the inquiry. A useful countercheck scans the same edition without the index, including absences and rejected candidates. A fast answer about yesterday's participants can miss an institution newly eligible today.

## 3. Bind results to the request

June is visible. A reader asks for July. The July block fails and a delayed June reply succeeds. Its digest, date and source are all correct. The reply is still wrong for the active question. An edition alone cannot distinguish the two intents.

Compare the active selection and request occurrence as well as the edition at the moment of display. Returning to June creates a third intent, even if it reuses verified bytes. A delayed result can fill a compatible cache without completing that third request. A previous plot remains informative only under its previous label. An error retrieving a block says nothing about whether the publisher supplied a figure.

The same distinction applies to writing. A stored result and a missing acknowledgement can coexist. Repeating the operation on the strength of the missing reply can create a second publication. A later observation of the original effect supplies stronger evidence. Where the destination cannot distinguish occurrences, uncertainty may be the most precise available answer.
