# Business rules: funding stage

## BR-0057 We pay premium to the billing party, which may be the insurer, or to another payee when asked

```yaml
requirements: {TX: [TX-Q-0027]}
interpretations: [TX-I-0004]
trigger: financial_exposure
priorities:
  legal: No provision bars paying an insurer. When we do, 25.63(b)'s financing statement goes with the payment (TX-Q-0027).
  financial: Every payment still runs through the release gate and Modern Treasury approval, whoever the payee is.
  agency: The premium goes where the policy is billed, or where the agency asks, with no detour through the agency.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Never pay the insurer (BR-0023). Rejected; there is no hard prohibition, and some policies are billed by the insurer.
```

Tripp, 2026-12-13: "we will pay the insurer if that is the billing party or it is otherwise requested.
there's no hard prohibition on that". Replaces BR-0023. The payee is whoever bills the premium (agency,
wholesaler, MGA or insurer), or another party when the agency or billing party asks. A county mutual is
still notified and paid as BR-0022 requires.

A payment to an insurer carries the statement that the policy is financed and that we hold a power of
attorney (25.63(b)). The rule speaks of a check; we pay by ACH, so we send the statement with any
payment to an insurer rather than argue the difference. The NOPFA is that statement: it says the policy is financed
and that we hold a power of attorney, and it goes to the insurer as BR-0073 sets out; the payee also gets its
remittance advice. No payout is held for it (Tripp, 2026-12-14; the two stay separate actions).

## BR-0024 Every premium payout carries a statement that the policy is financed and that we hold a power of attorney

```yaml
requirements:
  TX: [TX-Q-0027]
interpretations: [TX-I-0004]
trigger: legal_deadline
priorities: {legal: Required by 25.63(b) when the payee is an insurer (BR-0057); counsel recommends it
    for every other payee too., financial: 'Another notice of our interest in the unearned premium, to
    the party that remits to the insurer.', agency: The agency sees the same statement the insurer gets.,
  insured: Neutral.}
constraints: []
decider: Tripp
status: proposed
deferred_to: disbursement and NOPFA redesign workstream
privileged: true
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: [Rely on the NOPFA to the insurer alone. Counsel called 25.63(b) arguably inapplicable to
    us.]
```

Drafted from counsel's recommendation (COUNSEL-TX-2026-01-07#3). Deferred by Tripp on 2026-12-13 to the
disbursement and NOPFA redesign. The hard part there is human: some agencies send binders and invoices
promptly and some do not, and the process has to work well for both.

## BR-0072 Premium is paid the business day the release gate opens; ops is alerted after one business day of waiting; no delay notice

```yaml
requirements: {TX: [TX-Q-0028]}
interpretations: [TX-I-0012]
decisions: [DEC-0011]
trigger: financial_exposure
priorities:
  legal: 25.44's five working days cover processing, which is complete at countersignature (TX-I-0012); paying is owed promptly.
  financial: The warehouse draw is already out; a held payout costs interest and holds the agency's money.
  agency: Paid fast; that is the product.
  insured: Their cover is paid for.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Pay within five working days or send a delay notice (BR-0025). Rejected; the time limit attaches to processing, not paying.
```

Tripp, 2026-12-13. Replaces BR-0025. The release gate decides when money may go (including BR-0065's
binder check); this rule says it goes the same business day. DEC-0011's one-business-day alert stands.

## BR-0073 Each insurer gets its NOPFA by mail at its TDI address of record, once its policies are verified and paid, or by day 25, unless its carrier is in doubt

```yaml
requirements: {TX: [TX-Q-0024, TX-Q-0025]}
interpretations: [TX-I-0002, TX-I-0011]
decisions: [DEC-0019]
trigger: legal_deadline
priorities:
  legal: The 30 days run from countersignature (TX-I-0011) and are absolute; day 25 leaves margin, and a late notice is still mailed.
  financial: Without it, unearned premium can go to the agent instead of us, and the insurer gets 120 days instead of 60 (TX-Q-0012).
  agency: The insurer sees the party actually paid; on a split payout that is the billing company, not the retail agency.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - Mail at funding, never waiting (BR-0021). Rejected; the payee isn't known until the payout, and a notice naming the wrong payee can't be corrected in v1.
  - The AM Best address. Rejected; it is often the registered agent's.
  - Email to the insurer. Rejected; notice to the insurer is by mail (OQ-0017).
  - On day 25, mail to the insurer as signed even while a carrier-change hold is open. Rejected; the insurer itself is in doubt.
  - A per-loan waiver for the notice. Rejected; day 25 is its backstop.
```

