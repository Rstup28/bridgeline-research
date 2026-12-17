# Flow 1: signing to funded

The design of a loan's path from the agency's countersignature to every payout paid, every insurer noticed, built
bottom up: facts, conditions, gates, milestones, stages, and for every state where it waits, who resolves it and how.
The Executed stage is worked in detail. Signing is Grant's domain and gets its own session. This folder is the one
source; the page Tripp reviews is generated from it.

## Files

| File | What it holds | Edit it when |
|---|---|---|
| `model.yaml` | The state model: stages, milestones, gates, conditions, record statuses, the NOPFA, every hold and whether a screen exists for it, the phases | A stage, milestone, condition, status or hold is added or changes |
| `cards.yaml` | The page's content: the flow summary (`flow`: purpose, glossary, error cases E1 to E19, waivers W1 to W5) and the Executed cards (`cards`: each card's decision tree in `TREES`, its notes, the gate 4 matrix) | A card or tree changes |
| `decisions.yaml` | The decision log: `settled` (S ids), `open` (O ids), `todo` (T ids), `retired` | Tripp decides, or a question is raised |
| `audit-2026-12-17.md` | The consistency audit against the decided corpus records, with recommendations for Tripp | Each time decisions are written into the corpus |
| `notes/ofac-research.md` | The OFAC research memo (deferred, OQ-0029) | |
| `page/build.py`, `page/chart.py` | Build the page; `chart.py` draws the flowchart | The page's layout changes (the layout and look are locked) |
| `page/check.py` | Checks the files agree: every cited S, O, T and E id exists, and every hold says whether it has a screen | |

S, O, T and E ids are local to this workflow, not corpus record ids. Where a decision changes a corpus record, a
proposed corpus record cites the S ids: BR-0080 (gate 4 and payouts), BR-0081 (a bounce keeps the draw), BR-0082
(the NOPFA). They stay `proposed` while the workflow is designed and are revised in place; the decided records they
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

## Where it stands (2026-12-17, end of phase 1 draft)

- **Executed stage:** gate 4 and its eight conditions, milestones 4 to 6 and the NOPFAs are drawn as trees. The
  OFAC condition is deferred (S56): defined, its switch off, nothing built.
- **Decisions:** see `decisions.yaml`; the open ones are also listed on the page, under each card and in its summary.
- **Audit:** eighteen findings for Tripp in `audit-2026-12-17.md` (A13 to A18 from phase 1).
- **Phase 1 (drafted, waiting on Tripp):** `model.yaml` gains `switches` (O52: an agency setting on all policies
  confirmed only, one-loan waivers W1 to W3, set by a super admin with a reason; OFAC global), `endings` (void and
  cancel by the last milestone met, settled as S62 to S71: one end_application with a reason, the agency and Bridgeline can cancel until the first payout order is approved) and `transitions`, and the `ended` fact (S61's field: `applications.ended_at`
  and `ended_reason`, widened). The page has two new cards, "Switches and waivers" and "Ending a loan".

## Phases

| # | Phase | Status |
|---|---|---|
| 0 | Consolidate into the corpus: this folder, BR-0080 to BR-0082, OQ-0029, OQ-0030, TD-0048, the audit | Done 2026-12-17 |
| 1 | Complete the skeleton for Executed and Funded: every state and transition, void and delete at each stage, each condition's switch scope (global, agency, loan) and default | Drafted 2026-12-17; waiting on Tripp (O52, O54 to O56, O59, O60, O63 to O66); ending settled (S62 to S71) |
| 2 | A resolution path for every non-happy state (E1 to E11, and every hold), the manual paths (e.g. a payout made outside Modern Treasury), and a screen for every ops hold | |
| 3 | The open decisions: research subagents for the researchable ones, counsel for the legal ones, then one grill-me pass | |
| 4 | The alert schedule and the communications copy, derived from the finished model | |
| 5 | Build: update ipf-portal PR 606 (schema) against the final model, then each PR through write spec, review spec, write plan and ship | |

## Starting a new session

Attach `bridgeline-research` and `ipf-portal` (plus `ipf-borrower` and `ipf-servicing` for code reads), then:

> Read `bridgeline-research/CLAUDE.md`, then `workflows/signing-to-funded/map.md`, `model.yaml`,
> `decisions.yaml` and `audit-2026-12-17.md`. We are on phase N of the signing-to-funded workflow. [The task.]
> Work in that folder, keep `page/check.py` and `tools/corpus.py check` at 0 errors, rebuild the page and update
> the artifact after each change, and commit to the session branch.
