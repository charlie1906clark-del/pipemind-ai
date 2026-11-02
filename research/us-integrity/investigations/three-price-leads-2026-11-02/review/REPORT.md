# Independent review of the three price leads

Reviewed 2 November 2026 against baseline `66e42c07a72eda7b5b8a1cca322540cff4411610`. Reviewer: separate native agent `/root/nov2_price_review`. This is an independent source check within the research team, not an external audit or legal determination.

**Accept the four frozen evidence packets with the boundaries below.** The strongest new pricing observation is three matching accessory SKUs in two municipal Stryker quotations. Each Fairview quoted unit price is exactly **7/6** of Cedar Lake's: **16.6667% higher using Cedar as the denominator**. This is not the user's illustrative 12% rate. There are **three same-SKU quotation pairs, zero fully qualified paid-price comparators, zero established improper benefits, and no established fraud or loss**. The three federal leads were chosen for identifiable records and testability; the work does not establish that they are the three most likely fraud cases across government.

## What changed, and what did not

| Lane | New evidence accepted in this session | Retained or unresolved evidence | Review disposition |
|---|---|---|---|
| Medical and related municipal quotations | Two additional official award records; two government-hosted seller quotations with three exact accessory-SKU overlaps; manufacturer's accessory identities | NIH target award is a refreshed copy of the prior selection. Original target and peer CLINs, net invoices and payment records remain missing. Municipal orders are not joined to the NIH target. | Best next pricing inquiry: identify the actual price schedules, package discounts and accepted net invoices. No federal unit-price inference. |
| Common bolt, NSN 5306016864912 | Field's announcement of acquiring Cascade; supplier identity/qualification context; an advertised Suburban plain-finish bolt price | Seven government historical rows and the current $0.91 order line were already held. No new historical original award lines or qualified technical bridge were acquired. | Corporate and retail observations accepted within their scope. Current retail offer excluded as a qualified comparator. |
| Specialty bolt, NSN 5306004457358 | Two official 2018 award summaries to Freedom Military Supply and Service Company, independently retrieved by this reviewer | The $169 and $300 historical unit figures are secondary pointers. Their products match aggregate obligations but primary records do not verify exact NSN, quantity, unit price or terms. Current July 2026 order and eight approved-source CAGEs are reused. | Useful routes to original records, not qualified overpricing benchmarks or a demonstrated payment chain. |

## Municipal quote pattern: source and arithmetic confirmed