Tripp, 2026-12-14: "dec-0017 is correct". Replaces BR-0021. Designed 2026-12-13 (rounds 6 and 7) in `ipf-portal/docs/plans/2026-12-13-post-signature-origination-brief.md`; Grant reviews the build in the PRs.
- **One per insurer.** For each insurer on the loan, when every policy with it is verified (BR-0065) and its
  payout is approved in Modern Treasury, the notice is mailed. If that hasn't happened by calendar day 25 after
  countersignature (DEC-0019), it is mailed anyway, printing "TBD" for a missing policy number and the payee
  BR-0074 gives for an unpaid payee; except that an insurer with a carrier-change hold still open is blocked for
  ops instead. Ops is alerted daily from day 23 until the piece reaches the mail transport, escalating on day 27.
- **Payee.** The party actually paid, from the payout record (BR-0074).
- **Address.** The insurer's mailing address of record with TDI (reports 228 and 235), never AM Best's or the
  attorney for service. An insurer not found at TDI, or a "C/O" address, goes to ops. Lloyd's: ops enters the
  service-of-suit agent.
- **Channel.** Insurers by mail, always. Every other party in the chain (wholesaler, MGA or coverholder, the
  25.11 filer, the billing party) gets one email listing every role it plays, with the notice attached; the
  agency is not copied; our W-9 and ACH instructions go only on request through a known contact. A party with
  no email goes to ops, who enters one (saved) or skips it with a reason.
- **Dead loans.** When the payout record is closed with no premium sent (a down payment that bounced before any
  payout, a voided PFA, an ended application), no notice goes and a queued one is cancelled; if a new down
  payment opens a new record, that record carries the notice (BR-0070). A down payment that bounces after
  premium was paid still gets its notice. Anything else that looks dead goes to ops. No new loan status is needed.
- **Not built in v1:** corrected notices; a change after mailing, including a returned payout, goes to ops.

## BR-0074 Gross payouts go to the retail agency; split payouts go to the billing party, found in a fixed order

```yaml
requirements: {TX: [TX-Q-0027]}
interpretations: [TX-I-0004]
trigger: financial_exposure
priorities:
  legal: The NOPFA names who was paid (TX-Q-0024), so the payee must be right before the notice.
  financial: The system's payee was wrong on 10 of 16 payouts Modern Treasury refused; 13 gross records froze a wholesaler and 12 of those credits failed.
  agency: Gross means direct to retail; a deal a wholesaler bills is split, and its invoice is requested.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - The flow-of-funds resolver's "wholesaler first" payee step on gross loans. Rejected; dropped (its down payment collector step stays).
```

Tripp, 2026-12-13. Refines BR-0057 (pay the billing party). Gross: the retail agency, always, to its verified
payee account. Split: (1) the payout record; (2) the billing party on the invoice; (3) the billing party or
wholesaler named on the binder; (4) ops.

## BR-0065 Each loan's payout waits on one list of requirements; the binder check is on it unless the agency's setting is off, and three can be waived per loan

```yaml
requirements: {TX: [TX-Q-0024]}
trigger: financial_exposure
priorities:
  legal: The notice names the insurer and payee the binder shows, so the binder must agree with what we financed.
  financial: Paying before the binder overpaid one loan by $31, paid one whose insurer had changed, and paid seven before a binder existed.
  agency: Three facts about the agency shape the list (payee mode, who collects the down payment, whether the binder check holds the payout), so an agency that won't send binders before payment is still paid on time.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - Verify after paying (today). Rejected; the errors above.
  - Compare total premium within 5% or $500, TBD policies only (today). Rejected; it passed three real errors and raised two false alarms.
  - A per-agency upload switch that also carried the gate. Rejected; an agency that isn't gated should still be asked for binders, so we learn how often they differ.
  - One global gate setting. Rejected; Tripp set it per agency.
  - A waiver for every requirement. Rejected; countersignature, the payees' confirmation and verified accounts protect against paying without a contract, to nobody, or to the wrong account.
```

