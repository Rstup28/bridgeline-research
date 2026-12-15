# Action items

Work the corpus has found that someone has to do: checks in NLS, questions for counsel, form updates,
development requests. Each names its owner and the records it serves (`for:`). When done, set
`status: done` and `done: <date>`, and change the records it serves in the same commit.

Development requests come only from decided records (SPEC.md).

TD-0022 (a JUA check item) was removed on 2026-12-13 when JUA policies were blocked outright (BR-0041,
TD-0026); its number is not reused. TD-0031 (bank feed access) was removed the same day: Tripp ruled
the bank feed will not be brought in.

## TD-0001 Check how NLS applies a payment: installment first, then late charges and fees

```yaml
owner: ops
status: open
for: [BR-0003]
```

If NLS applies a payment to a late charge before the installment, an installment can look short only
because of a fee, and the system would send a NOITC we must not send. Read the NLS payment application
order for TC 200 and record what it is. Before the first cancellation.

## TD-0002 Confirm with WBD that the live PFA wording lets us accrue up to 18% after acceleration

```yaml
owner: Tripp
status: open
for: [OQ-0012, BR-0011]
```

Pipkin (COUNSEL-TX-2026-01-13#2, #3) found the earlier wording, "maximum rate authorized by applicable
state law", compliant up to 18%. The live PFA says "not to exceed the maximum rate permitted by
applicable law". Ask WBD whether that is a rate stated in the agreement for 25.54.

## TD-0003 Update the PFA if WBD says its wording does not state a post-maturity rate

```yaml
owner: Tripp
status: open
for: [OQ-0012, BR-0011]
after: [TD-0002]
```

Pipkin's January redline suggested "not to exceed 18% per annum".

## TD-0004 Set NLS to accrue interest at the PFA rate, capped at 18%, from the acceleration date

```yaml
owner: ops
status: open
for: [BR-0011]
```

Read what NLS does today when a loan is accelerated after cancellation, and record it.

## TD-0005 Research the Certificate of Mailing: what it is, who issues it, and which mail vendors provide it

```yaml
owner: Claude
kind: research
status: open
for: [OQ-0007, OQ-0016, TX-I-0001]
```

Feeds the mail vendor choice (views/mail-requirements.md) and DEC-0002.

First pass, 2026-12-13 (USPS sources: postalpro.usps.com/com, DMM revision in Postal Bulletin 22431):
a Certificate of Mailing is a USPS receipt, postmarked by USPS when the mail is handed over. It proves
the piece was presented for mailing on that date to that address; it does not prove delivery. USPS
keeps no copy, so we must keep ours. Forms: PS 3817 for one or two pieces at a retail counter; PS 3665
(a "firm sheet" listing each piece and address) for three or more, which can be submitted
electronically through PostalOne! with an EPS account. PS 3606-D (bulk) only counts identical pieces
and does not prove mailing to a particular address, so it is not enough for us. A mail vendor would
have to present our pieces on a 3665 firm sheet and return the stamped sheet, or an electronic
equivalent USPS issues, for each piece. Still to check: which vendors do this and in what form.

Researched and reviewed 2026-12-13: findings and a recommendation under OQ-0016 in questions/TX.md; sources
in runs/2026-12-13-certificate-of-mailing/. Left open for Tripp to close.

## TD-0006 File Pipkin's written advice against the NSF fee in counsel/

```yaml
owner: Tripp
status: open
for: [OQ-0005, BR-0020]
```

The answer is recorded from Tripp's account (2026-12-13); the corpus has no copy of the advice itself.

## TD-0007 Development: send the NOITC whenever a loan becomes past due, with no cut-off day

```yaml
owner: development
status: open
for: [DEC-0001, LA-0022, LA-0023]
```

ipf-servicing: remove the T+5 refusal (`MAX_REQUEST_AGE_DAYS` in `noitc.ts`) so a loan that becomes
past due late, for example when a payment is returned days after the due date, gets its NOITC at once.
That is only safe together with the printed-date rule in DEC-0002 (never fewer than 11 days after the
actual mailing date), because the printed date is fixed today at the due date plus 16
(`CANCELLATION_OFFSET_DAYS`). Ship the two together.

## TD-0008 Confirm that no NSF fee code is active in NLS

```yaml
owner: ops
status: open
for: [LA-0020, BR-0020]
```

## TD-0009 Read the NLS late-fee setup against BR-0013: day 11, 5% of the scheduled installment, once

```yaml
owner: ops
status: open
for: [LA-0019, BR-0013]
```

## TD-0010 Development: a collection contact log on the loan in the admin portal

```yaml
owner: development
status: open
for: [BR-0016, LA-0021]
```

ipf-portal admin application page. One entry per contact with the five fields of TAC 25.61 (date,
method, party contacted, who started it, what was said), entered the same day, never edited after the
day it is made (a correction is a new entry). The delinquency emails from `communication_outbox` show
in the same list. Ops uses it on every call or email with an insured or agent about a late payment;
it is the record an examiner asks for and our evidence if a cancellation or shortfall is disputed.

## TD-0011 Find hand-mailed NOPFAs in Dropbox for the 35 live loans accepted since 2026-07-22

```yaml
owner: Claude
status: open
for: [LA-0053]
```

The system has no NOPFA recorded as mailed for any of them. Record each hand mailing found (date,
carrier, proof) so the true-up can tell a late notice from a missing one (settled T2).

## TD-0012 Get the held NOPFAs mailed

```yaml
owner: Tripp
status: done
done: 2026-12-13
for: [BR-0021, LA-0024]
after: [TD-0011]
```

22 loans are past day 30 with no system record of a NOPFA. Done as standing practice: Tripp mails NOPFAs by hand
until the redesigned workflow replaces it (2026-12-13).

## TD-0013 Development: request the NOPFA at funding, without waiting for policy numbers, naming every payee

```yaml
owner: development
status: done
done: 2026-12-14
for: [DEC-0019, BR-0073, LA-0053]
```

Closed 2026-12-14 (Tripp: agreed). Replaced by DEC-0019 and BR-0073: the NOPFA is mailed once the
insurer's policies are verified and paid, and never later than 25 days after countersignature. The
origination plan builds it (ipf-portal `docs/plans/2026-12-13-post-signature-origination-master-plan.md`,
PRs 8 and 9). The text below is the original item.

ipf-portal `requestNopfaMail`: ready at funding (or by day 30 after the insured signs, whichever is first),
not at confirmed policy numbers and activation. ipf-servicing NOPFA: print every payee (gross: the
paid party; split: the billing company that received the net premium, never the retail agency) instead
of the agency's name, and allow a policy without a confirmed number. Input to the disbursement and NOPFA
redesign workstream.

## TD-0014 Development: block county mutual policies at pricing

```yaml
owner: development
status: open
for: [BR-0071, LA-0051]
```

Rewritten 2026-12-14 (Tripp: agreed). BR-0071 replaces settled A1: we do not finance county mutual
policies, so no written authorizations, release-gate check or NOPFA addressing are needed. Build: a
county-mutual flag on `carriers` and a block at extraction or pricing when a matched carrier is a Texas
county mutual (LA-0051). OQ-0001 stays open; LA-0051 is provisional on it.

## TD-0015 Development: alerts after one business day of waiting, and a daily approval queue

```yaml
owner: development
status: open
for: [BR-0072, DEC-0011, LA-0028, LA-0052]
```

ipf-borrower or ipf-portal payout-watch: alert when a payout has waited one business day for Modern
Treasury approval or with no payee; a daily list of everything waiting; and the working days from
acceptance to payout recorded per loan.
Input to the disbursement and NOPFA redesign workstream.


## TD-0016 Check the borrower portal's payoff figure against NLS and against 342.351

```yaml
owner: Claude
status: open
for: [LA-0030, BR-0026, TX-Q-0030]
```

For a few live loans: compare the portal figure with NLS's own payoff; confirm the pre-first-payment
start date (policy effective date in code, date the loan was made in 342.351(c)); confirm the refund
credit matches the Rule of 78s and that no credit under $5 is given or withheld wrongly.

## TD-0017 Send WBD one memo with the open counsel questions

```yaml
owner: Tripp
status: open
for: [TD-0002, OQ-0009]
```

The live PFA's post-maturity rate wording (TD-0002) and 25.44 delay notices (OQ-0009). The refund method
(OQ-0013) was confirmed by counsel on 2026-12-13. County mutuals (OQ-0001) are on Tripp's
research queue first (TD-0018); the per-program question (OQ-0011) is handled separately.

## TD-0018 Research: is one written authorization per county mutual enough under 651.165(b)?

```yaml
owner: Tripp
kind: research
status: open
for: [OQ-0001, BR-0071]
```

Tripp is researching this himself; it goes to counsel only if the research leaves it open.

Researched and reviewed 2026-12-13: findings and a recommendation under OQ-0001 in questions/TX.md; sources
in runs/2026-12-13-county-mutual-authorization/. Left open for Tripp to close.

## TD-0019 File counsel's written confirmation of the Rule of 78s refund path in counsel/

```yaml
owner: Tripp
status: open
for: [OQ-0013, TX-I-0005]
```

Recorded from Tripp's account (2026-12-13); the corpus has no copy of the confirmation itself.

## TD-0020 Development: an endorsement flow (Memorandum of Agreement)

```yaml
owner: development
status: open
for: [BR-0030, BR-0029, LA-0034]
```

Settled T11; the older spec needs updating. The agent starts it, the insured chooses whether to add the
increase, the Memorandum is signed, the eleven 651.154(b) figures reach the insured in writing before the
first amended payment, NLS is updated, and the insured and agent are emailed the new figures. Fix the
form's late-charge and refund-method items given only by reference (TX-I-0006).

## TD-0021 Development: a mid-term return premium flow

```yaml
owner: development
status: open
for: [BR-0029, LA-0035, BR-0062]
```

The opposite of an endorsement: premium returned on a live loan. Record it the day it arrives, post it in
NLS, re-figure the balance or schedule, and email the insured and the agent the new figures. The posting and
its figures are BR-0062 (`procedures/nls-return-premium.md`, `procedures/scripts/return_premium.py`).
The NLS posting (TC 220, TC 308 and the new PaymentAmount) is to be pressure-tested with Tripp's NLS
pressure-test skill before it is built (Tripp, 2026-12-15).

## TD-0023 Development: the day-30 void-and-reprice queue

```yaml
owner: development
status: open
for: [BR-0046, LA-0042]
```

PFAs not both signed and down-paid 30 days after being sent go to an approval queue; approving voids
through the existing path and sends the deal back to pricing. The warning points wait for the PFA
eligibility workstream (TD-0025).

## TD-0024 Claude: check the agency and partner agreements for counsel's adoption language

```yaml
owner: Claude
status: open
for: [CA-0007]
```

Find the signed agency and distribution partner agreements (Dropbox) and confirm each carries the
651.110 adoption sentence from COUNSEL-TX-2026-07-20#1 item 4.

## TD-0025 Tripp: the PFA eligibility workstream (signature and down-payment deadlines tied to the policy start date)

```yaml
owner: Tripp
status: open
for: [OQ-0020, BR-0047]
```

Separate workstream. Answers OQ-0020 and sets DEC-0012, DEC-0014 and DEC-0015.

## TD-0026 Development: block Texas Medical Liability JUA and Texas Automobile Insurance Plan policies at pricing

```yaml
owner: development
status: open
for: [BR-0041, LA-0044, BR-0056, LA-0045]
```

Flag the Texas Medical Liability Insurance Underwriting Association and the Texas Automobile Insurance
Plan Association in `carriers` and refuse a matched policy at pricing with a plain message to the agent.


## TD-0027 Development: print every PFA figure at 10 pt or larger and make the finance charge and APR stand out

```yaml
owner: development
status: open
for: [FORM-TX-PFA-LAYOUT, TX-Q-0038]
```

In `ipfa-pdf.service.ts`:
- **Figures.** Raise box A, B and C values (9 pt), the first payment date (8 pt) and the schedule of
  policies figures (7 pt) to at least 10 pt (651.153(c)).
- **Titles.** Print the FINANCE CHARGE and ANNUAL PERCENTAGE RATE box titles larger or heavier than the
  other two (651.153(b)).

No wording changes, so counsel's confirmation stands.

## TD-0028 Tripp: items for the next PFA revision with counsel

```yaml
owner: Tripp
status: open
for: [FORM-TX-PFA, BR-0020, BR-0036]
after: [TD-0002]
```

1. **NSF fee.** Drop the $30 NSF fee for Texas (BR-0020).
2. **Partner description.** A neutral description of a partner that is not a wholesale broker (an MGA).
3. **Post-maturity rate.** The post-maturity rate wording, if TD-0002 says so (TD-0003).

## TD-0029 Claude: bring the Memorandum of Agreement and any reinstatement request form into the corpus and check them

```yaml
owner: Claude
status: open
for: [FORM-TX-MOA, FORM-TX-REINSTATEMENT]
```

Find the current Memorandum of Agreement and any reinstatement request form in Dropbox. Copy them into
`forms/files/` and check them:
- **Memorandum of Agreement:** the eleven disclosures of 651.154(b).
- **Reinstatement request:** the 25.31(h) contents, with the boldface disclaimer.

## TD-0030 Tripp: give Claude cloud sessions read-only access to NLS production

```yaml
owner: Tripp
status: open
for: [LA-0035, LA-0053, LA-0052]
```

The workflow maps and audits need each loan's NLS transaction and status history: the only record of
work posted by hand in NLS. The cloud environment holds NLS credentials, but the `nls-prod` skill's
scripts are not installed there, so nothing can read NLS production. Install the skill's scripts (or an
equivalent read-only client) in the environment, confirm the credentials are production's, and keep the
production client free of any write command. Production has limited seats: the client must release its
token when done. Until then, the daily NLS snapshots in Supabase (`nls_loan_history`) stand in.

