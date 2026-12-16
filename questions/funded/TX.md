# Open questions: Funded, Texas

See [questions/README.md](../README.md) for how this folder is organised.

## OQ-0003 Do 651.108 / 651.159 make Fin. Code 342.203 the exclusive late-charge authority (306.005/.006 unavailable)?

```yaml
legacy_ids: [C4]
status: answered
answered_by: BR-0013
answered: 2026-12-13
who_can_answer: counsel
depends: []
```

Do 651.108 / 651.159 make Fin. Code 342.203 the exclusive late-charge authority (306.005/.006 unavailable)?

Answered by Tripp, 2026-12-13: yes. 342.203 is the only authority; 306.005/.006 are not used.

## OQ-0005 May we charge the $30 NSF fee (Bus. & Com. Code 3.506) on a PFA?

```yaml
legacy_ids: [C7]
status: answered
answered_by: BR-0020
answered: 2026-12-13
who_can_answer: counsel
depends: []
```

May we charge the $30 NSF fee (Bus. & Com. Code 3.506) on a PFA?

Answered by Tripp, 2026-12-13: no. Pipkin advised against it (written advice to be filed, TD-0006).

## OQ-0006 Unearned commission demand in the NOC: 60 days vs 651.162(c)'s day-90 (agent) / day-120 (insurer). Can the notice carry an ACH payment link?

```yaml
legacy_ids: [C10]
status: answered
answered_by: BR-0007
answered: 2026-12-13
who_can_answer: counsel
depends: [TX-Q-0011, DEC-0007, BR-0007]
```

Unearned commission demand in the NOC: 60 days vs 651.162(c)'s day-90 (agent) / day-120 (insurer). Can the notice carry an ACH payment link?

Answered by Tripp, 2026-12-13: the NOC form is not changed. It keeps asking the insurer for all unearned
premium, including unearned commission, within 60 days. Our own follow-up runs on the statute's
schedule (BR-0007, DEC-0007: demand to the agent at day 91, to the insurer at day 121). No ACH payment
link on the notice.

## OQ-0010 NOC cancellation date: margin over expected insurer receipt (25.59(a))

```yaml
legacy_ids: [C21]
status: answered
answered_by: TX-P-0031
answered: 2026-12-13
who_can_answer: counsel
depends: [DEC-0003, BR-0004]
```

NOC cancellation date: margin over expected insurer receipt (25.59(a)).

Answered 2026-12-13 by the rule's own text (TX-P-0031 (§25.59(a))): we print a date, and the policy is cancelled on the later of that date and the day after the insurer receives the notice. We do not need to predict receipt. When the insurer confirms a later date, that date governs the unearned premium clocks (LA-0008).

## OQ-0012 Is "not to exceed the maximum rate permitted by applicable law" (live PFA, pfa-2026-08-03.ts:140) a stated rate, or does the 6% default apply after cancellation?

```yaml
legacy_ids: [C6]
status: open
meanwhile: 'Accrue at the PFA rate, never above 18% a year (BR-0011, Tripp 2026-12-13, on COUNSEL-TX-2026-01-13#2 and #3). Confirm with WBD (TD-0002); update the PFA if needed (TD-0003).'
who_can_answer: counsel
depends: [TX-Q-0017, BR-0011]
```

Is "not to exceed the maximum rate permitted by applicable law" (live PFA, pfa-2026-08-03.ts:140) a stated rate, or does the 6% default apply after cancellation? Counsel's 1/13/26 redline said "not to exceed 18% per annum".

## OQ-0013 Refund method: does an 18%-route loan have to use 342.352, and is the Rule of 78s allowed for it?

```yaml
legacy_ids: [C5b]
status: answered
answered_by: TX-I-0005
answered: 2026-12-13
who_can_answer: counsel
depends: [TX-Q-0030, BR-0026]
```

Refund method: does an 18%-route loan have to use 342.352, and is the Rule of 78s allowed for it?

