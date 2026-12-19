# Binder and invoice survey: one extraction and reconciliation rule

Survey of every document held for the 45 countersigned live loans (67 financed policies), done on 2026-12-19 from local copies only. Per-loan detail is in `loans.csv` in this folder. No bank details, tax IDs or signatures are recorded.

## 1. Counts

| | |
|---|---|
| Loans | 45 (67 financed policies: 28 loans with 1 policy, 13 with 2, 3 with 3, 1 with 4) |
| Loans with Dropbox documents | 23 |
| Loans with no openable document (Supabase storage only, judged from db.json) | 22 |
| Documents read | 43 PDFs: 21 binders, policy decs or binding confirmations; 19 invoices; 3 credit memos. Two scans and one garbled text file were read from rendered page images |
| Binder documents carrying more than one financed policy | 1 known (BPF-2962810, three quota-share property policies on one binder, DB only). Every Dropbox binder carried exactly one financed policy, but two (BPF-2104022 Hamilton, BPF-7737063 Mesa) also list other policies in a schedule of underlying insurance |
| Package policies (one policy, several coverage lines on one document) | 8 (e.g. BPF-1404485, 2981982, 4187384, 5791507, 8862274) |
| Invoices covering more than one policy | 0. Every invoice seen covers one policy |
| Invoices itemized vs lumped | All 19 itemize premium apart from fees and taxes. 6 lump surplus lines tax and stamping fee into one line (QuoteWell); 2 regroup fees under labels that do not match the binder (QuoteWell "Broker fee" / "Other fees"). None lumps several policies |
| Credit memos | 3: two on cancelled prior policies netted into a new loan (BPF-5310503); one cancelling the financed policy itself (BPF-7410346) |
| Ops-entered invoices in DB | 5 loans (BPF-2981982, 3694578, 5310503, 7153264, 9854427) |

## 2. Document shapes seen

Binders and policy documents

