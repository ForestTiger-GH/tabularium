# Coordination and authority dependencies

TAB / A01. These are the direct uses by L1, L2, L3 in the target profile at this single Git revision. Use the interface and version selected by the cited rule. Both execution forms are subject to the same constraints where admitted. Use each row only on the named branch of the consuming rule. The operation given in Relation further restricts a use to that exchange. The protected terms apply under their own stated conditions. A port can supply a prior verified receipt. Any separate grant remains mandatory.

## Contents

1. **Consumer decisions.** Expand the local owner and follow each applicable port, rule and test.

## 1. Consumer decisions

From consumes To. A denotes ARC, L denotes LLD, each with a six-place number after TAB-A01. A bare member belongs to the heading. Expand comma lists pairwise across sides. A port use does not grant the caller a downstream authority. For a change follow incoming uses across all families.

### L1

| From | To | Relation | When |
| --- | --- | --- | --- |
| #R01 | A8001#P01 | implements the owner's decision | Name the act and check authority |
| #R01 | A1, A2, A4002, A5014 | must preserve the applicable HOW terms | Name the act and check authority |
| #V01 | #R01 | tests this rule | Name the act and check authority |
| #R02 | A8001#P01 | implements the owner's decision | Make the result durable |
| #R02 | A5002, A7015, A7016 | must preserve the applicable HOW terms | Make the result durable |
| #R02 | #R01 | requires this local decision | Make the result durable |
| #V02 | #R02 | tests this rule | Make the result durable |
| #R03 | A8001#P01 | implements the owner's decision | Inquire before retrying |
| #R03 | A7003, A7012 | must preserve the applicable HOW terms | Inquire before retrying |
| #R03 | #R01, #R02 | requires this local decision | Inquire before retrying |
| #V03 | #R03 | tests this rule | Inquire before retrying |

### L2

