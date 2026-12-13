# Texas provisions: servicing stage
Running the loan between funding and payoff: notices of changes, mid-term premium increases, assignment
and outsourced servicing, records. Ins. Code ch. 651 and 28 TAC ch. 25. Quotes are taken from
`sources/TX/` by script, never retyped.

## TX-P-0067 Tell the insured promptly of balance adjustments and schedule changes

```yaml
source: TX-S-TAC25.48
quote: The insured shall be promptly advised by the insurance premium finance company of any adjustments
  made to the account balance and of any changes in the repayment schedule.
disposition: loan_obligation
```

Any adjustment to the account balance and any change in the repayment schedule.

## TX-P-0068 An increase from an endorsement may be added to the existing loan, at the insured's option

```yaml
source: TX-S-IN651.154
quote: (a) If, in a premium finance agreement, a change in an insured's policy that is caused by an amendment
  of the rate classification by endorsement or otherwise results in an increased principal balance and
  the amount under the previous contract has not been fully paid, the subsequent increase, at the insured's
  option, may be consolidated with the previous contract if the agreement provides for consolidation.
disposition: loan_obligation
```

Only if the PFA provides for consolidation (ours does, by memorandum of agreement).

## TX-P-0069 Memorandum of agreement: eleven disclosures to the insured before the first amended payment

```yaml
source: TX-S-IN651.154
quote: '(b) A consolidation under this section may be accomplished by a memorandum of agreement between
  the agent and the insured if, before the first scheduled payment date of the amended transaction, the
  insurance premium finance company provides to the insured the following information in writing: (1)
  the amount of the premium increase; (2) the down payment on the increase; (3) the principal amount of
  the increase; (4) the total amount of any finance charge on the increase; (5) the total of the additional
  balance due; (6) the outstanding balance due under the original agreement; (7) the balance due under
  the consolidated agreement; (8) the annual percentage rate of any finance charge on the additional balance
  due; (9) the revised schedule of payments; (10) the amount or method of computing the amount of any
  default, deferment, or similar charge authorized by Chapter 342, Finance Code, that is payable in the
  event of late payment; and (11) the method of computing any unearned portion of the finance charge in
  the event of prepayment of the obligation.'
disposition: form_requirement
```

The consolidation may be a memorandum between agent and insured if we give the insured these figures in writing before the first scheduled payment of the amended loan.

## TX-P-0070 Additional premium financed only by memorandum or the insured's signature

```yaml
source: TX-S-TAC25.49
quote: The insurance premium finance agreement may contain a provision for amendment if increased or additional
  premiums are financed through use of a memorandum of agreement. Otherwise, any amendment financing increased
  or additional premiums shall be authorized by the signature of the insured at the time the insurance
  premium finance agreement is amended.
disposition: loan_obligation
```

Either the PFA provides for amendment by memorandum of agreement, or the insured signs the amendment.

## TX-P-0071 Payment to the last known holder binds an assignee unless the insured had notice

```yaml
source: TX-S-IN651.163
quote: Sec. 651.163. ASSIGNMENT OF PREMIUM FINANCE AGREEMENT. Unless the insured has notice of an actual
  or intended assignment of a premium finance agreement, payment by an insured under the agreement to
  the last known holder of the agreement is binding on all subsequent holders or assignees.
disposition: definition
```

If we assign a PFA (for example to a lender), an insured who keeps paying us is protected unless told of the assignment.

## TX-P-0072 A buyer of our PFAs needs no licence while we keep servicing them and stay responsible

```yaml
source: TX-S-IN651.051
quote: '(b) This subchapter does not apply to a person who purchases or otherwise acquires a premium finance
  agreement from a license holder if the license holder: (1) retains the right to service the agreement
  and to collect payments due under the agreement; and (2) remains responsible for servicing the agreement
  in compliance with this chapter.'
disposition: company_obligation
```

The licensing exemption for a lender or buyer of the receivables: XT IPF keeps the right to service and collect, and stays responsible for compliance.

## TX-P-0073 Books and records detailed enough for an examiner

```yaml
source: TX-S-IN651.101
quote: (a) A license holder shall maintain books, accounts, and records in sufficient detail to enable
  a representative of the department to determine whether the license holder is in compliance with this
  chapter and rules adopted by the commissioner.
disposition: company_obligation
```

Enough detail for TDI to determine compliance.

## TX-P-0074 Keep records four years after a loan's final entry

```yaml
source: TX-S-IN651.101
quote: (b) A license holder shall maintain for inspection the license holder's books, accounts, and records,
  including any cards used in a card system, for at least four years after the date the final entry of
  any premium finance agreement is recorded in those books, accounts, and records.
disposition: company_obligation
```

At least four years after the final entry on each PFA.

## TX-P-0075 Mailing address change: notice to TDI and every insured 15 days ahead

```yaml
source: TX-S-TAC25.27
quote: (a) Written notice of a change in business mailing address only shall be mailed to the Department
  and to all insureds of record at least 15 days prior to the change of mailing address.
disposition: company_obligation
```

With (b)'s contents: name, old and new mailing addresses, physical address, phone and effective date.

## TX-P-0076 An unauthorized charge can forfeit all charges

```yaml
source: TX-S-IN651.166
quote: '(b) An action described by Subsection (a) may be adjudged a forfeiture of all charges that: (1)
  are authorized under the premium finance agreement; or (2) the insured has agreed to pay.'
disposition: pricing_constraint
```

The penalty behind 651.108: forfeiture of all charges, and (c) twice the charge paid, within two years.
