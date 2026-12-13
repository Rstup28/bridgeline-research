# Business rules: origination stage

From the agent's submission to a signed, accepted PFA. Rules marked `decided` come from the settled
ledger (2026-12-10/11) and counsel's PFA review; `status: proposed` waits for Tripp.

## BR-0034 Every Texas loan is written on the one counsel-confirmed Texas PFA template; only the deal's own fields change

```yaml
requirements: {TX: [TX-Q-0038]}
trigger: legal_deadline
priorities:
  legal: The form is what TDI approved and counsel confirmed; deal fields cannot change its terms.
  financial: Every loan carries the same security, acceleration and refund terms.
  agency: One document to learn.
  insured: The same agreement every time, with every figure filled in.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - A multi-state template with neutral wording. Counsel did not answer this in writing (COUNSEL-TX-2026-07-28#3).
```

Settled C22 (counsel confirmed the template) and the 2026-12-12 reframing (one PFA template per state is
table stakes, forms section). The signed original is the signed PDF plus the SignWell audit trail
(settled C17).

## BR-0035 The agent may sign for the insured only when the base premium financed exceeds $1,000, with the agency agreement as authority

```yaml
requirements: {TX: [TX-Q-0039]}
interpretations: [TX-I-0009]
trigger: legal_deadline
priorities:
  legal: 651.151(b) allows it only above $1,000; base premium is the safe reading.
  financial: An agent signature outside the statute could leave the PFA unenforceable.
  agency: Large commercial deals close without chasing the insured for a signature.
  insured: Signs the small ones themselves.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Total premium including taxes and fees. Arguable, and more deals qualify, but not the safe reading.
```

Settled C8.

## BR-0036 Each paid agent's compensation is disclosed in the PFA: its source always, its percentage of the amount financed when 2% or more

```yaml
requirements: {TX: [TX-Q-0042]}
interpretations: [TX-I-0008]
trigger: legal_deadline
priorities:
  legal: The (f) exception is the only thing that lets us pay agents at all; the disclosure must print on every PFA.
  financial: Losing the exception would make every agent payment unlawful.
  agency: Disclosure is done for them, in counsel's words.
  insured: Sees who is paid and how much.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Disclose the percentage only above 2%, as the statute allows. We print it at exactly 2% too; harmless.
```

