# Open questions

Carried over on 2026-12-12 from the legal sweep list (`open-questions.md`, 2026-12-10), with
their old IDs in `legacy_ids`. `meanwhile` is the interim position we follow until each is answered.
What depends on each is filled in as the Texas stages are written.

## How this folder is organised (Tripp, 2026-12-16)

By the loan state the question bears on, with `global/` for questions that span more than one state,
split by domain. Inside each folder, one file per jurisdiction (`TX.md`, `AR.md`): one state's
analysis is never copied to another (L14). A question keeps its ID wherever it lives; to find one,
`grep -rn "^## OQ-0001" questions/`.

| Folder | What goes here |
|---|---|
| `signing/` | Before the agency countersigns: eligibility, the PFA's content, adverse action |
| `executed/` | Countersigned, not yet funded: the NOPFA, funding, processing time |
| `funded/` | After every payout is paid: charges, notices of intent to cancel and cancellation, refunds, return premium |
| `global/legal/` | Which law governs and how rates are computed, across every state |
| `global/mail/` | How a notice must be sent |
| `global/company/` | The licence and the company's own obligations |

Until 2026-12-16 every Texas question was in `questions/TX.md`. The research runs of 2026-12-13
(`runs/2026-12-13-*`) point there; OQ-0001 is now in `executed/TX.md` and OQ-0016 in `funded/TX.md`.
