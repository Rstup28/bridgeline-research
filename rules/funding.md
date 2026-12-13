# Business rules: funding stage

## BR-0021 The NOPFA goes to every insurer at funding, names who received the net premium, and never waits for a policy number

```yaml
requirements: {TX: [TX-Q-0024, TX-Q-0025]}
interpretations: [TX-I-0002]
decisions: [DEC-0010]
trigger: legal_deadline
priorities:
  legal: The 30-day limit runs from the insured's signature and is absolute; a late notice is still mailed, because not mailing guarantees the breach.
  financial: Without it, unearned premium can go to the agent instead of us, and the insurer gets 120 days instead of 60 (TX-Q-0012).
  agency: The insurer sees the party it will hear from about the premium; on a split payout that is the billing company, not the retail agency.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-13, applies_to_loans: all}
alternatives:
  - Wait until policy numbers are confirmed. Rejected; a quote-based PFA can wait past day 30.
  - Mail at activation (down payment settled). Rejected; activation can fall after day 30.
superseded_by: BR-0063
```

Settled C1 and A3, with the payee clarified by Tripp on 2026-12-13. One notice per insurer, to the
insurer's own address, never an agent or MGA (TX-Q-0024). The payee named is the party that received
the net premium: on a gross payout, the agency or wholesaler paid; on a split payout, the billing company
for that insurer's policies. The retail agency, paid only its commission on a split payout, is not named.
Notice is by mail; email to a carrier or a surplus lines agent is not notice, and an MGA's address is not
the insurer's (OQ-0017, answered 2026-12-13). Evidence: proof of mailing for each piece, as for the NOITC.

The disbursement and NOPFA workflow is being redesigned as a separate workstream, informed by this stage.

## BR-0022 A county mutual is notified and funded directly; the payout refuses an agent or MGA without written authorization

```yaml
requirements: {TX: [TX-Q-0026]}
questions: [OQ-0001]
trigger: legal_deadline
priorities:
  legal: 651.165(b) is specific to county mutuals; paying the agent without authorization is a breach on every such loan.
  financial: Paying the wrong party puts the premium at risk.
  agency: The agent is not paid for a county mutual policy without the mutual's written say-so.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Rely on knowing we finance no county mutuals. Rejected; the system checks every carrier.
```

Settled A1 and T6: a county-mutual flag on the carrier; the release gate refuses paying an agency or MGA
for that carrier without a written authorization on file, and the NOPFA goes to the county mutual.

## BR-0023 We pay premium to the agency or a billing party, never to the insurer

```yaml
requirements:
  TX: [TX-Q-0027]
interpretations: [TX-I-0004]
trigger: financial_exposure
priorities: {legal: Keeps 25.63(b)'s check statement out of play (TX-I-0004)., financial: 'One payment
    path, run through the release gate and Modern Treasury approval.', agency: The agency or billing party
    remits to the insurer as it does today., insured: Neutral.}
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: '2026-12-10', to: '2026-12-13', applies_to_loans: all}
alternatives: [Pay insurers directly. Never done.]
superseded_by: BR-0057
```

Settled A6. A county mutual (BR-0022) is the exception the law forces.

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
payment to an insurer rather than argue the difference.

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

## BR-0025 Premium is paid within five working days of acceptance; ops is alerted after one business day of waiting

```yaml
requirements: {TX: [TX-Q-0028]}
decisions: [DEC-0011]
questions: [OQ-0009]
trigger: legal_deadline
priorities:
  legal: 25.44's five working days from acceptance (the agency's countersignature), Monday to Friday without federal bank holidays.
  financial: The warehouse draw is already out; a held payout costs interest and holds the agency's money.
  agency: Paid fast; that is the product.
  insured: Their cover is paid for.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-13, applies_to_loans: all}
alternatives:
  - Measure by hand when asked. Rejected; measure from production (A2).
superseded_by: BR-0062
```

Settled A2, A4, A5 and C23. The release gate decides when money may go; this rule is about how long it
takes. Whether a delay notice must go to the insured and the agent when the gate holds for the agency's
own missing step is OQ-0009 (meanwhile: send it).

## BR-0062 Premium is paid the business day the release gate opens; ops is alerted after one business day of waiting; no delay notice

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

## BR-0063 Each insurer gets its NOPFA by mail at its TDI address of record, once its policies are verified and paid, or by day 25

