# Texas provisions: funding stage
Notice of the financing to the insurer, and processing and paying out the premium. Ins. Code ch. 651
and 28 TAC ch. 25. Quotes are taken from `sources/TX/` by script, never retyped. 25.63(a) and 25.64(b)
are in the cancellation stage (TX-P-0034, TX-P-0035).

## TX-P-0050 Notify the insurer of the PFA and of who was paid the premium

```yaml
source: TX-S-IN651.165
quote: '(a) An insurance premium finance company that enters into a premium finance agreement that includes
  an assignment or power of attorney shall notify the insurer or the Texas Windstorm Insurance Association,
  the Texas Automobile Insurance Plan Association, or the Texas Medical Liability Insurance Underwriting
  Association whose premiums are being financed: (1) of the existence of the agreement; and (2) to whom
  the premium payment has been made.'
disposition: loan_obligation
```

Every PFA with a power of attorney: notify the insurer (or TWIA, TAIPA, TMLIUA) that the agreement exists and to whom the premium was paid.

## TX-P-0051 County mutuals: notify and fund the county mutual itself

```yaml
source: TX-S-IN651.165
quote: (b) An insurance premium finance company shall notify and fund all premiums to a county mutual
  insurance company unless the insurance premium finance company is authorized in writing by the county
  mutual insurance company to notify or fund an agent or managing general agent.
disposition: loan_obligation
question: OQ-0001
```

Unless the county mutual authorizes us in writing to notify or fund its agent or MGA. Whether one blanket authorization is enough is OQ-0001.

## TX-P-0052 The notice before the 31st day after acceptance

```yaml
source: TX-S-IN651.165
quote: (c) Notice required under this section must be made before the 31st day after the date the premium
  finance agreement is accepted by the insurance premium finance company.
disposition: loan_obligation
```

The statute counts from acceptance. 25.64(a) counts from receipt and is stricter (TX-P-0053).

## TX-P-0053 The notice within 30 days after the agreement is received

```yaml
source: TX-S-TAC25.64
quote: (a) An insurance premium finance company which enters into an insurance premium finance agreement
  with an insured to finance an insurance policy or policies shall notify the insurer whose premiums are
  being financed of the existence of such agreement within a reasonable period of time not to exceed 30
  days after the date such agreement is received by the insurance premium finance company.
disposition: loan_obligation
```

The rule counts from the day the agreement is received, which is earlier than acceptance, so it sets the deadline. Received is the insured's signature (settled T1).

## TX-P-0054 A financing statement with every premium check delivered to an insurer

```yaml
source: TX-S-TAC25.63
quote: (b) Each premium financing check delivered to an insurance company shall contain with it a statement
  officially notifying the insurance company that the insurance policy has been financed and that the
  financier holds a power of attorney enabling it to recover monies in case of default by the insured.
  This document shall accompany the insurance application and premium finance company check as part of
  the total insurance application. These requirements shall also apply to the financing of insurance policies
  written through the Texas Workers' Compensation Insurance Fund and the Texas Medical Liability Insurance
  Underwriting Association.
disposition: loan_obligation
```

Applies when we deliver premium to the insurer, which we do when it is the billing party or when asked
(BR-0057). We treat an ACH payment like a check.

## TX-P-0055 Process within five working days of acceptance and pay promptly, or give notice of the delay

```yaml
source: TX-S-TAC25.44
quote: An insurance premium finance company shall exercise reasonable care in the processing of insurance
  premium finance agreements and shall promptly pay amounts due under such agreements. Reasonable time
  for processing of insurance premium finance agreements shall be within five working days after acceptance.
  If this time limitation cannot be met, the insurance premium finance company shall give notice of the
  delay to both insured and agent before the expiration of the five day period.
disposition: loan_obligation
question: OQ-0009
```

Reasonable care, prompt payment, five working days after acceptance, and a delay notice to insured and agent before the five days run out. Scope of "processing" and "amounts due" is OQ-0009.