What the ambiguity is (2026-12-13). It is not the price itself but which section authorizes the rate.
Ch. 651 borrows ch. 342's ceilings (651.109). Above the small-loan brackets, the rate we charge rests on
342.201(d), which allows the ch. 303 alternative rate (its floor is 18%, hence "18% route") and requires
interest computed by the true daily or scheduled installment earnings method: simple interest on the
balance, not precomputed. 342.352(a)(2) then says the refund method for a contract with interest under
342.201 is the scheduled installment earnings method, not the Rule of 78s (342.351), which is written for
precomputed interest. Counsel said either method complies (COUNSEL-TX-2026-01-13#1) but did not answer
Tripp's follow-up on exactly this (COUNSEL-TX-2025-12-29#2).

What is at stake: on a payoff mid-period, 342.352(c) lets us keep interest only for the days elapsed in
the current period; the borrower portal's figure (LA-0030) keeps the whole current period's interest. If
342.352 governs, payoffs can be overstated by up to one period's unearned interest. Linked to OQ-0004.

Answered 2026-12-13: counsel confirmed the Rule of 78s refund path (342.351), as reported by Tripp.
The written confirmation is to be filed in counsel/ (TD-0019).

## OQ-0016 How long after the NOITC is generated does the mail vendor actually mail it, and should postal delivery time be added?

```yaml
status: open
meanwhile: 'Print the later of the due date plus 16 and the expected mailing date plus 11 (DEC-0002).'
who_can_answer: Tripp, once the mail vendor is chosen
depends: [DEC-0002, BR-0019]
```

Sets DEC-0002's margin. Depends on the vendor swap (views/mail-requirements.md) and on TD-0005.

### Research findings (TD-0005, 2026-12-13)

Also serves OQ-0007 (answered) and TX-I-0001. Researched and then reviewed by a separate pass that saw only
the claims and their sources. Only claims that survived review are below; the claim ledger, the review,
the corrections and every source text are in `runs/2026-12-13-certificate-of-mailing/`. Grades: VERIFIED
(re-opened at the source and quote confirmed), CORRECTED (narrowed by the reviewer; the narrowed claim is
what is stated), INFERRED (reasoning, inputs shown). Not legal advice.

**What a Certificate of Mailing is**

1. USPS issues it, postmarked at acceptance, on PS 3817 (one or two pieces at a counter) or a PS 3665 firm
   sheet (three or more). It proves presentation for mailing on that date to the listed address, not
   delivery, and USPS keeps no copy. DMM 503.5.1.1: "may be presented only at the time of mailing and provide evidence that individual mailpieces have been presented to the USPS for mailing. Certificates of Mailing do not provide a record of delivery, and the Postal Service does not retain copies of either form." *Reviewer: VERIFIED.*
2. The bulk form PS 3606-D does not give per-recipient evidence, so it does not meet TX-I-0001.
   DMM 503.5.2.1: "specify only the number of identical-weight pieces mailed; it does not provide evidence that a piece was mailed to a particular address." *Reviewer: VERIFIED.*
3. USPS has also published an electronic Certificate of Mailing: a PS 3665 uploaded through PostalOne!,
   cleared by Business Mail Entry, returned as a signed PDF. It is built from the mailer's list, not from
   barcode scans. *Reviewer: VERIFIED (the "not from scans" part INFERRED).*
4. Postal Bulletin 22717 (12-10-26) changed who approves privately printed certificate forms: "Although this revision will not be published in the DMM until January 17, 2027, the standard is effective immediately."
   The online DMM did not yet show the change on 2026-12-13. *Reviewer: CORRECTED (new authority).*

**What Texas law requires and accepts**

5. The 10 days run from the actual mailing date. §651.161(b) (TX-P-0003): "The stated time may not be earlier than the 10th day after the date the notice is mailed." The Supreme Court
   of Texas held a NOITC mailed a day after its printed date void: BankDirect Capital Finance, LLC v.
   Plasma Fab, LLC, No. 15-0635 (Tex. 2017). The holding is limited to the time period: "BankDirect missed a statutory time-period requirement, not a manner-of-service requirement."
   Whether a defect in the manner of mailing can be cured was left open. *Reviewer: CORRECTED (narrowed).*
6. No Texas text requires a Certificate of Mailing. Ch. 651 contains no "certif", "registered",
   "postmark", "proof of mail" or "electronic" (scripted count, re-run by the reviewer). 25.58(a) asks only
   for records that "provide evidence to an examiner that the notice was mailed." *Reviewer: VERIFIED.*
7. A certificate is evidence of mailing, not conclusive proof, and proves nothing about contents.
   Sudduth v. Commonwealth County Mutual Ins. Co., 454 S.W.2d 196 (Tex. 1970): "Although the postal receipt tends to corroborate the affidavit of Linda Burpo, it does not constitute independent proof that notice of cancellation was mailed on April 11." The Court
   also held that an addressee's denial of receipt "is some evidence that no such letter was mailed". Har-Con Corp. v. Aetna Cas. & Sur. Co., 757 S.W.2d 153
   (Tex. App.—Houston [1st Dist.] 1988), a corporate insured, applied the same reasoning to a certified-mail
   green card: "The return receipt in this case proves only that some item was received at the address shown on the policy, and does not prove the mailing of the notice." Proof of mailing also starts a presumption of receipt, Thomas v. Ray, 889
   S.W.2d 237 (Tex. 1994): "When a letter, properly addressed and postage prepaid, is mailed, there exists a presumption that the notice was duly received by the addressee." These are insurer-cancellation cases, not ch. 651 cases, read on
   unofficial hosts with no citator check. *Reviewer: CORRECTED (Sudduth's receipt was an insured-mail
   form, not a PS 3817; decided on summary judgment).*
8. What ties a certificate line to a specific notice is our own file, which the rules already require.
   25.84: "The individual's file shall contain copies of premium finance agreements, memoranda, notices of intent to cancel or computer printouts of such notices, and cancellation notices." 25.85: "These documents shall be retained for a period of four years from the date a final entry is made thereon." USPS keeps no copy (finding 1), so the certificate goes in
   this file for the same four years. *Reviewer: VERIFIED (new authority).*
9. Tex. Ins. Code ch. 35 may bear on delivery method; this is the one contrary authority the review found.
   §35.004(b): "(b) Delivery of a written communication in compliance with this section is equivalent to any delivery method required by law, including delivery by first class mail, first class mail, postage prepaid, or certified mail." §35.004(l): "(l) A notice of the cancellation or termination of a policy to which this section applies must be: (1) a written communication; and (2) delivered to a party: (A) by electronic means; and (B) in paper or another nonelectronic form." Whether ch. 35 reaches a premium finance company
   (TX-P-0154) and a NOITC is unresolved (TX-P-0155, TX-P-0156). It does not undercut mailing on paper with
   a certificate, and it says nothing about proof of mailing. *Reviewer: VERIFIED (text); applicability open.*

**Vendors and the mailing lag (OQ-0016)** (vendor pages are the vendor's own claims)

10. LetterStream sells a real USPS certificate (PS 3665), web portal only: "Certificate of Mailing is not available through the API at this time. Certificate of Mailing must be enabled on the account and added to the mailing in the LetterStream portal" Price: "An additional $24.95 per job, plus $2.45 per recipient."
    It needs five or more First-Class recipients per job and must be added before payment.
    *Reviewer: VERIFIED.*
11. LetterStream's lag: "Most mailings are fulfilled and mailed within 2 business days"; "Jobs submitted during off-hours will begin processing on the next business day". Its mail is then "Sent to a pre-sort company each evening. Flown directly to the USPS main processing center that night." So its "Mailed" status
    can come before USPS acceptance, and the certificate's postmark is the better mailing date.
    *Reviewer: VERIFIED (the last sentence INFERRED).*
12. Lob, Click2Mail and PostGrid offer their own mailing records, not a USPS certificate. No vendor checked
    offers a USPS certificate through an API. SimpleCertifiedMail, Certified Mail Labels and Stannp could
    not be checked. *Reviewer: VERIFIED (absence findings within the pages read).*
13. Postal delivery time: no Texas text counts from receipt (findings 5 and 6), so adding it is not
    required. It is only a buffer against a dispute over whether the notice was mailed (finding 7).
    *Reviewer: VERIFIED (text); the buffer point INFERRED.*

**Still open:**
- No Texas case after 2001 on proof of mailing under ch. 651 or former art. 24.17 was found in free sources;
  a Westlaw or Lexis check is still needed.
- Whether USPS will issue a certificate for LetterStream's presorted permit-imprint mail is unconfirmed
  (an old 2004 bar on bulk permit-imprint mail appears to be gone). Ask LetterStream or USPS.
- The rule text came from Cornell's copy (the Secretary of State's site was unreachable).
- Reviewer's confidence: medium-high on findings 5, 6 and 13 (plain text and a Supreme Court opinion read in
  full); medium overall (old case law without a citator check, Cornell copy of the rules, ch. 35 open).

