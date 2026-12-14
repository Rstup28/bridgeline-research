# Texas provisions: origination stage
From the agent's submission to a signed, accepted PFA: the form and its contents, who may sign, rate
limits, agent compensation, declines and returns. Also the company-level licence-location and
advertising sections. Ins. Code ch. 651 and 28 TAC ch. 25. Quotes are taken from `sources/TX/` by
script, never retyped.

## TX-P-0077 The PFA is in writing on a form the commissioner approved

```yaml
source: TX-S-IN651.151
quote: (a) A premium finance agreement must be in writing on a form approved by the commissioner.
disposition: form_requirement
```

Forms are approved with the licence application; after that we keep them compliant (TX-P-0098).

## TX-P-0078 The insured dates and signs the PFA; the agent may sign for a commercial insured when premiums exceed $1,000

```yaml
source: TX-S-IN651.151
quote: '(b) A premium finance agreement must be dated and signed by the insured. An agreement may be signed
  on behalf of the insured by the insured''s agent if: (1) the agreement contains policies for other than
  personal, family, or household purposes; and (2) the premiums for the policies exceed $1,000.'
disposition: loan_obligation
```

"Premiums" is read as base premium before taxes and fees (TX-I-0009).

## TX-P-0079 The ten contents every PFA carries

```yaml
source: TX-S-IN651.151
quote: '(c) A premium finance agreement must contain: (1) the name and business address of the insurance
  agent or broker negotiating the related insurance contract; (2) the name and residence or business address
  of the insured as specified by the insured; (3) the name and business location of the insurance premium
  finance company to which payments are to be made; (4) a description of each insurance contract involved;
  (5) the amount of the premium for each insurance contract; (6) the total amount of the premiums for
  all insurance contracts; (7) the amount of any down payment; (8) the principal balance, which is the
  difference between the amounts under Subdivisions (6) and (7); (9) the total amount of the finance charge,
  which must describe each amount included and use the term "finance charge"; and (10) the balance payable
  by the insured, which is the sum of the amounts under Subdivisions (8) and (9).'
disposition: form_requirement
```

Agent, insured, lender, each policy and its premium, total premium, down payment, principal, finance charge, balance payable.

## TX-P-0080 APR, number of installments, installment amount and due dates

```yaml
source: TX-S-IN651.152
quote: 'Sec. 651.152. OTHER REQUIRED CONTENTS. In addition to the items required by Section 651.151, a
  premium finance agreement must contain the following, as applicable: (1) the finance charge expressed
  as an annual percentage rate, using the term "annual percentage rate"; (2) the number of installments
  required under the agreement; (3) the amount of each installment expressed in dollars; (4) the due date
  or period of each installment;'
disposition: form_requirement
```

Items (5) and (6), the late charge and the refund method, are TX-P-0038.

## TX-P-0081 Disclosures clear, conspicuous and in sequence; finance charge and APR more conspicuous; figures in 10-point or larger

```yaml
source: TX-S-IN651.153
quote: 'Sec. 651.153. FORM OF DISCLOSURES. (a) The disclosures required by Sections 651.151 and 651.152
  must be made clearly, conspicuously, and in meaningful sequence. (b) If the term "finance charge" or
  "annual percentage rate" is required to be used, the term must be printed more conspicuously than other
  required terminology. (c) Each numerical amount or percentage must be expressed as a figure and: (1)
  legibly handwritten; or (2) printed in not less than the equivalent of 10-point type, 75/1,000-inch
  computer type, or elite-size typewritten numerals.'
disposition: form_requirement
```


## TX-P-0082 The agent prepares the PFA and delivers the disclosures

```yaml
source: TX-S-IN651.155
quote: 'Sec. 651.155. RESPONSIBILITIES OF INSURANCE AGENT. An insurance agent shall: (1) prepare a premium
  finance agreement; and (2) deliver to the insured each disclosure statement required by law.'
disposition: third_party_duty
```

In our flow the portal prepares the PFA from the agent's submission and SignWell delivers it; the agent's representation (1) says the insured received a copy.

