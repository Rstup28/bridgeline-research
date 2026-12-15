# Business rules: cancellation stage

What we do when a loan goes to cancellation, within Texas law. Each rule names the requirements it
satisfies, by state; numbers come from decision records (`decisions/cancellation.md`).

Each decided rule records who decided it and when; `status: proposed` waits for Tripp, and `deferred_to` names the workstream that will settle it.

## BR-0001 Tripp approves every NOITC and every cancellation before anything is mailed

```yaml
requirements: {TX: [TX-Q-0001, TX-Q-0002, TX-Q-0005]}
trigger: legal_deadline
priorities:
  legal: A wrongful cancellation (wrong ground, cure date short, or default already cured) is the most serious servicing error we can make. A person checks each one.
  financial: Cancelling ends cover and starts the unearned premium recovery; doing it by mistake costs us the loan and the relationship.
  agency: The agent hears from us before the client loses cover by mistake.
  insured: A human looks at every case before cover is at stake.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-12, applies_to_loans: all}
superseded_by: BR-0018
alternatives:
  - Automatic NOITC and NOC on the ladder with no approval. Rejected; volume is small and the cost of a wrong cancellation is high.
  - Approve the NOC only. Rejected 2026-12-11; the NOITC sets the cure date the NOC depends on.
```

Each NOITC and each NOC appears on the daily approval queue. A decision not to cancel is recorded too:
who, when, why. Settled ledger T4 (cancellations) and 2026-12-11 (NOITCs).

## BR-0002 The NOITC goes by mail to the insured and the agent the day it is approved, with a cure date at least 11 days after mailing

```yaml
requirements: {TX: [TX-Q-0002, TX-Q-0003, TX-Q-0004, TX-Q-0008]}
interpretations: [TX-I-0001, TX-I-0002]
decisions: [DEC-0001, DEC-0002]
questions: [OQ-0007]
trigger: legal_deadline
priorities:
  legal: The 10-day cure period runs from the actual mailing date; DEC-0002 keeps a day of margin and the check is against the mailing date, not the generation date.
  financial: The NOITC is the first step to recovering unearned premium (TX-I-0002); a defective one can cost the collateral.
  agency: The agent gets the same notice the same day and can help the insured cure.
  insured: As much cure time as the ladder allows; the T+1 to T+16 emails run alongside.
constraints: []
decider: Tripp
decided: 2026-06-30
effective: {from: 2026-06-30, to: 2026-12-12, applies_to_loans: all}
superseded_by: BR-0019
alternatives:
  - Email the NOITC. Rejected; the statute requires mailing (TX-I-0001).
  - Print the cure date before mailing and mail whenever the cart is approved. Rejected; a late mailing shortens the statutory period.
```

Requested at T+1, mailed once Tripp approves, never after DEC-0001's last day. One piece to the insured
and one to the agent; for a TMLIUA policy a third copy to TMLIUA (TX-Q-0008). Each piece has proof of
mailing. Mail class: OQ-0007 (meanwhile, Certificate of Mailing or certified).

## BR-0003 Only a missed installment triggers cancellation; payments go to the installment before any fee

```yaml
requirements: {TX: [TX-Q-0001]}
interpretations: [TX-I-0003]
trigger: legal_deadline
priorities:
  legal: Counsel reads cancellation as available only for an unpaid or short installment (TX-I-0003).
  financial: Fees stay collectable as a debt; they are never a reason to end cover.
  agency: No cancellations over small fees the agent would have to explain.
  insured: Cover is never lost over a fee.
constraints: []
decider: Tripp
decided: 2026-12-13
privileged: true
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Apply payments to fees first, as the old PFA paragraph 9 did. Rejected on counsel's advice (struck in the 2026-07-28 redline).
```

Check NLS payment application against this before the first cancellation (TD-0001): if NLS applies payments to
late charges first, an installment can show as short only because of a fee.

## BR-0004 The NOC goes to the insurer only after the NOITC's printed date, with copies to the insured and the agent

```yaml
requirements: {TX: [TX-Q-0005, TX-Q-0006, TX-Q-0007, TX-Q-0008, TX-Q-0009]}
interpretations: [TX-I-0001, TX-I-0002]
decisions: [DEC-0003]
questions: [OQ-0007, OQ-0010]
trigger: legal_deadline
priorities:
  legal: The gate is the date printed on the NOITC and a recorded proof that the NOITC was mailed to both recipients.
  financial: The NOC starts both unearned premium clocks; it states the insurer's 60 days (TX-I-0002).
  agency: Copy the same day.
  insured: Copy the same day; the NOC's printed date (DEC-0003) tells them when cover ends.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Gate on NOITC mailing date + 10. Rejected; the statute's test is the time stated in the notice.
```

After Tripp approves (BR-0018): mail to the insurer, the insured at its last known address and the
agent, and keep a copy in the loan file. TMLIUA policies: a copy of the cancellation request to TMLIUA.
Record the insurer's receipt date (from tracking or the insurer) because it sets the cancellation date.

