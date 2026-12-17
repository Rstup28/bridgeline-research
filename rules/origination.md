# Business rules: origination stage

From the agent's submission to a signed, accepted PFA. Each decided rule records who decided it and when; `status: proposed` waits for Tripp, and `deferred_to` names the workstream that will settle it.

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
requirements:
  TX: [TX-Q-0042]
interpretations: [TX-I-0008]
trigger: legal_deadline
priorities: {legal: The (f) exception is the only thing that lets us pay agents at all; the disclosure
    must print on every PFA., financial: Losing the exception would make every agent payment unlawful.,
  agency: 'Disclosure is done for them, in counsel''s words.', insured: Sees who is paid and how much.}
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives: ['Disclose the percentage only above 2%, as the statute allows. We print it at exactly 2%
    too; harmless.']
questions: [OQ-0019]
```

Settled C9 and T13. Compensation is computed on accepted PFAs and never advanced (COUNSEL-TX-2026-07-15#1).
The wholesaler is described, not named (OQ-0019, Tripp 2026-12-13), following counsel's 2026-07-28 PFA.

One wording point: the clause says "wholesale broker". When the paid partner is an MGA or another kind of
distribution partner, that description is not accurate; counsel's 2026-07-20 revision dropped "a wholesale
insurance broker" for exactly this reason.

## BR-0037 A PFA goes out for signature only with every required content filled in; a policy number may follow under the agent's attestation

```yaml
requirements:
  TX: [TX-Q-0040]
interpretations: [TX-I-0010]
trigger: legal_deadline
priorities: {legal: 651.156 forbids taking an incomplete PFA; the policy number is not one of its required
    contents., financial: 'Holding every deal for a policy number delays funding; binders and invoices
    are collected after signing, in the origination and disbursement workstream.', agency: Agencies often
    bind after the insured signs., insured: Coverage is financed on time.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: [Hold the PFA until every policy number is known. Safest reading; slower for every agency
    that binds late.]
decided: 2026-12-13
questions: [OQ-0018]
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

## BR-0039 We never formally decline: an application we will not finance is blocked in the portal, and no adverse action notice is sent

```yaml
requirements:
  TX: [TX-Q-0043]
trigger: legal_deadline
priorities: {legal: 'Open: 25.41 on its face requires a notice to the insured with reasons (OQ-0008).',
  financial: Neutral., agency: Sees at once that it cannot proceed., insured: Hears nothing from us; the
    agency tells them.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: ['Send a short written notice of the action taken with the right to request reasons. Cheap,
    and meets Reg B for business credit.']
decided: 2026-12-13
questions: [OQ-0008]
```

Decided by Tripp 2026-12-13, on the view that other premium finance lenders send no such notice. The
agency sees that it cannot proceed; nothing goes to the insured.

The risk stays open as OQ-0008: 25.41 has no business-credit exception on its face, and requires notice
to the insured with reasons "as required by Regulation B". If counsel reads a portal block as a denial,
Reg B's business-credit rules are light: for a business with revenue over $1 million, notice of the
action taken, oral or written, within a reasonable time, and reasons only if asked in writing within 60
days (12 CFR 1002.9(a)(3)(ii)); at $1 million or less, the statement of action may be oral and the right
to reasons can be disclosed at application (1002.9(a)(3)(i)).

## BR-0040 We never change a PFA after it is sent; a change means void and re-send; a signed PFA found unacceptable goes back to the agent within 3 working days

```yaml
requirements:
  TX: [TX-Q-0044]
decisions: [DEC-0018]
trigger: legal_deadline
priorities: {legal: 25.43 forbids altering without the insured's agreement and sets three working days
    to return., financial: No dispute over which version was signed., agency: Knows within a day whether
    the deal will fund., insured: Signs exactly what is financed.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: [Correct small errors on the signed PFA with the insured's initials. Allowed by 25.43 with
    agreement; not how SignWell works.]
decided: 2026-12-13
```

Decided by Tripp 2026-12-13. Everything is checked before the PFA is sent, so a return should never
happen in practice; the rule is here so that, if one ever does, it is handled by hand within DEC-0018.
The void-and-re-send path exists (`void_agreement_to_ready`).

## BR-0041 We do not finance Texas Medical Liability JUA coverage; the portal blocks it

```yaml
requirements:
  TX: [TX-Q-0045]
trigger: legal_deadline
priorities: {legal: 25.47., financial: Neutral., agency: Rare; a medical practice's malpractice policy
    from the JUA., insured: Two agreements instead of one.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: ['Finance JUA coverage on its own PFA, as 25.47 allows. Rare, and needs a split at pricing.']
decided: 2026-12-13
```

Decided by Tripp 2026-12-13. Blocking the JUA altogether is stricter than 25.47, which only requires a
separate PFA, and it removes the need for a split. The JUA is the state's insurer of last resort for
medical malpractice; a commercial P&C book should rarely see it.

## BR-0042 The rate and refund chart is written when the first TDI exam is scheduled

```yaml
requirements:
  TX: [TX-Q-0046]
trigger: legal_deadline
priorities: {legal: 25.42., financial: Neutral., agency: Neutral., insured: Can see how the charge and
    the refund are worked out.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: [Write it now and keep it in step with the engine.]
decided: 2026-12-13
```

Decided by Tripp 2026-12-13. A one-page document: the rate cap within the ch. 342 ceilings, the 5% late
charge, and the Rule of 78s refund method with a table by term. Our pricing is solved per deal, so the
chart states limits and methods rather than listing rates. An insured who asks before then gets the
same in a letter.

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
requirements:
  TX: [TX-Q-0041]
trigger: legal_deadline
priorities: {legal: 25.45., financial: Neutral., agency: One PFA for all the policies submitted together.,
  insured: Pays one charge on one balance.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: []
decided: 2026-12-13
```

The aggregation engine already puts every policy on an application into one PFA.

## BR-0046 A PFA not both signed and down-paid within 30 days is voided and repriced

```yaml
requirements:
  TX: [TX-Q-0040]
decisions: [DEC-0013]
trigger: financial_exposure
priorities: {legal: No law sets the window; a stale agreement is not taken., financial: A price older
    than 30 days is no longer good., agency: A clear deadline; a fresh price if the deal lapses., insured: Re-signs
    at a current price.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: [Void automatically. Q-T12 put an approval queue first.]
decided: 2026-12-13
```

Decided by Tripp 2026-12-13 (DEC-0013): a 30-day eligibility window from the day the PFA is sent. The
warning points and the tie to the policy start date are deferred (BR-0047, OQ-0020).

## BR-0083 Every PFA expires at the later of 10 days after the earliest policy starts and 7 days after it is sent; the whole amount due at signing must be submitted by then

```yaml
requirements:
  TX: [TX-Q-0040]
interpretations: [TX-I-0011]
decisions: [DEC-0020]
trigger: financial_exposure
priorities: {legal: 'No law sets how long a PFA stays open; until the agency countersigns nothing has reached us (TX-I-0011), so expiring it is not a return under 25.43.', financial: 'A policy in force with nobody paying can be cancelled by the carrier for non-payment; the installments already due are collected before the agency countersigns.', agency: 'One date on every loan, shown up front; an expired PFA goes back to pricing rather than ending the deal.', insured: 'At least 7 days to sign and pay; a policy already started is financed with the earned installments paid up front.'}
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-17, applies_to_loans: new}
alternatives:
  - 30 days from sending, signed and down-paid (BR-0046, DEC-0013, decided, not built). To be replaced; it measures the price, and voiding after the down payment is what counsel advised against (BR-0047).
  - Measure from the invoice's due date. Not taken; not known for every policy.
```

Designed 2026-12-17 in `workflows/signing-to-funded/` (S79 to S85). Stays proposed while the workflow is
designed; once Tripp decides it, it replaces BR-0046 and DEC-0013 and answers OQ-0020. BR-0046 and DEC-0013 stay
in force until then.
- **The date:** `expires_at` = the later of the earliest policy effective date + 10 days and the day the PFA is
  sent + 7 days (S82). Shown to the agent and the insured.
- **What must happen by then:** the insured signs and submits the whole amount due at signing: the down payment
  plus every installment already due by the day it is paid. The agency cannot countersign before it (S81).
- **At expiry (S83):** the PFA is voided, the NLS loan closed if the insured signed, and the loan goes back to
  pricing for a new PFA; it is not ended. The agent and the insured are warned 3 days before, the agent told at expiry.
- **The price (S84):** this replaces DEC-0013's 30 days for the portal PFA; the API's price guarantee and finance
  links' 7 days are price checks before a PFA exists and stay.
- **After milestone 2 (S85):** an installment that falls due before funding is shown as due in the payment portal
  and can be paid.
- **Acceptance after countersignature (S80):** at the earlier of the down payment settling and 3 working days
  after countersignature (a per-state setting; Texas 3, 25.43), at countersignature if it settled first.

## BR-0047 Warnings for an unsigned PFA or an uncleared down payment, tied to the policy start date

```yaml
requirements:
  TX: [TX-Q-0040]
interpretations: [TX-I-0003]
decisions: [DEC-0012, DEC-0014, DEC-0015]
trigger: financial_exposure
priorities: {legal: 'The PFA cannot be cancelled for a missing down payment (TX-I-0003); nothing has been
    paid out, since the release gate waits for it unless a super admin waives it (BR-0065).', financial: No premium leaves before the down payment
    clears, unless waived (BR-0065)., agency: 'The agent represented it collected the down payment, so the chase is with the agent.',
  insured: Not cut off for an agency's delay.}
constraints: []
decider: Tripp
status: proposed
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: [Void at day 10. Counsel knows of no reputable lender that voids a PFA for a missing down
    payment (COUNSEL-TX-2026-07-28#1 item 8).]
deferred_to: PFA eligibility and policy start date workstream
```

Deferred by Tripp 2026-12-13 to the PFA eligibility workstream. The real risk is a policy already in
force that the carrier cancels for non-payment while we wait, so both the signature and the down payment
need deadlines measured from the policy start date (OQ-0020). The 7-day and 5/10-day points (DEC-0012,
DEC-0014, DEC-0015) wait with it. Counsel knows of no reputable lender that voids a PFA for a missing
down payment (COUNSEL-TX-2026-07-28#1 item 8), and a missing down payment is not a ground to cancel
(TX-I-0003).

## BR-0071 We do not finance county mutual policies; the portal blocks them

```yaml
requirements: {TX: [TX-Q-0026]}
questions: [OQ-0001]
trigger: legal_deadline
priorities:
  legal: 651.165(b) makes a county mutual a special case for notice and payment; not financing them removes the case.
  financial: No payout can go to an agent or MGA for a county mutual without its written authorization, because none is made.
  agency: Rare; none seen on a Bridgeline loan.
  insured: Finances the policy elsewhere or pays the mutual directly.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - Finance them, with a county-mutual check before the payout and the notice to the mutual (BR-0022). Rejected; none seen, and the check would be built for a case we have never had.
```

Tripp, 2026-12-14: "let's block county-mutual policies right now". Replaces BR-0022. The same treatment as
the JUA (BR-0041) and TAIPA (BR-0056).
