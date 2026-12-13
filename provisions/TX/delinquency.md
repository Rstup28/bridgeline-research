# Texas provisions: delinquency stage
Dispositions for the provisions the cancellation stage rests on (SPEC.md 13, step 3). Ins. Code ch. 651
and 28 TAC ch. 25. Quotes are taken from `sources/TX/` by script, never retyped.

## TX-P-0036 No charge or fee unless chapter 651 authorizes it

```yaml
source: TX-S-IN651.108
quote: Sec. 651.108. CERTAIN CHARGES PROHIBITED. In connection with a premium finance agreement entered
  into under this chapter, an insurance charge or any other charge or fee may not be imposed unless the
  charge or fee is authorized by this chapter.
disposition: pricing_constraint
```

Any fee on a PFA needs authority in ch. 651 (which reaches ch. 342 through 651.109 and 651.159). This is why the NSF fee is an open question (OQ-0005).

## TX-P-0037 A default charge only as 342.203 allows, and only if the PFA provides for it

```yaml
source: TX-S-IN651.159
quote: Sec. 651.159. DEFAULT CHARGE. A premium finance agreement may provide for the payment of a default
  charge by the insured as provided by Section 342.203, Finance Code, this code, or a rule adopted under
  those statutes.
disposition: pricing_constraint
```

The PFA may provide for a default charge as Fin. Code 342.203 allows. Ours does.

## TX-P-0038 The PFA states the default charge or its method

```yaml
source: TX-S-IN651.152
quote: (5) the amount or method of computing the amount of any default or delinquency charge that is payable
  in the event of late payment; and (6) the method of computing any unearned portion of the finance charge
  in the event of prepayment of the obligation.
disposition: form_requirement
```

Part of the PFA's required contents: the amount or method of any late-payment charge.

## TX-P-0039 Default charge only after the 10th day (precomputed interest)

```yaml
source: TX-S-FI342.203
quote: (a) A loan contract that includes precomputed interest or uses the scheduled installment earnings
  method and that is a regular transaction may provide for additional interest for default if any part
  of an installment remains unpaid after the 10th day after the date on which the installment is due,
  including Sundays and holidays.
disposition: pricing_constraint
```

If any part of an installment is unpaid after the 10th day after its due date, counting Sundays and holidays. (a), (b) and (c) say the same for each interest method; which method our loans use does not change the rule.

## TX-P-0040 Default charge only after the 10th day (scheduled installment earnings)

```yaml
source: TX-S-FI342.203
quote: (b) A loan contract that uses the scheduled installment earnings method and that is a regular transaction
  may provide for additional interest for default if any part of an installment remains unpaid after the
  10th day after the date on which the installment is due, including Sundays and holidays.
disposition: pricing_constraint
```

Same trigger, for the scheduled installment earnings method.

## TX-P-0041 Default charge only after the 10th day (simple interest)

```yaml
source: TX-S-FI342.203
quote: (c) A loan contract that includes simple interest and that is a regular transaction may provide
  for additional interest for default if any part of an installment remains unpaid after the 10th day
  after the date on which the installment is due, including Sundays and holidays.
disposition: pricing_constraint
```

Same trigger, for simple interest.

## TX-P-0042 Default charge at most 5 cents per $1 of the scheduled installment

```yaml
source: TX-S-FI342.203
quote: (d) The additional interest may not exceed five cents for each $1 of a scheduled installment.
disposition: pricing_constraint
```

5% of the scheduled installment, not of the amount unpaid.

## TX-P-0043 Once per installment

```yaml
source: TX-S-FI342.203
quote: (e) Interest under this section may not be collected more than once on the same installment.
disposition: pricing_constraint
```

The default charge may be collected only once on the same installment.

## TX-P-0044 The default charge may be collected when it accrues or later

