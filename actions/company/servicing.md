# Company actions: servicing

## CA-0002 Records are kept, and nothing about a live loan is deleted

```yaml
what: The database, NLS, signed PFAs with their audit trails, notices with proof of mailing, and the Dropbox loan folders are kept at least four years after each loan's final entry; no automatic deletion touches a live loan.
to_whom: TDI examiners, the lender's auditors
when: Always.
applies_to: every loan
rules: [BR-0032]
build: partial
where: "no retention policy written; ipf-portal purge_test_data deletes test rows only"
proof: none
effective: {from: 2026-12-13, applies_to_loans: all}
```

Rests on a proposed rule (BR-0032).

## CA-0003 A mailing address change is noticed to TDI and every insured 15 days ahead

```yaml
what: Written notice to TDI and to every insured of record, with the contents 25.27(b) lists, mailed at least 15 days before the new mailing address takes effect.
to_whom: TDI, insureds
when: At least 15 days before the change.
applies_to: every mailing address change
rules: [BR-0033]
build: manual
where: "Tripp, by hand (done for the P.O. box move)"
proof: none
effective: {from: 2026-12-11, applies_to_loans: all}
```
