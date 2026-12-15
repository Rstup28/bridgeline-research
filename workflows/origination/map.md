# Workflow map: after signature: verify, pay, notify

Mapped 2026-12-13 from evidence dated 2026-06-01 to 2026-12-13. This is the framing map for the whole
post-signature origination workflow. It sits above the NOPFA map (`workflows/nopfa/map.md`), which stays the
detailed map of the notice itself and is not repeated here.

Specced 2026-12-13: `ipf-portal/docs/plans/2026-12-13-post-signature-origination-brief.md` (decisions recorded here as
TX-I-0011, TX-I-0012, BR-0065, BR-0066, BR-0070 and BR-0072 to BR-0074 (BR-0065, BR-0066, BR-0070 and BR-0073 decided 2026-12-14), DEC-0019, LA-0049, LA-0050, LA-0052 and LA-0053).

Sources searched: all Bridgeline Outlook mailboxes in both domains plus partners@, support@, processing@ and
payables@; Dropbox (XT IPF); Granola (Tripp's account); Slack; Linear; Notion; production Supabase (read-only);
Modern Treasury (a read-only pull of 89 credit orders, April to December, reused from the NOPFA audit); TDI's
public reports site; ipf-portal, ipf-borrower, ipf-servicing and bridgeline-close at their 2026-12-10 to 12-12
heads; the skills `manual-disbursement`, `payout-statements`, `bridgeline-flow-of-funds` and `bridgeline-nopfa`;
this corpus. Not reached: NLS production, Modern Treasury approval history (who approved or denied, and when),
Grant's and Adam's meetings, mail attachments, phone calls, Gmail and Teams.

## In short

After an agency countersigns a PFA, three things have to happen for every policy on the loan: we check the bound
policy against what we financed (verify), we pay the premium to the right parties (pay), and we tell every insurer
by mail that the policy is financed and who was paid (notify). All three read the same three facts: the bound
policy facts, the chain of parties between the insured and the insurer, and the payment instructions. Today those
facts arrive mostly in one email: the invoice and binder an agency sends when Tripp asks for them. They are then
re-keyed by hand into Modern Treasury, a JSON file, a remittance PDF and a NOPFA.

Since 2026-11-10, 18 of the 34 loans paid were paid by hand in Modern Treasury, outside the system. Only 2 split
loans have gone through the Payouts card. On 10 of the 16 system credits that ops denied, the system had picked
the wrong payee. Every payout missed the five-working-day clock (BR-0025) after payment moved from the agency to
the billing party; before that, June to October was 15 on time out of 15. Verification is a policy-number capture
step, not a terms check, and it gates only the notice, never the payment. No table holds the party chain: it is
spread across four unlinked tables plus free text, and no insurer address of record comes from TDI.

What matters most for automating it: one record per loan of the parties in the chain and their servicing
addresses, fed by TDI for insurers; asking for the binder and invoice on day 0, not when Tripp gets to it; and a
verified-terms record that the payout, the NOPFA and later servicing all read.

## Scope

- **Starts:** the agency countersigns the PFA (`agreements.broker_signed_at`). This is acceptance, and it starts
  both the five-working-day payout clock and the 30-day notice clock (Tripp, 2026-12-13, definitive).
- **Ends:** every financed policy is verified or its difference is decided; the premium is paid to the right
  parties with the statements sent; every insurer has been mailed a NOPFA naming the payee; every other party in
  the chain has its email copy; and the records (portal, NLS, Dropbox) say so.
- **Out of scope, with pointers:** quoting, pricing and signing (the origination stage view); the mail vendor's
  internals (NOPFA map); endorsements and return premium after funding (workstreams 3 and 4); agency comp
  (`bridgeline-agency-comp`); servicing after funding, except a binder that arrives after the payout.

## Objectives

In the order of the servicing priorities:

1. **Legal compliance.**
   - Each insurer gets a NOPFA by mail at its own address, naming who was paid, by day 30 after countersignature.
     Success: every loan mailed by day 25 (Tripp's backstop), none late.
   - Premium is paid within five working days of countersignature, or the insured and agent are told of the
     delay. Success: every loan paid on time, or its delay notice sent before day 5.
   - Each payout carries the financing statement.
2. **Financial protection.**
   - Money goes to the party that bills the policy, to a bank account confirmed independently, once, and never twice.
   - What we financed matches what was bound, or a person decides the difference.
   - Every insurer and §25.11 surplus-lines filer is armed to return unearned premium to us.
3. **Agency experience.** One request on day 0 for everything we need, the agency confirming figures once, and
   payees paid without chasing us. Success: no agency chases funds; no loan waits on a request we were late to send.
4. **Insured experience.** Coverage is never at risk because premium is late. Success: no carrier non-payment
   notice on a financed policy.

## Constraints

**Law and rules** (Texas; corpus IDs):
- TX-Q-0024, BR-0021, DEC-0010, LA-0024: one NOPFA per insurer, at its own address (never an agent or MGA), naming
  the party that received the net premium; never waits for a policy number. TX-P-0152 (§25.31(e)) lists the six
  items the form must carry, including policy number and the person paid.
- TX-Q-0025: the corpus counts the 30 days from the insured's signature ("received", §25.64(a)), reading
  acceptance as the countersignature. **Tripp decided on 2026-12-13 that the clock starts at countersignature.**
  The corpus needs a superseding record (see Contradictions).
- BR-0025, DEC-0011, LA-0026, LA-0027, LA-0028, OQ-0009 (interim: send delay notices): pay within five working
  days of acceptance or notify the insured and agent before day 5; alert ops after one business day of waiting.
- BR-0057: pay the billing party, which may be the insurer, or another payee when asked.
- BR-0024, LA-0029: a financing statement goes with each payout (required when we pay an insurer).
- BR-0022, LA-0025, OQ-0001: a county mutual is notified and paid directly unless it authorizes otherwise in
  writing. Not built.
- BR-0037, OQ-0018 (interim: allow under the agent's attestation, with a placeholder that is never blank): a PFA
  may go out with a policy number to follow.
- BR-0040: a PFA is never changed after it is sent; a change means void and re-send. Before signature only;
  nothing in the corpus says what a bound-terms difference after signature means.
- TX-Q-0013: a surplus-lines agent returns gross unearned premium within 60 days of notice of cancellation, which
  is why the §25.11 filer is in the chain.
- OQ-0017: whether email notice to a carrier or surplus-lines agent counts. Tripp decided 2026-12-13: insurers by
  mail always; email is acceptable to every other party.

**Decided by Tripp on 2026-12-13** (constraints on the spec; not yet recorded in the corpus):
- Both clocks start at agency countersignature.
- A NOPFA fallback at day 25 after countersignature if the policy is not yet verified, printing "TBD" for a
  missing policy number (as the PFA does).
- The NOPFA always goes by mail to the carrier; email to every other party in the chain is acceptable.
- The payee on the NOPFA comes from the payout record, never from the agency.
- Insurer addresses always come from the TDI address of record, never AM Best (which often holds the registered
  agent's address).
- A Lloyd's routing table (the service-of-suit agent named in the policy) and stored servicing addresses per
  counterparty.

**Systems:**
- Modern Treasury holds every bank account. Every credit needs a second person to approve it: the person who
  creates or edits an order cannot approve it, so Tripp's orders are approved by Frances or Franklin.
- The warehouse draw settles a median 3 working days after countersignature (range 2 to 5, n=36). That leaves
  about 2 working days of the five for everything else.
- The `disbursement_outbox` row and the draw are created when the down payment is submitted, normally before
  countersignature (ipf-portal `queue-disbursement.ts:152-239`).
- Spec 2 Phase 2 (agency upload, AI invoice reading, agency confirmation panel, request job) is built.
  `features.payout_uploads` is on for IPG and the demo agency since 2026-12-11, and `job.payout_docs_request_scheduler`
  is on since 2026-12-11; the job acts only on loans countersigned from 2026-12-14. No upload has arrived yet (0 rows).
- NLS never records a disbursement (`postDisbursements`, TC 506/508, has no caller). bridgeline-close books
  payouts from the Modern Treasury feed.

**TDI data** (`notes/tdi.md`, fetched 2026-12-13):
- There is no per-company lookup a program can use.
- The public reports site has undocumented JSON endpoints that return whole reports with no key or CAPTCHA:
  report 228 (authorized insurers, 2,304 rows, mailing address kept apart from the attorney for service) and
  report 235 (surplus lines, 420 rows, an explicit mailing-address column; 129 rows are "C/O" a law firm or
  Lloyd's America).
- Report 220 (Lloyd's syndicates) has no address.
- The NAIC number is missing on about 600 rows and is not unique, so the key should be the TDI number.
- TDI publishes no terms for automated use, and the endpoints could change.

**Counterparties:**
- Agencies answer an invoice request in 11 minutes to 19 days.
- Agency invoice terms can be as short as about 10 days (Tripp, MT meeting 2026-12-08).
- CRC requires a W-9 and a copy of the PFA before it treats us as a finance company (BPF-3366368, 12-08).
- QuoteWell may issue a different bank account per invoice (Ascend). It has told us its notice address
  (service@) and remittance address (accounting@).
- Binders usually omit the commission and often omit surplus-lines tax, stamping fee and wholesaler fees. IPG
  removes the commission from QuoteWell quotes.

**People and time:**
- Tripp does every hand step: the request email, the split, the counterparty set-up, the orders, the statements,
  the NOPFA and the NLS status.
- Frances or Franklin approves orders and makes the verification calls.
- Requests go out from tripp@, payouts from payables@ and NOPFA emails from processing@: three mailboxes for one loan.

## The workflow as practiced

Working days (WD) count from agency countersignature, day 0. Two regimes exist: **gross** (Securance, BDA,
Tonnu, the "preferred" agencies) and **split** (every other agency since 11-10: net premium to the billing party,
commission and any agency fee to the retail agency).

1. **Down payment submitted; payout record and warehouse draw created** (system, usually before day 0).
   - The outbox row is stamped gross or split by `disbursement_payout_mode_for` (migration 0289).
   - For gross, the payee is frozen from the application's wholesaler or the agency (`resolveFlowOfFunds`). That
     wholesaler field records who brought the deal, not who bills it.
   - Evidence: code-pay F1-F12; data §2.

2. **Agency countersigns** (agency, in SignWell; day 0).
   - Insured signature to countersignature: median 0 days, but up to 36 (BPF-4187384), 20 (BPF-2426316) and 8
     (BPF-6336208).
   - NLS moves to `2. PREMIUM DISB PEND`. Nothing starts a payout clock or a notice clock.
   - Evidence: data §2; code-pay F2, F16.

3. **Draw settles** (Modern Treasury; median day 3).
   - Gross: the system creates the credit to the frozen payee the same minute.
   - Split: Slack says "build the payouts". Evidence: data §2; case BPF-9134542.

4. **Ask the agency for the invoice, commission, fee and binder** (Tripp, by hand from tripp@ or payables@).
   - One email per loan, no template, sent when Tripp gets to it: day 4 (BPF-3366368), day 6 (BPF-3694578, 12-11
     at 17:03 CT), day 10 (BPF-2981982).
   - It asks for the commission rate, any agency fee, the wholesaler's invoice "to confirm payment instructions",
     and a binder where the loan was financed off a quote. From 11-19 it also attaches a flow-of-funds summary
     (`bridgeline-flow-of-funds`) for the agency to approve.
   - Nothing in the system sends it. The Phase 2 request job will, from 12-14, for IPG.
   - Evidence: mail notes; `manual-disbursement` references/requests.md; cases A and B.
   - Variation: QuoteWell sends its invoice with ACH details at binder stage. The agency's first answer can be wrong
     (BPF-4232738: a $200-per-policy fee corrected an hour later).

5. **The invoice, binder and confirmation arrive** (agency, by email).
   - Most agencies answer within an hour once asked. Slow ones took 4 days (BPF-1404485, BPF-1740093) and 19 days
     (BPF-7737063: one IPG contact out twice, four reminders).
   - The invoice is the only source of who bills each policy, their payment instructions and the split.
   - Files are saved to Dropbox at payment time, if at all: of 16 hand-paid loans, 6 have a binder filed and 10 an
     invoice.
   - Evidence: mail notes; files-skills B1; case BPF-7737063.

6. **Set up a new payee** (Tripp creates it in Modern Treasury; Frances or Franklin calls to confirm).
   - The instructions come from the invoice, a wire form (RSI) or an email (QuoteWell changed its account by
     email after a call).
   - The one recorded callback against a published number found a mismatch: CRC's routing number on its flyer
     differed from its website (11-17).
   - In the portal, `payee_accounts` gets the account only when the Payouts card is used. CRC's was created and
     marked verified 23 days after it was paid (BPF-3366368), and RSI has none (BPF-7737063).
   - No W-9 is collected from any payee. There is no written procedure; Tripp asked for an SOP on 11-10.
   - Evidence: meetings-chat; mail notes; code-pay F17-F20; case A.

7. **Compute the split** (Tripp, by hand or with `manual-disbursement`).
   - Net premium = premium + billing-party fees + SL tax + stamping − commission, to the billing party.
     Commission plus agency fee goes to the agency. The agency fee is found as the draw minus the invoice totals.
   - The figures are re-keyed into a JSON loan file. The agency confirms in writing.
   - Evidence: `manual-disbursement`; mail notes.

8. **Pay** (Tripp, then a second approver, in Modern Treasury).
   - Gross: the system credit is approved, or denied when the payee is wrong or the deal is split. There were 16
     denials and 3 cancellations in November.
   - Split by hand: two ACH CCD orders typed into Modern Treasury with no `bl_` metadata (18 loans). Split through
     the Payouts card: ops enters the invoice, builds the plan, and the sweeper creates the orders (2 loans).
   - The portal and NLS do not learn about hand payouts. Outbox rows sit `failed` or `credit_sent`, and NLS
     `PERFORMING` is set by hand. There is no way to record "already paid", which risks a second payment
     (BPF-6336208).
   - Evidence: data §4; code-pay F21-F29; meetings-chat.

9. **Send the statements** (Tripp, from payables@, after both orders are released).
   - A Remittance Advice PDF goes to the billing party and a Commission Statement PDF to the agency
     (`payout-statements`); almost nobody replies. Gross payouts get only the system's agency email.
   - No financing statement (BR-0024) goes with any payout, and the insured gets nothing.
   - Evidence: files-skills A2; code-pay F23, F35.

10. **Verify the binder** (system for TBD and quote-only policies; nobody for the rest).
    - The binder goes through the reconcile flow: the agent uploads it, the agency uses the panel, or ops uploads it.
      `reconcile-pfa-details` reads 6 fields and gates on 4: carrier (≥85% name similarity), total premium (±5% or
      ±$500), and the effective and expiration dates.
    - It starts a median 4.9 calendar days after countersignature (0 to 22). 7 loans were paid before it existed.
    - A match writes back only the policy number. A mismatch posts to #dev-alerts and holds the NOPFA request;
      nothing else.
    - Policies that had a number at signing are never checked (Phase 2 decision D8).
    - No hand step compares premium, taxes, fees, MEP or dates either.
    - Evidence: code-verify V1-V23; data §3; meetings-chat (Marvin's review of 49).

11. **Notify** (Tripp, with `bridgeline-nopfa`; see the NOPFA map).
    - Hand-mailed notices go out in batches around days 18 to 28, after the payment has confirmed the payee. The
      payee is taken from the remittance advice. The address is the TDI address of record from Tripp's saved lists.
    - Email copies go to the §25.11 filer and intermediaries from processing@.
    - The system's request fires on verification and has never mailed a notice. Its payee is always the agency, and
      its address is AM Best.
    - Evidence: NOPFA map; cases BPF-7737063 (mailed the day after payment), BPF-3366368 (mailed to Newhall, payee
      CRC), BPF-2090044 (mailed day 28 with the bound amount).

12. **Clean up records** (Tripp; engineers patch the outbox).
    - NLS status to `PERFORMING`, outbox rows fixed in batches, files saved to the Dropbox loan folder.
    - Evidence: `manual-disbursement`; post-origination audit 2026-11-15.

## Cases traced

Timelines in scratch (`map-origination/cases/A.md`, `B.md`); WD from countersignature.

- **BPF-9134542** (Securance, gross, 3 policies). Draw and gross credit day 3. Three binders uploaded and verified.
  Approved in Modern Treasury 100 seconds later, completed day 4. No email at all on the loan. No NOPFA mailed by
  day 8. The hand NOPFA draft names CRC as payee (Securance was paid), says "quote only" although binders with
  numbers existed, and dates from the insured's signature. Shows that the gross path works when the payee is right,
  and that the notice is detached from both.
- **BPF-7737063** (IPG; attributed to QuoteWell, billed by RSI). The system credit to QuoteWell was denied on day 3.
  Both binders were verified by day 12. Payment waited only on the RSI invoice, asked through one IPG contact who was
  out twice. Paid by hand on day 17, 2.5 hours after IPG approved the flow of funds. RSI has no payee account record
  and no recorded verification call. NOPFA mailed the next day. Shows that payment waits on the invoice, not the
  binder.
- **BPF-3366368** (IPG; financed Admiral, bound Newhall; billed by CRC). Carrier mismatch flagged day 2, still open on
  day 37. Paid by hand to CRC on day 6 regardless. CRC's payee account was created 23 days after payment. NOPFA
  mailed by hand to Newhall with CRC as payee, which the system would have sent to Admiral. CRC then asked for a W-9
  and the PFA. Shows that verification does not stop a payment, and that the chain pushes back on us.
- **BPF-2981982** (IPG; billed by CRC; first automated split). Draw day 3, then nothing for 7 WD. Tripp asked IPG for
  the invoice on day 10; it came in 80 minutes. CRC was set up and marked verified in the same minute, the plan
  released, and the payouts sent and approved. The binder was verified on day 9 and the system queued a NOPFA that
  has not mailed (day 18). Shows that the request, not the agency, is the bottleneck.
- **BPF-2090044** (Securance gross; Kinsale via Brown & Riding). Paid day 3 against a quote. Binder on calendar day
  22 after chasing. The check flagged a false −9.3% (taxes and fees missing from the binder) and missed the real
  difference (the broker fee $30 lower), so we overpaid about $31, unwound by a Securance refund through a Modern
  Treasury invoice. NOPFA day 28. Shows that the premium check misfires both ways.
- **BPF-3694578** (IPG; Admiral via QuoteWell and Houston Specialty via Amwins; open now). Gate open since day 4. Tripp
  asked IPG for both invoices on Friday 12-11 at 17:03 CT, day 6; no reply found. Amwins has no billing-company or
  payee record in the portal. **Unpaid at 7 WD, past the five-day clock with no delay notice.** The NOPFA could
  already go: both policy numbers were verified 12-08 and the payees are known.

## Volumes and timings

From production Supabase and the Modern Treasury pull, live loans countersigned 2026-06-01 to 2026-12-13
(`notes/data.md`):

| Measure | Value |
|---|---|
| Loans / policies | 38 / 56 (1.47 per loan; max 4) |
| By month | Jun 3, Jul 2, Aug 1, Sep 3, Oct 6, Nov 17, Dec 6 to date |
| How the money went | system gross 14; Payouts card split 2; hand split 18; unexplained 1 (BPF-2357168); unpaid 3 |
| Draw settled | median day 3 (2 to 5) |
| Premium sent | median 3.5 WD (−1 to 17); system gross 3; hand split 4.5 |
| Paid within 5 WD | 28 of 34; all 6 late are November splits (17, 10, 9, 8, 6, 6 WD) |
| Binder check started | median 4.9 calendar days (0 to 22); 15 of 31 after day 5 |
| Binder differences | 7 loans: carrier change 1, premium −9 to −10% 2 (taxes and fees missing), date shifts 3 (one of 13 days); 9 silent premium differences within tolerance (up to −8.3%) |
| System credits denied or cancelled | 16 denied + 3 cancelled; wrong payee on 10 of 16 |
| Net premium by hand to | QuoteWell 11, Amwins 3, RSI 2, CRC 2 |
| Party chain links per policy | carrier 89%; AM Best mailing address 79%; MGA 88%; billing company 2 loans; TDI address, SL filer, Lloyd's agent 0 |

At November's pace (17 loans, about 25 policies) the workflow handles roughly 15 to 20 loans and 25 to 30
policies a month. A hand split takes 1 to 2 hours of Tripp's time per loan (Tripp to Grant, 2026-11-20).

## Variations and edge cases

- **Gross vs split.**
  - Set per agency by "preferred" status. In the data it is `payment_profiles.direct_pay_eligible` or the payout
    confirmation.
  - Securance, BDA and Tonnu are gross. IPG asked for split. New agencies are split.
  - Every November miss of the five-day clock is a split loan.
- **Billing party is not the application's wholesaler.** IPG's agency record is linked to QuoteWell, so every IPG
  loan is labelled QuoteWell while Amwins, RSI or CRC bill it (10 loans). Agent of record can differ too (RSI
  billed BPF-1740093 under Belus, IPG's parent).
- **Several billing parties on one loan** (BPF-3694578: QuoteWell and Amwins). **Several invoices from one party**
  (BPF-6106293: two Amwins invoices; BPF-3366368: two CRC invoices, one order).
- **Agency fees:** found as the draw minus the invoice totals. IPG adds $500 (BPF-4211226) or $200 per policy.
- **Financed on a quote:** 3 loans with no policy number at signing (BPF-3366368, -3880353, -7153264), all still
  unresolved.
- **Carrier changed at binding** (BPF-3366368). **Effective date moved 13 days** (BPF-3880353).
- **Binder after payment** (7 loans; BPF-2090044 on day 22, BPF-5791507 on day 16).
- **Paid before countersignature** (BPF-6336208, by hand the day before). **Paid outside Modern Treasury**
  (BPF-2357168: ePayPolicy from payables@; outbox says paid 10-30, before the system credit was created and denied).
- **Four-party chain** (BPF-2357168: retail IPG → wholesaler U.S. E&O/IGP → program administrator Norman-Spencer →
  carrier ISMIE). The system could not model it.
- **Lloyd's** on about 1 loan in 5.
  - TDI's syndicate list has no address and is missing syndicate 1609 (BPF-2426316).
  - The skill routes to Lloyd's America or the service-of-suit agent named in the policy.
  - Lloyd's "isn't handled" in the system (Weekly Sync 10-13); no ticket exists.
- **Admitted vs surplus lines:** an admitted carrier means no §25.11 filer copy (open on BPF-3694578, Houston
  Specialty).
- **Policy in force before paying a late-effective policy:** Tripp asked QuoteWell's service@ (BPF-4187384, answered in 35
  minutes).
- **Bank account changes by email** (QuoteWell to Ascend; a different account per invoice).

## Pain points

- **The request is late.** Nothing asks for the invoice and binder on day 0. Tripp asks when he gets to it, day 4 to
  day 10, and the draw has already used 3 of the 5 working days (all six late payouts; BPF-3694578 now).
- **Re-keying.** The same invoice lines are typed into a JSON file, Modern Treasury's form, the remittance advice
  and the NOPFA. Bank numbers are read back digit by digit (every hand split, 18 loans).
- **Wrong payee by default.** The system's gross payee comes from the attribution field, and ops denies and redoes
  it by hand (10 of 16 denials).
- **Hand payouts leave the records wrong.** Outbox, portal and NLS don't learn of them; engineers patch rows in
  batches; nothing marks a loan "already paid" (BPF-6336208, BPF-4187384, BPF-2981982).
- **Verification is weak and silent.**
  - Only TBD policies are checked, on 4 facts, with a tolerance that hides real fee errors.
  - Of Marvin's 49 reviews, 3 passed with a real error (BPF-9510040), 6 passed only because of the tolerance,
    and 2 were false flags.
  - Alerts go to an engineering channel.
  - Unresolved differences sit for weeks (BPF-3366368, day 37).
- **Payee verification is thin.** A phone call recorded as free text, sometimes after payment (CRC, 23 days later);
  no W-9; the one real callback found a mismatch.
- **One person.** Tripp is on every step, in three mailboxes, and the payee list exists only in a skill's reference file.
- **The notice waits for the payment.** Hand NOPFAs go out once the payee is confirmed, in batches near day 28.

## What exists today

- **Automated and live:**
  - The outbox and warehouse draw; the release gate (live, countersigned, down payment cleared, draw settled;
    split adds plan released and accounts verified).
  - The gross credit with a frozen recipient; Modern Treasury approval and webhooks; NLS `PERFORMING` at approval.
  - The payouts sweeper; payout-watch (`not_countersigned`, `split_unplanned`, `draw_to_return`).
  - Binder reconciliation for TBD policies; missing-policy reminders (counted from PFA creation, `missing`
    status only).
  - AM Best carrier feed; carrier matcher and review queue.
  - Bookkeeping from the Modern Treasury feed (bridgeline-close).
- **Built, partly live:** Spec 2 Phase 1 (Payouts card: invoice entry, build, payee accounts with phone
  verification, manual-payout record `executed_via='manual'`); used on 2 loans.
- **Built, just switched on, unused:** Spec 2 Phase 2 (agency upload panel, AI invoice reading, agency
  confirmation, request job from 12-14). On for IPG. AI reading untested on real invoices (Adam, 12-11). It reads no
  remit-to address.
- **Built, switched off:** the NOPFA mail pipeline (`mail.nopfa` off since 11-11; vendor API refusing calls).
- **Not built:**
  - The five-day clock, delay notice and 1-business-day alert (LA-0026/27/28).
  - The financing statement with payouts (LA-0029). Spec 3 payout emails (BRI-588, backlog).
  - The preferred-agency setting (BRI-584).
  - County mutual handling (LA-0025).
  - A party-chain record: `loan_parties`, proposed in the 2026-11-15 audit.
  - A verified-terms record.
  - Any TDI data. Lloyd's routing. A §25.11 filer field.
  - W-9 handling. Payee mailing addresses (`billing_companies` has a name and a remittance email only).
  - Line-by-line binder matching (proposed 12-08, no decision). Endorsements (draft spec v4).
- **Skills doing it by hand:**
  - `manual-disbursement` (pay; its `payees.md` is the only payee registry).
  - `payout-statements` (statements); `bridgeline-flow-of-funds` (split proposal; two-party model, dates from
    `executed_at`).
  - `bridgeline-nopfa` (notice, with its `routing.md` registry of about 20 carriers and 7 wholesalers, and TDI
    lists saved by hand: E&S and Authorized refreshed 12-04, SL-agent CSV and syndicate list from 06-17).
- **Plans:**
  - `docs/plans/2026-11-15-post-origination-audit.md` (audit and the `loan_parties` proposal);
    `2026-11-16-post-origination-process-map.md` (spec 5 binder reconciliation = later).
  - Spec 2 briefs, plans and decisions (built); spec 3 brief (not built); `docs/flow-of-funds-architecture-spec.md`.
  - `Notice_Routing_Logic_v27` (Dropbox, 2026-06-22: two-layer record, counterparty registry, reconciliation
    target state; its payee and timing rules are superseded).
  - `2026-12-11-policy-terms-research-plan.md` (on a branch only).

## Contradictions

1. **When the 30 days start.**
   - Tripp: countersignature (2026-12-13, definitive).
   - Corpus TX-Q-0025 and DEC-0010: the insured's signature, because the rule's "received" comes before the
     statute's "accepted".
   - `bridgeline-flow-of-funds`: `executed_at`. The NOPFA skill's drafts date from the insured's signature.
   - Countersignature has lagged the insured's signature by up to 36 days.
2. **Who the payee is.**
   - Tripp and practice since 11-10: whoever the invoice names, read from the payout record.
   - v27 §1.2(G): derived from the agency's preferred status, never the disbursement record.
   - The system's resolver: the application's wholesaler or the agency.
   - The NOPFA generator: always the agency. The flow-of-funds skill: the PFA's wholesaler label.
3. **The NOPFA fallback day.** Tripp: day 25. v27: day 20. Corpus DEC-0010: at funding, by day 30.
4. **Policy number on the notice.** Tripp and BR-0021: send with "TBD". v27: a hard prerequisite per policy. The
   system: waits for a verified number.
5. **Insurer address.** Tripp and practice (the skill): the TDI address of record. The system: AM Best mailing or
   domicile, which `recipients.ts` calls the "address of record".
6. **What verify means.**
   - Code: policy-number capture for TBD policies; gates the NOPFA only.
   - v27 §2.3: exact premium with taxes and fees, MEP ±2%, dates, counterparties; never blocks.
   - The 11-16 process map: binder reconciliation later.
   - Practice: no terms check by anyone.
7. **Clock anchors in reminders.** Missing-policy reminders count from PFA creation; the payout-docs job and
   payout-watch from countersignature; the five-day rule from acceptance. `review_required` loans fall through both
   reminder jobs.
8. **Payment instructions and verification.** The Phase 2 decisions say an agency upload never adds an account to a
   company on file and a super admin verifies by phone. Practice: Tripp sets up counterparties in Modern Treasury
   directly, and the portal record is created after the fact or never.
9. **The flag state.** The ipf-portal CLAUDE.md says `job.payout_docs_request_scheduler` is seeded off; production
   has it on since 12-11.

## Open questions for the spec

1. **The corpus record for the clock.** Countersignature is decided; TX-Q-0025 and DEC-0010 need superseding
   records saying so, and why the rule's "received" is read as the fully executed agreement. Matters because every
   deadline and alert keys on it. Who: Tripp (the corpus update), with counsel if he wants the reading confirmed.
2. **When to ask for the binder and invoice.** At countersignature (day 0), at down payment, or at signature?
   - Matters because the request is the bottleneck: agencies answer within an hour, but we ask on day 4 to 10.
   - Options: the Phase 2 request job from day 0 for every agency; an ask at signing; a standing arrangement with
     each billing party to send invoices to us directly.
   - Who: Tripp.
3. **What the binder check compares, and what a difference does.**
   - Which facts: premium line by line, taxes and fees, MEP, dates, carrier, policy count, parties.
   - What tolerance; which policies (all, or only TBD).
   - Whether a difference holds the payout, the notice, or neither. Who decides it, and by when.
   - Matters because today the check misses real errors and stops nothing. Who: Tripp.
4. **What invalidates a financed policy after signature.** A carrier change, a premium change past a threshold, a
   date move, a policy dropped: which mean a new notice, a refund, a re-paper or nothing? BR-0040 covers only before
   sending. Who: Tripp, possibly counsel; overlaps workstreams 3 and 4.
5. **The party-chain record.** One record per policy naming each party and its role:
   - roles: insurer, MGA or coverholder, wholesaler, billing party, §25.11 filer, Lloyd's service-of-suit agent,
     county mutual, retail agency;
   - its source (binder, invoice, TDI, agency) and whether confirmed;
   - each party's servicing addresses (notice, remittance, return premium, cancellation) and emails.
   Build on `loan_parties` (2026-11-15 audit) or v27 §2.4? Who maintains it, and how a new counterparty is added.
   Who: Tripp, then engineering.
6. **The TDI address table.**
   - Pull reports 228 and 235 on a schedule (how often), keyed on the TDI number.
   - On a miss: re-pull, then a person.
   - How to handle "C/O" addresses, insurers outside TDI's lists, and a change detected between refreshes.
   - Whether to ask TDI about automated use.
   Who: Tripp, engineering.
7. **Lloyd's routing.** Service-of-suit agent from the policy, Lloyd's America as the default, or both? Where the
   syndicate-to-agent table comes from, since TDI's list has no address. Who: Tripp.
8. **Payee verification standard.**
   - A callback on an independently sourced number, by someone other than the person who entered it, before the
     first payment.
   - W-9 required? Re-verify on any change of account?
   - Matters because bank details arrive by email and one callback already found a mismatch.
   Who: Tripp.
9. **Gross vs split ownership.** Keep it per agency (preferred status), or per loan? Who sets it, and where
   (BRI-584)? Who: Tripp, Grant.
10. **The five-day clock in the system.** A timer from countersignature with a delay notice to the insured and agent
    before day 5 (OQ-0009's interim position), an alert after one business day (DEC-0011), and a holiday calendar.
    What counts as "processing" when we wait on the agency's own invoice? Who: Tripp (OQ-0009), maybe counsel.
11. **The NOPFA trigger.**
    - Earliest of verified-and-paid, or day 25.
    - What the day-25 notice prints when the split payee is not yet known. The intended billing party from the
      binder? "To be paid to"?
    - The re-notice when the payee or carrier differs.
    Who: Tripp.
12. **Chain emails.** Which parties get a copy (wholesaler, MGA, §25.11 filer, billing party), from which mailbox,
    with what attachments (NOPFA, W-9, the PFA, our remittance instructions)? Do we answer CRC-style onboarding
    requests in advance? Who: Tripp.
13. **Hand payouts during the build.** Record them through `executed_via='manual'` so the outbox, NLS and the NOPFA
    payee stay true, or keep the skill path? Who: Tripp, Adam.
14. **The financing statement with each payout** (LA-0029). Attach the NOPFA itself to the remittance email, or a
    separate statement? Who: Tripp.
15. **County mutuals** (LA-0025, OQ-0001). In scope for the first build or later? Who: Tripp.

## Evidence log

| Source | Searched | Found | Gaps |
|---|---|---|---|
| Corpus | CLAUDE.md, workstreams §1-2, funding and origination stage views, records listed above | 25 records cited | Settlement label behind TX-Q-0025 not traced |
| Outlook | 3 strict sweeps across all mailboxes, about 52 threads read in full | Requests, invoices, wire instructions, callbacks, W-9 request, remittance emails | Attachments, Gmail, Teams, calls |
| Dropbox | per-loan folders (43), Operations, TDI data folder, specs | 16 loans with statements; no trackers; TDI files dated 12-04 and 06-17; v27 only | Invoices and binders not opened (bank data) |
| Granola | Tripp's meetings, 14 cited | Hand-payout steps, decisions 11-16, TDI 08-20, Lloyd's 10-13 | Grant's and Adam's meetings |
| Slack | DMs, payments, dev-alerts, agent-jobs, updates | Marvin's 49-record review, launch steps, Phase 2 rollout | Bot alert text empty in search |
| Linear / Notion | BRI-584, 585, 586, 588, 425, 121, 24, 365, 346, 606, 615, 298 | Status of specs 1-3; SOP request | No Lloyd's or TDI issue; Notion holds task titles only |
| Supabase | outbox, agreements, payments, extractions, reconciliation, payouts, invoices, payee and carrier tables | Counts and timings above | NLS not reached |
| Modern Treasury | 89 credit orders (reused pull) | 36 hand split orders, 16 denials, 3 cancellations | Approval history not pulled |
| TDI | reports site, open data, SLTX | Reports 228 and 235 pullable as JSON | Legacy host unreachable (502) |
| Code | three product repos and bridgeline-close | File paths in scratch notes | Production env values; deploy state |
| Skills | 4 skills and their references | The hand procedure for pay, statements, split, notice | Version history |

Raw notes and case timelines: the session scratchpad (`map-origination/notes/*.md`, `cases/A.md`, `cases/B.md`),
not committed.
