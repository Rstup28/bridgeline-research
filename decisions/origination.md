# Decisions: origination stage

Set points for the origination stage. The unsigned-PFA and down-payment points were settled on
2026-12-10 (T10) and reopened on 2026-12-12, so they are `status: proposed` again until Tripp confirms.

## DEC-0012 Ops is warned when a PFA sent for signature is still unsigned after 7 days

```yaml
value: 7
unit: days after the PFA is sent for signature
options:
  - {value: 5, note: "Earlier nudge; more warnings for deals that would have signed anyway."}
  - {value: 7, note: "Settled T10. The insured already gets reminder emails from the signing scheduler before this."}
  - {value: 10, note: "Fewer warnings; less time before the day-30 void."}
recommendation: 7
choice: 7
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
```

No law sets this; it is an experience point. The insured's own reminders already run in ipf-servicing
(`pfa-signing-reminder-scheduler`, cadence by the agent's chosen urgency).

## DEC-0013 A PFA still unsigned 30 days after it was sent goes to an approval queue to be voided

```yaml
value: 30
unit: days after the PFA is sent for signature
options:
  - {value: 14, note: "Clears stale deals faster; agencies whose insureds are slow to sign get cut off."}
  - {value: 30, note: "Settled T10; matches the API's 30-day price guarantee, after which the price is no longer good anyway."}
recommendation: 30
choice: 30
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
```

Settled T10 (void at 30) and Q-T12 (an approval queue first, not an automatic void). Voiding uses the
existing void path (`void_agreement_to_ready`), which returns the application to pricing.

## DEC-0014 Ops is warned when a down payment has not cleared 5 days after the insured signs

```yaml
value: 5
unit: days after the insured signs
options:
  - {value: 3, note: "Inside the three working days of 25.43; tight for an ACH down payment."}
  - {value: 5, note: "Settled T10. One ACH settlement cycle plus margin."}
recommendation: 5
choice: 5
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
```

## DEC-0015 A person decides on a PFA whose down payment has not cleared 10 days after the insured signs

```yaml
value: 10
unit: days after the insured signs
options:
  - {value: 10, note: "Settled T10."}
  - {value: 30, note: "Aligns with the unsigned-PFA void (DEC-0013)."}
recommendation: 10
choice: 10
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
```

The decision is chase or void; see BR-0047 for why voiding for a missing down payment is limited.

## DEC-0016 We decide whether a signed PFA is acceptable within 3 working days of receiving it

```yaml
value: 3
unit: working days after the insured signs (Monday to Friday, not federal bank holidays)
bound: {TX: {requirement: TX-Q-0044, direction: max}}
options:
  - {value: 1, note: "Same next-day review as payouts (DEC-0011); more margin."}
  - {value: 3, note: "The rule's limit."}
recommendation: 1
choice: 1
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
```

"Received" is the insured's signature (settled T1). Recommending 1 so a missed day still lands inside 3.
