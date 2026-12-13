# Texas provisions: cancellation stage
Dispositions for the provisions the cancellation stage rests on (SPEC.md 13, step 3). Ins. Code ch. 651
and 28 TAC ch. 25. Quotes are taken from `sources/TX/` by script, never retyped.

## TX-P-0001 The power to cancel comes only from the PFA

```yaml
source: TX-S-IN651.160
quote: Sec. 651.160. POWER OF ATTORNEY. A premium finance agreement may contain a power of attorney that
  enables the insurance premium finance company to cancel any or all of the insurance contracts listed
  in the agreement as provided by Section 651.161.
disposition: form_requirement
```

We may cancel a policy only because the PFA gives us a power of attorney to do so. Our PFA does (counsel confirmed, COUNSEL-TX-2026-01-07#1).

## TX-P-0002 Cancel only for a missed payment, only this way

```yaml
source: TX-S-IN651.161
quote: (a) An insurance premium finance company may not cancel an insurance contract listed in a premium
  finance agreement except as provided by this section for an insured's failure to make a payment at the
  time and in the amount provided in the agreement.
disposition: loan_obligation
```

The only lawful ground for us to cancel is the insured missing a payment, and only by the steps in the rest of 651.161.

## TX-P-0003 NOITC mailed to the insured, cure date at least 10 days out

```yaml
source: TX-S-IN651.161
quote: (b) The insurance premium finance company must mail to the insured a written notice that the company
  will cancel the insurance contract because of the insured's default in payment unless the default is
  cured at or before the time stated in the notice. The stated time may not be earlier than the 10th day
  after the date the notice is mailed.
disposition: loan_obligation
```

Before cancelling we must mail the insured a notice that we will cancel unless they cure by a stated date, at least 10 days after mailing.

## TX-P-0004 NOITC copy mailed to the agent

```yaml
source: TX-S-IN651.161
quote: (c) The insurance premium finance company must also mail a copy of the notice to the insurance
  agent or broker identified in the premium finance agreement.
disposition: loan_obligation
```

A copy of the intent-to-cancel notice must be mailed to the agent named in the PFA.

## TX-P-0005 NOC to the insurer only after the stated time

```yaml
source: TX-S-IN651.161
quote: (d) After the time stated in the notice required by Subsection (b), the insurance premium finance
  company may cancel each applicable insurance contract by mailing a notice of cancellation to the insurer.
  Each insurance contract shall be canceled as if the insured had canceled the contract, except that the
  return of a canceled contract is not required.
disposition: loan_obligation
```

Only after the cure date passes may we cancel, by mailing a notice of cancellation to the insurer.

## TX-P-0006 NOC also mailed to the insured and the agent

```yaml
source: TX-S-IN651.161
quote: '(e) The insurance premium finance company must also mail a notice of cancellation to: (1) the
  insured at the insured''s last known address; and (2) the insurance agent or broker identified in the
  premium finance agreement.'
disposition: loan_obligation
```

The notice of cancellation must also be mailed to the insured at its last known address and to the agent.

## TX-P-0007 Third-party cancellation notices are the insurer's job

```yaml
source: TX-S-IN651.161
quote: '(f) A statutory, regulatory, or contractual restriction that provides that an insurance contract
  may not be canceled unless notice is given to a governmental agency, mortgagee, or other third party
  applies to a cancellation under this section. The insurer shall: (1) give the prescribed notice on behalf
  of the insurer or the insured to each governmental agency, mortgagee, or other third party on or before
  the second business day after the date the insurer receives the notice of cancellation from the insurance
  premium finance company; and (2) determine the effective date of cancellation, taking into consideration
  the number of days'' notice required to complete the cancellation.'
disposition: third_party_duty
```

Where a mortgagee, agency or other third party must be told before cancellation, the insurer gives that notice and sets the effective date. It binds the insurer; it can push the cancellation date out.

## TX-P-0008 651.162 applies only if the PFA has an assignment or power of attorney

```yaml
source: TX-S-IN651.162
quote: (a) This section applies only to a premium finance agreement that contains an assignment or power
  of attorney for the benefit of the insurance premium finance company.
disposition: definition
```

Our PFA has both, so the return-of-premium rules below apply to every Texas loan.

## TX-P-0009 Insurer returns unearned premium before day 61 after cancellation

```yaml
source: TX-S-IN651.162
quote: (b) If an insurance contract listed in a premium finance agreement is canceled, the insurer shall
  return all unearned premiums that are due under the contract directly to the insurance premium finance
  company before the 61st day after the cancellation date.
disposition: third_party_duty
```

The insurer must pay us the unearned premium directly, before the 61st day after the cancellation date.

## TX-P-0010 Unearned commission: agent by day 90, insurer by day 120

```yaml
source: TX-S-IN651.162
quote: (c) The insurer may deduct from the unearned premiums returned to the insurance premium finance
  company the amount of any unearned commission due from the agent writing the insurance if the insurer
  notifies the agent to return the unearned commission to the insurance premium finance company. If the
  agent does not return the unearned commission to the insurance premium finance company before the 91st
  day after the cancellation date, the insurer shall remit the unearned commission to the insurance premium
  finance company before the 121st day after the cancellation date.
disposition: third_party_duty
```

The insurer may hold back unearned commission and tell the agent to pay it to us. If the agent hasn't by day 90, the insurer must pay it by day 120.

## TX-P-0011 TWIA, TAIPA, TMLIUA: the agent owes unearned commission within 60 days

```yaml
source: TX-S-IN651.162
quote: (d) Notwithstanding Subsections (a)-(c), an agent is liable for the return of unearned commissions
  on an insurance contract written through the Texas Windstorm Insurance Association, the Texas Automobile
  Insurance Plan Association, or the Texas Medical Liability Insurance Underwriting Association. An agent
  placing business through one of those plans shall return the unearned commissions to the insurance premium
  finance company before the 61st day after the date the agent is notified of the cancellation.
disposition: third_party_duty
```

For the three state plans the agent alone owes the unearned commission, within 60 days of being told of the cancellation.

## TX-P-0012 Insurer paying the producing agent stays liable, if we gave notice

```yaml
source: TX-S-IN651.162
quote: '(e) An insurer, other than the Texas Windstorm Insurance Association, the Texas Automobile Insurance
  Plan Association, or the Texas Medical Liability Insurance Underwriting Association, may return the
  unearned premiums to the producing agent. The insurer remains liable and shall remit the unearned premiums
  to the insurance premium finance company before the 121st day after the cancellation date if: (1) the
  producing agent does not return the unearned premiums to the insurance premium finance company before
  the 91st day after the cancellation date; and (2) the insurance premium finance company complied with
  Section 651.165.'
disposition: third_party_duty
```

An insurer may pay the unearned premium to the agent, but must pay us by day 120 if the agent hasn't by day 90, provided we gave the 651.165 notice (the NOPFA).

## TX-P-0013 No NOPFA: paying the agent discharges the insurer

```yaml
source: TX-S-IN651.162
quote: (f) If the insurance premium finance company failed to comply with Section 651.165, the insurer,
  including the Texas Windstorm Insurance Association, the Texas Automobile Insurance Plan Association,
  and the Texas Medical Liability Insurance Underwriting Association, may comply with its legal duty to
  return the unearned premiums due under the insurance contract to the insurance premium finance company
  by returning those unearned premiums to the producing agent.
disposition: third_party_duty
```

If we never gave the 651.165 notice, the insurer is off the hook once it pays the producing agent. The NOPFA (funding stage) protects this money.

## TX-P-0014 Refund any surplus to the insured; none under $5

```yaml
source: TX-S-IN651.162
quote: (g) If the crediting of return premiums to the account of an insured results in a surplus over
  the amount due from the insured, the insurance premium finance company shall refund the excess to the
  insured. If the amount of the excess is less than $5, the insured is not entitled to a refund.
disposition: loan_obligation
```

If returned premium exceeds what the insured owes, we refund the excess, unless it is under $5.

## TX-P-0015 No arbitrary acceleration absent default

```yaml
source: TX-S-IN651.164
quote: (a) A premium finance agreement may not contain any provision under which, absent default by the
  insured, the insurance premium finance company holding the agreement may arbitrarily or without reasonable
  cause accelerate the maturity of all or any part of the amount owing under the agreement.
disposition: form_requirement
```

The PFA may not let us accelerate arbitrarily without default. Acceleration on payment default is not restricted by this text.

## TX-P-0016 Reasonable cause for acceleration

```yaml
source: TX-S-IN651.164
quote: (b) For purposes of Subsection (a), reasonable cause includes a proceeding in bankruptcy, receivership,
  or insolvency instituted by or against the insured or the insolvency of or suspension of business or
  cessation of the right to engage in business by an insurer writing policies that are financed for the
  insured under the premium finance agreement.
disposition: definition
```

Bankruptcy, receivership, insolvency or an insurer ceasing business counts as reasonable cause.

## TX-P-0017 Failing to return amounts due after cancellation risks the licence

```yaml
source: TX-S-IN651.204
quote: (2) the department learns from any source that the license holder has failed to return all amounts
  due from an insurance premium finance company to the person whose insurance policy has been canceled
  as required by Section 651.162.
disposition: company_obligation
```

TDI may revoke or suspend our licence if we fail to return amounts due to an insured whose policy was cancelled.

## TX-P-0018 Insurer pays unearned premium within 60 days of receiving the NOC (90 on audit)

```yaml
source: TX-S-TAC25.10
quote: (a) If the insurance premium finance company notified the insurer of the existence of the premium
  finance agreement pursuant to the Insurance Code, Article 24.22, then the entire unearned premium owed
  the insurance premium finance company (in trust for the insured) shall be paid within 60 days from the
  date notice of cancellation was received. If an audit of the insured's records is required to determine
  the amount of premiums, the time shall be extended to 90 days. If the audit is delayed because of acts
  of the insured, the 90-day period shall be extended to provide a reasonable time to conduct the audit
  and determine the amount of premiums earned.
disposition: third_party_duty
```

Where we gave the NOPFA, the insurer has 60 days from receiving our notice of cancellation to pay, 90 if an audit is needed.

## TX-P-0019 No NOPFA: insurer has 120 days from cancellation

```yaml
source: TX-S-TAC25.10
quote: (b) If the insurance premium finance company does not give notice of the premium finance agreement
  to the insurer (as provided by the Insurance Code, Article 24.22), then the total unearned premium refund
  shall be paid directly to the insurance premium finance company within 120 days from the effective date
  of the cancellation, unless the insurer has already refunded the unearned premium to the insured due
  to cancellation.
disposition: third_party_duty
```

Without the NOPFA, the insurer has 120 days from the effective date of cancellation.

## TX-P-0020 Return money due the insured within 20 days of receiving returned premium

```yaml
source: TX-S-TAC25.10
quote: (c) The insurance premium finance company shall return any monies due to the insured within 20
  days from the date returned unearned premiums are received from the insurer or agent.
disposition: loan_obligation
```

Whatever we owe the insured must go back within 20 days of our receiving the unearned premium.

## TX-P-0021 Statutory plans: the agent owes the unearned commission

```yaml
source: TX-S-TAC25.10
quote: (d) This section shall apply to cancelled policies written through or in a statutory plan or pool,
  except that the agent who applied for the statutory plan or pool policy on behalf of the insured shall
  be solely responsible for the payment of any unearned commission owed to the insurance premium finance
  company unless the insuring company tenders the entire unearned premium including unearned commission.
disposition: third_party_duty
```

For plan or pool policies, the agent who applied owes us the unearned commission unless the insurer pays it all.

## TX-P-0022 Surplus lines agent returns unearned premium within 60 days

```yaml
source: TX-S-TAC25.11
quote: If an insurance premium finance company funds surplus lines insurance policy premiums or notifies
  a surplus lines agent or agency that its insurance policy premiums are financed, the surplus lines agent
  or agency shall return all gross unearned premiums to the insurance premium finance company within 60
  days of notice of cancellation.
disposition: third_party_duty
```

If we fund a surplus lines premium or notify the surplus lines agent, that agent must return gross unearned premium within 60 days of notice of cancellation.

## TX-P-0023 What the NOITC must contain

```yaml
source: TX-S-TAC25.31
quote: '(f) The format of the Notice of Intent-to-Cancel form shall be in accordance with the Insurance
  Code, Article 24.17(c). The form must include: (1) Insured''s name and mailing address; (2) Agent''s
  name and mailing address; (3) Date of mailing; (4) Date of cancellation; (5) Policy number; (6) Amount
  of payment due; and (7) Amount of late payment due if after ten days past due.'
disposition: form_requirement
```

Names and mailing addresses of insured and agent, date of mailing, date of cancellation, policy number, payment due, and late payment due if over ten days past due.

## TX-P-0024 What the NOC must contain

```yaml
source: TX-S-TAC25.31
quote: '(g) The format of the Notice of Cancellation form shall be in accordance with the Insurance Code,
  Article 24.17(d). The form must include: (1) Insured''s name and mailing address; (2) Agent''s name
  and mailing address; (3) Insurance company''s name and mailing address; (4) Date of mailing; (5) Date
  of cancellation; and (6) Policy number.'
disposition: form_requirement
```

Names and mailing addresses of insured, agent and insurer, date of mailing, date of cancellation, policy number.

## TX-P-0025 What the reinstatement request must contain

```yaml
source: TX-S-TAC25.31
quote: '(h) The format of the Reinstatement Request form must include: (1) Insured''s name and mailing
  address; (2) Agent''s name and mailing address; and (3) Insurance company''s name and mailing address;
  (4) Disclaimer, in boldface type, notifying that only a reinstatement has been requested and that the
  licensed insurance premium finance company cannot reinstate the policy.'
disposition: form_requirement
```

Names and addresses of insured, agent and insurer, and a boldface disclaimer that only a reinstatement has been requested and we cannot reinstate the policy.

## TX-P-0026 Finance charge stops on returned premium when received

```yaml
source: TX-S-TAC25.53
quote: If an insurance premium finance agreement is to be prepaid by return premium due to cancellation
  of the financed policy, the finance charge stops accruing on the date the return premium is received
  by the insurance premium finance company on that part of the outstanding indebtedness equal to the return
  premium.
disposition: loan_obligation
```

When returned premium pays the loan down, finance charge stops on that amount on the day we receive it.

## TX-P-0027 Interest after acceleration

```yaml
source: TX-S-TAC25.54
quote: If an insurance premium finance agreement contains a provision whereby the insurance premium finance
  company may accelerate the maturity of the contract for reasonable cause, other than default of the
  insured in making payment, and the insurance premium finance company exercises this right, the insurance
  premium finance company shall credit the insured's account with the amount of unearned finance charge
  as of the date of acceleration. The insurance premium finance company shall be entitled to collect additional
  interest under the premium finance agreement, from the date of acceleration at the lawful rate of charge
  provided in the premium finance agreement for interest after maturity. Likewise, an insurance premium
  finance company is only entitled to earn and collect interest at the lawful rate stipulated in the premium
  finance agreement as interest after maturity (or 6.0% per annum as authorized by law) when the insurance
  premium finance company accelerates the maturity of a premium finance agreement because of the default
  in payment(s) by the insured.
disposition: pricing_constraint
```

After acceleration for payment default we may earn only the PFA's lawful post-maturity rate, or 6% a year. See OQ-0012 on whether our PFA states a rate.

## TX-P-0028 Shortfall collectable only if close-out wasn't delayed

```yaml
source: TX-S-TAC25.57
quote: When a premium finance agreement utilizes a power of attorney to effect the cancellation of a financed
  policy, the insurance premium finance company may require the insured to pay to it any unpaid amount
  on the account not covered by the gross unearned premium returned by the insurer. This is allowed only
  if the insurance premium finance company has not delayed in closing out the loan for the purpose of
  creating additional indebtedness.
disposition: loan_obligation
```

We may collect what returned premium doesn't cover, but only if we didn't delay closing the loan to build up the debt.

## TX-P-0029 NOITC: title, 10 days, evidence of mailing, agent copy

```yaml
source: TX-S-TAC25.58
quote: (a) A notice of intent-to-cancel insurance because of default, as provided by the power of attorney
  agreement, shall be titled "Notice of Intent to Cancel" and shall be sent to the insured with a cancellation
  date not earlier than ten days after the mailing date of the notice of intent to cancel. The insurance
  premium finance company shall establish and maintain either a computer printout or a copy of the intent-to-cancel
  notice if the policy is subsequently cancelled. Such records shall provide evidence to an examiner that
  the notice was mailed. A copy of the notice of intent-to-cancel insurance because of default shall be
  sent to the insurance agent.
disposition: loan_obligation
```

Titled "Notice of Intent to Cancel", cancellation date at least ten days after mailing, a copy kept as evidence of mailing if the policy is later cancelled, and a copy to the agent.

## TX-P-0030 TMLIUA: copy of the NOITC and the cancellation request

```yaml
source: TX-S-TAC25.58
quote: (b) If the insurance policy financed by an insurance premium finance company is written under the
  authority of the Texas Medical Liability Insurance Underwriting Association (Insurance Code, Article
  21.49-3), a copy of the notice of intent-to-cancel and the request for cancellation shall be sent to
  the Texas Medical Liability Insurance Underwriting Association.
disposition: loan_obligation
```

For a TMLIUA policy, copies go to TMLIUA too.

## TX-P-0031 NOC: title, not before the 10 days run, copies, cancellation date

```yaml
source: TX-S-TAC25.59
quote: (a) A notice of cancellation because of default shall be titled "Notice of Cancellation" and may
  not be sent to the insurer before the ten-day waiting period of the notice of intent-to-cancel has expired.
  Copies of the Notice of Cancellation shall be sent to the insured, insurance agent, and insured's permanent
  account file. The insurance company policy cancellation date shall be the day following receipt of the
  notice of cancellation issued by the insurance premium finance company or the date specified on the
  notice of cancellation, whichever is later, unless otherwise stated in the insurance policy or by applicable
  law.
disposition: loan_obligation
```

Titled "Notice of Cancellation", not sent to the insurer until the NOITC period has run, copies to insured, agent and file. Cover ends the day after the insurer receives it or the date on the notice, whichever is later.

## TX-P-0032 TMLIUA: copies again at cancellation

```yaml
source: TX-S-TAC25.59
quote: (b) If the insurance policy financed by an insurance premium finance company is written under the
  authority of the Texas Medical Liability Insurance Underwriting Association (Insurance Code, Article
  21.49-3), a copy of the notice of intent-to-cancel and the request for cancellation shall be sent to
  the Texas Medical Liability Insurance Underwriting Association.
disposition: loan_obligation
```

Same TMLIUA copy rule at the cancellation step.

## TX-P-0033 Third-party notices and the cancellation date are the insurer's

```yaml
source: TX-S-TAC25.62
quote: If statutory, regulatory, or contractual restrictions provide that the insurance contract may not
  be cancelled unless notice is given to a governmental agency, mortgagee, certificate of insurance holder
  or other third party, the insurer shall give the required notice and calculate the cancellation date
  in conformity with the Insurance Code, Article 24.17(e).
disposition: third_party_duty
```

The insurer gives any required third-party notice and calculates the date.

## TX-P-0034 The NOC tells the insurer it has 60 days

```yaml
source: TX-S-TAC25.63
quote: (a) An insurance premium finance company may cancel an insurance policy pursuant to a power of
  attorney. However, it must notify the insurer in advance or at the time of financing that an insurance
  premium is being financed and that the insurance premium finance company has a power of attorney in
  accordance with the Insurance Code, Article 24.22. The cancellation notice shall advise the insurer
  that it has 60 days from the policy cancellation date to return the gross unearned premium.
disposition: loan_obligation
```

Cancelling under the power of attorney needs the insurer to have been told of the financing (the NOPFA), and the NOC must tell the insurer it has 60 days from the cancellation date to return gross unearned premium.

## TX-P-0035 "Insurer" means the risk-bearer, not the agent; account current doesn't count

```yaml
source: TX-S-TAC25.64
quote: (b) The word "insurer," as used in the Insurance Code, Articles 24.17 and 24.22, means the company
  or other entity formally liable on the insurance risk. It does not mean an insurance agent. Accordingly,
  notice to an insurance agent or to a managing general agency of the insurer is not notice under the
  Insurance Code, Article 24.22, unless the premium finance company has received written authorization
  from a county mutual insurance company to notify an agent or managing general agent. If the insurance
  premium finance company gave notice to the insurer in accordance with the Insurance Code, Article 24.22,
  the insurer shall, as provided in the Insurance Code, Article 24.17, return whatever unearned premiums
  are due under the insurance contract directly to the insurance premium finance company within 60 days.
  Return of unearned premium through an accounts current with an agent or agency does not satisfy the
  insurer's obligation under the Insurance Code, Article 24.17.
disposition: definition
```

Notice to an agent or MGA is not notice to the insurer (county mutuals aside), and return through an agent's account current does not satisfy the insurer.

## TX-P-0154 Ins. Code ch. 35: who is a "regulated entity" for electronic delivery

```yaml
source: TX-S-IN35.001
quote: '(2) "Regulated entity" means each insurer, organization, person, or program regulated by the department'
disposition: definition
flagged: Added 2026-12-13 from the TD-0005 review. The list that follows does not name premium finance
  companies; whether "person ... regulated by the department" reaches a licensed premium finance company
  is unresolved (OQ-0016 research findings).
```

Defines who may use ch. 35's electronic-delivery route. Whether it covers us is open.

## TX-P-0155 Ins. Code ch. 35: compliant electronic delivery equals a required mail method

```yaml
source: TX-S-IN35.004
quote: '(b) Delivery of a written communication in compliance with this section is equivalent to any delivery method required by law, including delivery by first class mail, first class mail, postage prepaid, or certified mail.'
disposition: unclear
question: OQ-0016
flagged: Added 2026-12-13 from the TD-0005 review. If ch. 35 reaches premium finance companies and the
  NOITC, it bears on TX-I-0001 (email is a courtesy only). Not decided; for Tripp, then counsel.
```

Read with TX-P-0154 and TX-P-0156. Nothing in the corpus relies on it yet.

## TX-P-0156 Ins. Code ch. 35: a cancellation notice still needs a paper copy

```yaml
source: TX-S-IN35.004
quote: '(l) A notice of the cancellation or termination of a policy to which this section applies must be: (1) a written communication; and (2) delivered to a party: (A) by electronic means; and (B) in paper or another nonelectronic form.'
disposition: unclear
question: OQ-0016
flagged: Added 2026-12-13 from the TD-0005 review. Whether a NOITC or a premium finance NOC is "a notice
  of the cancellation or termination of a policy to which this section applies" is unresolved.
```

Even where ch. 35 applies, a cancellation notice goes on paper as well. It says nothing about proof of mailing.