## TX-P-0083 No PFA that is not fully completed and executed

```yaml
source: TX-S-IN651.156
quote: Sec. 651.156. TAKING OF INCOMPLETE PREMIUM FINANCE AGREEMENT PROHIBITED. A license holder may not
  take a premium finance agreement that has not been fully completed and executed at the time the agreement
  is executed.
disposition: loan_obligation
```

See TX-I-0010 on policy numbers that follow under attestation.

## TX-P-0084 No waivers, incomplete instruments, wage assignments, real property liens or confessions of judgment

```yaml
source: TX-S-IN651.164
quote: '(c) A license holder may not take: (1) an instrument in which the insured waives any right accruing
  to the insured under this chapter; (2) an instrument that has not been fully completed and executed
  by the insured; (3) an assignment of wages as security for an insurance premium finance agreement entered
  into under this chapter; (4) a lien on real property as security for a premium finance agreement entered
  into under this chapter, except any lien created by law on the recording of an abstract of judgment;
  or (5) a confession of judgment or a power of attorney in favor of the license holder or a third person
  to confess judgment or to appear for an insured in a judicial proceeding.'
disposition: form_requirement
```

Applies to the PFA and anything signed with it.

## TX-P-0085 No rate or charge above what Finance Code ch. 342 allows

```yaml
source: TX-S-IN651.109
quote: (a) An insurance premium finance company may not take or receive from an insured a greater rate
  or charge than is authorized by Chapter 342, Finance Code.
disposition: pricing_constraint
```

Which ch. 342 route applies is OQ-0002 and C5.

## TX-P-0086 The charge begins on the earlier of the insurer-payment date or the policy effective date

```yaml
source: TX-S-IN651.109
quote: '(b) For purposes of this section, a charge begins on the earlier of: (1) the date from which the
  insurer requires payment of the premium and payment was made to the insurer for the financed policy;
  or (2) the effective date of the policy.'
disposition: pricing_constraint
```


## TX-P-0087 The finance charge is computed on premiums less the down payment

```yaml
source: TX-S-IN651.109
quote: (c) The finance charge is computed on the balance of the premiums due after subtracting any down
  payment made by the insured in accordance with the premium finance agreement.
disposition: pricing_constraint
```


## TX-P-0088 No compensation, profit share or fee share to an agent, unless an exception applies

```yaml
source: TX-S-IN651.110
quote: '(a-1) A person, partnership, or other entity described by Subsection (a) and involved in transactions
  related to the financing of insurance premiums may not: (1) directly or indirectly pay, allow, give,
  or offer to pay, allow, or give in any manner to an insurance agent or an employee of an insurance agent
  any consideration, compensation, or inducement for soliciting, accepting an application for, delivering,
  or administering premium finance agreements; (2) pay, allow, or offer to pay or allow an insurance agent
  or an employee of an insurance agent to share the profits of any person, partnership, or other entity
  if any portion of the share of profits is determined, either in whole or in part, by the amount of premium
  dollars financed or premium finance agreements placed; or (3) pay, allow, or offer to pay or allow an
  insurance agent or an employee of an insurance agent to share any portion of fees, including late fees,
  that are related to the premium finance agreement.'
disposition: company_obligation
```

For commercial lines the exception is (f), TX-P-0089.

## TX-P-0089 Commercial lines: agent compensation allowed if its source is disclosed, the percentage is disclosed above 2%, and it is based only on premiums actually financed

```yaml
source: TX-S-IN651.110
quote: '(f) Subsections (a-1) and (e) do not apply to a person, partnership, or other entity described
  by Subsection (a) and involved in transactions related to the financing of insurance premiums for commercial
  lines of insurance if, with respect to those transactions: (1) the insurance agent discloses in writing
  the source of any compensation to be received by the agent as a result of the insured entering into
  a premium finance agreement; (2) the agent provides in writing to the insured the amount of compensation,
  as a percentage of the premiums financed, if the amount of compensation received by the agent exceeds
  two percent of the premium amount financed; and (3) the amount of compensation is based only on actual
  premiums financed and is not paid as: (A) an advance on future premium finance agreements; or (B) a
  form of bonus for the agent agreeing to place finance agreements with the premium finance company.'
disposition: form_requirement
```

