# Specialty engine-mount bolt: historical buyer and price follow-up

Observed 2 November 2026; input baseline `66e42c07a72eda7b5b8a1cca322540cff4411610`.

Two additional **official award records** now establish an earlier DLA Oklahoma City → Freedom Military Supply and Service Company procurement trail. Their aggregate obligations reconcile exactly with two secondary catalogue price rows for this NSN. However, the original historical line quantities, exact item identity, condition and terms have not been acquired from a primary source. These are newly traced historical comparison candidates, **not qualified benchmarks or evidence of fraud**.

## What other purchases show

| Record | Source-supported buyer and recipient | Amount and price evidence | Limit |
|---|---|---|---|
| `SPE4A626PW775`, 9 July 2026 | DLA Aviation → Don Industrial Group LLC, UEI `XN9HKU6LUM59`, CAGE `745V4` | Retained original line: 2,243 EA × $272.99 = $612,316.57; separate $3,500 first-article test; $615,816.57 ordered total | Current order, not verified payment. Production due 10 April 2028. |
| `SPETA618P1329`, 12 July 2018 | **New primary API record:** DLA Oklahoma City → Freedom Military Supply and Service Company, UEI `PXBXKS1W38L3` | Official cumulative obligation $6,422. Secondary indexed NSN row reports 38 at $169; multiplication equals $6,422 | No original primary NSN/quantity/unit-price/condition/terms acquired. Actual outlay is null, not zero. |
| `SPETA618P0906`, 11 April 2018 | **New primary API record:** same DLA office → same Freedom recipient | Official cumulative obligation $900. Secondary indexed NSN row reports 3 at $300; multiplication equals $900 | Same limitations; an eight-year-old small quantity is not a contemporary high-volume comparator. |

Official API sources: [2018 July award](https://api.usaspending.gov/api/v2/awards/CONT_AWD_SPETA618P1329_9700_-NONE-_-NONE-/) and [2018 April award](https://api.usaspending.gov/api/v2/awards/CONT_AWD_SPETA618P0906_9700_-NONE-_-NONE-/). Selected public fields and exact response/selection hashes are retained in [acquisition](acquisition/api-manifest.json). The descriptions identify externally relieved bolts and PSC 5306; these selected API fields do not identify the exact NSN or purchased quantity.

The secondary [Freedom catalogue pointer](https://sam.directory/contractors/freedom-military-supply-and-service-company-pxbxks1w38l3) associates both historical rows with NSN `5306004457358` and CAGE `7QDA7`. This was read through search-index text. Its unit prices and CAGE are not promoted to primary-verified facts. Neither amount reconciliation nor matching a contractor name authenticates the missing line. No price-premium percentage, supplier margin, cash loss or savings amount is calculated.

The observed secondary prices are both below and above the current $272.99 production price. Retaining both prevents selecting only the low value. Quantity, eight years of time, item condition, qualification, delivery, certification and test obligations remain material unresolved differences. The catalogue's generic warning that surplus awards can involve used material does **not** establish that either specific 2018 order was surplus.

## Who is supposed to supply whom

The retained July 2026 original order expressly states that dealer Don will supply part `39-8820-501` from **SPS Technologies LLC, CAGE 27624**. This is a contractual intended-source relationship, not an invoice, bank transfer or accepted delivery.

Reinspection of original pages 3–4 shows eight listed approved source CAGEs for the same part:

| Contract-listed source | CAGE |
|---|---|
| Howmet Global Fastening Systems Inc | `06950` |
| Huck International, Inc | `17446` |
| SPS Technologies LLC | `27624` |
| SPS Technologies, LLC | `56878` |
| The Boeing Company | `81205` |
| The Boeing Company | `82918` |
| Aerospace Manufacturing Corporation | `0E0Z8` |
| Huck International, Inc. | `0HDW7` |

Consequently, Howmet's appearance on page 3 and SPS's appearance in the dealer clause are not a supplier-identity contradiction: the list continues onto page 4 and includes SPS 27624. Eight approved source identifiers do not establish eight bidders, independent corporate owners, eight available offers, or actual sources used. The two SPS identifiers are not interchangeable merely because the company names are similar.

The 2018 primary API records report Freedom itself as parent and one offer for each order. Neither field establishes beneficial ownership, actual bid independence, the historical upstream supplier or personal benefit. The previously retained SPS/Berkshire reported-parent observation is not newly verified by this pass and is not used as evidence of a price arrangement.

[Original page 2](../../federal-price-pilot-2026-10-30/selected/dla-award-page2.txt) · [original page 3](../../federal-price-pilot-2026-10-30/selected/dla-award-page3.txt) · [original page 4](../../federal-price-pilot-2026-10-30/selected/dla-award-page4.txt). This is local reuse of the earlier capture, preserving its original acquisition date.

## Other paths tested

- A public secondary pointer exposed older exact-NSN RFQ `SPE4A625T41QH`, reporting 743 production units and a separate test line. Original RFQ records for that identifier and `SPE4A626Q0688` returned **“No Public RFQs are on file for this search criteria.”** Date/identifier-derived PDF paths returned **“File was not found.”** No RFQ purchase-history table was acquired.
- The official SAM index supports the current solicitation identifier and 2,243-unit proposed requirement. Direct SAM opens supplied only an application shell. Indexed text is not represented as an archived original document.
- NSNLookup indexed history exposed `SPE4A623F244T` and `SPE4A623F212Y` from June 2023, but prices were unavailable. The duplicated F244T row is not counted as a second order. Exact USAspending search POSTs returned HTTP 503, while the later two 2018 award-detail GETs succeeded. Search failure does not establish absent awards.
- DIBBS award-record endpoints for both 2018 orders returned **“No Awards are on file for this search criteria.”** The successful primary API records demonstrate why that endpoint result must not be interpreted as historical nonexistence or concealment.
- HigherGov's secondary “standard unit price” label showed $139.19 in indexed text and $175.35 in the opened page. Neither is an acquired purchase line, and differing capture versions/meaning are unresolved. Both are excluded as benchmarks.
- Previously seen AeroBase and AEHI pointers still supplied no newly acquired independent price. Quote forms were not submitted.

All derived URLs are identified as such in acquisition manifests. A guessed archive path is not described as an attached source link. Full HTML bodies stayed outside the public repository; only selected endpoint messages and hashes were retained.

## Decision and exact continuation

This lead now has a more concrete historical buyer trail but remains **blocked for a justified price comparison**. The most discriminating next records are:

1. Original CLINs for `SPETA618P1329` and `SPETA618P0906`, identifying NSN, quantity, condition, source, delivery and testing/quality terms.
2. An accessible exact-NSN historical RFQ or original order with complete price and term information, preferably closer to 2026.
3. Actual quotations and price-reasonableness/selection records for `SPE4A626Q0688`.
4. The dealer's actual supplier invoice and credits, followed by accepted-delivery and government-payment evidence when available.

An incompatible condition/specification or properly supported contractual difference can close a proposed comparison. No supplier cost, undisclosed benefit, loss, wrongdoing or novel fraud is established. A legitimate dealer arrangement alone neither proves fair pricing nor establishes misconduct.

This worker executed **12 search queries and 23 declared read operations**: seven web open/click operations plus sixteen direct opener operations. Those are not a complete HTTP-hop count; redirects and search-tool internals are not enumerated. Four Decimal arithmetic checks passed. No contact, paid access, authenticated account, model API bridge or background monitoring was used. See [query log](query-log.json), [observations](observations.json), [source registry](sources.json), [prior inputs](prior-inputs.json) and [validation](VALIDATION.json). Independent acceptance is recorded separately by the reviewer.
