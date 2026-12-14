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
effective: {from: 2026-12-13, applies_to_loans: all}
alternatives: ['Method (2), crediting the finance charge on the returned premium and revising the schedule.
    Fairer to the insured on a large return; more work in NLS.']
decided: 2026-12-13
```

Sets how LA-0035 posts mid-term return premium.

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

An overpayment we owe an insured is refunded in full (BR-0027) rather than credited to later payments, so the
25.56 credit route is not used. Mid-term return premium is different: it is our collateral and reduces the
balance (BR-0053).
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