## TD-0032 Borrower portal payoff figure counts this period's interest twice

```yaml
owner: development
status: open
for: [LA-0030, BR-0026, TX-Q-0030, TD-0016]
```

ipf-borrower `calculatePayoffBalance` (`src/lib/nls/fetchLoanDetails.ts`). After the first payment the
payoff is `principal + interestBalance + perdiem × daysInCurrentPeriod + fees + late charges`. NLS's
`Current_Interest_Balance` already includes the interest earned so far in the current period, and
`Days_In_Current_Period` is the whole period (31), so the interest from the period's start to today is
counted twice. The insured is overcharged perdiem × days elapsed in the period. On NLS test loan 16 the
portal's figure (9,141.40) closed the loan but left $29.01 in suspense; the right figure (principal plus
the unpaid share of the full current period's interest, the 342.351 refund keeping interest through the
next installment date) closed loans 15 and 17 cleanly with nothing left over (runs in
`workflows/return-premium/notes/nls-runs-2026-12-13.txt`).

The fix: perdiem × days remaining in the period, not the whole period. Equivalently, principal plus the
full current period's interest less what has been paid toward it. Do not switch to NLS's own
`Current_Payoff_Balance` either: after early payments it leaves principal outstanding and the loan does
not close (test loans 8 and 14). The pre-first-payment branch (policy start date, prorated by
days ÷ 30) is untested. No production loan has been paid off yet, so no insured has been overcharged.

