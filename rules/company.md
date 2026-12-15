# Business rules: company obligations

What XT IPF does as a licensee. Each decided rule records who decided it and when; `status: proposed` waits for Tripp, and `deferred_to` names the workstream that will settle it.

## BR-0048 Tripp files the annual report and pays the assessment by April 1

```yaml
requirements: {TX: [TX-Q-0049]}
trigger: legal_deadline
priorities:
  legal: A fixed statutory date.
  financial: Neutral.
  agency: Neutral.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives: []
```

Settled T15. The report needs a sworn financial statement and an officer's or director's affidavit.

## BR-0049 The licence is renewed by December 31

```yaml
requirements: {TX: [TX-Q-0050]}
trigger: legal_deadline
priorities:
  legal: A fixed date; a lapsed licence stops new loans.
  financial: Neutral.
  agency: Neutral.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-10
effective: {from: 2026-12-10, applies_to_loans: all}
alternatives: []
```

Settled C16. The form is PF1C, postmarked by December 31, with the $200 fee and a franchise tax
certificate.

## BR-0050 A move of the office, a new name or a move of accounts is filed with TDI 30 days ahead, and insureds are told

```yaml
requirements: {TX: [TX-Q-0051, TX-Q-0047]}
trigger: legal_deadline
priorities:
  legal: 25.26, 25.29 and 25.65 set the filings and the letters.
  financial: Neutral.
  agency: Neutral.
  insured: Knows where to pay and whom it deals with.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives: []
```

Tripp, 2026-12-14. Replaces BR-0043, which said only "before" the move; 25.26 sets 30 days and a letter to
insureds. A change of owner (25.28) belongs to the entity structure workstream (BR-0031), whose memo of
2026-07-13 already lists the filings. The licence already carries "Bridgeline Premium Finance" as an
assumed name (OQ-0021, Tripp 2026-12-13), so a name filing arises only if the name changes.

## BR-0051 Everyone who works Texas loans is pointed to this corpus, and XT IPF answers for what they do

```yaml
requirements: {TX: [TX-Q-0052]}
trigger: legal_deadline
priorities:
  legal: 25.4 charges every employee who negotiates, makes or collects loans with knowing the law.
  financial: Neutral.
  agency: Neutral.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives:
  - A formal training programme with sign-off. Heavier than a team this size needs.
```

The corpus's stage views are the reference: what to do, and why.
Approved by Tripp 2026-12-14.

## BR-0052 An advertising file is kept: every written solicitation, with its dates of use

```yaml
requirements:
  TX: [TX-Q-0053]
trigger: legal_deadline
priorities: {legal: '25.73 asks for "all written communications soliciting the financing of insurance
    premiums", kept between examinations.', financial: Neutral., agency: Neutral., insured: Neutral.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: [Rely on C19 (advertising ignored). C19 dealt with deceptive advertising; the file is a
    separate duty an examiner can ask for.]
decided: 2026-12-13
```

Most of the file already exists in tools: the website and blog in git (bridgeline-pf-site), outreach email
campaigns in the sending tool, LinkedIn posts on the company page. The rule is to be able to export them
with dates for an exam. Advertising names the licensee (25.72).

## BR-0053 Return premium on a live loan is credited the day it arrives as a current payment that reduces the next payments

```yaml
requirements:
  TX: [TX-Q-0056]
trigger: legal_deadline
priorities: {legal: Method (1) of 25.50; effective the day received (25.52)., financial: No finance charge
    recomputed; the loan pays off sooner., agency: Neutral., insured: 'Pays less, sooner; told the new
    figures (BR-0029).'}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, to: 2026-12-13, applies_to_loans: all}
superseded_by: BR-0058
alternatives: ['Method (2), crediting the finance charge on the returned premium and revising the schedule.
    Fairer to the insured on a large return; more work in NLS.']
decided: 2026-12-13
```

Sets how LA-0035 posts mid-term return premium.

## BR-0058 A credit owed to the insured lowers the next installment when it is smaller than that installment; otherwise it erases the final installments

```yaml
requirements:
  TX: [TX-Q-0056, TX-Q-0058, TX-Q-0033]
trigger: financial_exposure
priorities:
  legal: 25.50 and 25.56 each allow both treatments. Under one installment we use 25.50(1) / 25.56(a); otherwise 25.56(b), with 25.50(2)'s credit to the final maturing installments. Effective the day received (25.52), and the insured is told the amount, the date and the method (25.50(3), 25.56).
  financial: The insured keeps paying the same amount every month, so a large credit never becomes months with no payment followed by a tail we have to collect. Interest accrues daily on the balance, so the credit cuts interest by itself.
  agency: The client's monthly payment does not jump around; the loan simply ends sooner.
  insured: Pays less interest and finishes early, the way an extra payment works on a car loan.
constraints: []
decider: Tripp
decided: 2026-12-13
effective: {from: 2026-12-13, to: 2026-12-13, applies_to_loans: all}
superseded_by: BR-0059
alternatives:
  - Always credit the next payments (BR-0053, 25.50(1)). Rejected; a large credit means several skipped months and then a tail of payments, often with no coverage behind them.
  - Shrink every remaining payment and keep the end date (the other reading of 25.50(2)). Rejected; less protective, and payments change every time a credit lands.
```

