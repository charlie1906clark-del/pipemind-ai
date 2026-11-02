# NIH defibrillator order and newly traced government buyers

Observed 2 November 2026. Baseline: `66e42c07a72eda7b5b8a1cca322540cff4411610`.

This pass adds two original USAspending award captures showing another NIH purchase directly from Stryker Sales and a VA purchase from TrillaMed. It also identifies specific candidate requirement records and obtains an accessible indexed view of TrillaMed's schedule. These are useful comparison paths, but **no original target or peer order line prices were acquired**. No qualified price mismatch, actual supplier cost, cash loss or buyer benefit is established.

## Three actual award records

| Buyer / office | Reported recipient | Award | Signed | Reported obligation |
|---|---|---|---|---:|
| NIH OLAO; NIH Clinical Center funding | TrillaMed LLC, UEI `GW9FLBWB5625` | `75N98026F00268` | 27 July 2026 | $1,928,503.77 |
| NIH OLAO; NIH Clinical Center funding | Stryker Sales, LLC, UEI `UJPNLN1M18B3` | `75N98026F00301` | 14 August 2026 | $121,009.40 |
| VA Network Contract Office 19 | TrillaMed LLC, UEI `GW9FLBWB5625` | `36C25926P0313` | 13 March 2026 | $78,133.29 |