## BR-0005 The day-16 email says we intend to cancel; it never says the policy is cancelled before an approved NOC is mailed

```yaml
requirements: {TX: [TX-Q-0005]}
trigger: experience_reminder
priorities:
  legal: An email claiming cancellation before the NOC is mailed would misstate the insured's position.
  financial: Neutral.
  agency: Agent is copied, as on the ladder.
  insured: A last clear warning before cover ends.
constraints: []
decider: Tripp
decided: 2026-12-11
effective: {from: 2026-12-11, applies_to_loans: all}
alternatives:
  - Send the NOC with the day-16 email. Rejected; the NOC goes only after approval and mailing.
```

Settled 2026-12-11 (Q-T14).

## BR-0006 Unearned premium is tracked on both clocks and chased at the earlier

```yaml
requirements: {TX: [TX-Q-0009, TX-Q-0010, TX-Q-0012, TX-Q-0013]}
decisions: [DEC-0004]
questions: [OQ-0011]
trigger: financial_exposure
priorities:
  legal: The insurer's and surplus lines agent's duties, which we track; a demand cites the statute.
  financial: This is our collateral; the loan cannot close without it.
  agency: The agent hears from us only if the money comes via the agent or is late.
  insured: A prompt close-out and refund depend on it.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Track only the 651.162 cancellation-date clock. Rejected; 25.10's receipt clock can fall earlier.
```

At the NOC, open a receivable per cancelled policy with three anchors: the insurer's receipt of the NOC,
the cancellation date, and for surplus lines the surplus lines agent's notice of cancellation. Remind at
DEC-0004's day; at day 60 on the earlier clock, send a written demand. Payment through an agent's account
current does not count. If the insurer paid the producing agent, track the agent to day 90 and the
insurer to day 120 (TX-Q-0012).

## BR-0007 Unearned commission is chased on the statute's schedule

```yaml
requirements: {TX: [TX-Q-0011]}
decisions: [DEC-0007]
questions: [OQ-0006]
trigger: financial_exposure
priorities:
  legal: The statute's own schedule, confirmed by Tripp 2026-12-13 (OQ-0006).
  financial: Commission is part of the unearned premium we are owed.
  agency: The agent gets until day 90 before a demand.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Demand at day 60, as the NOC's wording implies. Rejected; the NOC keeps its 60-day wording (OQ-0006, answered 2026-12-13), but our demands follow the statute.
```

## BR-0008 Returned premium is posted the day it arrives, effective that day

```yaml
requirements: {TX: [TX-Q-0014]}
trigger: legal_deadline
priorities:
  legal: Finance charge stops on that amount the day we receive it.
  financial: Posting late overcharges the insured and invites a 651.166 claim.
  agency: Neutral.
  insured: Pays no interest on money we already hold.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives: []
```

The NLS effective date must equal the receipt date.

## BR-0009 Any surplus is refunded by ACH within DEC-0005's limit; none under $5; unclaimed money to the Comptroller

```yaml
requirements: {TX: [TX-Q-0015]}
decisions: [DEC-0005]
trigger: legal_deadline
priorities:
  legal: 20 days from receipt; failing to return amounts due is a licence ground.
  financial: Neutral; it is the insured's money.
  agency: Neutral.
  insured: Gets the money back fast, to the account they already pay from.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, to: 2026-12-14, applies_to_loans: all}
superseded_by: BR-0063
alternatives:
  - Refund by check. Rejected; we always hold the insured's bank account (settled Q-T15).
```

Superseded on 2026-12-14 by BR-0063: the floor is now $1 (DEC-0017), not the statute's $5.

## BR-0063 Any surplus is refunded by ACH within DEC-0005's limit; none under DEC-0017's $1; unclaimed money to the Comptroller

```yaml
requirements: {TX: [TX-Q-0015]}
decisions: [DEC-0005, DEC-0017]
trigger: legal_deadline
priorities:
  legal: 20 days from receipt; failing to return amounts due is a licence ground. The statute lets us keep a surplus under $5 (651.162(g)); we refund down to $1.
  financial: Neutral; it is the insured's money.
  agency: Neutral.
  insured: Gets the money back fast, to the account they already pay from, down to $1.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - Refund by check. Rejected; we always hold the insured's bank account (settled Q-T15).
  - Keep the statute's $5 floor (BR-0009). Rejected; one $1 floor for every cash refund.
```

Supersedes BR-0009; only the floor changed. Tripp, 2026-12-14: "let's just add a $1 floor, I think that's
the typical state limit. replace all references to a floor on a refund with $1." A surplus is any return
premium beyond what the loan owes, whether the policy was cancelled or a mid-term return paid the loan off
(BR-0062). The refund credit of finance charge on a payoff is not a cash refund and keeps the PFA's $5
(Tripp, 2026-12-14).

## BR-0010 A shortfall is closed out within DEC-0006's limit and demanded from the insured

```yaml
requirements: {TX: [TX-Q-0016]}
decisions: [DEC-0006]
trigger: financial_exposure
priorities:
  legal: The shortfall is collectable only if the close-out was not delayed.
  financial: Protects the claim; a stale close-out can forfeit it.
  agency: The agent is told the final figure.
  insured: A prompt, final number.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives: []
```

