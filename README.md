# Bridgeline research and servicing corpus

Two things live here:

1. **The servicing corpus:** the trail from the words of the law to every action a loan needs, with
   the reason for each step. Design: [SPEC.md](SPEC.md).
2. **The research library:** every dated research run (`runs/`), so we never pay for the same
   research twice.

Not legal advice. Internal only: `counsel/` is privileged, so never share this repo outside the
company as it stands (SPEC.md section 8).

## Before you change servicing behaviour

1. Open [views/](views/README.md) and the page for the loan stage you're touching (e.g.
   `views/stage-cancellation.md`). Each action shows what happens, when, to whom, which job does it,
   what proof it leaves, and the rule, decision and law behind it.
2. If your change moves an action (its timing, recipient, content or the job that does it), it needs
   a corpus PR alongside the code PR: a new decision or rule that supersedes the old one. Ask Claude
   to draft it.
3. If you're unsure whether something is required, ask Claude. It answers from these files and cites
   record IDs.

## Servicing priorities

1. **Legal compliance.** Non-negotiable.
2. **Financial protection.** Customer-friendly, but we protect ourselves first. Access to debt capital
   limits our growth, and lenders stay only if our decisions are financially sound.
3. **The agency's experience.**
4. **The insured's experience.**

Only legal compliance is absolute. The rest is a general ranking weighed with judgment: financial
protection usually comes first, but a small cost can be worth a large gain in experience. A rule that
departs from the order says why.

## How the corpus fits together

```
sources/       the law, word for word (one file per section)
provisions/    each piece of the law and whether it applies to us (a disposition)
requirements/  what the law asks of us, in plain English
interpretations/  our reading of anything unclear (counsel's reading points into counsel/)
rules/         what we do, and why, within the law
decisions/     set points (e.g. how many days) with the options we weighed
actions/       what happens on a loan (loan/) or for the company (company/)
forms/         what each form must meet, and whether it does
questions/     open questions, with the cautious reading we follow meanwhile
negative/      laws verified not to exist
counsel/       privileged advice, in full
views/         generated summaries; never edit by hand
procedures/    step-by-step manual procedures, drawn from the actions, for work not yet built
todo/          action items: checks, counsel questions, form updates, development requests, by owner
```

**Scoping rules** (from legal-os; numbered rules in [LESSONS.md](LESSONS.md)):

- Every loan is commercial. A consumer-only rule doesn't apply, and we say so.
- Silence isn't prohibition. A provision prohibits only what its quoted words prohibit (L6).
- An analysis under one state's law is never copied to another state (L14).
- The insured's home state (its principal place of business, from the PFA address) governs the loan.
- Authority order: the statute's text, then counsel, then our own readings. Counsel resolves
  ambiguity, never clear text.

## Record format

A source is a file with a YAML header and the verbatim law as its body. Every other record is a
heading, a YAML block, then plain-English prose:

````
## TX-Q-0031 NOITC gives at least 10 days

```yaml
provisions: [TX-P-0120, TX-P-0201]
topic: cancellation.noitc.min_days
value: 10
effective: {from: 2005-04-01, applies_to_loans: new}
```

What this means, for a reader with no context.
````

Fields by record type (`tools/corpus.py check` enforces them):

