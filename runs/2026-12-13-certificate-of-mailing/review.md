# TD-0005 independent review (2026-12-13)

How I checked: I ran a script over every ledger quote (whitespace, curly quotes and `**` normalised) against the file cited for it. All 85 quote fragments match. T3 is an absence finding, and U18 and V-UNK cite no file. I re-ran T3's term counts on tx-ins-651.txt: "certif", "registered", "proof of mail", "postmark" and "electronic" each return 0, so T3 is confirmed. I also checked a sample against the live pages: DMM 503 (4 quotes), Notice 123 (2), IN.651 (1), LII 25.58 (1), LetterStream 755 (2) and 450 (1). All matched. I read the full text of BankDirect, Sudduth, Reyna, Rios, Weimer, INAC and TAC 25.31, 25.58 and 25.59 for context. Scripts are in notes/review-scripts/ (vq.py, vq2.py, live.py).

## 1. Row grades

| Row | Grade | Note |
|---|---|---|
| U1 | VERIFIED | Correct. Note that the private-facsimile route in 5.1.7 was changed on 12-10-26 (see U16 and N4). |
| U2 | VERIFIED | For electronic COMs the mailer can also download a PDF (U12, U13), so "only copy" applies to paper forms. |
| U3 | VERIFIED | |
| U4 | VERIFIED | Exhibit 1.4.1 lists First-Class Mail with no retail or commercial limit. |
| U5 | VERIFIED | |
| U6 | VERIFIED | |
| U7 | VERIFIED | The user guide says "BMEU/DMU" and the DMM says BMEU only for electronic 3665. The difference is minor. |
| U8 | VERIFIED | |
| U9 | VERIFIED | |
| U10 | VERIFIED | My own search of current DMM 503 and DMM 604 found no permit-imprint bar on individual COMs. 503.5.2.2 now expressly lets 3606-D fees be paid by permit imprint (N5). |
| U11 | VERIFIED | Notice 123 is effective Oct 4, 2026. Re-check after the next USPS price change, which usually comes in January. |
| U12 | CORRECTED | Quotes are fine. "It is not an Intelligent Mail barcode (IMb) record" does not appear in either USPS file (a grep for IMb or "Intelligent Mail" finds nothing). Label it INFERRED: the COM is built from the mailer's form and list (DMM 503.5.1.3), not from scans. |
| U13 | VERIFIED | |
| U14 | VERIFIED (as INFERRED) | It is reasonable that the DMM controls over a fact sheet. The 2026 user guide also routes electronic COMs to the BMEU/DMU. |
| U15 | VERIFIED | |
| U16 | CORRECTED | The 11-2-26 marker is real, but the page is not fully current. Postal Bulletin 22717 (dated 12-10-26, "effective immediately") revised 503.5.1.7: facsimile COM forms are now approved by the local postmaster or Business Mail Entry manager, not by com_facsimile@usps.gov. The live DMM still carries the old sentence (N4). This does not affect the PS 3817/3665 rows. |
| U17 | VERIFIED (historical) | |
| U18 | REPORTED | Pub 370 still cannot be opened: 403 direct, and the Wayback copy is blocked by egress. New context (N5): the archived 2004 DMM S914 put the permit-imprint bar on bulk mailings ("A certificate of mailing cannot be issued for a bulk mailing paid with a permit imprint", in the bulk-certificate paragraph). The same edition let Form 3877 permit-imprint mailers pay COM fees by permit imprint, and the current 503.5.2.2 expressly allows permit imprint for 3606-D. The old bar looks narrower than the ledger's snippet suggests and appears to be gone. I could not confirm that. The practical question for LetterStream (presort consolidator, permit) stays with the vendor or USPS. |
| T1 | VERIFIED | Live text matches. |
| T2 | VERIFIED | |
| T3 | VERIFIED (absence re-run) | Add a caveat: Tex. Ins. Code ch. 35 (N1) is a separate statute that can, in its own words, override delivery methods "required by law". Ch. 651's silence is therefore not the whole picture on method. Ch. 35 does not touch proof of mailing. |
| T4 | VERIFIED | Text read via LII, which is a secondary host; the official SOS TAC site was unreachable (502). LII lists ch. 25 as still in force with the 1995 text. Note: a copy of the notice alone does not show mailing, but the rule requires records that "provide evidence ... that the notice was mailed". Related rules the ledger lacks: 25.84 and 25.85 (N2). |
| T5 | VERIFIED (text); inference labelled | The text requires a "Date of mailing" field. Reading it as the actual mailing date is a reasonable inference and should be labelled as one. |
| T6 | VERIFIED | |
| T7 | CORRECTED | Correct on the facts and on mailing vs. notice date. Over-broad on "no substantial compliance": the majority confined its holding to the time-period requirement. It said BankDirect "missed a statutory time-period requirement, not a manner-of-service requirement" and noted that "Roccaforte concerned the manner of timely notice". It left open whether manner-of-mailing defects can be cured by substantial compliance. Fix the posture too: petition for review from the Third Court of Appeals, not a certified question. The vote was 6-1-2 (Guzman concurring; Johnson and Hecht dissenting). Reporter cite is 519 S.W.3d 76 (from memory, not re-opened). I found no later limiting authority. |
| T8 | CORRECTED | Add that the Sudduth "postal receipt" was a Post Office form for **insured mail**, not a PS 3817. It was unsigned and apparently filled in by the sender ("The receipt is not signed, moreover"), and the case was decided on summary judgment. Subsequent history I could check: followed in Rios (1971), Reyna (1973), Rhymes (1975) and Har-Con (1988, N3). I saw no sign that it has been overruled. That rests on the case lists on the unofficial host; no Shepard's or KeyCite was run. |
| T9 | VERIFIED | This is a contract-clause case ("mailing ... shall be sufficient proof of notice"). For § 651.161 it is an analogy, though the statute's text likewise turns on mailing, not receipt. |
| T10 | CORRECTED | "The jury still found no mailing" overstates the verdict. The jury declined to find mailing by a preponderance, and the insurer bore the burden. The court says: "The jury by its answer did not find that the notice of cancellation was not mailed." |
| T11 | VERIFIED | Here the trial court did find non-mailing. The court also contrasted the case with "a signed receipt as required by certified or registered mail". |
| T12 | VERIFIED | |
| T13 | VERIFIED (text); relevance INFERRED | |
| T14 | CORRECTED | The quote covers address and recipient only. It does not support "no method beyond mailing". The case is about the former art. 24.17(d) notice of cancellation **to the insurer**, not the NOITC. The court also said a company "may use the same methods of mailing the notice to the insurer that are available to the insured", which assumes several mailing methods are lawful. Narrow the claim to: the provision fixes no address and does not require direct mailing to the insurer's home office. Subsequent history was not checked. |
| L1 | VERIFIED | "An Administrator can send an email to support requesting access" is in the file. |
| L2 | VERIFIED | Live page matches. |
| L3 | VERIFIED | |
| L4 | VERIFIED | Live page matches. |
| L5 | VERIFIED | |
| L6 | VERIFIED | |
| L7 | CORRECTED | Quotes are fine. "So its 'Mailed' handoff is not the same as USPS acceptance" is an inference: label it INFERRED. The inference is material to OQ-0016, because USPS acceptance can come after LetterStream's "Mailed" stamp. |
| L8 | VERIFIED | |
| L9 | VERIFIED | |
| L10 | VERIFIED | |
| L11 | VERIFIED | |
| L12 | CORRECTED | Quotes are fine. "That limits USPS scan-based evidence of acceptance" is inference: label it INFERRED. |
| B1 | VERIFIED | The file has "exclusive to Enterprise edition customers"; "certificate of mailing" appears 0 times in the Lob file. |
| B2 | VERIFIED | |
| B3 | VERIFIED (old, promotional) | |
| C1 | VERIFIED | "No API route" is an absence finding within the two articles only. |
| C2 | VERIFIED | |
| P1 | VERIFIED | Access is by form or sales; statements come "a few days after" mailing. Saying it is not a COM is a fair INFERRED reading of U8 and the listed contents. |
| P2 | VERIFIED | |
| Q1 | VERIFIED | |
| E1 | VERIFIED | Labelling the vendor's line as an overclaim is supported by T10-T12, Har-Con and Thomas (N3, N6): Texas accepts affidavits and routine-practice evidence. |
| V-UNK | REPORTED (unknown) | Not re-tried. |