Counsel's reading is TX-I-0008. The disclosure is printed in our PFA (clause 11).

## TX-P-0090 Promotional merchandise of $10 or less

```yaml
source: TX-S-IN651.110
quote: (b) Subsection (a-1) does not prohibit the giving or offering of an article of merchandise to an
  insurance agent or an employee of an insurance agent that has a value of $10 or less on which there
  is an advertisement of the insurance premium finance company.
disposition: not_applicable
reason: A permission we do not use; (f) governs our agent compensation.
```

A permission. We rely on (f) for commercial lines.

## TX-P-0091 Payments to an agents' association under an approved contract

```yaml
source: TX-S-IN651.110
quote: '(c) Subsection (a-1) does not prohibit a person, partnership, or other entity described by Subsection
  (a) from making a payment under a contractual agreement with a validly organized and operating association
  of insurance agents or a subsidiary of the association if no part of a payment received under the agreement:
  (1) is distributed to an insurance agent or an employee of an insurance agent; or (2) inures directly
  to the benefit of a member of the association or an employee of the member. (d) A contractual agreement
  under Subsection (c): (1) must be in writing; and (2) is not valid until commissioner approval is received.'
disposition: not_applicable
reason: We have no contract with an agents' association.
```


## TX-P-0092 An agent who solely owns a premium finance company

```yaml
source: TX-S-IN651.110
quote: (e) Subsection (a-1) does not prohibit an insurance agent from being the sole owner or sole shareholder
  of an insurance premium finance company and receiving profits and fees of the insurance premium finance
  company if the insurance agent discloses in writing the agent's ownership interest in the insurance
  premium finance company to all insureds placed by the agent with the insurance premium finance company
  owned by the agent.
disposition: not_applicable
reason: No insurance agent owns XT IPF.
```


## TX-P-0093 No deceptive advertising; any rate advertised is stated as a simple APR

```yaml
source: TX-S-IN651.111
quote: Sec. 651.111. DECEPTIVE ADVERTISING PROHIBITED. (a) A license holder may not advertise or cause
  to be advertised in any manner any false, misleading, or deceptive statement or representation with
  regard to the rates, terms, or conditions of a premium finance agreement. (b) If rates or charges are
  stated in advertising, the license holder must express the rates or charges in terms of a simple annual
  percentage rate as defined by federal law.
disposition: company_obligation
```


## TX-P-0094 Business only at the address on the licence

```yaml
source: TX-S-IN651.104
quote: Sec. 651.104. BUSINESS LOCATION. A license holder may not engage in the business of insurance premium
  financing at any location other than the address stated on the license.
disposition: company_obligation
```


## TX-P-0095 Relocating the place of business: written notice to TDI, then the endorsement attached to the licence

```yaml
source: TX-S-IN651.105
quote: Sec. 651.105. RELOCATION OF PLACE OF BUSINESS. (a) A license holder who proposes to relocate the
  place where the holder engages in the business of insurance premium financing shall give written notice
  of the proposed change to the department. (b) If the department approves the proposed relocation, the
  department shall issue an endorsement to the license holder indicating the change and the date of the
  change. (c) The endorsement authorizes the license holder to engage in the business of insurance premium
  financing at the new location. The license holder shall attach the endorsement to the license for that
  location.
disposition: company_obligation
```

Separate from the mailing-address notice in 25.27 (TX-P-0075).

## TX-P-0096 Premium finance may share premises with another business unless TDI orders otherwise

