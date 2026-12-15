# Texas provisions: premium changes and account adjustments

Return and additional premium on a live loan, offsets and credits. Read with `servicing.md`.

## TX-P-0132 A premium decrease is effective when we receive the return premium, credited by one of two methods

```yaml
source: TX-S-TAC25.50
quote: 'Decrease in the premium due to an improperly rated policy, improperly calculated premium, or any
  other premium reduction shall be effective on the date the insurance premium finance company received
  the return premium from the insurance company and shall be handled as follows:'
disposition: loan_obligation
```


## TX-P-0133 An amendment never raises the rate above the Credit Code ceiling

```yaml
source: TX-S-TAC25.51
quote: When amending an insurance premium finance agreement, the agent or insurance premium finance company
  may not charge the insured a rate which exceeds that permitted under the Credit Code. When an increase
  in the principal amount financed creates a total amount financed greater than that permitted on the
  original loan made under either Article 5069-3.15 or 5069-3.16 of the Credit Code, the finance charge
  rate on the insurance premium finance agreement shall be reduced so as not to exceed the maximum amount
  permitted under the Texas Credit Code. This shall apply regardless of whether an additional finance
  charge is charged on the additional premium.
disposition: pricing_constraint
```


## TX-P-0134 For finance charge purposes, a premium change is effective when the return premium arrives or the additional premium is advanced

```yaml
source: TX-S-TAC25.52
quote: Any increases or decreases in premiums of a policy financed under an insurance premium finance
  agreement due to changes in the policy subsequent to the inception date of the policy shall be considered
  effective, for finance charge adjustment purposes, on the date the insurance premium finance company
  receives the return premium from the insurance company or advances additional premium to the insurance
  company.
disposition: pricing_constraint
```


## TX-P-0135 No offset of money paid to an insured by mistake without notice to the insured

```yaml
source: TX-S-TAC25.55
quote: An insurance premium finance company may not offset monies paid to an insured by mistake unless
  it notifies the insured that it is offsetting against an insured's account. The insurance premium finance
  company shall preserve a copy of such notice in the individual file of the insured.
disposition: loan_obligation
```


## TX-P-0136 An amount owed to an insured may be credited to the next payments, with written notice of the next payment

```yaml
source: TX-S-TAC25.56
quote: (a) Any amount found to be due an insured may be credited to the next payment(s) on the account
  of the insured when the insured has an existing obligation to the licensee. The licensee must notify
  the insured in writing of the date and amount of the next payment due after this credit has been given.
disposition: loan_obligation
```


## TX-P-0137 An insurer that knows of our PFA tells us of any additional or return premium

```yaml
source: TX-S-TAC25.8
quote: If an insurance company receives notice of a financed insurance premium, the insurer shall notify
  the insurance premium finance company whenever it notifies the insured or insurance agent of an additional
  or return premium arising under the financed policy. This section shall not apply to policies written
  pursuant to the provisions of the Texas Automobile Insurance Plan Association.
disposition: third_party_duty
```



## TX-P-0157 A premium decrease may be credited as a current payment, reducing the next payments, with no finance charge change

```yaml
source: TX-S-TAC25.50
quote: (1) credit the amount of return premium to the insured's account balance as a current payment and
  reduce in like amount the insured's next payment(s) due. No reduction of the original finance charge
  is necessary when the credit of return premium is given in this manner; or
disposition: loan_obligation
```

Method (1) of 25.50: the return premium comes off the next payment(s) and the finance charge is not reduced.

## TX-P-0158 Or credited with a finance charge credit at the same rate, with smaller payments or credits to the final installments

```yaml
source: TX-S-TAC25.50
quote: (2) credit the return premium on the insured's account balance plus finance charge credit on the
  returned premium equal to the difference between the amount of finance charge initially charged and
  the amount that should have been charged at the same finance charge rate on the reduced amount financed.
  The insured's repayment schedule shall be revised to reflect smaller monthly payments due to the reduction
  of the account balance or the finance charge and premium credits shall be applied to the final maturing
  installments;
disposition: loan_obligation
```

Method (2) of 25.50: the return premium plus a finance charge credit at the contract rate on the reduced amount financed; the schedule is revised to smaller payments, or the credits go to the final installments. BR-0062 (and BR-0078, proposed) use the smaller payments.

## TX-P-0159 The insured is told of the decrease, its effective date and the method

```yaml
source: TX-S-TAC25.50
quote: (3) the insurance premium finance company shall notify the insured of the decrease in premium,
  the effective date of the decrease and the method chosen to reflect the insured's reduced repayment
  obligation.
disposition: loan_obligation
```

## TX-P-0160 Alternatively, an improper charge on precomputed interest may be credited to the final installments with its proportionate interest

```yaml
source: TX-S-TAC25.56
quote: (b) Alternatively, if the error correction or adjustment to an account is related to an improper
  charge or proceeds improperly held by licensee on which interest has been precomputed, the licensee
  may credit the final maturing installment(s) of the contract provided credit is also given the insured
  for the proportionate interest originally charged on the amount being credited. The licensee must notify
  the insured in writing of any amount being credited and the resulting change in the final maturing installments.
disposition: loan_obligation
```

25.56(b), the alternative to (a): the final maturing installments, plus the interest originally charged on the amount, with written notice of the amount and the change to the final installments. Not used: an overcharge in the amount financed is credited under 25.50 (BR-0075; BR-0078, proposed; TX-I-0013).