Collection practice after the demand (the first expected shortfall, December 2026) was discussed with
counsel by phone on 2026-12-04; nothing is in writing yet.

## BR-0011 After acceleration for default, interest accrues at the PFA's rate, never above 18% a year

```yaml
requirements: {TX: [TX-Q-0017]}
questions: [OQ-0012]
trigger: financial_exposure
priorities:
  legal: 25.54 allows the lawful rate stated in the PFA for interest after maturity, or 6% if none is stated. Counsel (COUNSEL-TX-2026-01-13#2, #3) read our earlier wording as a stated rate, capped at 18%. Tripp treats the live wording the same way until WBD confirms (TD-0002).
  financial: The loan keeps earning while the shortfall is collected.
  agency: Neutral.
  insured: Never more than 18% a year, the ceiling counsel named.
constraints: []
decider: Tripp
decided: 2026-12-13
privileged: true
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Accrue no more than 6% until counsel confirms the live wording. Drafted 2026-12-12; Tripp chose to rely on Pipkin's January advice.
```

If WBD says the live wording does not state a rate, the PFA is updated (TD-0003) and this rule is
superseded for loans on the old form. NLS must accrue at this rate from the acceleration date (TD-0004).

## BR-0012 A reinstatement request is sent on our Reinstatement Request form, never as a promise to reinstate

```yaml
requirements: {TX: [TX-Q-0018]}
trigger: experience_reminder
priorities:
  legal: The form carries the boldface disclaimer.
  financial: Neutral.
  agency: The agent is named on the form.
  insured: Clear that only the insurer can reinstate.
constraints: []
decider: Tripp
decided: 2026-06-30
effective: {from: 2026-06-30, applies_to_loans: all}
alternatives: []
```

When the insured pays the full balance before unearned premium comes back and asks for reinstatement
(Cancellation SOP section 5.3).

## BR-0018 Tripp approves every notice of cancellation; NOITCs go out automatically

```yaml
requirements: {TX: [TX-Q-0001, TX-Q-0005]}
interpretations: [TX-I-0003]
trigger: legal_deadline
priorities:
  legal: The NOC ends cover, so a person checks each one (right ground, cure date passed from the actual mailing, default not cured). The NOITC changes nothing by itself; sending it on time is the legal protection, and automation does that better than a queue.
  financial: A wrongful cancellation costs the loan and the relationship; a late NOITC delays recovery of unearned premium.
  agency: The agent is told on the same day as the insured, every time.
  insured: Notice as early as the law and our ladder allow, with the full cure period.
constraints: []
decider: Tripp
decided: 2026-12-12
effective: {from: 2026-12-12, applies_to_loans: all}
alternatives:
  - Approve every NOITC and every NOC (BR-0001). Replaced 2026-12-12; the risk is in the NOC, and an approval step only makes NOITCs late.
  - No approval of either. Rejected; a wrong cancellation is the most serious servicing error we can make.
```

Replaces BR-0001. What changed: the NOITC needs no approval and is sent by the system on its own.
Each NOC still appears on the approval queue, and a decision not to cancel is recorded with who, when
and why. The system must still refuse to send a NOITC whose ground is not a missed installment (BR-0003).

## BR-0019 The NOITC is mailed automatically to the insured and the agent, with a cure date at least 11 days after mailing

```yaml
requirements: {TX: [TX-Q-0002, TX-Q-0003, TX-Q-0004, TX-Q-0008]}
interpretations: [TX-I-0001, TX-I-0002]
decisions: [DEC-0001, DEC-0002]
questions: [OQ-0007]
trigger: legal_deadline
priorities:
  legal: The 10-day cure period runs from the actual mailing date; DEC-0002 keeps a day of margin and the check is against the mailing date, not the generation date.
  financial: The NOITC is the first step to recovering unearned premium (TX-I-0002); a defective one can cost the collateral.
  agency: The agent gets the same notice the same day and can help the insured cure.
  insured: As much cure time as the ladder allows; the T+1 to T+16 emails run alongside.
constraints: []
decider: Tripp
decided: 2026-12-12
effective: {from: 2026-12-12, applies_to_loans: all}
alternatives:
  - Mail once Tripp approves (BR-0002). Replaced 2026-12-12 with BR-0018.
  - Email the NOITC. Rejected; the statute requires mailing (TX-I-0001).
```

Replaces BR-0002. What changed: no approval; the system requests the notice as soon as the loan is
past due (DEC-0001, no cut-off day; 2026-12-13) and it is mailed without a person in the loop. Everything else is unchanged: one piece
to the insured and one to the agent, a third to TMLIUA for a TMLIUA policy (TX-Q-0008), proof of mailing
for each, and the printed date set from the actual mailing date (DEC-0002). Mail class: first-class
with a Certificate of Mailing (OQ-0007, answered 2026-12-13). A failed or refused mailing alerts ops the same day, because no
person is watching each notice any more.