```yaml
source: TX-S-IN651.106
quote: 'Sec. 651.106. BUSINESS PREMISES. (a) Except as provided by Subsection (b), a license holder may
  engage in the business of insurance premium financing: (1) in any office, suite, room, or place of business
  in which any other business is solicited or engaged in; or (2) in association or in conjunction with
  any other business. (b) Subsection (a) does not apply if the department: (1) determines, after a hearing,
  that the conduct by the license holder of the other business at the location for which the license was
  issued has concealed evasions of this chapter; and (2) orders the license holder in writing to stop
  engaging in the business of insurance premium financing at that location.'
disposition: definition
```

A permission: XT IPF may work from offices it shares with Crosstimbers.

## TX-P-0097 Business by mail and with insureds outside our community is allowed

```yaml
source: TX-S-IN651.107
quote: 'Sec. 651.107. ENGAGING IN BUSINESS BY MAIL OR OUTSIDE THE COMMUNITY. This chapter does not prohibit
  a license holder from engaging in the business of insurance premium financing: (1) by mail; or (2) with
  persons who do not reside in the same community as the licensed location.'
disposition: definition
```

A permission: statewide, remote origination is fine.

## TX-P-0098 Forms approved with the licence application; afterwards we keep every form compliant

```yaml
source: TX-S-TAC25.31
quote: (a) The Department shall review and approve, prior to use, all insurance premium finance business
  forms submitted as part of the initial application for license. Thereafter, each licensee shall insure
  that any business form used complies with the requirements of the Insurance Code, Chapter 24, and this
  chapter.
disposition: company_obligation
```


## TX-P-0099 The six forms filed with the licence application

```yaml
source: TX-S-TAC25.31
quote: (b) An Insurance Premium Finance Agreement form, a Memorandum of Agreement form, a notice of Premium
  Finance Agreement form, a Notice of Intent to Cancel form, a Notice of Cancellation form, and a Reinstatement
  Request form shall accompany each license application. The forms shall reflect the applicant's preprinted
  information including the insurance premium finance company's name, physical address, mailing address
  and telephone number.
disposition: not_applicable
reason: Applies to the licence application; XT IPF is licensed. Ongoing compliance is TX-P-0098.
```


## TX-P-0100 The PFA follows the statutory format (now 651.151-.153)

```yaml
source: TX-S-TAC25.31
quote: (c) The format of the Insurance Premium Finance Agreement shall be in accordance with the Insurance
  Code, Article 24.11.
disposition: form_requirement
```

Article 24.11 was recodified as ch. 651 subch. D.

## TX-P-0101 A declined PFA: reasons to the insured under Reg B; the agent is told of the denial without reasons

```yaml
source: TX-S-TAC25.41
quote: Notice of adverse action shall be sent to the insured, giving reasons for denial of any insurance
  premium finance agreement, as required by Regulation B of the Equal Credit Opportunity Act, 15 United
  States Code §§1691 et seq. Notice that the loan was denied shall be sent to the agent, but shall not
  include the reasons for denial.
disposition: loan_obligation
```

Whether Reg B's business-credit rules shape this is OQ-0008.

## TX-P-0102 A rate and refund chart, available to examiners and, on request, to insureds

```yaml
source: TX-S-TAC25.42
quote: Each insurance premium finance company shall establish and maintain a rate and refund chart which
  complies with the authorized rates required by the Credit Code, Chapters 3 and 4, and the Insurance
  Code, Chapter 24. A copy of the rate and refund chart prepared by the insurance premium finance company
  shall be made available for review and inspection upon request by an examiner of the Department. The
  rate and refund chart shall also be made available to the insured upon request.
disposition: company_obligation
```


## TX-P-0103 No change to a PFA without the insured's agreement; an unacceptable PFA goes back to the agent within three working days

```yaml
source: TX-S-TAC25.43
quote: An insurance premium finance company may not alter any insurance premium finance agreement unless
  agreed to by the insured. The insurance premium finance company shall return any unacceptable agreement
  to the agent from whom it was received within three working days of the date of receipt.
disposition: loan_obligation
```


## TX-P-0104 No splitting one insured across concurrent PFAs to raise the charge