```yaml
source: TX-S-FI342.205
quote: Sec. 342.205. COLLECTION OF DEFAULT OR DEFERMENT INTEREST. Interest for default under Section 342.203
  or for installment deferment under Section 342.204 may be collected when it accrues or at any time after
  it accrues.
disposition: definition
```

Timing of collection only; it does not change the amount or trigger.

## TX-P-0045 Commercial-loan delinquency charge and returned-check fee

```yaml
source: TX-S-FI306.006
quote: 'Sec. 306.006. CERTAIN AUTHORIZED CHARGES ON COMMERCIAL LOANS. In addition to the interest authorized
  by this chapter, the parties to a commercial loan may agree and stipulate for: (1) a delinquency charge
  on the amount of any installment or other amount in default for a period of not less than 10 days in
  an amount not to exceed five percent of the total amount of the installment; and (2) a returned check
  fee in an amount that does not exceed the maximum fee authorized in Section 3.506, Business & Commerce
  Code, on any check, draft, order, or other instrument or form of remittance that is returned unpaid
  or dishonored for any reason.'
disposition: not_applicable
reason: "Fin. Code 342.203 is the only late-charge authority for a PFA (OQ-0003, answered 2026-12-13); this section is not used."
```

A general commercial-loan authority for a 5% delinquency charge and a returned-check fee. Whether a PFA may rely on it, given 651.108 and 651.159, is open.

## TX-P-0046 $30 processing fee on a dishonored payment

```yaml
source: TX-S-BC3.506
quote: (b) On return of a payment device to the holder following dishonor of the payment device by a payor,
  the holder, the holder's assignee, agent, or representative, or any other person retained by the holder
  to seek collection of the face value of the dishonored payment device may charge the drawer or indorser
  a maximum processing fee of $30.
disposition: not_applicable
reason: "We never charge a returned-payment fee (BR-0020, on counsel's advice; OQ-0005 answered 2026-12-13)."
```

A holder of a dishonored payment may charge up to $30. Whether 651.108 lets us charge it on a PFA is OQ-0005.

## TX-P-0047 Adding the processing fee to a Finance Code contract

```yaml
source: TX-S-BC3.506
quote: (d) Notwithstanding Subtitle B, Title 4, Finance Code, or any other law, a contract made under
  Subtitle B, Title 4, Finance Code, may provide that on return of a dishonored payment device given in
  payment under the contract, the holder may charge the obligor under the contract the processing fee
  authorized by this section, and the fee may be added to the unpaid balance owed under the contract.
  Interest may not be charged on the fee during the term of the contract.
disposition: not_applicable
reason: "We never charge a returned-payment fee (BR-0020, on counsel's advice; OQ-0005 answered 2026-12-13)."
```

Allows a contract made under Finance Code Title 4, Subtitle B to add the fee to the balance, interest-free. A PFA is made under Insurance Code ch. 651; whether this reaches it is OQ-0005.

## TX-P-0048 Lawful collection only before using the power of attorney

```yaml
source: TX-S-TAC25.60
quote: In attempting to collect money due on an insurance premium finance loan from the insured, and prior
  to implementing the power of attorney, a licensee shall not use unfair debt collection practices, but
  only lawful remedies authorized under the laws of this state.
disposition: loan_obligation
```

While collecting, and before cancelling, no unfair debt collection practices; only remedies Texas law allows.

## TX-P-0049 A written record of every collection contact

```yaml
source: TX-S-TAC25.61
quote: An insurance premium finance company or its designee shall preserve written record of each oral
  or written contact made by the company with the insured or any other person for the purpose of collecting
  late insurance premium finance payments. The record shall also include contacts made by the insured
  with the insurance premium finance company. The record shall include the date, method of contact, contacted
  party, person initiating the contact and essence of the contact. Each record shall be maintained in
  a manner that is readily understood.
disposition: loan_obligation
```

Every oral or written collection contact, ours and the insured's, with date, method, contacted party, who started it and what was said, kept so it is readily understood.
