# Decisions: origination stage

Set points for the origination stage. DEC-0013 (void and reprice at day 30) and DEC-0018 are decided.
The warnings for an unsigned PFA or an uncleared down payment (DEC-0012, DEC-0014, DEC-0015) are deferred
to the PFA eligibility workstream, which ties them to the policy start date (OQ-0020, TD-0025).

## DEC-0012 Ops is warned when a PFA sent for signature is still unsigned after 7 days

```yaml
value: 7
unit: days after the PFA is sent for signature
options:
- {value: 5, note: Earlier nudge; more warnings for deals that would have signed anyway.}
- {value: 7, note: Settled T10. The insured already gets reminder emails from the signing scheduler before
    this.}
- {value: 10, note: Fewer warnings; less time before the day-30 void.}
recommendation: 7
choice: 7
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
deferred_to: PFA eligibility and policy start date workstream
```

No law sets this; it is an experience point. The insured's own reminders already run in ipf-servicing
(`pfa-signing-reminder-scheduler`, cadence by the agent's chosen urgency).

## DEC-0013 A PFA not both signed and down-paid within 30 days of being sent is voided and repriced

```yaml
value: 30
unit: days after the PFA is sent for signature
recommendation: 30
choice: 30
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
decided: 2026-12-13
```

Decided by Tripp 2026-12-13. The reason is pricing alone: no law limits how long a PFA may wait for a
signature, and the agreement itself does not change (an installment already due at signing simply shows
in the payment portal with the down payment). After 30 days the price is no longer good (the API's price
check also stops at day 30), so the deal is voided and priced again.

The harder question is the policy, not the price: a policy already in force can be cancelled by the
carrier for non-payment while we wait. Tying both the signature and the down payment to the policy start
date is OQ-0020, for the PFA eligibility workstream (TD-0025).

## DEC-0014 Ops is warned when a down payment has not cleared 5 days after the insured signs

```yaml
value: 5
unit: days after the insured signs
options:
- {value: 3, note: Inside the three working days of 25.43; tight for an ACH down payment.}
- {value: 5, note: Settled T10. One ACH settlement cycle plus margin.}
recommendation: 5
choice: 5
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
deferred_to: PFA eligibility and policy start date workstream
```

## DEC-0015 A person decides on a PFA whose down payment has not cleared 10 days after the insured signs

```yaml
value: 10
unit: days after the insured signs
options:
- {value: 10, note: Settled T10.}
- {value: 30, note: Aligns with the unsigned-PFA void (DEC-0013).}
recommendation: 10
choice: 10
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
deferred_to: PFA eligibility and policy start date workstream
```

The decision is chase or void; see BR-0047 for why voiding for a missing down payment is limited.

## DEC-0016 We decide whether a signed PFA is acceptable within 3 working days of receiving it

```yaml
value: 3
unit: working days after the insured signs (Monday to Friday, not federal bank holidays)
bound:
  TX: {requirement: TX-Q-0044, direction: max}
options:
- {value: 1, note: Same next-day review as payouts (DEC-0011); more margin.}
- {value: 3, note: The rule's limit.}
recommendation: 1
choice: 3
decider: Tripp
effective: {from: 2026-12-13, to: 2026-12-14, applies_to_loans: all}
decided: 2026-12-13
superseded_by: DEC-0018
```

Decided by Tripp 2026-12-13 at the rule's own limit, with no build. Everything that could make a PFA
unacceptable is checked before it is sent, so in practice a signed PFA is never returned. If one ever is,
it goes back to the agent with the reason within 3 working days of the insured's signature.

## DEC-0018 We decide whether a signed PFA is acceptable within 3 working days of the agency's countersignature

```yaml
value: 3
unit: working days after the agency countersigns (Monday to Friday, not federal bank holidays)
interpretations: [TX-I-0011]
bound:
  TX: {requirement: TX-Q-0044, direction: max}
options:
- {value: 1, note: Same next-day review as payouts (DEC-0011); more margin.}
- {value: 3, note: The rule's limit.}
recommendation: 1
choice: 3
decider: Tripp
effective: {from: 2026-12-14, applies_to_loans: all}
decided: 2026-12-14
```

Tripp, 2026-12-14: "always count from countersignature". 25.43 counts from the day we receive the
agreement, and we receive it at the agency's countersignature (TX-I-0011), so every clock that runs from
receipt starts there. Replaces DEC-0016, which counted from the insured's signature. No build: everything
that could make a PFA unacceptable is checked before it is sent.