Tripp, 2026-12-14: approved. Designed 2026-12-13 (rounds 6 and 7) in `ipf-portal/docs/plans/2026-12-13-post-signature-origination-brief.md`; Grant reviews the build in the PRs. Rules 5, 7, 14 and 15 of the brief.
- **The list.** Every live payout record has: the record is live, countersigned, down payment cleared, draw settled, and a verified payee account
  (the agency's on gross, each payee's on split). A split loan adds payees confirmed (invoice confirmed and the
  plan released). Each policy financed off a quote adds "policy verified", which holds up that insurer's notice
  always and the payout when the agency's reconciliation setting is on. Payee mode and quote-or-binder are read only to build the list; the gate is every requirement that holds up the payout,
  done or waived.
- **Three agency settings.** Payee mode (split, the default, or gross). Who collects the down payment (Bridgeline,
  the default, or the agency or its distribution partner; `payment_profiles.collects_down_payment`, unchanged):
  it decides which proof ops records and whether the payout is the whole premium (Bridgeline collects) or the amount
  financed; "down payment cleared" stays today's rule: a succeeded down payment or ops' recorded receipt. The reconciliation setting (on by default for agencies added from now; existing agencies start
  off, except the two already uploading).
- **What is verified.** Every policy financed off a quote, when its binder arrives: base premium within $1,
  each tax and fee exact, MEP, dates, carrier and the parties named, read with the invoice, agency fee
  excluded. A policy financed off a binder is verified at signing. A later issued policy that differs goes to
  ops and doesn't undo verification. With the agency's setting off, binders are still compared and holds still
  go to ops; only the payout stops waiting.
- **What holds.** A carrier change, a missing policy, a higher total, a higher MEP, a lower total, and dates
  that leave the policy expiring before the final installment or starting so early an installment was already
  due. A lower MEP or other date shift is logged.
- **How a hold ends.** Ops records an outcome with its amount. A lower total on a gross loan waits for the
  lower-total rule from Tripp's return-premium work, incorporated by reference once it is decided.
- **Waivers, by a Bridgeline super admin only, never an agency, with a reason, on one payout record (a record a
  bounce closes takes its waivers with it):** the down payment clearing, the draw settling (only once the draw is initiated in Modern Treasury; the payout goes
  from the operating account while the draw is in flight, and a draw that fails afterwards is recorded on the record
  and stays in the ops queue until ops resolves it), the
  binder check (over any unverified policy, a held one included; Tripp, 2026-12-14, for flexibility). A gross lower total can be neither waived nor
  accepted until its rule exists. No waiver for countersignature, payees confirmed or payee
  accounts. A payout or notice done outside the system is recorded as done. A request to pay someone other than BR-0074's
  payee is handled one-off by ops as a payout outside the system (`manual`); the list is not rebuilt for it (Tripp,
  2026-12-14: handle these by hand until one is seen). Every payout records why it left:
  `verified`, `gate_override`, `agency_gate_off` or `manual`.

## BR-0066 Every agency is asked for its documents from countersignature, in one daily email per loan, worded by what they hold up

```yaml
requirements: {TX: [TX-Q-0028]}
trigger: experience_reminder
priorities:
  legal: Neutral.
  financial: Every late payout in the map waited on our request, not the agency's answer.
  agency: One email, one panel, one action; it says whether the payment or only the notice waits on it.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - A separate "ready to disburse" email. Rejected; a second stream for the same action.
  - Ask only agencies whose payment waits on the binder. Rejected; binders from every agency show how often they differ.
  - One wording for every loan. Rejected; an agency whose payment doesn't wait shouldn't be told it does.
  - Keep the missing-policy reminder running as its own job for agencies whose payment doesn't wait. Rejected; two jobs would each have to know the other's rule, which is the coupling this design removes. Its wording is reused instead.
```