**Recommendation (for Tripp to accept or reject):** answer OQ-0016 as follows. Postal delivery time is not
added. The 11 days in DEC-0002 count from the USPS postmark on the Certificate of Mailing, not from the
vendor's "Mailed" status, and the expected mailing date used to print the NOITC allows for LetterStream's
two business days plus the overnight presort hop. Because LetterStream offers the certificate only in its
portal, either the NOITC run goes through the portal or the vendor choice (views/mail-requirements.md)
weighs that gap. Keep the certificate and the notice copy in the account file for four years. Separately,
ask counsel whether ch. 35 applies to us (TX-P-0154).

## OQ-0022 How is the finance charge credit on return premium computed?

```yaml
status: answered
answered_by: BR-0062
answered: 2026-12-14
who_can_answer: Tripp, with counsel if the reading is unclear
depends: [BR-0062]
```

25.50(2) credits the finance charge initially charged less the finance charge on the reduced amount financed
at the same rate. Read literally over the whole term, that is the total finance charge times the return over
the amount financed. Read with 25.52 (the change counts for finance charges from the day received), only the
unearned part from that day is credited: under the Rule of 78s, the same figure times the share of digits
still to come. The first is larger, more so late in the loan.

Answered by Tripp, 2026-12-14: recalculate at the PFA's APR on the scheduled balance less the return, over the
installments scheduled after the day received: new installment = PMT(APR / 12, k, scheduled balance - R), and
the credit is what the lower installments give up beyond R. Interest already earned on the returned premium is
kept; neither the whole-term credit nor a Rule of 78s share is used (BR-0062).

