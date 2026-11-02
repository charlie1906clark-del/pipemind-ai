---
id: "TL-20261102-SPECIAL"
type: "research_collection"
title: "Specialty bolt: two historical award identities with unverified item-price joins"
status: "documented_fact"
visibility: public
as_of: "2026-11-02"
---
<!-- generated-by: us-integrity-engine-v1 -->

# Specialty bolt: two historical award identities with unverified item-price joins

Evidence status: **documented_fact**.
This note records supplied sources; it does not independently establish fraud.

## Properties

```json
{
  "actual_payment_verified": false,
  "comparison_disposition": "No newly qualified price comparator. Secondary 2018 price rows remain pointers despite exact aggregate obligation reconciliation.",
  "next_records": [
    "Original 2018 SPETA618P1329 and SPETA618P0906 CLINs with NSN, condition, source and terms",
    "Accessible exact-NSN historical RFQ with purchase-history rows and original award terms",
    "Current SPE4A626Q0688 actual quotes and price-reasonableness record",
    "Dealer supplier invoice, credits and accepted-delivery/payment records when available"
  ],
  "qualified_comparators": 0,
  "target_nsn": "5306004457358",
  "target_part": "39-8820-501",
  "visibility": "public"
}
```

## Sources

- [[TL-20261102-SRC-SPECIAL-PACKET]]

## Outgoing relationships

- examines_documented_line: [[FPP-LINE-SPE4A626PW775-0001]] — documented_fact (TL-20261102-E-1c2754808fdb189b5660); sources: [[TL-20261102-SRC-SPECIAL-PACKET]]
- includes_observation: [[TL-20261102-SPECIAL-APPROVED-SOURCES]] — documented_fact (TL-20261102-E-5b9cc8bfa0de945530f0); sources: [[FPP-TP-S-ORDER]], [[TL-20261102-SRC-SPECIAL-APPROVED-SOURCES]], [[TL-20261102-SRC-SPECIAL-APPROVED-SOURCES-CONTINUED]]
- includes_observation: [[TL-20261102-AWARD-SPETA618P1329]] — documented_fact (TL-20261102-E-760d2606742aafb27a68); sources: [[TL-20261102-SRC-SPECIAL-SPETA618P1329]]
- includes_observation: [[TL-20261102-AWARD-SPETA618P0906]] — documented_fact (TL-20261102-E-d0be830a70a447593db8); sources: [[TL-20261102-SRC-SPECIAL-SPETA618P0906]]
- examines_item_identifier: [[FPP-NSN-5306004457358]] — documented_fact (TL-20261102-E-e3a26036196be22742dd); sources: [[TL-20261102-SRC-SPECIAL-PACKET]]
- cites: [[TL-20261102-SRC-SPECIAL-PACKET]] — documented_fact (edge-9e7080c42c564fbb5fe2); sources: [[TL-20261102-SRC-SPECIAL-PACKET]]

## Backlinks

- [[TL-20261102-COLLECTION]]: includes_observation — documented_fact (TL-20261102-E-0e7b0c09aced66991abc)