Sources: [target API](https://api.usaspending.gov/api/v2/awards/CONT_AWD_75N98026F00268_7529_36F79720D0041_3600/), [Stryker API](https://api.usaspending.gov/api/v2/awards/CONT_AWD_75N98026F00301_7529_36F79721D0021_3600/), [VA API](https://api.usaspending.gov/api/v2/awards/CONT_AWD_36C25926P0313_3600_-NONE-_-NONE-/). Selected public fields, retrieval times, original-response digests and selected-artifact digests are retained in [award-capture/manifest.json](award-capture/manifest.json). Complete original response bodies were not archived.

All three figures are **award obligations**, not purchased unit prices or verified cash payments. All three acquired records have null total outlay. That does not prove no payment occurred. The target amount remains unchanged from the 30 October capture. The other two awards are newly captured comparison candidates, not new allegations.

The Stryker record's description explicitly identifies LIFEPAK 35 high-configuration defibrillators. Its performance starts on 17 August, distinct from the 14 August signature date. Some secondary listings use 17 August as the award date; the official fields are preserved separately. The API reports Stryker Corporation, UEI `LUKNHKAUQG65`, as parent. This is a source-reported parent relationship, not a verified ultimate beneficial-ownership analysis.

The VA record explicitly joins award `36C25926P0313` to solicitation `36C25926Q0258`. Its description identifies LIFEPAK defibrillators for RMR. The acquired target NIH record still identifies only generic defibrillators and solicitation `RFQ1821947`. The Stryker peer's solicitation identifier is null. Reported single-offer metadata does not establish a purchasing violation or bid independence.

## More precise requirement pointers, with the joins left open

Public secondary reproductions identify three records worth resolving:

| Pointer | What the public reproduction reports | What remains unverified |
|---|---|---|
| `NIH-OD-SS-26-005413`, June sources sought | 36 low-configuration units, literal part `70335000046`; 13 high-configuration units, `70335000035`; accessories, test equipment, training and trade-in/promotional terms | Authentic original notice/attachment and an explicit link to the July TrillaMed award |
| `36C25926Q0258`, VA RFQ | Three LIFEPAK 35 units plus adapters; literal parts `70335-00046` and `41335-000001` | Original RFQ attachment and awarded CLIN prices/configuration |
| `NOI-OD-26-007444`, July NIH notice of intent | Two high-configuration LIFEPAK 35 units intended for the Clinical Center PICU, proposed supplier Stryker Sales | Original notice and an explicit join to the August Stryker award |

These are **secondary-source pointers**, not independently authenticated primary requirements. Selected provenance is in [selected/web-observations.json](selected/web-observations.json). The NIH reproduction is [Govly](https://app.govly.com/public/opportunities/16672093); the VA pointer is [HigherGov](https://www.highergov.com/contract-opportunity/6515-36c25926q0258-request-for-quote-on-lifepak-36c25926q0258-k-c5ba1/); the NIH direct-supplier pointer is [CLEATUS](https://www.cleat.ai/government/contracts/notice-of-intent-to-sole-source-stryker-sales-llc-lifepak-35-defibrillators-high-configuration-21g2).

The observed original SAM links for the [June NIH notice](https://sam.gov/opp/30431a1d0a9c4ac8a24eb5a628410c04/view) and [VA RFQ](https://sam.gov/opp/5570d7c59686487e850cf42aac3c5ba1/view) returned application shells. Workspace-form opens also returned no readable notice. Candidate unauthenticated public-notice API routes returned 404 and supplied no evidence. No login, account, protected attachment access or circumvention was attempted.

The June sources-sought is explicitly market research. Its 49-device total is not the target award's established quantity. Dividing $1,928,503.77 by 49 would mix an unverified award join with a bundle containing other deliverables. Likewise, this pass does not divide the peer totals by two or three. Model, quantity, accessories, trade-ins, training and warranty all require original award-line evidence.

The literal part strings also have different zero padding between the NIH and VA reproductions. Removing punctuation alone does not make them identical. That discrepancy could be a transcription issue; exact identity remains unresolved.

## Supplier chain and schedule evidence

TrillaMed's [January 2026 capability statement](https://www.trillamed.com/wp-content/uploads/2026/01/Capability-Statement-TrillaMed-01212026.pdf) self-identifies it as a medical distributor, gives CAGE `56FN2` and the same UEI/FSS identifiers, and lists Stryker among its OEM partners. This supports a general reported business relationship. It does not show an actual upstream purchase, invoice, margin or transfer for the target NIH order.

An indexed web-rendered view of the [TrillaMed FSS price list](https://www.gsaadvantage.gov/ref_text/36F79720D0041/1124H2.3WSHBQ_36F79720D0041_TRILLAMEDFSSPRICELIST5152026.PDF) shows contract `36F79720D0041`, update 15 May 2026, modification 25, and the matching UEI. It includes terms and product/price rows. **No matched defibrillator price was acquired.** The tool's returned text had 300 reported lines; a LIFEPAK find returned no match in that representation, which does not certify absence from the complete catalogue. A direct attempt to acquire the original PDF returned 404.

The displayed schedule terms include Net 30 and a quantity-discount label of “None.” That label does not establish that an ordering agency could not negotiate a discount. The schedule's maximum-order field likewise does not by itself prove an unlawful order ceiling. No such compliance conclusion is made. A reviewer corrected an early preliminary description of the document as terms-only after locating its product rows; the final package preserves the narrower, correct scope.

## Disposition and next records

This pass establishes a better comparison map: NIH buys in this product category through TrillaMed and directly through Stryker; VA also buys LIFEPAK products through TrillaMed. These are reported award relationships, not observed cash-transfer chains. Distinct configuration, accessory and service scopes could explain very different totals. None of the totals is a qualified unit-price benchmark.

The next discriminating records are the signed target order and awarded quote `RFQ1821947`, then the exact peer award lines and their original requirement attachments. If an original record confirms a different model, service bundle or unrelated acquisition, close that proposed comparison. If lines match, compare contemporaneous quantities and terms, preserving credits and negative differences. Payment, actual upstream cost and any benefit require their own evidence.

The pass used **16 search queries and 24 read operations**, including four in-document finds, fourteen web opens/clicks and six direct GET attempts. Three direct GETs acquired official award records. The coordinator authorized four extra targeted queries after the peer paths emerged. These counts are not a complete redirect-level HTTP total. [Query ledger](query-log.json) retains unsuccessful routes and secondary-only findings. No outreach, quote request, purchase, tip or claim was submitted.