1. One wholesaler binder per policy, fully itemized (premium, each fee, SL tax, stamping, total, MEP). Most common. BPF-1404485 (Amwins), 1786309 (RT), 3366368 (CRC), 5720574 (QuoteWell, four binders), 7664806 (RLA), 8425553 (XPT).
2. Carrier binder showing only premium and the carrier's own fee, taxes and broker fee "the responsibility of the broker". BPF-2090044 (Kinsale), BPF-2104022 (Hamilton). The rest of the cost is evidenced only by the wholesaler's confirmation or invoice.
3. Wholesaler binding confirmation alongside a carrier binder, with different figures and a different date. BPF-2090044 (B&R confirmation: broker fee 362 and 6/15; carrier binder 6/16).
4. Policy declarations page with premium per coverage part and nothing else. BPF-2981982 (Great American, property 3,552 + equipment breakdown 304), BPF-2104022 (SiriusPoint, 35,000 only).
5. Issued policy with a full premium and fee schedule on the dec. BPF-4187384 (Everspan), BPF-8793232 (Mt. Hawley / RenRe).
6. Scanned binder with a lumped "SL Tax/Stamping Fee" line. BPF-1740093 (Gemini), BPF-7737063 (Mesa).
7. One binder, several policies, fees (and probably taxes) stated once for all of them. BPF-2962810 (DB only): the extractor "allocated" a 1,000.00 fee pro rata across three insurers.
8. Binder that names other policies as underlying insurance. BPF-2104022 (Hamilton excess names the SiriusPoint primary), BPF-7737063 (Mesa excess names the financed Lloyd's GL and two unfinanced policies). These are references, not policies on the binder.
9. One policy, two insurers with shares. BPF-8793232 (Mt. Hawley 75%, RenRe Syndicate 1458 25%), BPF-2426316 (Lloyd's and Palms).

Invoices

10. Wholesaler invoice per policy, gross premium less commission, fees and taxes itemized with a tax calculation table. Amwins (BPF-1404485, 3694578 XS, 6106293 x2, 6873042), RSI (1740093, 7737063 x2), CRC (2981982, 3821363, 7153264), Brown & Riding (2090044).
11. Invoice per policy with SL tax and stamping lumped as "Surplus lines tax" and fees as "Broker fee" plus "Other fees". QuoteWell (BPF-3694578 GL, 4187384, 4211226, 5310503 x2, 9854427). The line label can be wrong: BPF-3694578's GL invoice is titled "Excess Liability".
12. Admitted-carrier invoice, premium only, no commission shown. BPF-2357168 (IGP).
13. Invoice carrying the retail agency's own fee as a line commissioned 100% back to the agency. BPF-7737063 CFC GL ("Producer Fee" 1,000).
14. Invoice net of a credit memo from a cancelled prior policy. BPF-5310503 (both policies).
15. A credit memo filed as the "invoice" that is really a cancellation of the financed policy. BPF-7410346.

Every invoice is gross of commission with commission shown as a deduction, except BPF-2357168 (no commission line). Commission appears as a percent of premium only (10%, 12%, 12.5%, 15%), never on fees or taxes, except the 100% commissioned producer fee.

## 3. How financed figures relate to the documents

- Exact matches are the norm. Where a binder or invoice is itemized, base premium, each fee and each tax matched the financed breakdown to the cent on every openable document except BPF-2090044 and BPF-8793232 (repriced) and the agency fee cases below.
- Agency fee is the biggest source of false differences. Financed totals include the retail agency's fee; wholesaler binders and invoices usually do not. BPF-2426316, 3880353, 4211226 (500), 4232738 GL (200), 5310503 (500 each) differ by exactly the labelled agency fee. In BPF-4232738 XS the 200 agency fee is an unlabelled fee line, and in BPF-9510040 it is hidden inside a "Broker Fee" of 550, so nothing in the data says it is the agency's. In BPF-7737063 the agency fee is on the invoice (producer fee), so there it must stay in.
- Fee labels are unreliable across documents. The same 250 is "Amwins Service Fee" on the invoice and "Policy Fee" in the financed breakdown (BPF-6106293, 6873042); the same 200 is "Carrier Fee" on the binder and "Provider Fee" on the invoice (BPF-7737063); QuoteWell regroups policy fee 275 + inspection 150 as "Broker fee 425" (BPF-4187384). Category sums always matched where amounts were right.
- Taxes: SL tax and stamping are sometimes one line (QuoteWell, Gemini and Mesa binders, RLA). Where a carrier document omits taxes, the financed tax equals Texas 4.85% + 0.04% of premium plus taxable fees to the cent (BPF-2104022: 765.29 and 1,770.18). Taxes move when a taxable fee changes (BPF-2090044: broker fee -30 moved taxes -1.47).
- Repriced after financing: BPF-2090044 (broker fee 392 to 362, financed 31.47 too high) and BPF-8793232 (premium 26,700 to 26,676 with taxes, financed 25.18 too high). Both are "total lower".
- Earned versus unearned classification in the financed breakdown is inconsistent: BPF-3694578 marks surplus lines taxes earned; BPF-2104022 SiriusPoint marks taxes earned and fees unearned; BPF-8793232 marks all fees unearned. Documents state "fees fully earned" far more often than they state anything about taxes. This split is not a reconciliation figure; it should be set by rule, not read.
- MEP: stated on most carrier and QuoteWell/CRC binders, absent on 9 documents (RT, RLA, XPT, Amwins, SiriusPoint dec, Great American dec and others). Mismatches: BPF-2104022 Hamilton 25% vs financed 24%; BPF-8793232 35% or $9,337, rising to 80% or $21,341 with 50+ days of wind-season cover, vs financed 25%. "Premium is 100% minimum and deposit" and "Minimum Term Premium 100%" (BPF-2090044, 2104022, 1740093, 5720574, 7737063) are audit terms, not minimum earned on cancellation, and must not be read as MEP 100%. Gemini states MEP as a dollar amount ($2,000 = 25% of 8,000).
- Dates: binder effective dates differ from financed on BPF-5720574 (all four, +3 days), 8996381 (+4), 3880353 (+13), 8425553 Century (-40). Wholesaler documents also disagree with the carrier binder: B&R confirmation one day early (BPF-2090044), Amwins invoices one day late (BPF-6106293), CRC invoice 21 days early (BPF-7153264), QuoteWell credit memo one day late (BPF-7410346).
- Carrier names: harmless variants ("Co" / "Company" / "Corporation" / "Inc.", "Ins Co", "Lloyd's of London (100%)" / "Lloyd's of London - Non-Admitted" / "Certain Underwriters at Lloyd's", "Gemini Insurance Co."). Real differences: Admiral financed but Newhall bound (BPF-3366368, both policies); "Hamilton Insurance DAC" financed but "Hamilton Select Insurance Inc" on the binder (BPF-2104022); "RLI" financed but Mt. Hawley 75% and RenRe Syndicate 1458 25% on the policy (BPF-8793232). MGA names (PIVIX, Preferred Concepts, WGA) appear beside the insurer and are not the carrier.
- Policy numbers: financed number blank, "TBD" or a quote number on 29 policies; the binder supplies it. Formatting varies: "MAC E789081 05 00" vs "MACE78908105", "AAM-05-0729-01" vs "AAM05072901", "12PRM160720-01" vs "12PRM16072001" (same document). CRC appends "(REN: prior number)".
- Credits: BPF-5310503's financed base premiums are the invoice premium minus the prior policy's credit memo net of commission (10,000 - 6,835.87 = 3,164.13; 5,450 - 1,358.82 = 4,091.18), while taxes and fees are the invoice's in full. Ops typed the GL net due as 3,675.94; the documents give 3,675.81.
- Today's binder reader misread totals as the premium on three policies (BPF-2090044, 2981982, 3694578 XS) and never ran on 16 financed policies. On BPF-2962810 it would merge three insurers' figures into one.

## 4. Proposed rule

### 4a. Extraction

Coverage documents (binder, binding confirmation, policy declarations, quote):

Per document:
- document kind (carrier binder, wholesaler binder or confirmation, policy declarations, quote, other), issuer, document date, named insured.
- document-level lines: any premium, fee, tax or total stated once for more than one policy, recorded once with the list of policies it covers. Never apportioned; an "allocated" figure is never produced.

Per policy on the document (one entry per policy the document binds or issues; a package with several coverage lines is one policy):
- policy number as printed, plus a normalized form (upper case, spaces, hyphens, dots and slashes removed; any "(REN: ...)" or "Renewal of" number kept separately as prior number).
- insurer or insurers, each with its share if shown; MGA or program administrator kept separately.
- coverage line(s); effective and expiration dates.
- base premium, and per coverage part if shown (summed into base).
- each fee line: label, amount, who charges it (carrier, wholesaler, agency or producer), earned flag only if stated.
- each tax line: label, amount, and a flag when SL tax and stamping are one line.
- minimum earned premium: percent and/or dollar amount, and a "conditional" flag with the text when it depends on dates or circumstances. Audit terms ("minimum and deposit", "minimum term premium") are recorded separately and never as MEP.
- stated total.
- role: "bound here" or "referenced" (schedule of underlying insurance, prior policy). Referenced policies are never matched.

Invoices and credit memos:

Per document: kind (invoice, credit memo, endorsement), issuer, number, date, bill-to, insured, transaction type (new, renewal, endorsement, cancellation), gross total, commission (rate and amount), net due.

Per line: the policy it belongs to (normalized number) or "document level" when it covers several, category (premium, carrier fee, wholesaler fee, agency or producer fee, surplus lines tax, stamping fee, combined tax, other), label, gross amount, commission on that line, net. A credit memo keeps its own policy number and negative amounts.

### 4b. Reconciliation

Inputs per financed policy: base premium, fee lines, tax lines, MEP, dates, carrier, policy number, and a typed agency fee amount (the retail agency's own fee). The typed agency fee is a prerequisite: today it is found only by label, and on BPF-4232738 and BPF-9510040 it cannot be found at all.

Expected amount on a third-party document = financed total minus the agency fee, plus the agency fee back if the document carries an agency or producer fee line (BPF-7737063).

Step 1, match. For each financed policy, take coverage documents and invoice lines in this order:
1. normalized policy number equal, when the financed number is usable (not blank, not "TBD"/"N/A", not a quote number);
2. otherwise the bound policy on a document of the same loan with the same coverage family and the closest base premium, accepted only if no other financed policy of that loan is as close. Dates are compared afterwards, never used to match (BPF-8425553 differs by 40 days and must still match).
A financed policy with no coverage document that binds it: hold "policy missing". The financed source document counts as the coverage document when it is itself a binder or issued policy with a usable number (BPF-5310503, 6336208, 7271910). A coverage document whose number differs from a usable financed number, or a match that is not unique: hold "needs review".

Step 2, compare amounts, at the finest level the document gives:
- base premium within $1.00;
- fees, excluding the agency fee, compared as a category sum within $0.01 (labels ignored, because they differ between documents for the same fee);
- taxes compared as a category sum within $0.01 (SL tax plus stamping);
- when the document gives only a total, that total must equal the expected amount to the cent;
- when a figure is stated once for several policies (document-level line, or an invoice total over several policies), compare it with the sum of the financed figures of exactly those policies; a difference holds all of them together;
- when the document is silent on a category, that category is confirmed by another document of the loan (binder or invoice). Surplus lines tax may instead be confirmed by computing the home state rate (Texas: 4.85% tax and 0.04% stamping on premium plus taxable fees, rounded to the cent). A category no document confirms: hold "needs review".
- direction: document higher than financed = "total higher"; lower = "total lower", with the amount and the categories that moved.

Step 3, compare the rest:
- carrier: compare sets of insurers after normalizing (case, punctuation, "the", Company/Co/Corporation/Corp/Inc/Ltd/Limited/Ins/Insurance; every Lloyd's form and syndicate share mapped to one Lloyd's entity, the syndicate number kept) and through the carriers table's alias list. MGA names are ignored. A different legal entity, even in the same group, is "carrier differs" (BPF-2104022 Hamilton, 3366368, 8793232).
- MEP: document MEP higher than financed = "MEP higher"; equal, lower or absent passes (absent is noted, not held). A dollar MEP is converted to a percent of base premium; a conditional MEP is judged at its highest value.
- dates: the effective date on the carrier's binder or policy governs and must equal financed exactly, else "dates differ". A wholesaler confirmation or invoice that differs from the carrier document by 3 days or less is noted only; by more than 3 days, "needs review" (BPF-7153264).
- policy number: when the financed number is blank or TBD, it is filled from the matched coverage document; not a hold.

Step 4, invoice-specific:
- an invoice is tied to financed policies by policy number, else through the binder match;
- a credit memo linked by ops to an invoice of the same insured is netted line by line before comparison: invoice minus credit net of commission must equal the expected amount to the cent, fees and taxes still compared against the invoice's own lines, and the credit's net reduces premium (BPF-5310503);
- a credit memo or cancellation on a financed policy itself is never a payout document: hold "needs review" and route to servicing (BPF-7410346);
- commission is read per invoice (rate times premium) and checked separately within 20%; an invoice with no commission line is noted, not held (BPF-2357168).

Passes: every financed policy matched, every amount within tolerance, every category confirmed by some document, carrier same, MEP not higher, carrier-document effective date equal.

### Test against every loan

| Loan | Outcome under the rule | Right? |
|---|---|---|
| BPF-1262566 | Pass | Yes |
| BPF-1404485 | Pass | Yes |
| BPF-1740093 | Pass | Yes |
| BPF-1786309 | Pass | Yes |
| BPF-2090044 | Hold: total lower 31.47 (broker fee -30, taxes -1.47) | Yes |
| BPF-2104022 | Hold: carrier differs (Hamilton Select vs Hamilton Insurance DAC); MEP higher (25% vs 24%); needs review (SiriusPoint fees on no document) | Yes |
| BPF-2357168 | Pass (commission not on invoice, noted) | Yes |
| BPF-2426316 | Pass after excluding agency fee 500 | Yes |
| BPF-2962810 | Not testable (document not openable); shape handled by document-level lines | Unknown |
| BPF-2981982 | Pass (coverage parts summed; number normalized) | Yes |
| BPF-3366368 | Hold: carrier differs, both policies (Newhall bound, Admiral financed) | Yes |
| BPF-3374955 | Pass, number filled from TBD | Yes |
| BPF-3462849 | Pass | Yes |
| BPF-3694578 | Pass (invoice matched by number despite "Excess Liability" label) | Yes |
| BPF-3821363 | Pass | Yes |
| BPF-3880353 | Hold: dates differ (13 days) | Yes |
| BPF-3955376 | Hold: policy missing, both (financed from quotes, no binder) | Yes |
| BPF-4187384 | Pass (fee and tax sums; labels differ) | Yes |
| BPF-4211226 | Pass after excluding agency fee 500 | Yes |
| BPF-4232738 | GL pass; XS hold total lower 200 until the agency fee is typed, then pass | Yes for the data as it is |
| BPF-4239890 | Pass | Yes |
| BPF-4366453 | Pass | Yes |
| BPF-4610027 | Pass | Yes |
| BPF-5118578 | Hold: policy missing (no binder evidence) | Yes |
| BPF-5310503 | Pass after netting the linked credit memos | Yes |
| BPF-5720574 | Hold: dates differ, all four (9/11 vs 9/8) | Yes |
| BPF-5736693 | Pass | Yes |
| BPF-5791507 | Pass | Yes |
| BPF-6106293 | Pass (invoice period 1 day off, noted) | Yes |
| BPF-6336208 | Pass (financed source is the policy) | Yes |
| BPF-6498458 | Hold: policy missing (XS quote only; GL number TBD) | Yes |
| BPF-6873042 | Pass | Yes |
| BPF-7153264 | Hold: needs review (invoice term 21 days off the binder) | Yes |
| BPF-7271910 | Pass (financed source is the binder) | Yes |
| BPF-7410346 | Hold: needs review (cancellation credit on the financed policy) | Yes |
| BPF-7664806 | Pass | Yes |
| BPF-7737063 | Pass (producer fee on the invoice kept in) | Yes |
| BPF-8425553 | Hold: dates differ (Century, 40 days) | Yes |
| BPF-8793232 | Hold: total lower 25.18; carrier differs; MEP higher (35%/80% vs 25%) | Yes |
| BPF-8798505 | Pass | Yes |
| BPF-8862274 | Hold: total lower 0.30 (only a total to compare) | Yes |
| BPF-8996381 | Hold: dates differ (4 days) | Yes |
| BPF-9134542 | Pass | Yes |
| BPF-9510040 | Hold: total lower 200 on all three until the agency fee is typed, then pass | Yes for the data as it is |
| BPF-9854427 | Pass | Yes |

Result: 28 pass, 16 hold, 1 not testable. With a typed agency fee, BPF-4232738 and BPF-9510040 move to pass (30 pass, 14 hold).

### How the candidate rule changed

1. Started from the design as stated (per-line comparison of each tax and fee by label, total within the binder tolerance, dates exact on every document). It broke on:
   - BPF-4187384, 6106293, 6873042, 7737063: same fees under different labels. Changed to category sums for fees and for taxes, keeping $0.01.
   - BPF-2426316, 3880353, 4211226, 4232738, 5310503, 9510040: financed includes the agency fee, the documents do not. Changed the expected amount to financed minus a typed agency fee; and BPF-7737063, where the agency fee is on the invoice, made the rule add it back when the document shows it.
   - BPF-2090044, 6106293: wholesaler documents a day off the carrier binder. Changed so the carrier document governs dates; wholesaler dates hold only beyond 3 days (BPF-7153264 still holds at 21).
   - BPF-2104022: carrier binder and dec omit taxes and fees. Added "confirmed by another document or by the computed state tax"; the SiriusPoint fees remain unconfirmed and hold, correctly.
   - BPF-2090044, 2104022, 1740093: "100% minimum and deposit" would read as MEP 100%. Separated audit terms from MEP.
   - BPF-2104022, 7737063: underlying-insurance schedules would be read as extra policies. Added the "referenced" role.
   - BPF-5310503: premium differs from the invoice by a credit memo. Added linked-credit netting; BPF-7410346 added the rule that a credit on the financed policy itself never pays out.
   - BPF-2981982, 2357168, 8425553: number formatting. Added normalization and prior-number stripping.
   - BPF-8425553: a 40-day date difference would defeat a date-based match. Matching now never uses dates.
2. A fallback that accepted a total within $1 when only a total is given would have passed BPF-8862274's 0.30 gap; kept exact to the cent because nothing can be attributed to a category.

### Loans the rule still cannot settle

- BPF-2962810: the only multi-policy binder; its document is not openable, so the lumped-line handling is untested on a real file.
- BPF-4232738 and BPF-9510040 hold only because the agency fee is not a typed field. The rule is right on the data; the data must change.
- The 22 DB-only loans were judged on the reader's total, carrier and dates alone; per-fee and MEP checks on them could not be tested.

## 5. Open questions for Tripp

1. Agency fee: will pricing capture the agency's own fee as its own amount on every policy (so it is never a labelled guess), and when an agency fee is collected on the wholesaler invoice (BPF-7737063 producer fee), is that still paid to the wholesaler and passed back, or should it be split out?
2. Dates: should any carrier-document date difference hold (as proposed), or only beyond some number of days? 1 to 4 days is common (BPF-5720574, 8996381) and changes the schedule but not the money.
3. MEP: should a 1-point difference (BPF-2104022, 24% vs 25%) hold, and how should a conditional MEP (BPF-8793232, 35% or 80% by wind-season days) be set on the loan? Several financed MEPs are 24% where documents say 25% or nothing; is 24% deliberate?
4. MEP absent from the binder on about 9 documents: accept the financed MEP, or require ops to confirm it?
5. Carrier within a group: is RLI for a Mt. Hawley/RenRe policy, or Hamilton DAC for Hamilton Select, a hold (proposed) or an alias? The NOPFA must reach the right insurer, which argues for a hold.
6. Credits: is netting a prior policy's cancellation credit into a new loan's premium (BPF-5310503) an approved practice, and must ops link the credit memo to the invoice explicitly?
7. Repriced after financing (BPF-2090044, 8793232, financed higher by 31.47 and 25.18): reprice the loan, return the excess to the warehouse, or pay the lower invoice and adjust the borrower?
8. A binder showing only a total (all 22 DB-only loans today): accept a to-the-cent total match as confirming every component, as proposed?
9. Earned versus unearned on fees and taxes: should it be set by rule (fees earned, taxes as the home state treats them) instead of read from documents, given the financed data is inconsistent?
10. BPF-7410346: the financed policy was cancelled effective 11/24/2026 per the credit memo. Is servicing aware?
11. BPF-5310503: the ops-entered GL net due (3,675.94) is 0.13 above the documents (3,675.81). Correct the entry?

## 6. Tripp's answers (2026-12-19)

Recorded as S133 to S146 in `decisions.yaml`, with O77 and T21 to T23. The rule in section 4 changes as follows.

| # | Answer | Change to the rule |
|---|---|---|
| 1 | S133, S134 | The agency fee is read from the typed `agency_fee` line; ops types it once for older loans; no line holds. An agency fee on a wholesaler invoice is paid to the agency directly and added back only to compare gross |
| 2 | S135 | Carrier-document dates within 7 days and the same length: no hold, the carrier's dates become the verified dates. Over 7 days or a different length: "dates differ". Wholesaler documents over 3 days off the carrier's: "needs review" |
| 3 | S136, S137, S138, S139 | MEP rounded up to the next 5% for pricing and compared rounded. Up to 5 points higher: no hold, verified MEP recorded. Over 5: hold. Conditional MEPs go to the pricing exercise (T21) and hold meanwhile. The 24% figures were agency-typed |
| 4 | S139 | No MEP on any document: the financed MEP stands, marked "MEP not stated", no hold |
| 5 | S140 | Unchanged: a different legal entity holds, aliases are spellings only; ops confirms the insurers and eligibility is re-run |
| 6 | S141, O77 | Credits are never netted by rule: every credit holds for ops review |
| 7 | S142 | Lower by $100 or less: ops pays the invoice figure and credits the insured's loan in NLS by hand. Over $100: held until O32 |
| 8 | S143 | A total-only document passes within $1 (not to the cent). The 22 storage-only loans are re-read after #625 |
| 9 | S144 | Earned flags set by rule (T21, T22); never a reconciliation hold |
| 10 | S145 | BPF-7410346 is handled by hand as the first voluntary cancellation |
| 11 | S146 | Typed invoices compared like any other; BPF-5310503 passes on amount and is corrected in its credit review |

Effect on the test table: BPF-5720574 and 8996381 now pass with corrected dates; BPF-2104022's MEP no longer holds (its carrier and the SiriusPoint fees still do); BPF-8862274 passes (0.30 within $1); BPF-5310503 holds for ops review (credit). BPF-4232738 and 9510040 pass once ops types the agency fee.
