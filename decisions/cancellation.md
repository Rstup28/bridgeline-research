# Decisions: cancellation stage

Set points for the cancellation stage. Each number lives here and nowhere else; rules and actions refer
to the decision. `bound` is the requirement the value must stay within, checked by `tools/corpus.py`.

Values taken from the delinquency ladder and the 2026-12-10/11 obligations interview are marked
`decided`. Values drafted here for the first time are marked `status: proposed` until Tripp confirms.

## DEC-0001 The NOITC is sent as soon as the loan is past due, with no cut-off day

```yaml
value: 1
unit: requested on the first day the loan is past due, however it became past due; no latest day
options:
  - {value: 1, note: "Request the day the loan is past due, including when a returned payment makes it past due days later. No cut-off; the printed date is set from the mailing date (DEC-0002)."}
  - {value: 5, note: "Request at T+1 and refuse after T+5, as the code does. Only needed while the printed date is fixed at the due date plus 16; it leaves a loan whose payment is returned late with no NOITC."}
recommendation: 1
choice: 1
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, applies_to_loans: all}
```

Tripp, 2026-12-13: a borrower paid on the due date, the payment came back five days later, and the
loan was past due at once; the NOITC should have gone then. A cut-off protects nothing once the printed
cancellation date is computed from the actual mailing date (DEC-0002): the 10 days always run in full.
The code's T+5 refusal (`MAX_REQUEST_AGE_DAYS`) exists only because the printed date is fixed at the
due date plus 16; removing it is TD-0007.

## DEC-0002 The printed NOITC cancellation date is at least 11 days after the actual mailing date

```yaml
value: 11
unit: days from the actual mailing date to the printed cancellation date
bound: {TX: {requirement: TX-Q-0002, direction: min}}
questions: [OQ-0016]
options:
  - {value: 10, note: "The statutory floor. No margin if the mailing date is a day later than planned."}
  - {value: 11, note: "One day of margin over the floor."}
  - {value: 15, note: "Leaves room for postal delivery before the cure period starts to bite."}
recommendation: 11
choice: 11
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
```

The law counts the 10 days from the date the notice is mailed, not the date it is received
(TX-P-0003 (§651.161(b)), TX-P-0029 (§25.58(a))). So what the printed date has to absorb is (a) the
10 days and (b) the time between printing the date and the vendor actually mailing the piece. Postal
delivery time is not a legal requirement; adding it gives the insured more real time to cure. Tripp
decided 11 on 2026-12-14; the new mail vendor's timing (OQ-0016) affects only the margin.

