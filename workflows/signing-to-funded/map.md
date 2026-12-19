# Flow 1: signing to funded

The design of a loan's path from the agency's countersignature to every payout paid, every insurer noticed, built
bottom up: facts, conditions, gates, milestones, stages, and for every state where it waits, who resolves it and how.
The Executed stage is worked in detail. Signing is Grant's domain and gets its own session. This folder is the one
source; the page Tripp reviews is generated from it.

## Files

| File | What it holds | Edit it when |
|---|---|---|
| `model.yaml` | The state model: stages, milestones, gates, conditions, record statuses, the NOPFA, switches, endings, the screens, every hold (H) with its resolution and screen, the error-case paths, the manual paths (M), the phases | A stage, milestone, condition, status or hold is added or changes |
| `cards.yaml` | The page's content: the flow summary (`flow`: purpose, glossary, error cases E1 to E19, waivers W1 to W5) and the Executed cards (`cards`: each card's decision tree in `TREES`, its notes, the gate 4 matrix) | A card or tree changes |
| `decisions.yaml` | The decision log: `settled` (S ids), `open` (O ids), `todo` (T ids), `retired` | Tripp decides, or a question is raised |
| `audit-2026-12-17.md` | The consistency audit against the decided corpus records, with recommendations for Tripp | Each time decisions are written into the corpus |
| `pr606-gap-2026-12-17.md` | ipf-portal PR 606 (the schema) compared with the final model: what matches, G1 to G6 for Tripp, G7 to G15 from decisions already made | PR 606 is revised, or a decision it depends on changes |
| `pr606-revision-plan-2026-12-18.md` | The plan to revise PR 606 in place to S101 to S106 (a copy of ipf-portal's `docs/plans/2026-12-18-pr606-revision-plan.md`), with points P1 to P6 for Tripp | The plan changes before it is built |
| `notes/ofac-research.md` | The OFAC research memo (deferred, OQ-0029) | |
| `page/build.py`, `page/chart.py` | Build the page; `chart.py` draws the flowchart | The page's layout changes (the layout and look are locked) |
| `page/check.py` | Checks the files agree: every cited S, O, T, E, H and M id exists; every hold has a resolution and a listed screen; every proper-path error case has a path | |

S, O, T and E ids are local to this workflow, not corpus record ids. Where a decision changes a corpus record, a
proposed corpus record cites the S ids: BR-0080 (gate 4 and payouts), BR-0081 (a bounce keeps the draw), BR-0082
(the NOPFA), BR-0083 and DEC-0020 (PFA expiry). They stay `proposed` while the workflow is designed and are revised in place; the decided records they
will replace (BR-0065, BR-0070, BR-0072's detail, BR-0073, DEC-0019) stay in force until Tripp decides them.

## Commands

```bash
cd workflows/signing-to-funded
python3 page/check.py                      # 0 errors before a commit
python3 page/build.py /tmp/flow1.html      # the page; Tripp reviews it as the artifact "Flow 1: signing to funded"
cd ../.. && python3 tools/corpus.py build && python3 tools/corpus.py check   # if a corpus record changed
```

The artifact is claude.ai slug `9f8a3a37-08af-401b-ac75-9193618927a2`: republish the built page to it with
`publish_files` (read its live version first). Say "updated", never "published".

## How the work is done

- **Card by card.** Each card opens with a decision tree drawn left to right; each branch shows its trigger and
  its actions. Waiver branches are left out (the reference keeps only error cases and waivers, S48).
- **Two tags on every line.** Decision: Tripp, Draft (to confirm) or Open. Kind: Today (the code now), Change
  (behaviour someone would notice), Restructure (the gate redesign, invisible), Not built. A Today line still needs
  Tripp's decision.
- **Tripp decides.** Draft with a recommendation; record his words. Read-only on every outside system, production
  included. No schema or code changes in this work. Counsel is cited by issue id only.
- **Ask before querying production.** List the data needed as a gap instead (Tripp, 2026-12-17).

## Where it stands (2026-12-17, phase 2 done)

- **Executed stage:** gate 4 and its eight conditions, milestones 4 to 6 and the NOPFAs are drawn as trees. The
  OFAC condition is deferred (S56): defined, its switch off, nothing built.
- **Decisions:** see `decisions.yaml`; the open ones are also listed on the page, under each card and in its summary.
- **Audit:** eighteen findings for Tripp in `audit-2026-12-17.md` (A13 to A18 from phase 1).
- **Phase 1 (done 2026-12-17):** `model.yaml` has `switches` (S75, S76: agency settings on all documents
  collected and all policies confirmed, one-loan waivers on those and the down payment and draw, all set by a
  Bridgeline super admin with a reason; OFAC global), `endings` (by the last milestone met, S62 to S74: one
  `end_application` with a reason; delete or Generate new PFA before milestone 2 (S78); cancel until any payout
  order is approved; never after), `transitions`, and the `ended` fact (S77). Counsel: O60, O66. O67 settled as S97.
- **Phase 2 (drafted 2026-12-17, to confirm):** `model.yaml` has `screens` (eight: a new funding queue, the Payouts
  card, payee verification, NOPFA review, switches and waivers, the end-loan dialog, cancellation tasks, and the
  agency's and insured's screens), `holds` H0 to H34 (each with a resolution path and the screen it is worked from),
  `error_cases` (E1, E3 to E11, each naming its hold) and `manual_paths` M1 to M9 (work done outside the system and
  how it is recorded). The page draws the three cards Error cases, Ops holds and their screens, and Manual paths
  from `model.yaml`. `check.py` fails on a hold with no resolution or no listed screen, an error case with no path,
  or an undefined H or M id. Settled since: S87 to S100 (error cases, O44, O67, O68, O75, O76); O71 deferred (S95). Screens designed in T14.
- **PFA expiry (2026-12-17, S79 to S82):** TX-I-0011 confirmed; acceptance at the earlier of the down payment settling
  and 3 working days after countersignature (per state); milestone 2 is the whole amount due at signing; every PFA
  expires at the later of the earliest effective date + 10 days and sent + 7 days. Proposed BR-0083 and DEC-0020
  (to replace BR-0046 and DEC-0013). Then S83 to S86: expiry sends the loan back to pricing, DEC-0013's
  price window retired, installments due before funding payable in the portal, day 25 also needs the down payment
  settled (ops alert, H32).
- **Screens to refine later (2026-12-17):** a gate 4 checklist for both audiences (S98), agency waiver requests on
  documents only (S99, S107, H33, H34), per-condition fields for PR 606 (T16), and the experience-review skill
  that inventories every action from today's code plus the planned changes (T17). Flag the rule to Grant in the PRs (T15). Audit A23 to A27.

## Phases

| # | Phase | Status |
|---|---|---|
| 0 | Consolidate into the corpus: this folder, BR-0080 to BR-0082, OQ-0029, OQ-0030, TD-0048, the audit | Done 2026-12-17 |
| 1 | Complete the skeleton for Executed and Funded: every state and transition, void and delete at each stage, each condition's switch scope (global, agency, loan) and default | Done 2026-12-17 (S62 to S78) |
| 2 | A resolution path for every non-happy state (E1 to E11, and every hold), the manual paths (e.g. a payout made outside Modern Treasury), and a screen for every ops hold | Done 2026-12-17 (S79 to S100); screens refined in the experience review (T17) |
| 3 | The open decisions: counsel for the legal ones (O60, O66), then one grill-me pass | |
| 4 | The alert schedule and the communications copy, derived from the finished model | |
| 5 | Build: update ipf-portal PR 606 (schema) against the final model, then each PR through write spec, review spec, write plan and ship. Every NLS change goes through the `nls-pressure-test` skill first (T18). Every PR opens with a plain English rationale for why the work is needed (Tripp, 2026-12-18; `CLAUDE.md`) | |
| 6 | Research for later PRs, not needed on day 1: Lob events (O49, O50), Lloyd's (O51), name-match services (T9), NLS close by API (T11) | |

## Starting a new session

Attach `bridgeline-research` and `ipf-portal` (plus `ipf-borrower` and `ipf-servicing` for code reads), then:

> Read `bridgeline-research/CLAUDE.md`, then `workflows/signing-to-funded/map.md`, the latest `handoff-*.md`,
> `build-map-2026-12-19.md`, `model.yaml` and `decisions.yaml`. We are on phase N of the signing-to-funded
> workflow. [The task.]
> Work in that folder, keep `page/check.py` and `tools/corpus.py check` at 0 errors, rebuild the page and update
> the artifact after each change, and commit to the session branch.
