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
2. If your change moves an action (its timing, recipient, content or the job that does it), update
   the corpus alongside the code change: a new decision or rule that supersedes the old one, or a new
   action. Ask Claude to draft it (see "Making a change").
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
CLAUDE.md      how a Claude session navigates and changes this repo; read it first
sources/       the law, word for word (one file per section)
provisions/    each piece of the law and whether it applies to us (a disposition)
requirements/  what the law asks of us, in plain English
interpretations/  our reading of anything unclear (counsel's reading points into counsel/)
rules/         what we do, and why, within the law
decisions/     set points (e.g. how many days) with the options we weighed
actions/       what happens on a loan (loan/) or for the company (company/)
forms/         what each form must meet, and whether it does
questions/     open questions, with the position we follow meanwhile, and answered ones, by loan state
               (signing/, executed/, funded/) or global/<domain>/, one file per jurisdiction
negative/      laws verified not to exist
counsel/       privileged advice, in full
views/         generated summaries; never edit by hand
procedures/    step-by-step manual procedures, drawn from the actions, for work not yet built
todo/          action items by loan state (signing/, executed/, funded/) or global/<domain>/, and briefs for
               the servicing workstreams (workstreams.md)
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
## TX-Q-0000 NOITC gives at least 10 days

```yaml
provisions: [TX-P-0000, TX-P-0001]
topic: cancellation.noitc.min_days
value: 10
effective: {from: 2005-04-01, applies_to_loans: new}
```

What this means, for a reader with no context.
````

Fields by record type (`tools/corpus.py check` enforces them):

| Record | Fields |
|---|---|
| Provision `TX-P-` (federal `US-P-`) | `source`, `quote`, `disposition` (loan_obligation, company_obligation, form_requirement, pricing_constraint, third_party_duty, definition, not_applicable, unclear), `reason` (if not_applicable), `question` (if unclear). A chapter note uses `scope: rest_of_chapter`, `chapter`, `reason`, `read_on` instead of `source`/`quote` |
| Requirement `TX-Q-` | `provisions`, `interpretations`, `questions`, `topic`, `value`, `effective`, `legacy_ids` |
| Interpretation `TX-I-` | `provisions`, `reading`, `why`, `decided_by`, `counsel` (issue ID), `privileged`, `status` (working, counsel-confirmed, superseded), `superseded_by`, `contradicts_text`, `questions` |
| Business rule `BR-` | `requirements` (by state), `decisions`, `interpretations`, `questions`, `trigger` (legal_deadline, financial_exposure, experience_reminder), `priorities`, `constraints`, `decider`, `decided` or `status: proposed`, `deferred_to` (a workstream), `effective`, `alternatives`, `superseded_by`, `privileged` |
| Decision `DEC-` | `value`, `unit`, `bound` ({TX: {requirement, direction: min or max}}; the requirement must carry `value`), `questions`, `options`, `recommendation`, `choice`, `decider`, `decided` or `status: proposed`, `deferred_to`, `effective`, `superseded_by` |
| Loan action `LA-` / company action `CA-` | `stage` (loan actions), `what`, `to_whom`, `when`, `applies_to`, `rules`, `build` (built, partial, differs, not_built, manual), `where`, `channel` (mail, mail_tracking, email, ...), `proof` ({system, table, field} or none), `effective`, `superseded_by` |
| Form `FORM-TX-` | `file`, `sha256`, `requirements` ({TX-Q-…: meets, does_not_meet, not_checked}) |
| Open question `OQ-` | `status` (open, answered), `depends`, `meanwhile` (if open), `who_can_answer`, `answered_by` and `answered` (if answered), `legacy_ids` |
| Action item `TD-` | `owner`, `status` (open, done), `done` (date, if done), `for` (records it serves), `after` (items it waits on), `kind: research` (if it is research, listed in the research queue) |
| Verified absence `AR-N-` (any state) | `finding`, `method`, `scope`, `verified`, `provenance`, `governs_instead`, `recheck_by`, `status` |
| Counsel issue `COUNSEL-<ST>-<date>#<n>` | headings in `counsel/` files; the text stays there |

`effective` is `{from: <date>, to: <date once superseded>, applies_to_loans: new|all}`. Changing a
decided record means a new record and `superseded_by` on the old one, never an edit. The old record then moves to its
folder's `superseded.md`, and no live record may link it. A record still
`status: proposed` may be revised in place until Tripp decides it. Adding a cross-reference or fixing a
typo is not a change of substance.

## Making a change

1. Claude drafts the records. Every claim about the law quotes the exact words, copied by script.
2. New rules and decisions go in as `status: proposed` with a recommendation. Tripp decides; his answer
   and its date go into the record (`decided`, and his words in the prose or the decision's reason).
3. `python3 tools/corpus.py build` regenerates `views/`, then `python3 tools/corpus.py check`: links
   resolve, quotes appear word for word in the source, set points stay within their legal bounds,
   every Texas and federal source is covered, form hashes match, views are current. 0 errors.
4. Commit straight to `main`, views included. The record carries the approval; git carries the history.
5. For a large batch of new dispositions, a second Claude pass given only the source text rereads them;
   it changes the record or raises an open question rather than leaving a flag.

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
| 2026-12-13 | [certificate-of-mailing](runs/2026-12-13-certificate-of-mailing/README.md) | TD-0005: what a USPS Certificate of Mailing proves and who issues it (DMM 503), what Texas law requires and accepts as proof of mailing a NOITC (651.161, 25.58, 25.84-.85, BankDirect, Sudduth, Har-Con; Ins. Code ch. 35), which mail vendors provide one, and vendor mailing lag for OQ-0016 |
| 2026-12-13 | [county-mutual-authorization](runs/2026-12-13-county-mutual-authorization/README.md) | TD-0018 / OQ-0001: whether one standing written authorization per county mutual satisfies Ins. Code 651.165(b); the text, 25.64(b), the clause's history from the 1986 rule through S.B. 1302 (1989), the 1994-95 Texas Register and the 2003 recodification; chs. 912 and 4053; no court, AG or TDI construction found |

## Not legal advice

These are working research notes. Anything that decides how we treat a customer goes to counsel.
