# CLAUDE.md

Bridgeline Premium Finance's servicing corpus. XT IPF, LLC (dba Bridgeline Premium Finance) lends to
commercial insureds to finance insurance premiums. Texas is live, Florida is next, and about 14 states
that don't regulate premium finance come later. The corpus traces each obligation from the words of the
law to every action a loan or the company needs, with the reason for each step:

```
source → provision → requirement → (interpretation) → business rule / decision → loan or company action
```

Internal only. `counsel/` is privileged: never copy counsel text out of this repo, into another repo, a
ticket, Slack or a public artifact. Refer to it by issue ID (`COUNSEL-TX-2026-07-20#2`).

## Read first

1. `views/README.md`: the index of the generated views. Start here for any question.
2. `README.md`: the layout, the record fields, the servicing priorities and the scoping rules.
3. `SPEC.md`: the design and why it is this way. Read only when changing how the corpus works.
4. `LESSONS.md`: numbered rules (L1, L2, ...) from earlier research. Cite them when they apply.

## Finding things

| You want | Open |
|---|---|
| What happens on a loan at a stage, and why | `views/stage-<stage>.md` (origination, funding, delinquency, cancellation, servicing, payoff-refund) |
| Company obligations (licence, filings, records, advertising) | `views/company.md` |
| What is not built, or built differently from the rule | `views/not-built.md` |
| Decisions waiting for Tripp | `views/decisions-needed.md` |
| Open questions and the interim position on each | `views/open-questions.md` |
| Action items by loan state (Signing, Executed, Funded, then global by domain), and the research queue | `views/action-items.md` (records in `todo/<state>/` and `todo/global/<domain>/`) |
| Forms and whether each meets the law | `views/forms.md` |
| The four servicing workflows being designed | `todo/workstreams.md` |
| A workflow's map, audit and the pipeline that automates it | `workflows/README.md` |
| A record by ID | `grep -rn "^## BR-0030" --include=*.md .` (any ID: `TX-P-`, `TX-Q-`, `TX-I-`, `BR-`, `DEC-`, `LA-`, `CA-`, `FORM-TX-`, `OQ-`, `TD-`, `COUNSEL-TX-`) |
| Everything that cites a record | `grep -rn "BR-0030" --include=*.md . \| grep -v views/` |
| A manual procedure ops follows until the system does it | `procedures/` (linked from the stage view) |
| Which counsel file holds an issue | `counsel/README.md` (issue IDs only) |
| The text of a statute or rule | `sources/TX/<chapter>/<section>.md` (e.g. `sources/TX/IN651/651.161.md`, `sources/TX/TAC25/25.58.md`) |

To trace a question downward, start from the stage view's action, then follow its `rules:`, each rule's
`requirements:`, `decisions:` and `interpretations:`, and each requirement's `provisions:` to the
quoted words in `sources/`. To trace upward from a law, grep the section's source ID
(`TX-S-IN651.161`) to find its provisions, then grep those.

## Commands

```bash
python3 tools/corpus.py build   # regenerate views/ (commit them)
python3 tools/corpus.py check   # must show 0 errors before every commit
```

`check` enforces links, field values, quotes appearing word for word in the cited source, set points
within their legal bounds, coverage (every Texas and federal source is cited or under a chapter note),
form file hashes, and views being current. Warnings are known gaps (actions with no proof, forms not
yet checked); they don't block.

## Rules for changing the corpus

- **Quote the law by script, never retype it.** A provision's `quote` is copied from the source file.
- **Authority order:** the statute's text, then counsel, then verified absences (`negative/`), then
  our own readings. Counsel resolves ambiguity, never clear text.
- **Over-restriction is as wrong as over-permission.** A provision prohibits only what its quoted words
  prohibit. Silence is not prohibition (L6).
