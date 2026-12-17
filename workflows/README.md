# Workflows: from "how does this work" to pull requests

One folder per servicing or operations workflow being automated, written by a pipeline of skills:

| Stage | Skill | Writes |
|---|---|---|
| 1 | `map-workflow` | `workflows/<slug>/map.md`: the workflow as practiced, with evidence from mail, Dropbox, meetings, Slack, Linear, data, code and this corpus |
| 2 | `audit-workflow` (complex or money workflows) | `workflows/<slug>/audit.md` and `cases.csv`: every case in history, edge cases counted, money reconciled, live cases needing action |
| 3 | `spec-workflow` | The decision brief in `ipf-portal/docs/plans/YYYY-MM-DD-<slug>-brief.md`, decisions recorded in this corpus, a pointer added to the map |
| 4 | `write-plan` | One plan per repo, in that repo's `docs/plans/` |
| 5 | `test-driven-development`, `ship` | PRs, each updating the corpus action it builds |

Maps and audits summarize confidential mail and data; raw pulls never come into this repo. No heading in
these files may start with a corpus record ID. The ranked workflows and their record anchors are in
`todo/workstreams.md`.

`signing-to-funded/` is shaped differently: it designs the flow from countersignature to funding as a state model
(`model.yaml`), card-by-card decision trees (`cards.yaml`) and a decision log (`decisions.yaml`), with the page
Tripp reviews generated from them (`page/`). Its decisions that change corpus records are proposed records
(BR-0080 to BR-0082). Start from its `map.md`.
