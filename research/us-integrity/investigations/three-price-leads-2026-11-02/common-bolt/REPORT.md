# Common-bolt buyer, price and company follow-up

Observed 2 November 2026, using retained baseline `66e42c07a72eda7b5b8a1cca322540cff4411610`. Target: NSN **5306016864912**. This lane investigated other purchases, the actual award recipients, their publicly described business relationships and a recipient's own catalogue.

**New evidence adds a corporate-acquisition chain and a seller-specific catalogue price; it does not add an authenticated government price line or qualify a benchmark.** Field Fastener's own announcement says it acquired Cascade Nut & Bolt before Cascade's March 2025 award. Suburban Bolt's own current catalogue advertises a superficially similar item at $0.49480 each, but its plain finish differs from the zinc-yellow provisional commercial description, and its exact NSN equivalence is unknown. The comparison is rejected as a qualified benchmark.

## What the government previously ordered from whom

These are the **same seven distinct history rows acquired on 30 October**, reanalysed for the user's buyer/supplier question. They are not seven new acquisitions. The original [DLA RFQ](https://dibbs2.bsm.dla.mil/Downloads/RFQ/9/SPE4A626U3619.PDF), pages 7–8, supplies the printed quantities and unit costs. Prior exact official USAspending joins supply the recipient, awarding office and cumulative obligations. Every row's multiplication agrees with that retained obligation. Neither source establishes cash paid.

| Signed date | Award | Recipient / CAGE | History quantity | Printed unit cost, USD | Quantity × cost, USD |
|---|---|---|---:|---:|---:|
| 2024-12-04 | SPE4A625V4508 | Karen Carlisle / 8A1E8 | 536 | 1.92 | 1,029.12 |
| 2025-03-24 | SPE4A625PK654 | Cascade Nut & Bolt / 51Y73 | 240 | 1.44 | 345.60 |
| 2025-04-30 | SPE4A625V208Q | Butt Fareed Ahmad / 6ZF42 | 472 | 1.17 | 552.24 |
| 2025-05-16 | SPE4A625V252D | Karen Carlisle / 8A1E8 | 665 | 1.10 | 731.50 |
| 2025-06-16 | SPE4A625V346U | Suburban Bolt & Supply / 7W108 | 448 | 1.05 | 470.40 |
| 2025-11-14 | SPE4A626P5931 | Dialogic Corp / 0NFB8 | 706 | 1.00 | 706.00 |
| 2026-05-26 | SPE4A626V138W | Butt Fareed Ahmad / 6ZF42 | 1,212 | 0.93 | 1,127.16 |

The retained original current order **SPE4A627F0588**, dated 19 October 2026, is **906 EA at $0.91 = $824.46 ordered**, under parent SPE4A626D61WS, with recipient CAGE 8A1E8. Its ordered unit is authenticated by the original instrument. Historical unit-of-issue, packaging, revision and complete terms remain unverified; the historical table therefore labels quantities and costs as printed rather than silently assigning EA to them.

All seven retained historical award joins identify **DLA Aviation** as the awarding office. They show different suppliers to that office, not different government buyers. No additional agency's exact-item paid price or private customer's invoice was acquired in this lane. Secondary listings sometimes split SPE4A625V208Q into 164 + 276 + 32 = 472; these are not three independent awards.

The nominal history ranges from $0.93 to $1.92. The current $0.91 is approximately 2.15% below the latest printed $0.93. Those descriptions are arithmetic, not adjusted price estimates. Unequal quantities, dates and unverified historical terms prevent a defensible excessive-price calculation. A lower current price also does not by itself rule out persistent excessive margin. The seven printed-quantity products total $4,962.02, which is not a loss estimate or cash total.

## New corporate relationship: Cascade → Field → historical Derry statement