- **Every loan is commercial.** A consumer-only rule doesn't apply, and the record says so.
- **One state's analysis is never copied to another state** (L14). The insured's home state governs.
- **Decided records are superseded, never edited.** Give the old one `effective.to` and
  `superseded_by`, and write a new one. Then move the old record into its folder's `superseded.md`, the archive (`rules/superseded.md`,
  `decisions/superseded.md`, `actions/loan/superseded.md`), and repoint every live record to the new one: `check`
  fails on a live record that still links a superseded one. Superseded records are archived, not deleted, so a loan
  can always be traced to the rule that governed it (Tripp, 2026-12-15). A record still `status: proposed` (not yet decided by Tripp)
  may be revised in place. Fixing a typo or adding a cross-reference is not a change of substance.
- **Tripp decides.** Draft new rules and decisions as `status: proposed` with a recommendation; only
  his answer makes them `decided`. Record his words as the reason.
- **Working rules stay proposed until the design settles.** While a workflow is still being designed, its
  rules stay `status: proposed` and are revised in place, round after round, so there is only ever one
  version of each. Tripp marks them `decided` once the final design is agreed. Supersede only a decided rule
  that has been in force; never write a record that is superseded the same day. A proposed rule that will
  replace a decided one says so in its text, and the decided rule stays in force until then.
- **Deferred work** carries `deferred_to: <workstream>` and drops out of `decisions-needed`.
- **Audit for consistency every time a rule or decision is added, changed or superseded**, before it is
  committed, and put what you find in front of Tripp to resolve. Business logic drift here becomes drift in the
  product code. The audit:
  1. **The corpus.** Grep every record, procedure, script, workflow map and to-do that cites the new record,
     the record it replaces, and each requirement it cites. Read every other rule and decision on the same
     requirements or topic. Look for contradictions, method descriptions that no longer hold, and links to
     replaced records (`check` fails on a live record whose YAML still links a superseded one).
  2. **The code and the data.** Search `ipf-portal`, `ipf-borrower`, `ipf-servicing` (and `bridgeline-close`
     for anything that books) for where today's behaviour is implemented, and compare it with the rule. Where
     they disagree, read production data (read-only) to see whether the conflicting path has run and how many
     loans it can reach.
  3. **Surface each finding** with: what conflicts (record IDs, files, code paths); the practical impact, that
     is, where the existing logic is already built in (code, procedures, scripts, emails, docs) and which live
     loans it affects or could; and a recommended resolution. Fix only mechanical things yourself (a stale
     cross-reference, a broken link). Anything of substance waits for Tripp.
  4. **Record what stays open** as a TD or an OQ, so it shows in the views until it is resolved.
- Run `build` then `check`. Commit to `main` with the session's Co-Authored-By and Claude-Session
  lines. If a push is blocked, stop and ask Tripp rather than working around it.

## Designing a servicing workflow from this corpus

The corpus says what must happen and why; the product repos (`ipf-portal`, `ipf-borrower`,
`ipf-servicing`) decide how. When designing a flow:

1. Start from its brief in `todo/workstreams.md` and read every record it lists.
2. Treat `decided` rules and decisions as constraints, `proposed` ones as drafts to confirm, and open
   questions' `meanwhile` as the interim position to build to.
3. Each action's `build` and `where` say what exists today and where it lives in code; read the code
   before trusting the record, which was true on its "as read" date.
4. If the design changes an action, a rule or a set point, update the corpus in the same piece of work:
   a superseding record, a new decision, or a new action, with the action's `where` pointing at the
   new code.
5. **Every pull request opens with a plain English rationale: why this work is needed**, written so someone outside
   the code follows it (what is wrong or missing today, what it costs, what the change makes possible). If the reason
   can't be put plainly, the work shouldn't be done (Tripp, 2026-12-18). Calls a reviewer must make (for Grant: schema,
   money path) are callouts at the top, each with its own rationale.

## Mistakes to avoid

- **Don't edit `views/`.** It is generated; edit the record and run `build`.
- **Don't add a heading of the form `## <ID>` outside a record.** The loader reads any heading that
  matches an ID pattern as a record.
- **Don't quote counsel in a commit message, PR or chat beyond what the person needs.** Refer to the
  issue ID.
- **A record's "as read" commit can be stale.** Production behaviour comes from the code and the
  database, not the corpus.