Tripp, 2026-12-14: approved. Designed 2026-12-13 (rounds 6 and 7) in `ipf-portal/docs/plans/2026-12-13-post-signature-origination-brief.md`; Grant reviews the build in the PRs. From the first weekday run at least 12 hours after countersignature, the agent of record (collaborators
copied) at every agency gets one email each weekday listing the binder for each quote-financed policy and, on a
split loan, each policy's invoice, until everything is in. It says "confirm your payout" when any listed document
holds up the payment (BR-0065). When only the notice waits, it says "confirm policy numbers", new wording in the missing-policy
reminder's style, without that reminder's claim that the NOPFA can't go until numbers arrive, and pointing at the
same upload panel. Once the down payment has cleared, the draw has settled and only documents hold up the payment,
it also copies the agency's finance contact. One job sends both wordings; the missing-policy reminder job and the
per-agency upload switch are retired.

## BR-0070 NLS status follows the loan's progress; a down payment that bounces before payout sends the loan back to down payment pending and keeps the countersignature

```yaml
requirements: {TX: [TX-Q-0028]}
trigger: financial_exposure
priorities:
  legal: Neutral.
  financial: The payout stays shut until a down payment clears or is waived; NLS isn't reset on a loan whose premium already left.
  agency: Doesn't countersign twice.
  insured: The payment site shows the down payment as due again.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - Keep the record open and the draw out on a bounce. Deferred; draw timing and returns will be redone with the credit facility, and today's handling works until then.
  - A new NLS code per requirement. Rejected; NLS is for servicing and billing, and the list says what holds a loan up.
```

Tripp, 2026-12-14: approved. Designed 2026-12-13 (rounds 6 and 7) in `ipf-portal/docs/plans/2026-12-13-post-signature-origination-brief.md`; Grant reviews the build in the PRs. NLS keeps its four codes and today's writers: 21 at origination, 22 when a down payment Bridgeline collects is
posted (an agency- or partner-collected loan goes 21 to 23), 23 once countersigned with the draw queued, and 24 once the payout is
approved in Modern Treasury (the gross credit, or every split payout). A down payment that bounces before any
premium is paid follows today's handling: NLS goes back to 21 with the reversal, the payment site shows the down
payment as due, the payout record is closed and ops returns the draw; the countersignature is kept. A new down
payment moves the loan to 22, queues a new draw and moves it to 23, and the payout goes once every requirement is
done. A bounce after any premium was paid posts the reversal but leaves NLS where it is and alerts ops (Tripp,
2026-12-14); today's code resets it to 21, which this changes. When a draw is returned is out of scope until the credit
facility work.


## BR-0077 On a split loan the NOPFA names each policy's billing party, all of them when one insurer's policies were billed through several; on a gross loan, the retail agency

```yaml
requirements: {TX: [TX-Q-0024]}
trigger: legal_deadline
priorities:
  legal: The notice says to whom the premium was paid (TX-Q-0024). On a split loan the premium is paid to the billing party, which remits it to the insurer; the agency's commission and fee are not premium paid toward the policy.
  financial: The insurer sees the party it will deal with about the premium and any return, so unearned premium is less likely to go astray.
  agency: The retail agency is not named for its commission on a split loan.
  insured: Neutral.
constraints:
  - "split loan: each policy's billing party (the party remitting premium to the insurer), from the payout record (BR-0074); never the agency's commission or fee"
  - "one insurer's policies billed through several billing parties: the one notice names every one of them"
  - "gross loan: the retail agency (BR-0074)"
decider: Tripp
decided: 2026-12-15
questions: [OQ-0025]
effective: {from: 2026-12-15, applies_to_loans: all}
alternatives:
  - Name every party paid on the loan, the agency for its commission included. Rejected; the commission is not premium paid toward the policy.
  - Name one billing party per notice and send one notice per billing party. Rejected; BR-0073 sends one notice per insurer.
```

Proposed by Tripp, 2026-12-15: "yes, the NOPFA should only name each policy's billing party on a split loan. if
for some reason there's a NOPFA with multiple policies with one carrier financed through multiple billing
parties, I think we should name all billing parties". Decided by Tripp, 2026-12-15: "BR-0077 -- good". Refines BR-0073's "the party actually paid, from the
payout record" and follows BR-0074's payees. It is still to be checked with counsel before ipf-portal's
post-signature origination PR 9 (NOPFA data) is built; the counsel files do not settle it (OQ-0025, answered by Tripp 2026-12-15: settled without a counsel check, split loans only).