```yaml
source: TX-S-TAC25.45
quote: A licensee may make more than one insurance premium finance loan agreement with the same insured.
  However, no licensee shall induce or permit any person to be obligated directly or indirectly under
  more than one insurance premium finance agreement concurrently, for the purpose of obtaining a higher
  authorized charge than would otherwise be permitted.
disposition: pricing_constraint
```

Several PFAs for one insured are allowed; doing it to earn a higher charge is not.

## TX-P-0105 Texas Medical Liability JUA coverage goes on its own PFA

```yaml
source: TX-S-TAC25.47
quote: Insurance coverage provided by authority of the Insurance Code, Article 21.49-3 (Texas Medical
  Liability Insurance Underwriting Association Act) may not be financed in conjunction with other types
  of insurance under a single insurance premium finance agreement, but must be financed by a separate
  agreement.
disposition: loan_obligation
```

## TX-P-0157 An agent's fee for a motor vehicle record or property photograph is capped at the agent's cost

```yaml
source: TX-S-IN4005.003
quote: (a) A general property and casualty agent or personal lines property and casualty agent may charge a
  client a fee to reimburse the agent for costs the agent incurred in obtaining a motor vehicle record or photograph
  of property described under Section 4005.002. The fee may not exceed the actual costs to the agent.
disposition: third_party_duty
```

The only numeric limit Texas puts on an agent's fee: actual cost, for these two items only.


## TX-P-0158 An agent may charge a reasonable service fee

```yaml
source: TX-S-IN4005.003
quote: '(b) For services provided to a client, a property and casualty agent described by Subsection (a) may
  charge a reasonable fee, including a fee for: (1) special delivery or postal charges; (2) printing or reproduction
  costs; (3) electronic mail costs; (4) telephone transmission costs; and (5) similar costs that the agent
  incurs on behalf of the client.'
disposition: third_party_duty
```

No dollar or percentage cap; the standard is "reasonable". The list is examples, not a limit.


## TX-P-0159 An agent's fee needs the client's notice and written consent before the expense

```yaml
source: TX-S-IN4005.003
quote: '(c) A property and casualty agent described by Subsection (a) may charge a client a fee under this
  section only if, before the agent incurs an expense for the client, the agent: (1) notifies the client of
  the agent''s fee; and (2) obtains the client''s written consent for each fee to be charged.'
disposition: third_party_duty
```

Written consent for each fee, obtained before the agent incurs the expense. Binds the agent, not us.
If an agent fee is ever carried in the amount we finance, this is the consent the agent must hold.


## TX-P-0160 An agent paid commission may not take an extra fee for the same services, except listed, disclosed fees

```yaml
source: TX-S-IN4005.054
quote: 'Sec. 4005.054. RECEIVING ADDITIONAL FEE PROHIBITED. A person who holds a license under this code and
  receives a commission or other consideration for services as an agent may not receive an additional fee for
  those services provided to the same client except for a fee: (1) described by Section 550.001 or 4005.003;
  and (2) for which disclosure is made as required under Section 4005.003 or Section 4005.004.'
disposition: third_party_duty
```

An agent fee on top of commission is lawful only if it is a fee 550.001 or 4005.003 describes and it was
disclosed under 4005.003 (TX-P-0159) or 4005.004.


## TX-P-0161 What an insurer or agent may collect with an application or policy

```yaml
source: TX-S-IN550.001
quote: '(a) An insurer or an insurer''s agent or sponsoring organization may not solicit or collect, in connection
  with an application for insurance or the issuance of a policy, a payment other than: (1) a premium; (2) a
  tax; (3) a finance charge; (4) a policy fee; (5) an agent fee; (6) a service fee, including a charge for
  costs described by Section 4005.003; (7) an inspection fee; or (8) membership dues in a sponsoring organization.'
disposition: third_party_duty
```

The closed list of charges an agent may collect with a policy. "An agent fee" and "a service fee" are on
it; neither is capped here. A finance charge is listed too, but ours is governed by ch. 651, not this
section. Subsections (b)-(d) (sponsoring organizations, criminal penalties) do not bear on a loan action.