No row is FAILED. Corrections: U12, U16, T7, T8, T10, T14, L7 and L12.

## 2. New or missing authority (quotes script-verified; files in td0005/review-primary/)

**N1. Tex. Ins. Code ch. 35, Electronic Transactions** (tx-ins-35.txt; IN.35)
- § 35.001(2): "\"Regulated entity\" means each insurer, organization, person, or program regulated by the department, including:" Premium finance companies are not named in the list, but they are licensed by TDI, so the definition arguably covers them.
- § 35.004(b): "Delivery of a written communication in compliance with this section is equivalent to any delivery method required by law, including delivery by first class mail, first class mail, postage prepaid, or certified mail."
- § 35.004(l): "A notice of the cancellation or termination of a policy to which this section applies must be: (1) a written communication; and (2) delivered to a party: (A) by electronic means; and (B) in paper or another nonelectronic form."

Why it matters: ch. 651's silence (T3) is not the whole answer on delivery method. Even under ch. 35, a cancellation notice still needs a paper copy. Whether ch. 35 reaches premium finance companies, and whether a NOITC counts as "a notice of the cancellation", are open questions for counsel. Either way, ch. 35 does not undercut the decision to mail on paper with a COM, and it says nothing about proof of mailing.

**N2. 28 TAC §§ 25.84, 25.85** (tac-28-25-84.txt, tac-28-25-85.txt; LII copies)
- § 25.84: "The individual's file shall contain copies of premium finance agreements, memoranda, notices of intent to cancel or computer printouts of such notices, and cancellation notices."
- § 25.85: "These documents shall be retained for a period of four years from the date a final entry is made thereon."