The [Fairview Park official agenda](https://www.fairviewparkohio.gov/AgendaCenter/ViewFile/ArchivedAgenda/_05192025-318) includes quote **11063850**, dated **7 March 2025**, for Fairview Park Fire Department, Ohio. I re-read the official parsed source and visually inspected the retained original PDF's physical pages 104–105. I checked the PDF's recorded SHA-256 against the original retained by the producer. Its remittance entity is **Stryker Sales, LLC**. The packet contains a proposed ordinance with blank adoption fields; the quote itself does not prove acceptance or payment.

The [Cedar Lake official accessible packet](https://cedarlakein.gov/Documents/Agenda_Minutes/Town_Council/2026/2026-04-21_Town_Council_Packet.html) includes quote **11244904**, dated **16 April 2026**, for Cedar Lake Fire Department, Indiana. I independently read this municipal HTML conversion, including its quoted prices and conditional terms. The underlying Cedar PDF was not independently acquired or checked. The seller brand is Stryker; this review does not resolve a distinct Cedar legal remittance entity from the selected HTML.

| Printed accessory SKU | Fairview quantity × quoted unit USD | Cedar quantity × quoted unit USD | Exact Fairview/Cedar unit ratio |
|---|---:|---:|---:|
| 11335-000001, battery | 2 × 700.00 = 1,400.00 | 3 × 600.00 = 1,800.00 | 7/6 |
| 11140-000102, charger | 1 × 2,100.00 = 2,100.00 | 2 × 1,800.00 = 3,600.00 | 7/6 |
| 11140-000131, power cord | 1 × 75.60 = 75.60 | 2 × 64.80 = 129.60 | 7/6 |

The [manufacturer's accessory guide](https://www.stryker.com/content/dam/stryker/ems/resources/accessory-catalogs/LIFEPAK%2035%20Accessory%20Catalogue.pdf), physical page 2, independently corroborates these identities and states that the charger excludes the cord. Its footer is December 2025; it is identity corroboration, not a March 2025 historical price source.

The exact higher-price percentage is `100 × (7/6 − 1) = 50/3%`. Reversing the denominator gives Cedar **100/7%**, or 14.2857%, lower. These are three lines within one two-quote comparison, not three independent repeated purchasing events. The pair denominator is the displayed Cedar equipment summary and Fairview table; a larger unabridged quote could contain additional lines.

The dates differ by **405 days**. Fairview explicitly applies a **2025 pricing schedule**; Cedar is a later **EMS+ finance package** with mixed equipment, services and credits. The selected quantities differ. Ordinary schedule changes, negotiated package discounts, financing and allocations among equipment, service and trade-in lines are plausible explanations. The actual accessory discount schedule has not been acquired, so none is asserted as the proven explanation.

The main devices have different printed SKUs: **70335-000042** at Fairview and **70335-000043** at Cedar. Exclude them from an exact-item comparison. Fairview's fourteen equipment extensions total **$99,407.20**; adding the positive **$2,100.00** data/modem line, subtracting **$7,000.00** trade-in credit, and adding **$745.55** freight reconciles **$95,252.75**. Treating the modem amount as another discount would be wrong. Cedar's **$436,071.64** is a mixed package, not a device-only price denominator. Its separate earlier financing proposal must not be merged with the April quote.

**Reopen on:** the accepted orders and net invoices for those two exact quote numbers, the applicable 2025/2026 schedules, discount authority, and bundle allocation rules. Close or narrow an overcharge hypothesis if authorized scope or discount differences explain it. Without these records, retain a neutral quote-price variation, not a supplier markup, payment discrepancy, loss or kickback allegation.

## Federal medical buyer and seller paths

The new official award records provide real buyer and recipient links:

| Official award | Signed date | Buyer office and recipient | Reported obligation USD |
|---|---|---|---:|
| 75N98026F00268, retained target refreshed | 27 July 2026 | NIH OLAO, funded by NIH Clinical Center → TrillaMed LLC, UEI GW9FLBWB5625 | 1,928,503.77 |
| 75N98026F00301, new peer | 14 August 2026 | NIH OLAO, funded by NIH Clinical Center → Stryker Sales, LLC, UEI UJPNLN1M18B3 | 121,009.40 |
| 36C25926P0313, new peer | 13 March 2026 | VA Network Contract Office 19, funded by 554-Denver → TrillaMed LLC | 78,133.29 |

I independently fetched both new peers from the public USAspending API. Dates, recipient identifiers, descriptions, obligation values and offices agree with the producer's selected records. The August NIH order starts performance on **17 August**, distinct from its signed date. Its parent award is **36F79721D0021**, and the source reports Stryker Corporation, UEI **LUKNHKAUQG65**, as recipient parent. These are award and reported corporate relationships, not proof of beneficial ownership or a bank transfer.

All three selected award records have unknown outlay values. An obligation is not demonstrated paid cash. Original awarded quantities and unit prices remain null. Do not divide $1,928,503.77 by a secondary sources-sought count of 49, $121,009.40 by a possible notice count of two, or $78,133.29 by a secondary count of three. Requirements can change, and accessories, testing, training, services and trade-in allocations change the scope.

The VA award's official solicitation identifier **36C25926Q0258** is a real identifier join. It does not authenticate the secondary site's requirement contents as awarded. The two possible NIH notices have no verified joins to their respective orders. Literal part numbers with different zero padding remain unresolved; they were not normalized into an exact product match.

I read the official GSA-hosted TrillaMed schedule view for **36F79720D0041**, updated **15 May 2026**, modification **25**. An early producer description that treated it as only terms was corrected: product-price rows are visible after the terms. No matching defibrillator line price was acquired from the retrievable view. Four no-match text searches do not establish absence from the complete underlying catalog. The direct URL retrieval failed while an existing parsed source view remained readable. A general issuer statement naming Stryker as an OEM partner is not the NIH order's supplier invoice. The schedule's quantity-discount field does not by itself establish what negotiated discounts were available on a particular order.

**Reopen on:** exact target CLINs and awarded quote **RFQ1821947**, original VA and direct-Stryker order lines, effective exact-model FSS rows, and net invoice/credit records. If the municipal SKUs are absent from the NIH order, do not use the municipal accessory comparison against it. If product configuration, service terms or pricing rules explain differences, close that difference as an adverse lead while retaining the sourced record.

## Common bolt: useful company context, no newly qualified price

The retained RFQ history has **seven distinct awards**, all joined to **DLA Aviation**, not seven different agencies. Their printed quantities sum to **4,279** and their quantity-times-price products sum to **$4,962.02**, matching prior official aggregate obligations. Historical unit of issue, packs and complete price-affecting terms remain unverified. The history table does not explicitly print currency; USD is corroborated through the matched official obligations. Splitting one award into deliveries must not create new comparator awards.

The current original **SPE4A627F0588**, dated **19 October 2026**, states **906 EA × $0.91 = $824.46 ordered**, under parent **SPE4A626D61WS**, to CAGE **8A1E8**. This record was already held. It is not a new cash trace. The nominal range of old printed costs is descriptive; varying date, quantity and terms do not establish a wrongful premium.

I independently read [Field's acquisition announcement](https://www.fieldfastener.com/blog/field-acquires-cascade-nut-and-bolt-inc). The **1 September 2024 announcement date** supports an issuer-reported acquisition of Cascade Nut and Bolt in Salem, Oregon. Its company-history text also reports Derry Enterprises acquiring Field in 1990. The release does not provide the acquisition closing instrument, consideration, ownership percentages, current beneficial owners, or a source for a specific government bolt lot. The link to the retained Cascade CAGE/UEI rests on matching company name and location, not identifiers printed in the release.

The new Suburban offer, **A0060240048 at $0.49480/EA**, is a current advertisement for a **plain-finish** Grade 8 bolt. It is excluded: finish differs from the provisional commercial description, the authoritative NSN bridge is missing, and pack, quantity tier, dates, certification and terms are not matched. The embedded `ZORO` label does not identify an actual manufacturer or supply transaction. A historical supplier-hosted DLA qualification letter was consulted through a source view; a separate direct request returned 404. Its stated expiration is not proof of a current qualification lapse.

**Reopen on:** the authoritative NSN technical package and original dated historical CLINs, quotes and evaluation records. Close the current plain-finish retail comparison as a qualified benchmark unless exact technical and transactional equivalence can be established. No public company identity or acquisition fact here supports a named adverse allegation.

## Specialty bolt: award-level confirmation is not line-level confirmation

Independent API retrieval confirms **DLA Oklahoma City → Freedom Military Supply and Service Company**, UEI **PXBXKS1W38L3**, for **SPETA618P1329**, signed **12 July 2018**, obligation **$6,422**, and **SPETA618P0906**, signed **11 April 2018**, obligation **$900**. Both have unknown outlays. The secondary rows' **38 × $169 = $6,422** and **3 × $300 = $900** reconcile arithmetically. This is consistency, not primary proof of NSN, quantity, condition, manufacturer, unit price or contract terms. Retaining both the lower and higher historical nominal figure avoids selecting only the low observation.

The retained July 2026 original **SPE4A626PW775** orders **2,243 EA × $272.99 = $612,316.57**, plus **$3,500** for first-article testing, total **$615,816.57 ordered**. First-article and production due dates are **13 August 2027** and **10 April 2028**. A 2018 small-quantity secondary pointer cannot establish a comparable price against that scope and timing.

The current contractual path is **DLA Aviation → Don Industrial Group LLC, CAGE 745V4 → intended SPS Technologies source, CAGE 27624**. This means contract-designated source, not verified delivery or payment. The eight approved-source CAGE entries are not eight bidders, eight independent owners, or eight available competing offers. They include repeated company families. The upstream supplier for the two historical Freedom awards remains unknown.

**Reopen on:** original 2018 lines and terms, the current supplier quotes and price-reasonableness record, and actual source invoices/credits if available. Without those records, retain two verified historical awards and their unverified line pointers; do not calculate a loss or accuse any supplier or buyer.

## Verification, corrections and boundaries

The reviewer independently received four original API response bodies, hashed them in memory and retained selected projections; full API response bodies were not archived. The local original Fairview PDF was acquired by the producer and independently inspected by the reviewer. Cedar was checked through the municipality's accessible HTML. This is distinct from simply comparing two agent summaries.

The reviewer ledger records **zero search queries, seven web opens, five direct API attempts, six in-document finds, and two local quote-page image inspections**. Four API attempts succeeded; one failed because the reviewer initially used the HHS top-tier code instead of the observed NIH subtier code. The corrected URL succeeded, and the failed attempt remains logged. These operation counters are not actual HTTP-hop totals and should not be summed as such. Missing or inaccessible public records are not evidence that records, bidders or transactions do not exist.

Reviewer feedback before freeze also required explicit secondary provenance on all three medical requirement pointers and explicit currency limitations on the common-bolt history. The final packets contain those corrections. No unresolved source error justifies blocking their scoped observations. No named adverse claim is approved by this review.

`verify_case.py` checks four producer manifests, **48 producer artifact pins** and **27 declared prior-input pins**, the actual history-source joins, four independently acquired API projections, exact decimal amounts, and municipal fractions and dates. The 27 prior pins include overlapping dependencies; they are not 27 independent sources. The script reports five grouped case checks, not an inflated unit-test count. It does not assess whether a price is commercially reasonable or establish paid cash, intent, deception or benefit.

The coordinator's frozen aggregate `REPORT.md`, `SELECTION.json` and `RUN-LEDGER.md` were also inspected. Their prioritization, three quote-pair count, zero qualified excessive-price comparators, and distinction between 47 producer/coordinator searches and separate reviewer operations are accepted. No material overstatement requiring correction was found.

`review.json` pins the exact accepted packets, aggregate files, prior inputs and reviewer artifacts. Its own bytes and future graph outputs are excluded to avoid circular hashes. The captured `verification.json` is the pre-receipt verification run; the script can then check the receipt's pins without rewriting it. This review does not approve later edits or unreviewed graph claims. No contact, login, quote request, complaint or external referral was made by the reviewer.