Superseded the same day; what it covered is now split across three rules: BR-0059 (return premium always goes
to the final installments, with a finance charge credit), BR-0060 (an insured's partial prepayment pays the next
installment, then the final ones) and BR-0061 (an error in the insured's favour, proposed). Its financial note was also wrong: loans are precomputed by the Rule of 78s, so a principal credit
does not cut interest by itself.

Tripp, 2026-12-13: "If the overcharge is less than the next installment, we'll apply it against the next
installment (simplest approach). If the overcharge is greater than the next installment, we'll use method 2
and apply the credit to the final maturing installments", and "the insured keeps paying the same amount
and finishes early. this is the most protective for us, and how auto loans, etc work, so people should be
used to it. they end up paying less in interest because the final installments are erased."

**What it covers.** Every amount we credit to a live loan on the insured's behalf: return premium on a live
loan (an audit, a coverage reduction, a policy the insured cancels while others stay in force), an
overcharge or other error found in the insured's favour (25.56), and any similar adjustment. A credit equal
to the next installment counts as "one installment or more" and goes to the end.

**What it does not cover.** A surplus beyond everything owed is refunded (BR-0009, BR-0027). Money we paid an
insured by mistake is offset only with notice (BR-0054). Whether an insured's own payment above the
installment follows the same rule is not decided: NLS today treats it as paid ahead (BPF-3374955's two
$1,000 payments on a $524 installment, 10/14 and 11/23, left nothing due on 11/08 or 12/08 and the maturity
unchanged).

**How it lands in the systems.** A plain NLS PAYMENT pays ahead, so a credit of one installment or more needs
a transaction that reduces principal without advancing the next due date (not yet identified; to be tested
in NLS test). Autopay keeps debiting the full installment in that case. A credit under one installment
lowers the next autopay debit through the subscription's pending credit. Every rule that credits a loan
(LA-0035 and the cancellation and payoff stages) follows this one.


## BR-0054 We never offset money paid to an insured by mistake without telling them first in writing

```yaml
requirements: {TX: [TX-Q-0058]}
trigger: legal_deadline
priorities:
  legal: 25.55, with a copy of the notice in the insured's file.
  financial: Recovers the mistake.
  agency: Neutral.
  insured: No surprise deduction.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives: []
```

An overpayment we owe an insured is refunded (BR-0064) rather than credited to later payments, so the
25.56 credit route is not used. Mid-term return premium is different: it is our collateral and lowers the
remaining installments (BR-0062).
Approved by Tripp 2026-12-14.

## BR-0055 We never finance motor club dues

```yaml
requirements: {TX: [TX-Q-0059]}
trigger: legal_deadline
priorities:
  legal: 25.6.
  financial: Neutral.
  agency: Neutral.
  insured: Neutral.
constraints: []
decider: Tripp
decided: 2026-12-14
effective: {from: 2026-12-14, applies_to_loans: all}
alternatives: []
```

Tripp, 2026-12-14. 25.6 bars motor club dues and nothing else; this rule says nothing about agency fees. Motor club dues never reach a commercial PFA in practice; recorded so the extraction rules keep it so.

## BR-0056 We do not finance Texas Automobile Insurance Plan policies; the portal blocks them

```yaml
requirements:
  TX: [TX-Q-0060]
trigger: legal_deadline
priorities: {legal: 25.9 requires a bilingual comparison form before financing a TAIPA policy., financial: Neutral.,
  agency: Rare; assigned-risk auto., insured: Neutral.}
constraints: []
decider: Tripp
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: ['Finance them with the TDI comparison form, in English and Spanish, kept for examiners.']
decided: 2026-12-13
```

The same treatment as the JUA (BR-0041).

## BR-0079 We never offset money paid to an insured by mistake without telling them first in writing; money owed to the insured of a live loan is credited, not refunded

```yaml
requirements: {TX: [TX-Q-0058]}
trigger: legal_deadline
priorities:
  legal: 25.55, with a copy of the notice in the insured's file. Money owed to an insured while the loan is live is credited to it under 25.56(a) or 25.50 (TX-P-0136, TX-P-0158).
  financial: Recovers the mistake; credits stay on the loan while the insured still owes us.
  agency: Neutral.
  insured: No surprise deduction; money we owe them comes off what they owe.
constraints: []
decider: Tripp
status: proposed
questions: [OQ-0027]
effective: {from: 2026-12-15, applies_to_loans: all}
alternatives:
  - BR-0054's note, an overpayment refunded rather than credited and the 25.56 credit route not used. Rejected; BR-0061, BR-0076 and BR-0078 all credit a live loan.
```

Proposed 2026-12-15 (the decision tree's call 4) to replace BR-0054 once decided; BR-0054 stays decided and in force
until then. The rule itself is unchanged: an offset of money paid to an insured by mistake comes only after written
notice. What changes is the note that sits under it. Money the insured sent beyond what was due is a partial
prepayment while the loan is live (BR-0060) and is refunded only once nothing is owed (BR-0064); cash we collected by
mistake is credited to the next payments (BR-0076); a reduction in what we financed lowers the remaining installments
(BR-0062 and BR-0075; BR-0078, proposed). Answers OQ-0027 once decided.