Settled C9 and T13. Compensation is computed on accepted PFAs and never advanced (COUNSEL-TX-2026-07-15#1).
Whether the wholesaler must be named is OQ-0019.

## BR-0037 A PFA goes out for signature only with every required content filled in; a policy number may follow under the agent's attestation

```yaml
requirements: {TX: [TX-Q-0040]}
interpretations: [TX-I-0010]
trigger: legal_deadline
priorities:
  legal: 651.156 forbids taking an incomplete PFA; the policy number is not one of its required contents.
  financial: Holding every deal for a policy number delays funding; payouts still wait for binders (BR-0024).
  agency: Agencies often bind after the insured signs.
  insured: Coverage is financed on time.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Hold the PFA until every policy number is known. Safest reading; slower for every agency that binds late.
```

How the portal works today. Pending OQ-0018.

## BR-0038 The finance charge accrues from the earliest policy effective date, on premiums less the down payment, at a rate within ch. 342

```yaml
requirements: {TX: [TX-Q-0041]}
trigger: legal_deadline
priorities:
  legal: Never earlier than 651.109(b) allows; never above the ch. 342 ceiling.
  financial: Accrual from the effective date is the latest start the statute contemplates, so we never overcharge.
  agency: Neutral.
  insured: No charge before coverage starts.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives:
  - Start on the insurer-payment date when it comes first. Allowed by 651.109(b)(1); we do not use it.
```

Counsel's wording in PFA clause 3 (COUNSEL-TX-2026-07-28#1 item 8) and settled C22. The pricing grid
caps the APR at 17.9%. Which ch. 342 route applies is OQ-0002 and C5.

## BR-0039 A declined PFA: the insured gets the reasons in writing; the agent is told of the decline without reasons

```yaml
requirements: {TX: [TX-Q-0043]}
trigger: legal_deadline
priorities:
  legal: 25.41 requires it in every decline; Reg B covers business credit (OQ-0008).
  financial: Neutral.
  agency: Knows the deal will not be financed, at once.
  insured: Knows why.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Show the decline in the portal only (Tripp's view in C15). Does not reach the insured.
```

OQ-0008's meanwhile: reasons within 30 days. There is no decline flow in the portal today: the
`rejected` status is written by nothing.

## BR-0040 We never change a PFA after it is sent; a change means void and re-send, and an unacceptable PFA goes back to the agent with the reason

```yaml
requirements: {TX: [TX-Q-0044]}
decisions: [DEC-0016]
trigger: legal_deadline
priorities:
  legal: 25.43 forbids altering without the insured's agreement and sets three working days to return.
  financial: No dispute over which version was signed.
  agency: Knows within a day whether the deal will fund.
  insured: Signs exactly what is financed.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Correct small errors on the signed PFA with the insured's initials. Allowed by 25.43 with agreement; not how SignWell works.
```

The void-and-re-send path exists (`void_agreement_to_ready`). What is missing is the review: a check,
within DEC-0016 of the insured's signature, that the PFA is acceptable (complete, credit, OFAC, payee),
and a return to the agent with the reason when it is not. A down payment that has not cleared is not, on
our reading, an unacceptable agreement: the agent represented it collected the down payment (BR-0047).

## BR-0041 Texas Medical Liability JUA coverage is financed only on its own PFA

```yaml
requirements: {TX: [TX-Q-0045]}
trigger: legal_deadline
priorities:
  legal: 25.47.
  financial: Neutral.
  agency: Rare; a medical practice's malpractice policy from the JUA.
  insured: Two agreements instead of one.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Not finance JUA coverage at all. Simpler; turns away a rare deal.
```

Needs the carrier match to flag the JUA so the portal splits it (or refuses it) at pricing.

## BR-0042 The pricing grid and the Rule of 78s table are our rate and refund chart, printable on request

```yaml
requirements: {TX: [TX-Q-0046]}
trigger: legal_deadline
priorities:
  legal: 25.42.
  financial: Neutral.
  agency: Neutral.
  insured: Can see how the charge and the refund are worked out.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - A separate static chart document. Drifts from the engine.
```

## BR-0043 Any move of the place of business is noticed to TDI in writing before it happens

```yaml
requirements: {TX: [TX-Q-0047]}
trigger: legal_deadline
priorities:
  legal: 651.104 and 651.105.
  financial: Neutral.
  agency: Neutral.
  insured: Neutral.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: []
```

Separate from the mailing-address change of 25.27 (BR-0033), which was the PO box move.

## BR-0044 Our marketing states no rate except as an APR and makes no claim about rates or terms we cannot stand behind

```yaml
requirements: {TX: [TX-Q-0048]}
trigger: legal_deadline
priorities:
  legal: 651.111.
  financial: Neutral.
  agency: Neutral.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives: []
```

Settled C19: no separate control. The site's publishing checklist already bans specific APRs and "lowest
rate" claims (bridgeline-pf-site `docs/publishing-checklist.md`).

## BR-0045 Nothing about an insured's concurrent policies is split across PFAs to raise the charge

```yaml
requirements: {TX: [TX-Q-0041]}
trigger: legal_deadline
priorities:
  legal: 25.45.
  financial: Neutral.
  agency: One PFA for all the policies submitted together.
  insured: Pays one charge on one balance.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: []
```

The aggregation engine already puts every policy on an application into one PFA.

## BR-0046 An unsigned PFA is chased, then voided through an approval queue

```yaml
requirements: {TX: [TX-Q-0040]}
decisions: [DEC-0012, DEC-0013]
trigger: experience_reminder
priorities:
  legal: Keeps stale, unexecuted agreements and stale prices off the book.
  financial: A price older than 30 days is no longer good.
  agency: Warned before the deal lapses.
  insured: Reminded to sign.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Void automatically at day 30. Rejected (Q-T12).
```

## BR-0047 A down payment that has not cleared is chased with the agent, and a person decides at day 10

```yaml
requirements: {TX: [TX-Q-0044]}
interpretations: [TX-I-0003]
decisions: [DEC-0014, DEC-0015]
trigger: financial_exposure
priorities:
  legal: The PFA cannot be cancelled for a missing down payment (TX-I-0003); nothing has been paid out, since the release gate waits for it.
  financial: No premium leaves before the down payment clears.
  agency: The agent represented it collected the down payment, so the chase is with the agent.
  insured: Not cut off for an agency's delay.
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives:
  - Void at day 10. Counsel knows of no reputable lender that voids a PFA for a missing down payment (COUNSEL-TX-2026-07-28#1 item 8).
```

The person's choice at day 10 is to keep chasing or to void the unfunded agreement with the agent's
agreement. Cites TX-Q-0044 because a void is a return of the PFA to the agent.