| From | To | Relation | When |
| --- | --- | --- | --- |
| #R01 | A8002#P01 | implements the owner's decision | Decide what is due |
| #R01 | A4, A10, A12, A7004, A7013, A7016 | must preserve the applicable HOW terms | Decide what is due |
| #R01 | A8001#P01 | requires the port to record or inspect work and request approved effects | Decide what is due |
| #R01 | L1#R01, L1#R02, L1#R03 | requires the rule to record or inspect work and request approved effects | Decide what is due |
| #R01 | A8003#P01 | requires the port to qualify dispatch computation | Decide what is due |
| #R01 | L3#R01, L3#R02 | requires the rule to qualify dispatch computation | Decide what is due |
| #V01 | #R01 | tests this rule | Decide what is due |
| #R02 | A8002#P01 | implements the owner's decision | Run the bounded job graph |
| #R02 | A7013, A7016 | must preserve the applicable HOW terms | Run the bounded job graph |
| #R02 | #R01 | requires this local decision | Run the bounded job graph |
| #R02 | A8001#P01 | requires the port to record or inspect work and request approved effects | Run the bounded job graph |
| #R02 | L1#R01, L1#R02, L1#R03 | requires the rule to record or inspect work and request approved effects | Run the bounded job graph |
| #R02 | A8003#P01 | requires the port to qualify dispatch computation | Run the bounded job graph |
| #R02 | L3#R01 | requires the rule to qualify dispatch computation | Run the bounded job graph |
| #R02 | A8005#P01 | requires the port to request a watch | Run the bounded job graph |
| #R02 | L5#R01, L5#R02 | requires the rule to request a watch | Run the bounded job graph |
| #R02 | A8006#P01 | requires the port to request office work | Run the bounded job graph |
| #R02 | L6#R01, L6#R02 | requires the rule to request office work | Run the bounded job graph |
| #R02 | A8007#P01 | requires the port to request a review | Run the bounded job graph |
| #R02 | L7#R01, L7#R04 | requires the rule to request a review | Run the bounded job graph |
| #R02 | A8008#P01 | requires the port to refresh the catalogue | Run the bounded job graph |
| #R02 | L8#R02 | requires the rule to refresh the catalogue | Run the bounded job graph |
| #R02 | A8011#P01 | requires the port to request an economic batch | Run the bounded job graph |
| #R02 | L11#R01, L11#R02 | requires the rule to request an economic batch | Run the bounded job graph |
| #R02 | A8012#P01 | requires the port to request a composition | Run the bounded job graph |
| #R02 | L12#R01, L12#R02, L12#R03 | requires the rule to request a composition | Run the bounded job graph |
| #R02 | A8013#P01 | requires the port to request a restoration test | Run the bounded job graph |
| #R02 | L13#R02 | requires the rule to request a restoration test | Run the bounded job graph |
| #R02 | A8014#P01 | requires the port to close a check or dispatch an approved intent | Run the bounded job graph |
| #R02 | L14#R01, L14#R02, L14#R03 | requires the rule to close a check or dispatch an approved intent | Run the bounded job graph |
| #R02 | A8015#P01 | requires the port to request exposure | Run the bounded job graph |
| #R02 | L15#R01, L15#R03 | requires the rule to request exposure | Run the bounded job graph |
| #V02 | #R02 | tests this rule | Run the bounded job graph |
| #R03 | A8002#P01 | implements the owner's decision | Limit each execution environment |
| #R03 | A7013, A7016 | must preserve the applicable HOW terms | Limit each execution environment |
| #R03 | #R01, #R02 | requires this local decision | Limit each execution environment |
| #R03 | A8001#P01 | requires the port to record or inspect work and request approved effects | Limit each execution environment |
| #R03 | L1#R01, L1#R02 | requires the rule to record or inspect work and request approved effects | Limit each execution environment |
| #R03 | A8003#P01 | requires the port to qualify dispatch computation | Limit each execution environment |
| #R03 | L3#R01, L3#R03 | requires the rule to qualify dispatch computation | Limit each execution environment |
| #V03 | #R03 | tests this rule | Limit each execution environment |
| #R04 | A8002#P01 | implements the owner's decision | Pass a bounded script request |
| #R04 | A7013 | must preserve the applicable HOW terms | Pass a bounded script request |
| #R04 | #R01, #R02, #R03 | requires this local decision | Pass a bounded script request |
| #R04 | A8001#P01 | requires the port to record or inspect work and request approved effects | Pass a bounded script request |
| #R04 | L1#R01, L1#R02, L1#R03 | requires the rule to record or inspect work and request approved effects | Pass a bounded script request |
| #R04 | A8003#P01 | requires the port to qualify dispatch computation | Pass a bounded script request |
| #R04 | L3#R01 | requires the rule to qualify dispatch computation | Pass a bounded script request |
| #R04 | A8005#P01 | requires the port to request a watch | Pass a bounded script request |
| #R04 | L5#R01, L5#R02 | requires the rule to request a watch | Pass a bounded script request |
| #R04 | A8006#P01 | requires the port to request office work | Pass a bounded script request |
| #R04 | L6#R01, L6#R02 | requires the rule to request office work | Pass a bounded script request |
| #R04 | A8007#P01 | requires the port to request a review | Pass a bounded script request |
| #R04 | L7#R01, L7#R04 | requires the rule to request a review | Pass a bounded script request |
| #R04 | A8008#P01 | requires the port to refresh the catalogue | Pass a bounded script request |
| #R04 | L8#R02 | requires the rule to refresh the catalogue | Pass a bounded script request |
| #R04 | A8011#P01 | requires the port to request an economic batch | Pass a bounded script request |
| #R04 | L11#R01, L11#R02 | requires the rule to request an economic batch | Pass a bounded script request |
| #R04 | A8012#P01 | requires the port to request a composition | Pass a bounded script request |
| #R04 | L12#R02, L12#R03 | requires the rule to request a composition | Pass a bounded script request |
| #R04 | A8013#P01 | requires the port to request a restoration test | Pass a bounded script request |
| #R04 | L13#R02 | requires the rule to request a restoration test | Pass a bounded script request |
| #R04 | A8014#P01 | requires the port to close a check or dispatch an approved intent | Pass a bounded script request |
| #R04 | L14#R01, L14#R03 | requires the rule to close a check or dispatch an approved intent | Pass a bounded script request |
| #R04 | A8015#P01 | requires the port to request exposure | Pass a bounded script request |
| #R04 | L15#R01, L15#R03 | requires the rule to request exposure | Pass a bounded script request |
| #V04 | #R04 | tests this rule | Pass a bounded script request |
| #R05 | A8002#P01 | implements the owner's decision | Check the execution boundary |
| #R05 | A7004, A7013 | must preserve the applicable HOW terms | Check the execution boundary |
| #R05 | #R01, #R02, #R03, #R04 | requires this local decision | Check the execution boundary |
| #R05 | A8001#P01 | requires the port to record or inspect work and request approved effects | Check the execution boundary |
| #R05 | L1#R02, L1#R03 | requires the rule to record or inspect work and request approved effects | Check the execution boundary |
| #V05 | #R05 | tests this rule | Check the execution boundary |
| #R02 | A8001#P01 | prohibits direct writes from untrusted workers | any untrusted worker |

### L3

| From | To | Relation | When |
| --- | --- | --- | --- |
| #R01 | A8003#P01 | implements the owner's decision | Resolve the capability |
| #R01 | A4001, A4007, A4008 | must preserve the applicable HOW terms | Resolve the capability |
| #R01 | A8001#P01 | requires the port to resolve admissible rights and record qualification | Resolve the capability |
| #R01 | L1#R01, L1#R02 | requires the rule to resolve admissible rights and record qualification | Resolve the capability |
| #V01 | #R01 | tests this rule | Resolve the capability |
| #R02 | A8003#P01 | implements the owner's decision | Bind each family |
| #R02 | A4007, A4008 | must preserve the applicable HOW terms | Bind each family |
| #R02 | #R01 | requires this local decision | Bind each family |
| #V02 | #R02 | tests this rule | Bind each family |
| #R03 | A8003#P01 | implements the owner's decision | Prepare and execute |
| #R03 | A4003, A4004, A4005, A4006 | must preserve the applicable HOW terms | Prepare and execute |
| #R03 | #R01, #R02 | requires this local decision | Prepare and execute |
| #R03 | A8001#P01 | requires the port to resolve admissible rights and record qualification | Prepare and execute |
| #R03 | L1#R01 | requires the rule to resolve admissible rights and record qualification | Prepare and execute |
| #V03 | #R03 | tests this rule | Prepare and execute |
| #R04 | A8003#P01 | implements the owner's decision | Compare before switching |
| #R04 | A4009, A4010, A4011 | must preserve the applicable HOW terms | Compare before switching |
| #R04 | #R01, #R02, #R03 | requires this local decision | Compare before switching |
| #V04 | #R04 | tests this rule | Compare before switching |
| #R02 | A8001#P01 | prohibits treating a computed proposal as an approval | any form |
