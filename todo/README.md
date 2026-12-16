# Action items

Work the corpus has found that someone has to do: checks in NLS, questions for counsel, form updates,
development requests. Each names its owner and the records it serves (`for:`). When done, set
`status: done` and `done: <date>`, and change the records it serves in the same commit.

Development requests come only from decided records (SPEC.md).

## How this folder is organised (Tripp, 2026-12-16)

By the loan state the work changes, with `global/` for work that spans more than one state, split by
domain. A record keeps its ID wherever it lives; to find one, `grep -rn "^## TD-0036" todo/`.

| Folder | What goes here |
|---|---|
| `signing/` | Before the agency countersigns: pricing, eligibility, the PFA form, signing |
| `executed/` | Countersigned, not yet funded: payout gates, the NOPFA, funding |
| `funded/` | After every payout is paid: installments, autopay, delinquency, cancellation, payoff, return premium, refunds |
| `global/payment-processing/` | How borrower payments are taken and posted, whatever the state |
| `global/nls/` | NLS set-up and data that every state reads |
| `global/legal/` | Counsel memos, filings and agreements that span states |
| `global/mail/` | Mail vendors and proof of mailing, for every notice |
| `global/access/` | Access and tooling for the people and agents doing the work |

A new domain gets its own folder under `global/`. Each folder holds one `actions.md`.

`workstreams.md` (the servicing workstream briefs) is not a list of action items and stays here.

TD-0022 (a JUA check item) was removed on 2026-12-13 when JUA policies were blocked outright (BR-0041,
TD-0026); its number is not reused. TD-0031 (bank feed access) was removed the same day: Tripp ruled
the bank feed will not be brought in.