```yaml
requirements: {TX: [TX-Q-0024, TX-Q-0025]}
interpretations: [TX-I-0002, TX-I-0011]
decisions: [DEC-0017]
trigger: legal_deadline
priorities:
  legal: The 30 days run from countersignature (TX-I-0011) and are absolute; day 25 leaves margin, and a late notice is still mailed.
  financial: Without it, unearned premium can go to the agent instead of us, and the insurer gets 120 days instead of 60 (TX-Q-0012).
  agency: The insurer sees the party actually paid; on a split payout that is the billing company, not the retail agency.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, to: 2026-12-13, applies_to_loans: all}
alternatives:
  - Mail at funding, never waiting (BR-0021). Rejected; the payee isn't known until the payout, and a notice naming the wrong payee can't be corrected in v1.
  - The AM Best address. Rejected; it is often the registered agent's.
  - Email to the insurer. Rejected; notice to the insurer is by mail (OQ-0017).
superseded_by: BR-0067
```

Tripp, 2026-12-13. Replaces BR-0021.
- **One per insurer.** For each insurer on the loan, when every policy with it is verified (BR-0065) and its
  payout is approved in Modern Treasury, the notice is mailed. If that hasn't happened by calendar day 25 after
  countersignature (DEC-0017), it is mailed anyway, printing "TBD" for a missing policy number and the payee
  BR-0064 gives for an unpaid payee. Ops is alerted daily from day 23 until the piece reaches the mail
  transport, escalating on day 27.
- **Payee.** The party actually paid, from the payout record (BR-0064).
- **Address.** The insurer's mailing address of record with TDI (reports 228 and 235), never AM Best's or the
  attorney for service. An insurer not found at TDI, or a "C/O" address, goes to ops. Lloyd's: ops enters the
  service-of-suit agent.
- **Channel.** Insurers by mail, always. Every other party in the chain (wholesaler, MGA or coverholder, the
  25.11 filer, the billing party) gets one email listing every role it plays, with the notice attached; the
  agency is not copied; our W-9 and ACH instructions go only on request through a known contact. A party with
  no email goes to ops, who enters one (saved) or skips it with a reason.
- **Dead loans.** When the payout record is closed with no premium sent (a down payment that bounced before
  any payout, a voided PFA, an ended application), no notice goes and a queued one is cancelled. A down
  payment that bounces after premium was paid still gets its notice. Anything else that looks dead goes to
  ops. No new loan status is needed.
- **Not built in v1:** corrected notices; a change after mailing, including a returned payout, goes to ops.

## BR-0064 Gross payouts go to the retail agency; split payouts go to the billing party, found in a fixed order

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

## BR-0065 No payout until every financed policy is verified against its binder, with recorded overrides

```yaml
requirements: {TX: [TX-Q-0024]}
trigger: financial_exposure
priorities:
  legal: The notice names the insurer and payee the binder shows, so the binder must agree with what we financed.
  financial: Paying before the binder overpaid one loan by $31, paid one whose insurer had changed, and paid seven before a binder existed.
  agency: Asked once, early, for the documents payment waits on; the finance contact is copied once only documents remain.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, to: 2026-12-13, applies_to_loans: all}
alternatives:
  - Verify after paying (today). Rejected; the errors above.
  - Compare total premium within 5% or $500, TBD policies only (today). Rejected; it passed three real errors and raised two false alarms.
superseded_by: BR-0068
```

Tripp, 2026-12-13. The design is in `ipf-portal/docs/plans/2026-12-13-post-signature-origination-brief.md`;
Grant reviews it in the PRs.
- **What is verified.** Every policy financed off a quote, when its binder arrives: base premium within $1,
  each tax and fee exact, MEP, dates, carrier and the parties named, read with the invoice, agency fee
  excluded. A policy financed off a binder is verified at signing. A later issued policy that differs goes to
  ops and doesn't undo verification.
- **What holds.** A carrier change, a missing policy, a higher total, a higher MEP, a lower total, and dates
  that leave the policy expiring before the final installment or starting so early an installment was already
  due. A lower MEP or other date shift is logged.
- **How a hold ends.** Ops records an outcome with its amount. A lower total on a gross loan waits for the
  lower-total rule from Tripp's return-premium work, incorporated by reference once it is decided.