| Record | Fields |
|---|---|
| Provision `TX-P-` | `source`, `quote`, `disposition` (loan_obligation, company_obligation, form_requirement, pricing_constraint, third_party_duty, definition, not_applicable, unclear), `reason` (if not_applicable), `question` (if unclear), `flagged`. A chapter note uses `scope: rest_of_chapter`, `chapter`, `reason`, `read_on` instead of `source`/`quote` |
| Requirement `TX-Q-` | `provisions`, `interpretations`, `topic`, `value`, `effective`, `legacy_ids` |
| Interpretation `TX-I-` | `provisions`, `reading`, `why`, `decided_by`, `counsel` (issue ID), `privileged`, `status` (working, counsel-confirmed, superseded), `superseded_by`, `contradicts_text` |
| Business rule `BR-` | `requirements` (by state), `decisions`, `trigger` (legal_deadline, financial_exposure, experience_reminder), `priorities`, `constraints`, `decider`, `decided`, `effective`, `alternatives`, `supersedes`, `privileged` |
| Decision `DEC-` | `value`, `bound` ({TX: {requirement, direction: min or max}}), `options`, `recommendation`, `choice`, `decider`, `decided`, `effective`, `supersedes` |
| Loan action `LA-` / company action `CA-` | `stage` (loan actions), `what`, `to_whom`, `when`, `applies_to`, `rules`, `build` (built, partial, differs, not_built, manual), `where`, `proof` ({system, table, field} or none), `effective`, `supersedes` |
| Form `FORM-TX-` | `file`, `sha256`, `requirements` ({TX-Q-…: meets, does_not_meet, not_checked}) |
| Open question `OQ-` | `status` (open, answered), `depends`, `meanwhile`, `who_can_answer`, `answered_by` |
| Verified absence `TX-N-` | `finding`, `method`, `scope`, `verified`, `provenance`, `governs_instead`, `recheck_by`, `status` |
| Counsel issue `COUNSEL-TX-<date>#<n>` | headings in `counsel/` files; the text stays there |

`effective` is `{from: <date>, to: <date once superseded>, applies_to_loans: new|all}`. Changing
what we do means a new record that supersedes the old one, never an edit.

## Making a change

1. Claude drafts in a branch. Every claim about the law quotes the exact words.
2. `python3 tools/corpus.py check`: links resolve, quotes appear word for word in the source,
   set points stay within their legal bounds, views are current.
3. A second Claude pass, given only the source text, rereads each disposition and requirement. Its
   disagreements go in the records' `flagged:` fields and the PR description.
4. Tripp resolves the flags and merges. Merging is approval.
5. `python3 tools/corpus.py build` regenerates `views/`, which are committed.

Needs Python 3 and PyYAML (`pip install pyyaml`).

## Research library rules

1. **Search here first.** Before starting new research, search this repo (`grep -ri`) for the statute,
   rule or topic. Re-use a verified answer; only re-check it if the source may have changed since its
   retrieval date.
2. **One run, one folder:** `runs/YYYY-MM-DD-<topic>/` holding the report or ledgers, `notes/`, and
   `primary/` (the raw texts fetched).
3. **Never mark a claim Confirmed without quoting the primary text.** Secondary sources (blogs,
   summaries, our own memos) are leads, not authority.
4. **Counsel's word is its own source.** It lives in `counsel/`.
5. Add every new run to the index below.

## Index

| Date | Run | What it answers |
|---|---|---|
| 2026-06 to 08 | [legal-os-outputs](runs/2026-06-to-08-legal-os-outputs/README.md) | legal-os's Q&A answers on Texas servicing topics, pre-counsel memo work, multi-state comparisons and the 14 non-licensing states survey. Leads, not authority |
| 2026-12-10 | [agentic-servicing-ops-best-practices](runs/2026-12-10-agentic-servicing-ops-best-practices/report.md) | How to build supervised AI agents for servicing exceptions and graduate them to coded rules: approvals for money and notices, architecture, case records, escalation, failure modes, US regulatory view |
| 2026-12-10 | [texas-premium-finance-obligations](runs/2026-12-10-texas-premium-finance-obligations/) | Every Texas statute (Ins. Code ch. 651; Fin. Code chs. 302, 303, 306, 342; Prop. Code chs. 72, 74) and 28 TAC ch. 25 rule behind a premium finance loan's obligations, verified against official text; federal Reg Z / Reg B reach; counsel's positions; LetterStream proof-of-mailing options |
| 2026-12-12 | [regulatory-knowledge-corpus](runs/2026-12-12-regulatory-knowledge-corpus/report.md) | Best practice for a regulatory knowledge corpus: examiner expectations, legal-informatics standards (what to borrow, what to skip), obligation extraction and AI controls, traceability and decision records, multi-state rule modelling and choice of law |

## Not legal advice

These are working research notes. Anything that decides how we treat a customer goes to counsel.