## OQ-0023 Does an overcharge we find (25.56) follow the return premium rule?

```yaml
status: answered
answered_by: BR-0061
answered: 2026-12-14
who_can_answer: Tripp
depends: [BR-0062, BR-0061]
```

25.56 allows a current payment or a credit to the final installments with a proportionate interest credit,
the same two choices as 25.50. BR-0058 covered overcharges; BR-0059 covers return premium only.

Answered by Tripp, 2026-12-14: no. An overcharge rests on 25.56(a) and is credited to the next payments as an
NLS PAYMENT (BR-0061); return premium rests on 25.50 (BR-0062).

## OQ-0026 How does a finance charge credit change the agency's compensation and the close's agency spread?

```yaml
status: answered
answered_by: BR-0075
answered: 2026-12-15
who_can_answer: Tripp
depends: [BR-0062, BR-0075]
```

The agency spread is part of the finance charge, so a finance charge credit (BR-0062, and BR-0075 on every
overcharge in the amount financed) lowers the spread actually earned. Nothing follows it today: ipf-servicing's
agency comp statements accrue the fixed `pricing_proposals.agency_spread_amount` frozen at signing
(`_shared/agency-comp/accrual-candidates.ts`) and offset only on a charge-off or payoff (`offset.ts`); the close
(bridgeline-close) accrues and amortizes the spread from `RAW_AgencySpread` against the final scheduled payment,
which a reprice does not move. Options: reduce the agency's accrual by its share of C (an adjustment on the next
statement); leave comp as earned at signing; or offset only on termination as today.

Answered by Tripp, 2026-12-15: "let's just leave it fixed at signing for now. if this becomes a real issue, we can
revisit". A finance charge credit under BR-0062 or BR-0075 does not change the agency's compensation: comp stays
the spread frozen at signing, accrued and offset as today, and the close is unchanged.

## OQ-0027 Is a fee we charged by mistake, once paid, an overpayment refunded under BR-0064 or a credit to the next installments under 25.56(a)?

```yaml
status: answered
answered_by: BR-0079
answered: 2026-12-15
who_can_answer: Tripp
depends: [BR-0054, BR-0061, BR-0076, BR-0064]
```

BR-0054 (decided 2026-12-14) says an overpayment we owe an insured is refunded (BR-0064) "rather than credited to
later payments, so the 25.56 credit route is not used". BR-0061 (decided the same day) and BR-0076 credit an error
of ours under 25.56(a). They agree if an overpayment means only money the insured sent beyond what was owed, and an
error means an amount we charged wrongly; the records do not say so.

Answered 2026-12-15 by BR-0079 and BR-0076: a fee we charged by mistake, once paid, is cash collected by
mistake and is credited to the next installments (BR-0076); only money owed once nothing is left on the loan is
refunded (BR-0064).

## OQ-0028 How does BR-0078 apply when return premium reaches a loan already cancelled (accelerated)?

```yaml
status: open
meanwhile: 'As today: the return is applied to the Rule of 78s payoff (BR-0026), a shortfall is closed out and demanded (BR-0010) and a surplus refunded within 20 days (BR-0063).'
who_can_answer: Tripp
depends: [BR-0078, BR-0010, BR-0026, BR-0063, TX-Q-0014]
```

BR-0078 counts the installments scheduled after the return is received, but a cancelled loan has been
accelerated: the balance is due in full and installments may be past due. What "the remaining installments" means
there (for example, the past-due installments plus the PFA-schedule balance at the last installment date, less the
return) is left to the cancellation workflow. Tripp, 2026-12-15: "we're getting into the cancellation workflow, which
is a larger exercise. let's table for now". The risk meanwhile: 25.53 stops the finance charge on the returned part
the day it is received, and the Rule of 78s payoff keeps it to the next installment date, a few days' interest on the
returned amount.