- **Overrides, by a Bridgeline super admin only, never an agency.** Turn an agency's uploads off (no request,
  no gate); override the gate on one loan with a reason; or record a payout or notice as done outside the
  system. Every payout records why it left: `verified`, `gate_override`, `agency_gate_off` or `manual`.

## BR-0066 Documents are requested from countersignature, in one daily email per loan

```yaml
requirements: {TX: [TX-Q-0028]}
trigger: experience_reminder
priorities:
  legal: Neutral.
  financial: Every late payout in the map waited on our request, not the agency's answer.
  agency: One email, one panel, one action; it lists only what payment waits on.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, to: 2026-12-13, applies_to_loans: all}
alternatives:
  - A separate "ready to disburse" email. Rejected; a second stream for the same action.
superseded_by: BR-0069
```

Tripp, 2026-12-13. From the first weekday run at least 12 hours after countersignature, the agent of record
(collaborators copied) gets one email each weekday listing the binder for each quote-financed policy and, on a
split loan, each policy's invoice, until everything is in. Once the down payment has cleared and the draw has
settled, the same email says payment waits on these documents and also copies the agency's finance contact.
Every request and reconciliation email says payment needs the binder and/or invoice.

## BR-0067 Each insurer gets its NOPFA by mail at its TDI address of record, once its policies are verified and paid, or by day 25, unless its carrier is in doubt

```yaml
requirements: {TX: [TX-Q-0024, TX-Q-0025]}
interpretations: [TX-I-0002, TX-I-0011]
decisions: [DEC-0017]
trigger: legal_deadline
priorities:
  legal: The 30 days run from countersignature (TX-I-0011) and are absolute; day 25 leaves margin, and a late notice is still mailed.
  financial: Without it, unearned premium can go to the agent instead of us, and the insurer gets 120 days instead of 60 (TX-Q-0012).
  agency: The insurer sees the party actually paid; on a split payout that is the billing company, not the retail agency.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Mail at funding, never waiting (BR-0021). Rejected; the payee isn't known until the payout, and a notice naming the wrong payee can't be corrected in v1.
  - The AM Best address. Rejected; it is often the registered agent's.
  - Email to the insurer. Rejected; notice to the insurer is by mail (OQ-0017).
  - On day 25, mail to the insurer as signed even while a carrier-change hold is open. Rejected; the insurer itself is in doubt.
```

Tripp, 2026-12-13, round 6. Replaces BR-0063, which it repeats with two changes: a carrier-change hold open
on day 25 sends that insurer's notice to ops, and a bounced down payment no longer makes a loan dead.
- **One per insurer.** For each insurer on the loan, when every policy with it is verified (BR-0068) and its
  payout is approved in Modern Treasury, the notice is mailed. If that hasn't happened by calendar day 25 after
  countersignature (DEC-0017), it is mailed anyway, printing "TBD" for a missing policy number and the payee
  BR-0064 gives for an unpaid payee; except that an insurer with a carrier-change hold still open is blocked for
  ops instead. Ops is alerted daily from day 23 until the piece reaches the mail transport, escalating on day 27.
  The notice has no waiver; day 25 is its backstop.
- **Payee.** The party actually paid, from the payout record (BR-0064).
- **Address.** The insurer's mailing address of record with TDI (reports 228 and 235), never AM Best's or the
  attorney for service. An insurer not found at TDI, or a "C/O" address, goes to ops. Lloyd's: ops enters the
  service-of-suit agent.
- **Channel.** Insurers by mail, always. Every other party in the chain (wholesaler, MGA or coverholder, the
  25.11 filer, the billing party) gets one email listing every role it plays, with the notice attached; the
  agency is not copied; our W-9 and ACH instructions go only on request through a known contact. A party with
  no email goes to ops, who enters one (saved) or skips it with a reason.
- **Dead loans.** When the payout record is closed with no premium sent (a voided PFA, an ended application,
  or ops closing it), no notice goes and a queued one is cancelled. A down payment that bounces before any
  payout leaves the record open (BR-0070). A down payment that bounces after premium was paid still gets its
  notice. Anything else that looks dead goes to ops. No new loan status is needed.
- **Not built in v1:** corrected notices; a change after mailing, including a returned payout, goes to ops.

## BR-0068 Each loan's payout waits on one list of requirements; the binder check is on it unless the agency's setting is off, and three can be waived per loan

