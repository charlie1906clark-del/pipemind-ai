# Public buyer quotations: three repeated accessory price differences

Observed 2 November 2026. This is a municipal-government comparison supporting the medical research lane. It is not evidence that these accessories were ordered on the NIH target contract or that either municipality paid the quoted amounts.

Two government-hosted Stryker quotations contain three identical printed accessory part numbers. Fairview Park's 7 March 2025 quote 11063850 is exactly **7/6** of Cedar Lake's 16 April 2026 quote 11244904 on each selected unit price: **16.6667% higher using Cedar as denominator**, or Cedar **14.2857% lower using Fairview as denominator**. This is an observed quotation pattern, not a demonstrated supplier markup, overcharge, recurring paid arrangement or buyer benefit.

| Exact printed part | Item | Fairview quoted quantity | Fairview unit USD | Cedar quoted quantity | Cedar unit USD |
|---|---|---:|---:|---:|---:|
| 11335-000001 | LIFEPAK FLEX battery | 2 | 700.00 | 3 | 600.00 |
| 11140-000102 | LIFEPAK FLEX charger | 1 | 2,100.00 | 2 | 1,800.00 |
| 11140-000131 | Hospital-grade North America power cord | 1 | 75.60 | 2 | 64.80 |

Stryker's own accessories guide corroborates the three catalogue identities and says the charger excludes the power cord. The selected pairs are all the exact accessory-SKU overlaps between the displayed Cedar equipment summary and the Fairview equipment table, rather than three independent recurring purchasing events. A larger unabridged Cedar quote could expose other lines; that denominator is not claimed complete.

## What explains or could explain the difference

- Fairview expressly references a 2025 pricing schedule. Cedar is a later EMS+ finance package with equipment, ProCare, data and trade-in allocations. An ordinary schedule or negotiated package discount is a concrete alternative; the actual accessory discount schedules were not acquired.
- The quotes are 405 days apart and involve different quantities and overall bundles. The quoted expiry fields coexist with a separate 30-day-price statement. Neither is a currently executable offer established by this research.
- The main defibrillator models differ: Fairview 70335-000042 at 45,232.00, Cedar 70335-000043 at 44,620.00. Those base devices are excluded from an exact-item comparison.
- Fairview's 95,252.75 total includes accessories, a separate positive 2,100.00 modem line, negative 7,000.00 trade-in credit and 745.55 freight. Cedar's 436,071.64 total covers mixed EMS equipment/services. Neither total divided by device count is a device unit price.
- Neither source proves signed acceptance, delivery or cash payment. The Fairview agenda contains a proposed ordinance with blank adoption fields. No inferred transfer or benefit is added.

The next useful records are accepted orders/net invoices for these exact quote numbers and the applicable 2025/2026 discount/package schedules. Reopen the comparison on those records; narrow or close it if they explain the spread. The NIH order needs its own exact CLINs before any municipal comparator can be used against it.

## Sources and actual acquisition

[Fairview official agenda](https://www.fairviewparkohio.gov/AgendaCenter/ViewFile/ArchivedAgenda/_05192025-318), physical PDF pages 104–105, was downloaded and visually inspected. The full 183-page PDF is retained outside the public repository because it contains unrelated records and contact/account fields. Its digest is recorded in [acquisition.json](acquisition.json). Only the [cropped equipment table](selected/fairview-quote-accessory-table.png) is published here.

[Cedar Lake official accessible packet](https://cedarlakein.gov/Documents/Agenda_Minutes/Town_Council/2026/2026-04-21_Town_Council_Packet.html) was downloaded. It describes itself as an accessible conversion of a PDF. The underlying PDF was not acquired; the [three selected table rows](selected/cedar-accessory-rows.txt) bind the HTML-derived evidence actually checked.

[Manufacturer accessory guide](https://www.stryker.com/content/dam/stryker/ems/resources/accessory-catalogs/LIFEPAK%2035%20Accessory%20Catalogue.pdf) supplies identity corroboration, not prices. The manufacturer battery storefront asks for login to see price details; public embedded current metadata was not treated as a historical or executable quote.

The scoped ledger records 7 search queries, 7 web opens, 4 in-document finds and 2 successful direct GET attempts. These counters are not summed as actual HTTP requests; redirects were not separately instrumented. No login, contact, quote request, purchase or form submission occurred. An initial local extraction import failed because bs4 was unavailable; the successful extraction uses the standard library. See [sources.json](sources.json), [observations.json](observations.json) and [query-log.json](query-log.json).