**Related: the request keeps asking after a waiver.** A Bridgeline super admin's waiver of the binder check
(BR-0065) releases the payout but leaves the policy unverified, so its insurer's notice still waits for it and
the daily request (BR-0066) keeps asking for that policy, worded "confirm policy numbers": the NOPFA needs the
policy number. Decided by Tripp 2026-12-14 as decision D40 of
`ipf-portal/docs/plans/2026-12-13-post-signature-origination-brief.md`; implied by BR-0065 and BR-0066 but not
written in either, so recorded here.

**Built today.** No. ipf-servicing's NOPFA data (`_shared/notices/nopfa-data.ts`, `premiumPayee`) prints the
retail agency's name on every notice, as one string (TD-0042).

## BR-0080 The payouts wait on eight conditions read live at gate 4; each payout is paid, failed or replaced on its own, and the loan is Funded when every payout is completed

```yaml
requirements: {TX: [TX-Q-0024, TX-Q-0028]}
trigger: financial_exposure
priorities:
  legal: The notice names the insurer and payee the documents show, so the documents must agree with what we financed before money leaves.
  financial: Nothing is paid until the money is in, the contract is complete, the documents agree and every account is verified; a failed payout never fails the loan.
  agency: The agency confirms its own figures and payouts on one screen, gross or split, instead of waiting on ops to build a plan.
  insured: Neutral.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-17, applies_to_loans: new}
alternatives:
  - One list of requirements with a released payout plan (BR-0065, decided). To be replaced; the plan release is dropped (S40) and the list becomes separate conditions.
  - Fail the whole funding record when a gross payout fails (today). Rejected; the payout is marked failed and replaced (S51).
```

Designed 2026-12-16 and 2026-12-17 in the workflow `workflows/signing-to-funded/` (state model `model.yaml`,
decisions `decisions.yaml`, ids S21 to S51). Stays proposed while the workflow is designed; once Tripp decides it,
it replaces BR-0065's requirement list and refines BR-0072. BR-0065 and BR-0072 stay in force until then.
- **Gate 4, eight conditions (S24, S33):** agency countersigned, down payment settled, warehouse draw settled, all
  documents collected, all policies confirmed, payouts confirmed, payee accounts verified, and OFAC screening clear
  (its switch off everywhere, nothing built: S56). Each is one function that computes it from its facts whenever it
  is read, never stored; the gate is read live; a milestone, once met, stays met and is recorded with its time (S21,
  S49, S101).
- **Documents (S30, S31):** a binder for every policy and, on a split loan, the billing company's invoice. A binder
  already held, or one the policy was financed off, counts; we never ask again for one we have.
- **Policies (S34 to S38):** each policy's financed, binder and invoice figures are compared, accepting $1 on the
  base premium (as BR-0065) and $0.01 on each tax and fee (S38). When they differ, the agency picks the figure (financed, binder or invoice). On a split loan the
  invoice owns the split premium. Holds other than amounts (S133 to S147, 2026-12-19), which replace BR-0065's when
  this rule is decided: dates hold when the carrier's effective date is more than 7 days off, the policy's length
  differs, or the policy ends before the last installment or starts so early an installment was already due; within
  that, the carrier's dates become the verified dates. A document MEP (rounded up to 5%) more than 5 points above the
  financed MEP holds; less is recorded. A different legal entity holds, even in the same group. A document that shows
  only a total passes within $1.
- **Payouts (S36, S39, S40, S44 to S46):** as each policy is confirmed its payouts are shown to the agency
  prefilled, gross and split alike; the agency's confirmation writes them, with no separate release; an edit, or a
  new or different account, alerts ops and starts the account unverified. No account changes once an order exists.
- **Switches (S57, S58):** down payment settled, warehouse draw settled and all policies confirmed each have a
  switch, so payouts can go early on an agency's request; it replaces BR-0065's agency binder-check setting. With
  all policies confirmed off, the agency still confirms the payouts and enters every amount.
