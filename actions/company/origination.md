# Company actions: origination

## CA-0004 The rate and refund chart can be produced for an examiner or an insured

```yaml
what: A printable chart of the pricing grid's rates and the Rule of 78s refund table, kept in step with
  the engine.
to_whom: TDI examiners, insureds who ask
when: When the first TDI exam is scheduled; then on request.
applies_to: the company
rules: [BR-0042]
build: manual
where: Tripp, when the exam is scheduled
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

## CA-0005 A move of the place of business is noticed to TDI first

```yaml
what: Written notice to TDI before relocating; the endorsement is kept with the licence.
to_whom: TDI
when: Before any move of the place of business.
applies_to: the company
rules: [BR-0050]
build: manual
where: "Tripp"
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

## CA-0006 Marketing is checked for rate claims before it is published

```yaml
what: Website and blog posts state no rate except as an APR and no claim about rates or terms we cannot stand behind.
to_whom: the public
when: Before publishing.
applies_to: the company
rules: [BR-0044]
build: manual
where: "bridgeline-pf-site docs/publishing-checklist.md; post:lint flags APRs"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

## CA-0007 Every agency and partner agreement carries counsel's adoption language

```yaml
what: Each agency and distribution partner we pay signs an agreement in which it adopts the PFA's compensation disclosure as its own 651.110(f) disclosure.
to_whom: agencies, distribution partners
when: At onboarding.
applies_to: the company
rules: [BR-0036]
build: manual
where: "agency and partner agreements, signed outside the portal; not checked (TD-0024)"
proof: none
effective: {from: 2026-12-10, applies_to_loans: all}
```

The PFA's agent representation (15) carries the adoption for the signing agent (COUNSEL-TX-2026-07-20#1
item 5). A wholesaler never signs the PFA, so its own agreement is where its adoption lives.