```yaml
requirements: {TX: [TX-Q-0024]}
trigger: financial_exposure
priorities:
  legal: The notice names the insurer and payee the binder shows, so the binder must agree with what we financed.
  financial: Paying before the binder overpaid one loan by $31, paid one whose insurer had changed, and paid seven before a binder existed.
  agency: Two settings per agency (payee mode and whether the binder check holds the payout), so an agency that won't send binders before payment is still paid on time.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Verify after paying (today). Rejected; the errors above.
  - Compare total premium within 5% or $500, TBD policies only (today). Rejected; it passed three real errors and raised two false alarms.
  - A per-agency upload switch that also carried the gate (BR-0065). Rejected; an agency that isn't gated should still be asked for binders, so we learn how often they differ.
  - One global gate setting. Rejected; Tripp set it per agency.
  - A waiver for every requirement. Rejected; countersignature, the payees' confirmation and verified accounts protect against paying without a contract, to nobody, or to the wrong account.
```

Tripp, 2026-12-13, round 6. Replaces BR-0065. The design is in
`ipf-portal/docs/plans/2026-12-13-post-signature-origination-brief.md` (rules 5, 7, 14 and 15); Grant reviews
it in the PRs.
- **The list.** Every loan has: countersigned, down payment cleared, draw settled, and a verified payee account
  (the agency's on gross, each payee's on split). A split loan adds payees confirmed (invoice confirmed and the
  plan released). Each policy financed off a quote adds "policy verified", which holds up that insurer's notice
  always and the payout when the agency's reconciliation setting is on (the default). Payee mode and
  quote-or-binder are read only to build the list; the gate is every requirement that holds up the payout,
  done or waived.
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
- **Waivers, by a Bridgeline super admin only, never an agency, with a reason, per loan:** the down payment
  clearing, the draw settling, the binder check. No waiver for countersignature, payees confirmed or payee
  accounts. A payout or notice done outside the system is recorded as done. Every payout records why it left:
  `verified`, `gate_override`, `agency_gate_off` or `manual`.

## BR-0069 Every agency is asked for its documents from countersignature, in one daily email per loan, worded by what they hold up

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
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - A separate "ready to disburse" email. Rejected; a second stream for the same action.
  - Ask only agencies whose payment waits on the binder (BR-0066 with the upload switch). Rejected; binders from every agency show how often they differ.
  - One wording for every loan. Rejected; an agency whose payment doesn't wait shouldn't be told it does.
```

Tripp, 2026-12-13, round 6. Replaces BR-0066. From the first weekday run at least 12 hours after
countersignature, the agent of record (collaborators copied) at every agency gets one email each weekday listing
the binder for each quote-financed policy and, on a split loan, each policy's invoice, until everything is in.
It says "confirm your payout" when any listed document holds up the payment (BR-0068) and "confirm policy
numbers" when only the notice waits. Once the down payment has cleared, the draw has settled and only documents
hold up the payment, it also copies the agency's finance contact. The per-agency upload switch and the
missing-policy reminder are retired.

## BR-0070 NLS status is read from the loan's requirements; a down payment that bounces before payout sends the loan back to down payment pending and keeps the draw

```yaml
requirements: {TX: [TX-Q-0028]}
trigger: financial_exposure
priorities:
  legal: Neutral.
  financial: No second draw and no second countersignature after a bounce; the payout stays shut until a down payment clears.
  agency: Doesn't countersign twice.
  insured: The payment site shows the down payment as due again.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Close the record and return the draw on a bounce (today's code). Rejected; draw mechanics will be redone with the credit facility, and a redraw adds a second cycle for nothing.
  - A new NLS code per requirement. Rejected; NLS is for servicing and billing, and the list says what holds a loan up.
```

Tripp, 2026-12-13, round 6. NLS reads 21 until the down payment is submitted, 22 once it is (the agency can
countersign only after this), 23 once countersigned with the draw queued, and 24 once the payout is approved
in Modern Treasury (the gross credit, or every split payout). When a down payment bounces before any premium is
paid, NLS goes back to 21 (the payment site already does this with the reversal), the payment site shows the
down payment as due, and the countersignature, the payout record and the draw are kept; only "down payment
cleared" returns to waiting (BR-0068). A new down payment moves the loan to 22 and straight on to 23, and the
payout goes once it clears if every other requirement is done. A bounce after premium was paid reverts nothing.
When a draw is returned is out of scope until the credit facility work.