- **Approval (S40, S50):** only in Modern Treasury; at approval each payee is emailed that its payment is on the way.
- **Paid (S51, S53):** a payout that fails or is returned before completing is marked failed on its own and a new
  order replaces it. The loan becomes Funded when every payout is completed; activity and Slack follow for every
  loan, gross or split.

## BR-0081 A down payment returned after countersignature and before any payout keeps the funding record and the draw; the insured pays again to have the PFA accepted

```yaml
requirements: {TX: [TX-Q-0028]}
trigger: financial_exposure
priorities:
  legal: Neutral.
  financial: The draw stays in Modern Treasury rather than going back and out again; nothing goes back to the warehouse for now (S42).
  agency: Doesn't countersign twice; the loan picks up where it was once the insured pays.
  insured: Told the down payment was returned and the PFA is not accepted until they pay again on the payment site.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-17, applies_to_loans: new}
alternatives:
  - Close the record and return the draw on a bounce (BR-0070, decided; ipf-borrower closeDrawOnBounce). To be replaced once this is decided.
```

Designed 2026-12-16 in `workflows/signing-to-funded/` (S14, S42, S47). Stays proposed while the workflow is
designed; once Tripp decides it, it replaces BR-0070's handling of a bounce before payout (BR-0070's NLS statuses
are unchanged). BR-0070 stays in force until then. The down payment is marked failed when Modern Treasury's
return arrives; the insured and the agency are emailed; NLS reverses the down payment and goes back to 21; the
draw stays in Modern Treasury. What ends a record whose insured never pays again is open (the nearest rule is
DEC-0015).

## BR-0082 Every insurer's NOPFA is sent at once, at the earlier of the loan becoming Funded and day 25 after countersignature; sent means the mailing vendor confirmed it; it is resent only for a new policy number or carrier

```yaml
requirements: {TX: [TX-Q-0024, TX-Q-0025]}
interpretations: [TX-I-0011]
decisions: [DEC-0019]
trigger: legal_deadline
priorities:
  legal: Day 25 from countersignature meets 25.64(a)'s 30 days from receipt and 651.165(c)'s 31 days from acceptance (S43); a notice counts as sent only when the vendor says it entered the mail.
  financial: Funded means every payee is known and paid, so the notices name the parties actually paid.
  agency: One batch per loan; the parties in the chain get the notice by email.
  insured: Neutral.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-17, applies_to_loans: new}
alternatives:
  - One notice per insurer as its policies are verified and paid (BR-0073, decided). To be replaced; all at once (S41).
  - No corrected notices (BR-0073). To be replaced; a new policy number or carrier sends a new one (S55).
```

Designed 2026-12-17 in `workflows/signing-to-funded/` (S41, S43, S52, S54, S55). Stays proposed while the
workflow is designed; once Tripp decides it, it replaces BR-0073's timing, alert days and corrected-notice line,
and DEC-0019's trigger (its 25 days are unchanged). BR-0073 and DEC-0019 stay in force until then.
- **When:** the earlier of the loan's status changing to Funded and calendar day 25 after countersignature with
  the PFA accepted, the down payment settled and the loan not ended, voided or cancelled (S60, S61, S86; a PFA
  accepted, or a down payment settled, after day 25 sends its notices that day; an accepted loan whose down payment
  has not settled at day 25 alerts ops to chase it or cancel before day 30; an ended loan sends none, and BR-0073's "looks dead" ops hold goes), for every insurer on the loan at
  once. On the day-25 path a missing policy number prints TBD and an unpaid payee is
  the expected one.
- **Alerts:** to ops from day 20; escalation at day 27 (to confirm).
- **Mail:** certified, to the insurer's TDI address of record (BR-0073, unchanged).
- **Carrier in doubt (S59):** a carrier match that is not confirmed holds that insurer's notice, on either path,
  until ops confirms the match, reviews and if needed edits the notice's fields, and approves it.
- **Email:** to every unique party among the billing company, the surplus lines agent and the MGA or wholesaler.
- **Sent:** only on the mailing vendor's confirmation of the piece, written once. The vendor is expected to move
  from LetterStream (probably to Lob); which event counts is open in the workflow (O49).
- **Resent:** only when the identifying information (a policy number, e.g. one sent as TBD) or the party it must
  reach (the carrier) changes. Amounts, dates and removed policies send nothing.