This bears on keeping COM PDFs: USPS does not store them (U13), so they should go into the account file and be kept on this schedule.

**N3. Har-Con Corp. v. Aetna Cas. & Sur. Co., 757 S.W.2d 153 (Tex. App.—Houston [1st Dist.] 1988)** (txcase-harcon-1988.txt)
- "The return receipt in this case proves only that some item was received at the address shown on the policy, and does not prove the mailing of the notice."

The court applied Sudduth to a corporate insured even though the insurer had a certified-mail green card. No USPS product proves contents, whether a COM or certified mail. Contents are proved by the company's own records and process evidence. Directly relevant because our loans are commercial. Writ history was not checked.

**N4. USPS Postal Bulletin 22717, "DMM Revision: Certificate of Mailing — Privately Printed Forms Approval"** (usps-pb22717.txt; dated "Product Classification, Product Solutions, 12-10-26")
- "Prior to use, mailers must send a sample of their privately printed form to the local postmaster or manager, Business Mail Entry, for review and approval of the form in writing."
- "Although this revision will not be published in the DMM until January 17, 2027, the standard is effective immediately."

The live DMM still reads: "Prior to use, mailers must send a sample of their privately printed form to com_facsimile@usps.gov for review and approval." (usps-dmm-503-live.txt).

**N5. Permit imprint**
- Archived DMM, 2004-12-09, S914 (usps-dmm-archive-20041209-s914.txt): "A certificate of mailing cannot be issued for a bulk mailing paid with a permit imprint." and "Mailers using Form 3877 with a permit imprint mailing can pay certificate of mailing fees with permit imprint."
- Current DMM 503.5.2.2 (usps-dmm-503-live.txt): "Mailers using Form 3606-D with a permit imprint mailing also may pay certificate of mailing fees, at the time of mailing, using the same permit imprint."

