# Coordination and authority dependencies

TAB / A01. These are the direct uses by L1, L3 in the target profile at this single Git revision. Use the interface and version selected by the cited rule. Both execution forms are subject to the same constraints where admitted. A narrower condition in the named rule applies only to that case.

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
| #R02 | A5002, A7015 | must preserve the applicable HOW terms | Make the result durable |
| #R02 | #R01 | requires this local decision | Make the result durable |
| #V02 | #R02 | tests this rule | Make the result durable |
| #R03 | A8001#P01 | implements the owner's decision | Inquire before retrying |
| #R03 | A7003, A7012 | must preserve the applicable HOW terms | Inquire before retrying |
| #R03 | #R01, #R02 | requires this local decision | Inquire before retrying |
| #V03 | #R03 | tests this rule | Inquire before retrying |

### L3

| From | To | Relation | When |
| --- | --- | --- | --- |
| #R01 | A8003#P01 | implements the owner's decision | Resolve the capability |
| #R01 | A4001, A4007, A4008 | must preserve the applicable HOW terms | Resolve the capability |
| #R01 | A8001#P01 | requires permission to resolve admissible rights and record qualification | Resolve the capability |
| #R01 | L1#R01 | requires the named contract for resolve admissible rights and record qualification | Resolve the capability |
| #V01 | #R01 | tests this rule | Resolve the capability |
| #R02 | A8003#P01 | implements the owner's decision | Bind each family |
| #R02 | A4007, A4008 | must preserve the applicable HOW terms | Bind each family |
| #R02 | #R01 | requires this local decision | Bind each family |
| #V02 | #R02 | tests this rule | Bind each family |
| #R03 | A8003#P01 | implements the owner's decision | Prepare and execute |
| #R03 | A4003, A4004, A4005, A4006 | must preserve the applicable HOW terms | Prepare and execute |
| #R03 | #R01, #R02 | requires this local decision | Prepare and execute |
| #R03 | A8001#P01 | requires permission to resolve admissible rights and record qualification | Prepare and execute |
| #R03 | L1#R01 | requires the named contract for resolve admissible rights and record qualification | Prepare and execute |
| #V03 | #R03 | tests this rule | Prepare and execute |
| #R04 | A8003#P01 | implements the owner's decision | Compare before switching |
| #R04 | A4009, A4010, A4011 | must preserve the applicable HOW terms | Compare before switching |
| #R04 | #R01, #R02, #R03 | requires this local decision | Compare before switching |
| #V04 | #R04 | tests this rule | Compare before switching |
| #R02 | A8001#P01 | prohibits treating a computed proposal as an approval | any form |