Meanwhile: print the later of the due date plus 16 (today's cushion) and the expected mailing date plus
11. For a loan past due at T+1 that is the due date plus 16, as now; for a loan that becomes past due
late, the later mailing date wins.

## DEC-0003 The NOC's printed cancellation date is its mailing date plus 5 days

```yaml
value: 5
unit: days after the NOC's mailing date
questions: [OQ-0010]
options:
  - {value: 0, note: "Print the mailing date (what the code does today when the NOC goes at T+16). Under 25.59(a) cover then ends the day after the insurer receives it, so the printed date is never operative."}
  - {value: 5, note: "The position from the legal sweep list (C21). Close to typical mail transit, so the printed date usually is the operative one."}
  - {value: 10, note: "Certain to be later than receipt. Keeps cover, and our exposure, running longer."}
recommendation: 5
choice: 5
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
```

Under 25.59(a) cover ends on the later of the day after the insurer receives the NOC and the date printed
on it (TX-Q-0009). A printed date a few days out makes the cancellation date predictable for the insured,
the agent and the unearned premium clocks. OQ-0010 (answered 2026-12-13) confirmed we need not predict
receipt: the later of the two dates governs, and an insurer-confirmed later date drives the clocks (LA-0008).

## DEC-0004 We chase unearned premium at day 45 and treat day 60 as the insurer's breach

```yaml
value: 45
unit: days after the earlier of the insurer's receipt of the NOC and the cancellation date
bound: {TX: {requirement: TX-Q-0010, direction: max}}
options:
  - {value: 30, note: "Early reminder; more ops work on policies that would pay anyway."}
  - {value: 45, note: "A reminder with two weeks left before the 60-day deadline."}
  - {value: 60, note: "Wait for the deadline. Nothing chased until the insurer is already late."}
recommendation: 45
choice: 45
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
```

Track both clocks (TX-Q-0010) and chase at the earlier (settled C12). At day 60 on either clock the
insurer is late and we send a written demand citing 651.162(b). Day 120 for premium paid to the producing
agent is tracked separately (TX-Q-0012). Priority: financial protection; this is our collateral.

## DEC-0005 Any surplus is refunded within 20 days of receipt, by ACH to the account the insured pays from

```yaml
value: 20
unit: days from receiving the returned premium
bound: {TX: {requirement: TX-Q-0015, direction: max}}
options:
  - {value: 10, note: "Pay within 10 days. Better for the insured; tighter for ops."}
  - {value: 20, note: "The legal limit, with a warning at day 10 and at risk at day 15."}
recommendation: 20
choice: 20
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
```

Settled C13 and Q-T15: refunds go by ACH to the insured's account on file; none under $5 (now $1, DEC-0017);
unclaimed money goes to the Comptroller. Ops is warned at day 10 and the refund is at risk at day 15, so the
legal limit is never the working target.

## DEC-0017 No cash refund to an insured under $1

```yaml
value: 1
unit: dollars; a surplus or overpayment below this is not refunded
options:
  - {value: 0, note: "Refund every cent. What BR-0027 did for overpayments."}
  - {value: 1, note: "The figure 342.353 uses for refunds under ch. 342."}
  - {value: 5, note: "The statute's floor for a surplus (25.10(g)) and the PFA's for the refund credit."}
recommendation: 1
choice: 1
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
```

Tripp, 2026-12-14: "let's just add a $1 floor, I think that's the typical state limit. replace all references
to a floor on a refund with $1." It covers cash refunds: a surplus of returned premium (BR-0063) and an
overpayment (BR-0064). It does not change the refund credit of finance charge on a payoff, which keeps the
PFA's "no refund of less than $5.00" (Tripp, 2026-12-14: "it's fine to leave the PFA floor as $5"); NLS
posts that credit at any amount in any case. No bound: Texas allows keeping a surplus under $5 and sets no
floor for an overpayment, so $1 is within the law either way.

## DEC-0006 A cancelled loan is closed out within 30 days of the last expected returned premium

```yaml
value: 30
unit: days after all expected returned premium is received or written off
options:
  - {value: 10, note: "Fastest; risks closing before a late commission arrives."}
  - {value: 30, note: "Room for unearned commission and the insurer's audit to settle, without looking like delay."}
  - {value: 60, note: "Most complete figures; the longer we wait the weaker our claim under 25.57."}
recommendation: 30
choice: 30
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
```

A shortfall is collectable only if we didn't delay the close-out (TX-Q-0016). 25.57 sets no number, so
there is no bound; 30 days is our own line for "not delayed". Priority: financial protection (keeping the
shortfall collectable) and the insured (a prompt, final figure).

## DEC-0007 We demand unearned commission from the agent at day 91 and from the insurer at day 121

```yaml
value: 91
unit: days after the cancellation date (agent demand)
bound: {TX: {requirement: TX-Q-0011, direction: min}}
questions: [OQ-0006]
options:
  - {value: 60, note: "Demand on the NOC's own 60-day wording. Earlier than the statute gives the agent. Rejected: the NOC keeps its 60-day ask, our demands follow the statute (OQ-0006)."}
  - {value: 91, note: "The statute's schedule: agent by day 90, then the insurer by day 120."}
recommendation: 91
choice: 91
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
```

The statute's schedule, confirmed by Tripp 2026-12-13 (OQ-0006). Ops is warned at day 80.
The demand to the insurer follows at day 121. For TWIA, TAIPA and TMLIUA policies the agent has 60 days
from notice instead (TX-Q-0011).
