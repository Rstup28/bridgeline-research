# NLS test evidence: the amendment block, 2026-12-14

Test data only (XT_IPF_Test). No borrower data. Cited by `workflows/endorsements/map.md` as E36–E39.

- `AME12141721-report.md`: final full matrix, verdict PASS pending watch (266/266 gating checks).
- `AME12141721-checks.json`, `AME12141721.log`: every check and every posting of that run.
- `AME12141721-watch.json`: the first amended bill to re-check on each test loan, from 2026-12-22
  (`python3 watch.py` in `ipf-portal/.claude/skills/nls-pressure-test/scripts`).
- `AME12141634-report-first-run.md`: the first full run. It failed on three harness faults only, all fixed
  before the final run: two checks counted a later payment's own postings against the block, and the
  repeat-post check gated instead of producing a guard.
- `proposal-amendment.py`: the proposal tested, a copy of
  `ipf-portal/.claude/skills/nls-pressure-test/proposals/amendment.py` at the time of the run.

The earlier hand runs (tags `AMTEST-20261214-*`) are summarised in the skill's
`references/nls-behaviours.md`.
