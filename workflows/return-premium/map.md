# Workflow map: return premium

Mapped 2026-12-13 from evidence dated 2026-01-01 to 2026-12-13. Sources searched: this corpus; all 24
Bridgeline mailboxes in both domains, including partners@, support@, processing@ and payables@
(2026-03-01 on); Dropbox; Granola; Slack; Linear; Notion; ipf-portal, ipf-borrower, ipf-servicing and
bridgeline-close; production Supabase (IPF); Modern Treasury (read-only). Not reached: NLS production
transaction history (only the daily snapshots in Supabase), the Susser operating account (1018) feed, and
email attachments (the endorsement, QuoteWell's return premium invoice).

## In short

Return premium is premium an insurer gives back on a financed policy. It comes from an audit, a coverage
reduction, a policy cancelled mid-term, or a cancellation after our notice. Texas says it is ours to
receive and must be credited to the loan the day it arrives. Bridgeline has never received a true carrier
return premium. In 2026 there is one pending case and one small near-case:

- **Pending, BPF-7410346 (Mac And Tac).** The insured asked to cancel. The policy was cancelled on 11/24
  with $3,933.38 gross to return. As of 12/12 nothing had been received, and the loan was still
  performing on autopay.
- **Near-case, BPF-2090044 (Blue Prairie).** On 7/29 an agency returned $31.47 of overfunded premium.
  NLS snapshots show it was never credited to the loan.

Nothing in the system supports any step: no intake, no matching, no NLS posting, no notice to the insured,
no surplus refund, no tracking of what is still owed. Tripp does all of it by email. Three things matter
most for automating it:

1. **Where the cash lands and how we know which loan it is for.** It comes from wholesalers by ACH,
   referenced by insured and policy. The amount is known only from paperwork the agency forwards.
2. **One posting rule in NLS** with the receipt date as the effective date (BR-0053, BR-0008), plus the
   same-day notice (BR-0029).
3. **Deciding what a whole-loan voluntary cancel is.** It could be a mid-term credit with the insured
   paying on (LA-0035), or a cancellation that accelerates the loan (the Credit Loss Policy, NLS status
   26). The records and the practice disagree.

## Scope

- **Starts:** an insurer, wholesaler, MGA, surplus lines agent or agency tells us of, or sends, premium
  returned on a policy we financed.
- **Ends:** the money is posted to the loan in NLS effective the day received. The insured (and agent) are
  told the new figures the same day. Any surplus over the balance is refunded by ACH within 20 days. Any
  shortfall left after the last expected return is billed or closed out.
- **In:**
  - (a) mid-term return premium on a live loan: an audit, a reduction, one policy of several cancelled,
    a premium-reducing endorsement, an overfunded premium returned;
  - (b) the money side of a cancellation, whether the insured asked for it or we cancelled for
    non-payment: receipt, posting, surplus, shortfall.
- **Out:**
  - sending the notices of intent and of cancellation (`views/stage-cancellation.md`,
    `procedures/TX-first-cancellation.md`);
  - additional premium endorsements (workstream 3, `ipf-portal/docs/plans/2026-10-26-additional-premium-endorsements.md`);
  - borrower overpayments (BR-0027, LA-0032);
  - chasing an insurer that is late on a cancellation refund. Here that is only a pointer, to LA-0011 and
    LA-0012.

## Objectives

1. **Legal compliance.**
   - Credit the return the day it arrives, effective that day (TX-Q-0056, TX-Q-0014).
   - Tell the insured promptly (TX-Q-0033; same day by BR-0029).
   - Refund any surplus within 20 days, none under $5 (TX-Q-0015).
   - Success: every receipt posted with its receipt date and the email sent the same day.
2. **Financial protection.**
   - Every return premium owed actually reaches us: not via the agent's account current (TX-P-0035), and
     the agent's unearned commission comes back too.
   - Cash is matched to the right loan, and nothing sits unapplied.
   - Success: no receipt unapplied for more than a day, and no expected return forgotten.
3. **Agency.** Agents know what to do when an insured cancels or is audited, where to send money, and
   that they will hear from us. Today Tripp explains it case by case.
4. **Insured.**
   - They see their balance and schedule fall and understand why.
   - They stop being billed when the loan is satisfied.
   - They get any surplus back fast, to the account they pay from.

## Constraints

**Law and rules**
- **TX-Q-0056 / TX-P-0132, TX-P-0134.** A decrease is effective the day we receive the return. It is
  credited as a current payment that reduces the next payments (method 1), or with a finance charge credit
  and a revised schedule (method 2).
- **BR-0053** (decided 2026-12-13). Method 1, credited the day it arrives. Method 2 was the rejected
  alternative.
- **BR-0008 / TX-Q-0014.** The NLS effective date equals the receipt date, and finance charge stops on
  that amount that day. Decided for the cancellation stage; the same rule as BR-0053 for live loans.
- **BR-0029 / TX-Q-0033.** Any change to what the insured owes or when they owe it is emailed to them the
  same day. The agent is copied where the change came from the agency.
- **TX-P-0136 (§25.56) and BR-0054** (proposed). An amount owed to an insured may be credited to the next
  payments with written notice of the next payment. BR-0054's note says we refund in full instead and do
  not use the 25.56 route.
- **TX-Q-0015, BR-0009, DEC-0005.** A surplus over the balance is refunded by ACH within 20 days of
  receipt, none under $5. Not refunding is a licence ground (TX-P-0017).
- **TX-P-0137 (§25.8).** An insurer that knows of our PFA must tell us whenever it tells the insured or
  agent of a return premium. This is a third-party duty; the NOPFA is what gives the insurer notice.
- **Cancellation clocks.**
  - The insurer has 60 days to pay us directly (TX-Q-0010), 90 on an audit.
  - The producing agent has until day 120 if the insurer paid it, but only where we gave the NOPFA
    (TX-Q-0012).
  - A surplus lines agent has 60 days (TX-Q-0013).
  - Account current through an agent is not payment to us (TX-P-0035).
  - Tracked under BR-0006 and DEC-0004 (chase at day 45).
- **Counsel:** COUNSEL-TX-2026-07-28#2 (PFA review: refunds, cancellation, return premium) and
  COUNSEL-TX-2026-01-07#4 (what perfects the right to unearned premium). A meeting with WBD on
  2026-12-04 covered the first cancellation. Privileged; not summarized.

**Systems**
- **NLS.** Status codes 26 CARRIER REFUND PEND and 27 BORROWER REFUND PEND exist
  (`ipf-portal/src/lib/services/nls/nls-client/rest-client.ts:392-405`). No code sets them, and BRI-444
  (set 26 when the NOC is released) is in Backlog. No transaction code or recipe exists for posting a
  return premium; the known codes are 100–250 and 50x.
- **Modern Treasury.**
  - The ipf-borrower webhook handles payment orders only. An incoming payment from a wholesaler
    falls through to `unhandled_event` (`ipf-borrower/src/app/api/webhooks/mt/route.ts:123-193`).
  - There is no MT credit to a borrower anywhere, so a surplus refund has no rail. LA-0014 says it
    "would be" an ipf-borrower MT credit.
- **bridgeline-close.**
  - No posting rule exists for return premium.
  - The chart carries 1220 Unearned Premium Refund Receivables, 1230 Unearned Commission Refund
    Receivables, 1023 Borrower Refund Trust and 2030 Borrower Refunds Payable, all unused.
  - A receipt would land in the Classify residual and be booked by hand (inference).
  - Early termination is refused at Generate (D127, `_refuse_terminations`). The first loan that
    pays off with return premium will block the close until that is built.
- **Borrower portal.**
  - Shows NLS figures directly. Every history row other than a 502 is labelled "monthly"
    (`ipf-borrower/src/lib/nls/fetchPayments.ts`), so a return premium credit would read as a monthly
    payment.
  - Statuses 27–29 map to "Unknown" (`ipf-borrower/src/app/api/loan/[loanNumber]/route.ts:18-27`).
- **Agency comp.**
  - The offset fires at charge-off (31) or payoff (30), not at 26 (`ipf-servicing` `_shared/agency-comp/offset.ts`).
  - A flat cancel is a manual ledger adjustment (`ipf-portal/docs/agency-comp-ledger.md`).

**Counterparties**
- **QuoteWell** (wholesaler; Kayla Hadden, Granola 11/16 and email 12/07):
  - it returns premium to whoever remitted the original premium, so for loans we funded that means us;
  - it collects from the carrier first, then pays;
  - it sends its return premium invoice to the agent, not to us.
- **Agencies:**
  - Securance's stated practice (email 7/28): apply an overpayment to future installments, apply return
    premium to the balance, and re-amortize a large one;
  - an agency partner said returns come back short and are hard to track, because of minimum earned
    premium, short rate and filing timing (Granola, 9/30).
- **Wholesalers may take up to 120 days** to process cancellation refunds (Notion advisory note,
  2026-05-15).

**People and time**
- Tripp does every step, with Grant copied. There is no named owner for watching payables@ or matching
  inbound cash.
- "The day it arrives" needs someone to see the ACH the day it lands.

## The workflow as practiced

It has rarely run, so this section is split. Confidence: **high** = seen in data or mail; **medium** = stated
in mail or a meeting but not seen done; **low** = required by the rules, never done.

### What has happened

1. **The agency tells us the insured wants to cancel, or that premium changed** (high).
   - The agent emails Tripp. For Mac And Tac, IPG asked how to cancel (11/25).
   - Bridgeline learns of the event from the agency, never from the insurer, despite TX-P-0137.
2. **Tripp tells the agency what to do** (high; email 11/25, from a Claude artifact shared with Grant).
   - Cancel as usual and copy processing@.
   - The easiest route is for the insured to pay the loan off in the borrower portal; the refund then
     goes to the insured.
   - Otherwise the carrier's refund comes to Bridgeline: short rate, with minimum earned premium and fees
     not returned, and the insured owes any shortfall.
   - Any refund or unearned commission that reaches the agency must be sent to Bridgeline within 10
     business days.
   - This is guidance written for this one case; no template or SOP exists.
3. **The insured chooses** (high).
   - Mac And Tac would not pay off (11/30), so the return premium is to go against the balance.
   - The loan stays at NLS status 24 PERFORMING with autopay active. One installment settled on 11/27 and
     the next debit is scheduled for 12/23 (Supabase, 12/12 sync). No status 26 was set.
4. **The wholesaler issues its paperwork, routed through the agency** (high).
   - QuoteWell's cancellation endorsement and credit #10744 (12/02, billed to IPG): premium $3,750,
     commission $375, surplus lines tax $181.88, stamping fee $1.50. Gross $3,933.38; net of commission
     $3,558.38.
   - Bridgeline received it from the agency, not from QuoteWell. It was filed in Dropbox on 12/07.
5. **The wholesaler asks where to send the money; Bridgeline produces remittance instructions** (high).
   - QuoteWell asked for ACH details (12/07).
   - "ACH Remittance Instructions_2026.12.08.pdf" (Dropbox, Operations/ACH Authorization) directs
     premium, return premium and related funds to XT IPF at Cross River Bank, with the loan number,
     insured and policy number, and remittance advice to payables@.
   - Mail shows no reply sending it. Before this there was no standing instruction anywhere.
6. **Bridgeline estimates the shortfall and asks counsel how to collect it** (high).
   - Tripp expects about $500 still owed (12/03). The inferred gap is about $920 on the net credit, or
     about $545 if IPG also returns the $375 commission. Neither figure counts interest.
   - Counsel was consulted 12/02–12/04 (privileged). A collection agency was ruled out for under $1k
     (Slack DM, 11/25).
7. **Money arrives** (high for the near-case; not yet for Mac And Tac).
   - Blue Prairie: Tripp sent Securance a Modern Treasury payment link (7/28), and $31.47 arrived by ACH
     on 7/29 (MT incoming payment).
   - Mac And Tac: nothing in MT as of 12/12.
8. **It is posted to the loan** (Blue Prairie: high that it was **not** posted).
   - Tripp decided on 7/31 to apply the refund to future installments.
   - Every drop in BPF-2090044's NLS principal from June to November equals that month's billed
     principal, so the $31.47 has not reached the loan in 4.5 months.
   - Where it sits (MT, 1019, unbooked) is unknown.

### What the rules require that no one has done yet

9. **Record the expected return the day we learn of it** (low): amount, policy, source, and whether it
   comes from the insurer, wholesaler, surplus lines agent or agent. For a cancellation, open the
   receivable and its clocks (LA-0011, BR-0006).
10. **Match the incoming cash to the loan the day it lands** (low): MT incoming payment or Susser deposit
    to the loan, by the reference on the remittance.
11. **Post in NLS, effective the receipt date, as a current payment reducing the next payments** (low;
    BR-0053, BR-0008). Decide how the tax and fee components are treated (open question 4).
12. **Email the insured and the agent the new figures the same day** (low; BR-0029, LA-0035), naming the
    next payment's date and amount.
13. **Refund any surplus ≥ $5 by ACH within 20 days**, warning at day 10 and at risk at day 15 (low;
    BR-0009, DEC-0005, LA-0014).
14. **Recover the agent's unearned commission, or record why not** (low; LA-0012, the 11/25 guidance).
15. **If the return leaves a balance on a loan with no collateral left,** bill the shortfall or close out
    (low; LA-0015, DEC-0006), set the NLS status (26, then 30 or 31), and take the agency comp offset.
16. **Book it in the close** (low): receivable 1220 or 1230 at notice, cash on receipt, refund payable 2030.

## Cases traced

**BPF-7410346, Mac And Tac Industrial.** Agency IPG, wholesaler QuoteWell, carrier LIO Specialty; one GL
policy. Financed $4,903.61, minimum earned premium 25%. Marvin noted on 11/25 that the loan was
under-collateralized from signing.

| Date | Source | Event |
|---|---|---|
| 10/23 | Supabase | Down payment $865.34; settled 10/28 |
| 11/16 | Granola | QuoteWell explains it returns premium to whoever remitted it |
| 11/23–27 | Supabase | First installment $470.88 by autopay, settled |
| 11/24 | Endorsement | Policy cancelled at the insured's request, pro rata |
| 11/25 | Mail, Slack DM | IPG asks; Tripp's guidance to the agency; Tripp and Grant discuss the role, the fee and a loss under $1k |
| 11/30 | Mail | Insured declines to pay off; return premium to go against the loan |
| 12/02 | Mail, Dropbox | Endorsement and QuoteWell credit #10744 forwarded by the agency; counsel contacted |
| 12/04 | Granola | Counsel meeting (privileged) |
| 12/07 | Mail | QuoteWell: not yet collected from the carrier; asks for ACH details |
| 12/08 | Dropbox | Remittance instructions PDF created |
| 12/12 | Supabase | NLS principal $4,478.74, status 24, 0 days past due; autopay active, next debit 12/23 |

- **Elapsed:** 19 days from cancellation with no cash yet.
- **What it shows:**
  - The insurer never told us directly; the agency did.
  - The money waits on the wholesaler collecting from the carrier.
  - We had no remittance instructions until a counterparty asked.
  - The insured keeps paying meanwhile.
  - The policy left the documented path at step 3: the Credit Loss Policy would put the loan in status
    26 and accelerate it, but it was left performing.

**BPF-2090044, Blue Prairie.** Agency Securance. Premium overfunded by about $31 because the broker fee
fell at binding.

| Date | Source | Event |
|---|---|---|
| 7/13–14 | Mail | Tripp notices the overfunding and asks Securance to return it; revised binder received |
| 7/28 | Mail | Securance asks how to send it; Tripp sends his first Modern Treasury invoice link |
| 7/29 | Modern Treasury | $31.47 ACH in from Securance, "Refund Overpayment for Loan# BPF-2090044" |
| 7/31 | Mail | Tripp: apply to future installments; re-amortize when the amount is substantial |
| 6/18–11/17 | Supabase | Each principal drop equals the billed principal; no $31.47 credit |

- **Elapsed:** about 4.5 months held without being credited.
- **What it shows:** this is a premium reduction under §25.50 ("improperly calculated premium"). It was
  never posted, and nothing in the system would show that it hadn't been.

**Nearby, not return premium on our loans:**
- **Maximus Universal Protection (December, new IPG deal).** QuoteWell netted $8,194.69 of credits from
  the insured's cancelled prior policies into the new policies, after taking back $863.60 of IPG's
  commission. IPG kept that commission as earned, and Tripp accepted.
- **BPF-8996381, Academia Del Valle.** An additional premium of $78.67, collected by the agency through
  QuoteWell's processor rather than added to the loan.

## Volumes and timings

- **Carrier or wholesaler return premium received:** 0 in 2026 (MT incoming payment details; NLS
  snapshots 2026-04-22 to 12-12, 3,660 rows, 61 loans).
- **Other premium returned:** 1, an agency's overfunding refund of $31.47 (7/29).
- **Pending:** 1 (BPF-7410346, $3,558.38 net to $3,933.38 gross).
- **Unexplained principal changes in NLS** (outside installments): none that are return premium. Two
  are explained otherwise: BPF-8425553 on 5/7, a payment outside the portal; BPF-4232738 on 12/5–12/12,
  a reversal and re-post.
- **Cancellations by Bridgeline:** 0. There are no NOC mail rows and no cancellation emails queued.
  36 notices of intent to cancel went out on 11 loans, all cured or still open.
- **Book size:** 45 executed agreements. As the book grows, expect audit and endorsement returns on
  auditable policies and voluntary cancels. No base rate exists yet (estimate: low single digits a month
  within a year, unverified).
- **Timings:** carrier to wholesaler is unknown. Wholesaler payout may take up to 120 days (Notion,
  2026-05-15). Receipt to posting is 4.5 months and counting for the one receipt.

## Variations and edge cases

- **Whole-loan voluntary cancel versus one policy of several cancelled** (seen: 1 of the first kind). The
  first leaves no collateral; the second is a true mid-term reduction.
- **Gross versus net of commission** (seen: 1). The wholesaler may net the agent's commission out and bill
  the agent for it, so part of what is owed to us sits with the agency.
- **Taxes and fees in the return** (seen: 1). The surplus lines tax ($181.88) and stamping fee were
  financed. Whether they are credited to the loan, and whether the stamping fee is refundable at all, is
  not addressed.
- **Minimum earned premium and short rate** (seen: 1). The return is smaller than the unearned share of
  the premium, which creates a shortfall.
- **Return through the agency instead of to us** (stated as practice by Securance and the agency partner).
  Not valid payment for the insurer under TX-P-0035.
- **Insured pays off before the return arrives** (Tripp's preferred route, 11/25). The return then
  belongs to the insured. The wholesaler still sends it to us, because we remitted the premium, so it
  becomes a surplus refund within 20 days.
- **Audit returns** (not seen). The insurer may take 90 days; carriers collect audit premium themselves
  (QuoteWell, 10/09).
- **Risk retention groups and captives** (not seen; open in Granola 10/29 and 11/23): whether they return
  unearned premium at all.
- **Overfunding at binding** (seen: 1). An agency, not an insurer, returns premium we over-remitted.

## Pain points

- **We don't hear about it from the insurer** (every case). We depend on the agent forwarding paperwork.
  The amount, timing and payer are known only through them.
- **No remittance instructions existed until a wholesaler asked** (12/07). Payers have no standing way to
  reference which loan the money is for.
- **Received money is not applied** (Blue Prairie, 4.5 months). Nothing flags cash in MT that hasn't
  reached a loan.
- **Everything depends on Tripp** (every case). He gives guidance, decides, does the math and talks to
  counsel. A Claude artifact served as the procedure.
- **The insured keeps being billed** on a cancelled policy while the return is pending. That is correct
  under method 1 until the credit lands, but nobody has told them so.
- **Shortfall collection has never been run.** The amount is small (under $1k), and the only options
  discussed are demand letters.

## What exists today

- **Automated:** nothing for this workflow.
- **Built but unused:**
  - NLS statuses 26 and 27 and the nls-sync capture of `custom_status_code`;
  - the NOC wording telling insurers to pay us and stating that the insured owes the rest
    (`generate-notice-of-cancellation.ts`);
  - the NOPFA and NOA wording that return premium belongs to us;
  - the receivable and payable accounts in the close's chart.
- **Not built:**
  - LA-0035 (manual), LA-0011, LA-0012, LA-0014, LA-0015 (not built), LA-0013 (manual);
  - TD-0021 (development item, open);
  - BRI-444 (set status 26 at NOC, Backlog);
  - the close's refund and recovery rules (`bridgeline-close/SPEC.md` §5.5, §5.6, §10; D127).
- **Plans:**
  - the additional premium spec excludes decreases (D3) and leaves a refund across a loan family manual
    (D15);
  - the loan servicing events brief (2026-12-06) describes return premium to agencies;
  - the email copy deck has a placeholder "#27 Borrower Refund Notification (v2)";
  - no return premium spec exists.
- **Documents (Dropbox):**
  - Collection Policy (2026-03-04): 60 days, unearned commission, 20-day surplus refund;
  - Credit Loss Policy FIN-CL-001 (2026-01-28): status 26 accelerates maturity and writes off unearned
    interest; charge-off 45 days after the final refund;
  - NLS maturity and write-off scripts (2026-03-09, placeholders);
  - ACH Remittance Instructions (2026-12-08).
- **Skills:**
  - none covers receiving or posting return premium;
  - `bridgeline-agency-comp` says a voluntary cancel repaid by return premium ends in status 30 and
    triggers the commission offset;
  - `nls-prod` lists the statuses but gives no posting recipe.

## Contradictions

1. **Mid-term credit or acceleration for a voluntary whole-loan cancel.**
   - LA-0035 includes "a policy cancelled by the insured mid-term" and BR-0053 credits it as a current
     payment, so the insured pays on.
   - The Credit Loss Policy puts a cancelled loan in 26 CARRIER REFUND PEND, accelerates maturity and
     writes off unearned interest.
   - Practice on Mac And Tac: still status 24, autopay running.
2. **Crediting method.**
   - BR-0053 (12/13) chose method 1 and rejected method 2's revised schedule.
   - Tripp's 7/31 practice: apply to future installments, and re-amortize when the amount is substantial.
     Re-amortizing is method 2.
3. **Money owed to the insured: credit forward or refund.**
   - BR-0054's note (proposed) says money owed to an insured is refunded in full, never credited to
     later payments.
   - On 7/31 Tripp chose to credit the overfunding forward. Under §25.50, though, that is a premium
     reduction, not money owed to the insured, so method 1 applies. The two records need to say which is
     which.
4. **"The day it arrives" versus practice.**
   - BR-0053 and BR-0008 require same-day posting.
   - The one receipt is unposted after 4.5 months.
5. **Who tells us.**
   - TX-P-0137 puts the duty on the insurer.
   - In practice the agent forwards the wholesaler's paperwork, and the wholesaler bills the agent, not
     us.
6. **Unearned commission.**
   - The 11/25 guidance, the Collection Policy and LA-0012 say the agent returns it.
   - In Maximus, Tripp accepted IPG keeping commission QuoteWell took back. That was on policies we did
     not finance, so it is consistent in substance, but the rule for our own loans has not been tested.
7. **The close.** A loan paid off by return premium would be refused at Generate (D127) until early
   termination is built.

## Open questions for the spec

1. **What happens to a loan whose only policy is cancelled?**
   - Why it matters: it decides the NLS status, whether billing continues, whether interest stops,
     agency comp, and the close.
   - Options: credit and keep billing (LA-0035, today's practice); or accelerate with status 26 (Credit
     Loss Policy).
   - Who: Tripp.
2. **Method 1 only, or re-amortize above a threshold?**
   - Why: it decides what NLS posting does and what the email says.
   - Options: BR-0053 as decided; or Tripp's 7/31 threshold, which would need a superseding rule.
   - Who: Tripp.
3. **Where return premium is paid, and how payers reference it.**
   - Why: it decides what we can match automatically.
   - Options: the 12/08 Cross River (MT) instructions on every NOPFA and remittance; a per-loan
     reference; virtual accounts.
   - Who: Tripp and ops.
4. **Taxes, fees and commission in a return.**
   - Is the surplus lines tax and stamping fee credited to the loan?
   - Do we expect the gross amount from the wholesaler or net of commission, with the rest from the
     agent?
   - Why: it sets the expected amount, and so the shortfall and the receivable.
   - Who: Tripp; counsel only if the statute is unclear.
5. **What we record before the money comes.**
   - Why: without an expected return, nothing can be late.
   - Options: a receivable per policy entered by ops from the endorsement; or extend LA-0011's tracker to
     mid-term returns.
   - Who: Tripp.
6. **Who sees incoming cash the day it lands, and what alerts if it is unapplied.**
   - Why: "the day it arrives" is a legal deadline.
   - Options: MT incoming payment webhook plus a Slack alert; a daily match in the close; a person on
     payables@.
   - Who: Tripp.
7. **The surplus refund rail.**
   - Why: it has a 20-day legal limit, and today there is no MT credit to a borrower.
   - Options: an ipf-borrower MT credit to the insured's account on file; by hand in the MT dashboard.
   - Who: Tripp and development.
8. **The insured and agent notice.**
   - Why: it has a same-day deadline (BR-0029); the content must give the next payment's date and amount
     (TX-P-0136 if 25.56 is used).
   - Options: a new co-branded or Bridgeline-voice email. Under the C7 rule, a balance reduction is not a
     delinquency notice, so it could be co-branded.
   - Who: Tripp.
9. **Shortfall collection after a voluntary cancel.**
   - Why: it happens on every cancel because of minimum earned premium and short rate.
   - Options: keep the schedule; demand letter (LA-0015); write off under a floor.
   - Who: Tripp (counsel was consulted 12/04).
10. **The live case now.** Not a spec question, but a decision for this week.
    - BPF-7410346's next autopay debit is 12/23, and the return premium is not in.
    - Who confirms with QuoteWell that the remittance instructions reached them, and how the $3,558.38 or
      $3,933.38 will be posted when it lands?
    - Who: Tripp.
11. **The unapplied $31.47 on BPF-2090044.** Post it now, as a current payment effective 7/29, and tell
    the insured? Who: Tripp, ops.

## Evidence log

- **Corpus:**
  - read the workstream 4 brief, TX-Q-0056, TX-Q-0010/12/13/14/15, TX-Q-0033, TX-Q-0058, TX-P-0132–0137,
    TX-P-0035, BR-0053, BR-0054, BR-0008, BR-0009, BR-0006, BR-0027, BR-0029, DEC-0004/5, LA-0011–0015,
    LA-0035, TD-0021, `procedures/TX-first-cancellation.md`;
  - counsel cited by issue ID only.
- **Mail:** 24 mailboxes, 2026-03-01 to 12-13, three sweeps (the term list is in scratch). Threads read
  in full: Mac And Tac (IPG, QuoteWell), Blue Prairie (Securance), Maximus, Academia Del Valle, and the
  notice of intent to cancel threads. Not reached: attachments; anything after 12/07 on Mac And Tac.
- **Dropbox:** found the Collection Policy, Credit Loss Policy, NOC form, NLS scripts, ACH Remittance
  Instructions (12/08) and the Mac And Tac endorsement. No tracker exists.
- **Granola:**
  - QuoteWell's routing rule (11/16) and its audit premium practice (10/09);
  - the agency partner on short returns (9/30);
  - risk retention groups and captives (10/29, 11/23);
  - counsel on 12/04, cited by date and firm only.
- **Slack:**
  - Grant's research post (8/11; no return premium ledger exists);
  - the Tripp–Grant DM (11/25);
  - two bot messages on BPF-7410346 with empty text.
- **Linear:** BRI-444, BRI-437, BRI-626, BRI-475, BRI-476. None covers return premium.
- **Notion:** one advisory note (2026-05-15). No SOP.
- **Code:** all four repos, grep of return, returned and unearned premium and related terms; hits listed
  above. Nothing found that posts or tracks return premium.
- **Supabase:**
  - nls_loan_sync and nls_loan_history (3,660 rows), payments, subscriptions, agreements, mail_outbox,
    mail_requests, communication_outbox, reconciliation_records, activities;
  - spot checks on BPF-7410346 and BPF-2090044 on 12/13.
- **Modern Treasury:** incoming payment details (1 ever), payment orders (89 credits, none to a
  borrower).
- **Not reached:** NLS production transaction history (the nls-prod scripts are missing in this session)
  and the Susser 1018 feed. A return paid by check or to Susser would not show in anything read.