[Field's issuer announcement](https://www.fieldfastener.com/blog/field-acquires-cascade-nut-and-bolt-inc) is dated **1 September 2024** and reports acquisition of Cascade Nut and Bolt in Salem, Oregon. The same page states that Derry Enterprises acquired Field in 1990. The acquired name and location correspond to the previously identified award recipient, CAGE 51Y73 / UEI US4BABY42KV8; the announcement does not itself print those identifiers.

This adds a **source-reported corporate relationship** predating Cascade's 24 March 2025 award. It illustrates why the earlier USAspending profile showing the recipient as its own reporting parent was not sufficient beneficial-ownership evidence. The corporate announcement does not provide the acquisition structure, closing instrument, consideration, current ownership percentages, source of this bolt lot or onward government-money transfers. Cascade's linked company domain currently redirects to Field's site, a supporting web-presence observation rather than legal-title evidence.

No ownership or supply relationship between Field and the other four history recipients was established by this search. An acquisition itself is not a procurement anomaly.

## New seller-specific price, with a concrete exclusion

Following links from Suburban Bolt's own site reached its [Grade 8 catalogue](https://shop.suburbanbolt.com/category/psearch/18?webdesc=grade-8). SKU **A0060240048** is described as a steel Grade 8, 3/8-24 × 3/4-inch hex-head cap screw with **plain finish**, advertised at **$0.49480 / EA**. The public HTML independently retained outside the repository agrees with the web extraction. [Selected fields](selected/suburban-product.json) retain the original capture digest and the precise item identifier.

This is a current advertised price from a company that appears in the retained government history. It is not the amount another customer paid, the company's purchase cost or proof that the government's NSN is that product. It is excluded from qualified comparisons because:

- Its plain finish differs from the zinc-yellow provisional retailer description already researched; authoritative government technical equivalence remains unverified.
- It was observed in November 2026, after the June 2025 Suburban award and October 2026 current order.
- Available quantity, applicable pricing tiers, certifications, packaging, freight and accepted government terms are not established.

The embedded catalogue field `iitm_mfg` says `ZORO`; this is retained as an **unresolved catalogue label**, not an authenticated manufacturer or supply transaction. Embedded availability fields are zero, while their inventory scope and semantics are unknown. No fulfillable stock quantity is claimed. Generic cart/wishlist success text appears in the page template; no cart, order, quote or account action was performed.

Suburban's [current capabilities statement](https://www.suburbanbolt.com/hubfs/Website/Defense/Suburban%20Bolt%20Capabilities%20Statement%2010-15-2026.pdf) prints CAGE 7W108 and UEI JE5NG1MWNU77, agreeing with the retained official identity crosswalk. Its filename contains 15 October 2026; that is not independently verified as publication date. The statement and [defence page](https://www.suburbanbolt.com/military-fasteners) describe distribution, sourcing documentation and inventory services. These are company claims about services, not evidence that a particular service or upstream manufacturer supplied the target order.

A seller-hosted [DLA letter](https://www.suburbanbolt.com/images/pdf/Approval%20-%20ReApp%20Suburban%20Bolt%20and%20Supply%207W108.pdf), dated 26 July 2022, describes a three-year Class 2 threaded-fastener distributor qualification, contingent on continuing compliance, with stated expiry 26 July 2025. The June 2025 award falls within that stated interval. The web tool exposed historical PDF text; a separate direct GET returned 404, so no new original PDF was acquired. The letter cannot establish current qualification, a current lapse, this order's eligibility requirements or lot origin.

## Original-document routes and coverage

Four exact historical solicitation identifiers were taken from the retained official award records and tried at the previously observed DIBBS RFQ archive convention. These were explicitly **derived candidate paths**, not claimed observed attachments. Eight opener operations produced one timeout and three file-not-found HTML responses; no original historical RFQ was acquired. [RFQ acquisition receipt](rfq-acquisition.json). These outcomes do not establish missing awards, concealed documents or payment irregularities.

This lane used **12 search queries**, **12 web document opens/clicks**, **one in-document find**, and **11 urllib opener operations**. The resulting 24 declared read operations mix types and are not a complete HTTP request count; redirect hops are not separately counted. Of three company-body GETs, Field's release and the catalogue were acquired, while the old qualification PDF returned 404. [Company acquisition receipt](company-acquisition.json). Full HTML remains outside the public repo; only selected fields and locators are published.

The exact next useful material remains an authoritative NSN technical record plus original dated historical order/quote terms and actual bid/evaluation evidence. Public advertisements and company descriptions alone cannot resolve an excessive-price, procurement-influence, buyer-benefit or cash-loss question. [Structured observations](observations.json), [sources](sources.json), [query log](query-log.json) and [prior input pins](prior-inputs.json) preserve this boundary.