The same formula is in ipf-servicing (`supabase/functions/nls-sync/utils.ts`, `calculatePayoffBalance`), which
writes `nls_loan_sync.current_payoff_balance` (found 2026-12-14). That figure is printed as the payoff on the
NOITC (`_shared/notices/noitc-data.ts`), as the balance to clear on the NOC (`noc-data.ts`), as the
outstanding balance in the billing and reminder emails (`communications-scheduler/envelope.ts`,
`passes/standard-comms.ts`), and read by ipf-portal's loan pages and the public API's loans. On BPF-7410346
on 12/13 it read $4,548.46 against a correct $4,520.57 (principal $4,478.74 plus the period's $41.83): $27.89
too high, the interest earned so far in the period counted twice. Fix both copies together.
Close this item (`status: done`, `done: <date>`) when the fix ships, and update LA-0030's `build`.

## TD-0033 Return premium: revised schedule and notice to the insured, and the autopay amount

```yaml
owner: development
status: open
for: [BR-0062, LA-0035, BR-0029, TX-Q-0056]
```

When a return premium is posted (BR-0062, `procedures/nls-return-premium.md`): show the insured the revised
schedule from NLS in the borrower portal and send the 25.50(3) notice (the amount of the decrease, its effective
date and the method) the same day; set the autopay subscription's monthly amount (ipf-borrower `subscriptions`)
to the new installment. Today none of the three happens: autopay would keep debiting the old installment.
Also: NLS records the TC 220 in payment history as a PAYMENT of the return premium (a ZZ summary row), and
ipf-borrower's payment history (`fetchPaymentsFromNLS`) shows every such group as a succeeded payment, so the
insured would see a payment they never made. Show a group whose rows include TC 220 as a return premium
credit, not a payment.

## TD-0034 Refund of unearned interest after a return premium: NLS's figure is too low

```yaml
owner: development
status: open
for: [BR-0062, BR-0075, BR-0078, BR-0026, LA-0030, TX-Q-0030]
```

NLS takes BR-0062's finance charge credit (TC 308) off the last installments' interest instead of lowering every
remaining period's interest at the contract rate. A loan that runs to term is unaffected. One that ends early
afterwards (payoff or cancellation) gets too small a refund from NLS's own figures: up to about $61 on a $2,500
return on a $10,000 loan (runs in `workflows/return-premium/notes/nls-runs-2026-12-13.txt`). The payoff and
cancellation figures must recompute the unearned interest on the reduced schedule for any loan with a return
premium, and post the difference as a TC 308. Also ask Nortridge whether NLS can re-spread precomputed interest
or reverse a TC 308.
Any corrective TC 308 posting is to be pressure-tested with Tripp's NLS pressure-test skill before it is
built (Tripp, 2026-12-15).

## TD-0035 Confirm NLS's interest rate equals the PFA's APR on every live loan

```yaml
owner: Claude
status: open
for: [BR-0062]
kind: research
```

BR-0062's calculation uses the PFA's APR, and NLS's schedule is built from the rate on the NLS loan. For each live
loan compare the signed proposal's APR (ipf-portal `pricing_proposals`) with the NLS loan's rate, and the PFA's
first due date and term with NLS's. Any difference is listed before the first return premium is posted.

## TD-0036 ipf-borrower's NLS duplicate-post checks never match

```yaml
owner: development
status: open
for: [LA-0030, BR-0062]
```

ipf-borrower `src/lib/nls/client.ts` (`isRegularPaymentAlreadyPosted`, `isDownPaymentAlreadyPosted` and the
lookup near line 485) guards against posting the same payment to NLS twice by matching the MT payment order id
against payment history's `User_Reference`. NLS stores the XML's `PaymentMethodReference` in
`Payment_Method_Reference` and leaves `User_Reference` empty (NLS test, 2026-12-13/14, every row read; production
assumed the same). NLS itself accepts a repeated reference (`workflows/return-premium/notes/nls-fieldcheck-2026-12-14.txt`),
so a retried post (the `after()` post in payment/create, the retry-nls-posts cron) can credit a loan twice. Match
on `Payment_Method_Reference`, with a test fixture shaped like NLS's real response.

## TD-0037 Autopay turns a prepayment into skipped debits and posts installments to NLS twice

```yaml
owner: development
status: open
for: [BR-0060, BR-0061]
```

Tripp, 2026-12-14: "this needs to be fixed." Two faults in ipf-borrower, on the same path:

1. **A prepayment on an autopay loan becomes pay-ahead.** `src/lib/payments/processOneTimePayment.ts` (about
   line 332) records a custom, total-due or monthly payment made while autopay is active as the
   subscription's `pending_credit_amount`, and the MT webhook's settlement handler (`handlers.ts`, about line
   346) adds it on settlement. The autopay job (`src/app/api/autopay/process/route.ts`) then debits the
   installment less the credit. NLS has already applied the payment as BR-0060 says (the next installment,
   then principal), so the insured skips debits that NLS still expects. BR-0060 rejected paying ahead.
2. **The credit-covered path double-posts.** When the credit covers the installment,
   `processCreditCoveredPayment` skips the debit and posts a full installment to NLS (`postRegularPayment`).
   The money was already posted once, so NLS is credited twice.

Fix: a manual payment on an autopay loan posts to NLS (BR-0060) and creates no pending credit, and each
autopay debit is the amount NLS says is due. A BR-0061 credit is an NLS PAYMENT too, so it needs no
subscription credit either. Until fixed, a BR-0061 credit of one installment or more on an autopay loan is
held. Tripp, 2026-12-14: fix this before the first early payoff offer under the voluntary cancellation
workflow goes out (TD-0038).

Production, 2026-12-14 (read-only): 25 active subscriptions, none carrying a credit; no custom or total-due
payment has ever been made on a loan with autopay. Neither fault has run yet; the next such payment
triggers the first.

## TD-0038 Run the voluntary cancellation workflow by hand on BPF-7410346, then spec it

```yaml
owner: ops
status: open
for: [LA-0011, LA-0012, LA-0014, LA-0015, BR-0063, BR-0010]
```

Tripp designed the workflow on 2026-12-14: `workflows/voluntary-cancellation/map.md`. An insured who cancels
every policy keeps a live loan; we log the refund and its deadlines, email the insured (agency copied) that
the schedule continues until the refund arrives, and offer an early payoff: the payoff under 342.351 less the
expected gross refund, with the finance charge accrued until the refund arrives written off. Run it on Mac
and Tac (offer about $587.19 if paid by 12/22, refund due from QuoteWell by 1/23, IPG's $375 commission by
2/22) before writing rules or code. First: TD-0037 fixed; the figure checked against NLS; the write-off
posting tested in NLS test; a rule in the close for a loan that ends early. Open questions are the map's Q1
to Q5. Once the case closes, write the rules from it and update LA-0011 and LA-0012, which today cover only
policies we cancel.

## TD-0039 Development: the NLS posting for an overcharge in the amount financed (BR-0075)

```yaml
owner: development
status: open
for: [BR-0075, TX-Q-0056, TD-0021]
```

BR-0075 posts as BR-0062 does (TC 220 for R, TC 308 for C, the new installment as PaymentAmount), with two
differences not yet tested in NLS: a day-0 effective date, before the first installment (premium not yet paid
out, k = the full term), and an effective date months back (the overpayment received back, BPF-2090044's 7/29).
Extend `procedures/scripts/return_premium.py` and `procedures/nls-return-premium.md` to take the effective date
and k from BR-0075. To be pressure-tested with Tripp's NLS pressure-test skill before it is built (Tripp,
2026-12-15). BR-0075 was decided 2026-12-15. No product PR delivers this posting (ipf-portal's post-signature
origination PR 4 pays the bound amount but does not post to NLS): until it is built, after the NLS pressure
test, ops posts by hand per `procedures/nls-return-premium.md`.
BR-0078 (proposed 2026-12-15) would replace BR-0075 with the same formula; this item then serves it, with the
difference on installments already paid going to BR-0076's posting (TD-0040).

## TD-0040 Development: an NLS posting that credits the next installments in order (BR-0076)

```yaml
owner: development
status: open
for: [BR-0076, TX-Q-0058, TD-0037]
```

BR-0076 credits an error outside the amount financed to the next installment, then the one after, and so on.
BR-0061's tested posting (one PAYMENT) does that only up to one installment: NLS sends the rest to principal and
takes off the final installments (RPTEST-20261213-8). Find and test a posting that lowers the following bills in
order without touching principal or the finance charge (for example a credit held and applied bill by bill, or
the PAYMENT plus a schedule edit). Until then a credit of one installment or more goes to Tripp. To be
pressure-tested with Tripp's NLS pressure-test skill before it is built (Tripp, 2026-12-15). Built only once
BR-0076 is decided. No product PR delivers this posting: until it is built, after the NLS pressure test, ops
posts by hand per procedure (`procedures/nls-payments.md`).

## TD-0041 Development: a lower total pays the bound amount on a gross loan, and the insured's loan is repriced on both kinds

```yaml
owner: development
status: open
for: [BR-0075, BR-0065, TD-0039]
```

Gross: BR-0065 holds a lower total on a gross loan until BR-0075; once decided, pay the retail agency the bound
amount and return the difference to the warehouse. Not built: ipf-borrower's `createCreditPO` credits the full
premium and `returnWaitsForGate` (`src/lib/disbursement/payouts.ts`) handles a `total_lower` return only on a
split record; ipf-portal's post-signature origination plan puts gross pay-bound-and-return in PR 4. Split:
ipf-portal's accept-total action (`src/lib/services/payouts/actions.ts`, `AcceptTotalDialog.tsx`) pays the lower
figures and returns the shortfall, then says the borrower's loan "must be corrected in NLS by hand", with no
method; point it at BR-0075 and its procedure. BR-0075 was decided 2026-12-15. Delivered by ipf-portal PR 4 of
the post-signature origination program (gross pay-bound-and-return); the insured's NLS reprice is TD-0039, which
ops posts by hand until it is built.

## TD-0042 Development: the NOPFA names each policy's billing party on a split loan

```yaml
owner: development
status: open
for: [BR-0077, BR-0073, BR-0074, OQ-0025]
```

ipf-servicing `_shared/notices/nopfa-data.ts` sets `premiumPayee` to the retail agency's name on every notice
(its comment: revisit if direct-to-wholesaler disbursement ships), and `_shared/pdf/generate-notice-of-pfa.ts`
prints it as one string. BR-0077 needs the payee per policy from the payout record: on a split loan each policy's
billing party, every one of them for an insurer billed through several; on a gross loan the retail agency. BR-0077 was
decided 2026-12-15. Delivered by PR 9 of the post-signature origination program (planned in ipf-portal's
plans; NOPFA data, payee by rule 8), in ipf-servicing; not before counsel answers OQ-0025.

## TD-0043 Development: fix autopay before any credit or reprice is built

```yaml
owner: development
status: open
for: [BR-0062, BR-0075, BR-0076, BR-0078, LA-0035, LA-0054]
after: [TD-0037]
```

Tripp, 2026-12-15: "we need to fix autopay separately, flag that as a prerequisite for implementing any of this refund
/ return premium logic". Three faults, all in ipf-borrower (read 2026-12-15 on `main`):
1. A manual payment on an autopay loan becomes `pending_credit_amount`, so the next debits are skipped although NLS
   applied the payment (TD-0037, 1).
2. When the credit covers an installment, `processCreditCoveredPayment` (`src/app/api/autopay/process/route.ts`) posts
   a full installment to NLS with no money moving, counts it as paid and emails the insured a payment confirmation
   (TD-0037, 2).
3. `subscriptions.monthly_amount` is written only at enrollment (`src/app/api/autopay/enroll/route.ts`); nothing
   updates it after a reprice, so autopay keeps debiting the old installment (TD-0033's autopay part).
The fix: each autopay debit is the amount NLS says is due; a manual payment or a BR-0076 credit creates no
subscription credit. Until it ships, no credit under BR-0062, BR-0075, BR-0076 or BR-0078 is built, and one on an
autopay loan is held for Tripp.

## TD-0044 Development: the NLS posting when a BR-0078 credit pays the loan off

```yaml
owner: development
status: open
for: [BR-0078, TX-Q-0014, OQ-0028]
after: [TD-0043]
```

Under BR-0078 (proposed) a credit whose new installment is at or below zero pays the loan off at the balance at the
PFA's rate as of the last installment date, which is below NLS's Rule of 78s payoff (ipf-borrower
`src/lib/nls/fetchLoanDetails.ts`, copied in ipf-servicing `nls-sync/utils.ts`). Find and test the posting that closes
the loan at that figure (for example TC 220 for the balance and a TC 308 for the difference) and refunds the rest
(BR-0063). `procedures/scripts/return_premium.py` today stops on this case and sends it to BR-0026; change it once
BR-0078 is decided. Pressure-tested with Tripp's NLS pressure-test skill before it is built (TD-0021).

## TD-0045 Development: the close books return premium, overcharge credits and refunds to insureds

```yaml
owner: development
status: open
for: [BR-0062, BR-0075, BR-0076, BR-0078, BR-0063, BR-0064]
```

Read 2026-12-15 (bridgeline-close `master`). `engine/generate_journal_entries.py` and `app/jegen.py` treat every
TC 220 as a collection through Modern Treasury (DR 1024, matched to an MT settlement), so a TC 220 for return
premium or an overcharge, whose cash came from an insurer or agency, would sit unsettled and fail `cash_in_transit`.
No rule books a finance charge credit (TC 308), and a new NLS code blocks Approve through `tc_coverage`. Nothing
books a refund to an insured (2030 Borrower Refunds Payable and 1023 exist unused). Needed before the first posting
under any of these rules, BPF-2090044's included.