I found no current bar. U18 stays a question for the vendor.

**N6. Texas presumption of receipt ("mailbox rule")**
- Thomas v. Ray, 889 S.W.2d 237, 238 (Tex. 1994) (txcase-thomas-1994.txt): "When a letter, properly addressed and postage prepaid, is mailed, there exists a presumption that the notice was duly received by the addressee." and "This presumption may be rebutted by an offer of proof of nonreceipt."
- Rhymes v. Fidelity & Cas. Co., 533 S.W.2d 379 (Tex. Civ. App. 1975) (txcase-rhymes-1975.txt): "Testimony that the letter was not received by the insured is only evidence that the notice may never have in fact been mailed." The jury found that mailing occurred.

Under § 651.161 receipt is not an element, so this presumption matters only indirectly. Proof of mailing is what triggers it, and a denial of receipt lets the other side argue non-mailing (Sudduth).

**Not found:** any Texas appellate case after 2001 on proof of mailing under ch. 651 or former art. 24.17. My web searches turned up only BankDirect and INAC. I also found no TDI bulletin or guidance naming a COM or any other proof format. Free-search coverage is limited, so a Westlaw or Lexis check is still needed.

## 3. My short answers

1. **What a COM proves.** It is USPS evidence, postmarked by USPS, that a piece addressed to the named addressee was presented for mailing on that date (U1, U3, U6). It does not prove delivery (U2). It does not prove what was in the envelope (T8, T10, T11, N3). USPS keeps no copy (U2, U9, U13).
2. **Does Texas law require a COM?** No. § 651.161 says only "mail" (T1, T2). Ch. 651 names no method and no proof form (T3). The rule requires only records that "provide evidence to an examiner that the notice was mailed" (T4, N2). Where the Legislature wanted USPS-accepted proof, it said so elsewhere (T13).
3. **Does Texas law accept a COM?** Yes, as evidence. Nothing prohibits it. Courts treat a 3817 or similar receipt as corroboration, not conclusive proof. With a denial of receipt it can still go to the fact-finder (T8, T10, T11, T12, N3). The owner's decision that first-class mail with a COM is enough is permitted by the law; it is a company standard, not a legal requirement. It is not over-restrictive as a policy choice, but it should not be described as what the law requires. To be complete, the COM should be paired with the company's own record tying each COM line to the specific NOITC: a copy or printout of the notice and the job manifest (T4, N2, and the content gap in N3).
4. **Do the 10 days run from mailing or receipt?** From the date the notice is actually mailed, not the date printed on it and not receipt (T1, T7; T5 for the form field; T9 by analogy).
5. **Must delivery time be added?** Not by law (T1, T7). What the law requires is that the stated cure time be at least 10 days after the actual mailing date, with no tolerance for even one day (T7). For OQ-0016 the risk is the gap between generating the notice and the date USPS accepts it. That gap runs 1-2+ business days at LetterStream, Lob and PostGrid (L4, L5, B2, P2), longer over weekends and holidays (L4, L9), and there is a presort hop before USPS (L7). The COM postmark date is the best evidence of the real mailing date (U1, U3), and the printed cancellation date must be at least 10 days after it. Adding delivery time is an optional buffer against Sudduth-type disputes over whether mailing happened at all. It is not a statutory requirement.

## 4. Confidence

**Medium-high on the statutory answers (2, 4, 5).** They rest on the plain text of § 651.161 and a Texas Supreme Court opinion read in full.

**Medium overall,** because:
- The COM case law is old (1964-1988) and comes from an unofficial host, with no citator check.
- The TAC text was read on LII, not the official SOS site.
- Whether ch. 35 applies to premium finance companies, and to a NOITC, is unresolved.
- BankDirect leaves the manner-of-mailing standard open.
- The permit-imprint question (U18) for a presort-consolidated vendor is unconfirmed.
