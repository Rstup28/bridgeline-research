# Servicing knowledge corpus: specification

**Status:** v3, 2026-12-13. Decided by Tripp in the design interview of 2026-12-12, revised after a
two-reviewer spec review the same day, and brought in line with practice on 2026-12-13 (Texas steps 1-5
done; changes go straight to `main`, the record carrying Tripp's decision). Section 14 is the decision log and section 15 the
alternatives considered.

## 1. What this is and why

Bridgeline needs a servicing system that does everything the law requires on every loan, scales to
new states, and never makes us work out the same legal reasoning twice. Today that reasoning lives in
people's heads, in email threads with counsel, in legal-os (a statute Q&A tool), in the obligations
catalogue and in the code.

This repo becomes the one place that holds the **whole trail**, from the words of the law to the
action a loan needs, with the reason for every step:

```
Source text  →  Provision  →  Requirement  →  Business rule  →  Action
(the law,       (one piece     (what the law    (what we do,      (what happens on a loan or
 verbatim)       of it, and     asks of us, in   and why, within   for the company, which job
                 whether it     plain English)   the law)          does it, what proof it leaves)
                 applies to us)
```

A developer, product manager or ops person about to change servicing behaviour should be able to open
this repo and, in a few minutes, see what the law requires, what we decided, and why. Claude is the
first reader: it answers questions by reading these files, and drafts every change to them.

**It replaces legal-os** (`Rstup28/bridgeline-compliance-agent`). One home for the law and our
reasoning about it, so the two can't drift (section 12).

### Servicing priorities

Every rule records how it serves these, in this order:

1. **Legal compliance.** Non-negotiable: a rule may never trade it away.
2. **Financial protection.** We want to be customer-friendly, but we protect ourselves first. Access
   to debt capital is what will ultimately limit this business's growth, and keeping our lenders
   depends on our servicing decisions being financially sound.
3. **The agency's experience.**
4. **The insured's experience.**

Only the first is absolute. The other three are a general ranking, not a fixed order: financial
protection usually comes before experience, but a rule weighs them with judgment. For example, a small
financial cost may be worth a large gain for the agency or the insured. When a rule ranks them other
than in this order, its reasoning says why.

Every trigger (a reminder, an escalation, a void, a cancellation) is justified against these. A
trigger is one of three kinds:

- **legal deadline:** fixed by a state's law;
- **financial exposure:** keyed to a money or collateral event;
- **experience reminder:** to the insured first, then the agency. Ops is involved only for a legal
  or financial trigger.

## 2. Scope

**In:**
- Plain Markdown files with YAML headers, in git.
- One small Python script that checks the corpus and builds a few summaries (section 10).
- Claude drafts; Tripp decides, and his decision is recorded in the record itself.
- Three sections of output:
  - **A. Loan actions**, the main deliverable;
  - **B. Company obligations** (licensing, reporting, records, complaints);
  - **C. Forms compliance:** what each of our forms (PFA, NOPFA, NOITC, NOC and the insured emails)
    must contain and do, and whether the current form does.

**Out:**
- Examiner-grade rigour.
- Tags or comments in the product repos (ipf-portal, ipf-borrower, ipf-servicing).
- Recording a rule version on each loan.
- Scrapers that watch for changes in the law.
- An AI evaluation programme.
- Formal sign-off gates.
- The credit facility: not final, and not a legal source.
- The one-time audit and true-up of past manual actions. It comes after this, and will run off the
  action list's `applies_to`, `effective` and `proof` fields.
- Choosing the LetterStream replacement. The corpus states what any mailing process must do; the
  vendor choice is judged against that.

**Not legal advice.** It's internal, and it isn't shared outside the company as it stands, because
the counsel folder is privileged. Section 8 covers what goes into an extract.

## 3. Who reads it

The readers over the next six months are Adam and other developers, a product manager, and ops staff.
None of them has the context of the conversations that produced this. So:

- every record says what it means in plain English;
- every citation prints the human-readable section beside the ID (`TX-P-0001 (§651.161(b))`);
- the pages are organised by **stage of the loan**, not by statute.

Counsel isn't a reader. When counsel is needed, the `counsel-memo` workflow carried over from legal-os
produces a memo.

## 4. The layers

### 4.1 Sources: the law, word for word

- **What counts as a source:** statutes and government rules only.
  - In: state codes, state administrative rules, federal statutes and regulations.
  - Not sources: our own forms, vendor terms and the credit facility. Forms and vendors are judged
    *against* the rules (section C, and vendor selection).
  - Private rule sets such as NACHA's: recorded as a constraint inside the business rule they shape
    (e.g. the ACH retry limit), with a `last_verified` date and the rule's own citation. *(Proposed;
    confirm.)*
- **Federal law:** included only where a Texas loan action depends on it (e.g. E-SIGN for the signed
  PFA, Reg B adverse-action when we decline), and dispositioned section by section. Reg Z follows
  legal-os's rule: Part 226 as §651.001(9) cites it, not Part 1026.
- **Storage:** one file per section under `sources/<ST>/`. The YAML header holds:
  - the official citation;
  - the URL;
  - the retrieval date;
  - the effective date, where known;
  - the fetcher that produced it.

  The body is the text exactly as published, including Texas's two spaces after a full stop. Text
  that didn't extract cleanly is never saved (legal-os L5).
- **When the law changes:** a re-fetch that changes the text writes a new version of the file
  (`651.161@2027-09-01.md`) and keeps the old one. The old version is marked with the date it stopped
  being in force. An amendment enacted but not yet in force is fetched and held the same way, under
  its future effective date. It is never left out.
- **Retrieval:** legal-os's fetchers and their ground-truth tests move here at the first re-fetch
  (section 12). Re-fetching is deliberate, not scheduled.

### 4.2 Provisions: the pieces of the law, and whether they apply

A provision is a subsection, or a whole section or subchapter where it plainly doesn't touch us.

**Coverage**, in two steps (section 13):

1. **First:** every provision a Texas loan action rests on is dispositioned in full. Every other
   chapter in a held source gets one line saying it was read on a date and why it doesn't bear on a
   loan action.
2. **Then:** every remaining provision is dispositioned, so no text is left unread. `check` confirms
   that the provisions of each source together quote all of it.

Each provision has:
- **A permanent ID** (`TX-P-0001`), never reused. If the legislature renumbers a section, the ID stays
  the same and only the printed citation changes.
- The **citation**, and the **quoted text** it covers.
- A **disposition**, exactly one of:

  | Disposition | Meaning |
  |---|---|
  | `loan_obligation` | requires something on each loan |
  | `company_obligation` | requires something of the company |
  | `form_requirement` | governs what a form says or does |
  | `pricing_constraint` | limits rates, fees or charges |
  | `third_party_duty` | binds an insurer, agent or other party, and affects us |
  | `definition` | defines a term used elsewhere |
  | `not_applicable` | doesn't apply to us; the reason is required (e.g. personal lines only, §651.151(b)) |
  | `unclear` | can't tell without a judgment call; it links an open question |

- There is no `approved` status. A provision the second reader disputes is corrected, or made `unclear`
  with an open question; no flag is left standing.

**Scoping rules, inherited from legal-os:**
- Every loan is commercial. A consumer-only provision is `not_applicable` and says so.
- Over-restriction is as wrong as over-permission (L6): a provision prohibits only what its quoted
  words prohibit.
- An analysis made under one state's text is never copied to another state (L14).
- **Authority order:** the statute's text, then counsel, then our own interpretations and verified
  negatives. Counsel resolves ambiguity but never overrides clear text. An interpretation that
  appears to contradict the text is flagged (`contradicts_text: true`), never silently followed.

### 4.3 Requirements: what the law asks of us, in plain English

A requirement (`TX-Q-0000`) states, in plain English, one thing the law asks of us. It holds:
- the provisions it rests on;
- any interpretations it uses;
- a **topic** key (`cancellation.noitc.min_days`, `nopfa.deadline_days`);
- its **value**, where it has one (days, a cap, a method).

**Shared slots across states come at Florida.** Texas requirements carry the topic key for now. When
Florida is added, the topics in use become the shared list of requirement types (`taxonomy.yaml`),
each with:
- an ID;
- a direction for "strictest" (`max`, `min` or `named method`);
- `renamed_to` / `deprecated` fields.

From then on, each state's requirements fill those slots, and the state matrix shows them side by
side. For each state, a slot holds one of:
- **law:** the state's own provisions, cited;
- **no statute:** a verified absence (section 4.8);
- **not yet researched:** the honest default for a new state.

A slot added later starts as `not yet researched` for every state. A rule unique to one state goes
under a `state_specific` topic, not into a shared slot.

### 4.4 Interpretations

An interpretation is our reading of an unclear provision, kept as its own record (`TX-I-0007`). It
holds:
- the provision it reads;
- the reading itself;
- why;
- who decided: Tripp, or counsel;
- its status (`working`, `counsel-confirmed`, `superseded`, with `superseded_by`).

When counsel decided, the interpretation **points to the counsel issue** (`COUNSEL-TX-2026-01-13#3`)
and does not copy counsel's words. Counsel's text stays in `counsel/` (section 8). Requirements cite
interpretations; they never restate them.

When an interpretation is superseded, `check` flags every requirement, rule, decision and action
built on it.

### 4.5 Business rules and set points

A business rule (`BR-0000`) is behaviour, not wording. It says what we do, within the law. It holds:
- the states it covers, and for each, the requirements it satisfies;
- its trigger kind (legal deadline / financial exposure / experience reminder);
- how it serves each of the four priorities (required for set points; brief elsewhere);
- any outside constraint (e.g. NACHA, with `last_verified`);
- **decider:** Tripp, for every rule for now;
- the date decided, and its **effective** block (section 6);
- the alternatives rejected, and why.

**Set points** (the 7/30-day unsigned-PFA window, the 5/10-day down payment, the countersignature
wait, the number of days in a notice) each get a **decision record** (`DEC-0004`). It holds:
- **the value** (machine-readable);
- **the bound:** the requirement it must stay within, per state;
- the options, each scored against the four priorities;
- Claude's recommendation;
- Tripp's choice;
- the options rejected.

The number lives in the decision record and nowhere else. Rules and actions refer to it.
`check` confirms the value stays within its bound for every state served.

**States.** `states.yaml` lists every state with:
- licensed (yes / no / applying);
- serving (yes / no);
- research status (not_started, in_progress, coverage_complete, negative_only);
- `coverage_enforced`, which turns the coverage warning into an error once the state's coverage is done;
- an optional free-text `note`;
- tier, for states with no premium finance act:
  - **license required:** e.g. DC, NM;
  - **conduct rules elsewhere:** e.g. Nebraska §44-522 in its general insurance code;
  - **silent.**

A license-required state gets a licensing dossier, not a default. A state isn't served until its
research is done.

**The house default** fills only slots verified as `no statute`. The script computes it (the
strictest value among licensed states, by each slot's direction). A business rule holds the reasoning
for the default, not the copied values.

**Governing state (settled, 2026-12-12):** the insured's home state governs the loan. For a business
insured, the home state is the state of the insured's address on the PFA, meaning its principal place
of business. The policy's state and the PFA's choice-of-law clause don't change it.

### 4.6 Actions

**Loan actions** (`LA-0012`) are the main deliverable (section A). **Company actions** (`CA-0003`)
make up section B. Each action holds:
- **what** happens, and **to whom** (insured, agent, carrier, ops);
- **when:** the trigger event and timing. Any number comes from a decision or requirement, by
  reference;
- **applies_to:** which loans, e.g. every Texas loan, or only loans with a surplus-lines policy. This
  is the denominator for the true-up;
- **which rules** it carries out;
- **build:** `built` | `partial` | `differs` | `not_built` | `manual`;
- **where:** the system and job, not a file path. For example, `ipf-servicing:
  communications-scheduler, noic pass`;
- **proof:** `{system, table, field}`, or `none`. For example, `{ipf-portal DB, mail_outbox,
  mailed_at}`. `check` lists every `none` as a finding;
- **effective** (section 6).

An action is **provisional** when it depends on an unclear provision with an open question: it runs on
the conservative reading until the question closes. The script derives this; nobody types it.

### 4.7 Forms (section C)

One record per form and state (`FORM-TX-NOITC`), including the emails to insureds. It holds:
- the requirements the form must satisfy;
- the current version: a copy in `forms/files/` with its hash, so a changed form shows up in review;
- for each requirement: `meets` / `doesn't meet` / `not checked`, with the line of the form that shows
  it.

`check` confirms both directions: every `form_requirement` provision reaches a requirement and a
form, and every form requirement has a provision.

Rule scope is behaviour, so the **exact wording** of a form isn't in the rules. Only whether the form
meets each requirement is.

### 4.8 Verified absences

A record (`TX-N-0001`, `AR-N-0001`) that a specific authority does not exist. It holds:
- what was looked for;
- the method (enumerating the chapters is acceptable; a keyword search that found nothing is not;
  legal-os L8);
- the scope, with counts;
- the date and who established it;
- what governs instead;
- `recheck_by` (`check` warns when it's past).

If the legislature later enacts the authority, the record is marked `withdrawn`, not deleted.

### 4.9 Open questions

`OQ-0001…` replaces `open-questions.md`. Each one holds:
- the question;
- what depends on it;
- the conservative reading we follow meanwhile;
- who can answer it (Tripp, counsel, a regulator);
- when it was answered and by which record.

### 4.10 Action items

Work the corpus finds that someone has to do: a check in NLS, a question for counsel, a form update, a
development request. One record each, `TD-NNNN`, in `todo/`, filed by the loan state it changes (`signing/`, `executed/`,
`funded/`) or, when it spans states, under `global/<domain>/` (todo/README.md):

- `owner`: who does it (Tripp, ops, development, Claude);
- `status`: `open` or `done`, with `done: <date>`;
- `for`: the records it serves; `after`: action items that must finish first;
- `kind: research` for a research item, which `views/action-items.md` lists as the research queue.

A development request is written only from a decided record. `views/action-items.md` lists the open
ones by loan state and domain, naming each owner. When one is done, the records it serves change in the same commit.

## 5. IDs and citations

- Permanent IDs, by prefix:

  | Prefix | Record |
  |---|---|
  | `<ST>-S-` | source |
  | `<ST>-P-` | provision |
  | `<ST>-Q-` | requirement |
  | `<ST>-I-` | interpretation |
  | `<ST>-N-` | verified absence |
  | `COUNSEL-<ST>-<date>#<issue>` | counsel issue |
  | `BR-` | business rule |
  | `DEC-` | decision record |
  | `LA-` | loan action |
  | `CA-` | company action |
  | `FORM-<ST>-` | form |
  | `OQ-` | open question |
  | `TD-` | action item |

  `<ST>` is the two-letter state, or `US` for federal.
- An ID is never reused, renumbered or deleted. A withdrawn record stays, marked `withdrawn`.
- Records imported from the earlier work carry `legacy_ids`. For example, catalogue v1's `T6` and
  `C12`, and the settled ledger's entries, so the old numbering still finds them.
- In prose, a reference is the ID plus the current citation: `TX-P-0001 (§651.161(b))`, written by
  hand. `check` warns if the printed citation no longer matches the source. Quoted text and source
  bodies are never rewritten.

## 6. When the law or a rule changes

- **Records are superseded, never edited in substance.** This applies to requirements, rules,
  decisions and actions. The new record cites the one it replaces and says what changed and why.
  Fixing a typo is an edit; changing what we do is a new record.
- **A proposed record is a draft, not a version.** Until Tripp decides it, a `status: proposed` record is
  revised in place; superseding applies only once a record is decided and in force. This keeps one version
  of each rule while a design is still moving.
- **Every requirement, rule, decision and action carries `effective`:**
  - `from`: a date;
  - `to`: a date, once superseded;
  - `applies_to_loans: new | all`.

  **The default is `new`:** a change applies to loans booked on or after its effective date. A
  decision record can extend it to existing loans. Together with the action's `applies_to`, that tells
  the true-up which rule governed any loan on any date, without stamping anything on the loan.
- **What gets flagged for review:**
  - each source version has a fingerprint (sha256 of its whitespace-normalised text);
  - each provision has a fingerprint of its own quoted passage;
  - when a re-fetch changes a source, `check` lists the provisions whose quoted passage changed, and
    every record that cites them, through to the actions. Nothing else is flagged;
  - re-reading those records clears the flag;
  - the commit that follows a text-changing re-fetch includes a transition note: which loans follow
    the new text, and from when.

## 7. Making a change

1. **Claude drafts.** A claim about the law quotes the exact words it rests on, copied by script.
2. **The quote check:** `check` confirms that every quoted passage appears word for word in the cited
   source version.
3. **The second reader**, for a large batch of new dispositions: a separate Claude pass, given only the
   source text and the draft, rereads each disposition and requirement. A disagreement is resolved in
   the record (corrected, or made `unclear` with an open question).
4. **Tripp decides** each new rule and set point, drafted as `status: proposed`. His answer and its date
   go into the record.
5. `build` regenerates the summaries, `check` passes with 0 errors, and the change is committed straight
   to `main`.

**What triggers a change:**
- a new state;
- a re-fetch that changed text;
- a counsel answer;
- a decision;
- a change to how we service loans.

A developer changing servicing behaviour reads the stage page for the stage they're touching first.
If the change moves an action, the corpus change goes with it.

## 8. Counsel and extracts

- `counsel/` holds counsel's advice in full, unanonymised. Every file carries the header
  **"Privileged & Confidential: attorney-client communication"**.
- Each memo is split into issues with IDs (`COUNSEL-TX-2026-01-13#3`). Each records the attorney,
  firm, date and source document.
- Never write our own research into `counsel/` (legal-os L8).
- **Counsel's words appear only in `counsel/`.** Interpretations, rules and decisions point to the
  issue ID and state our resulting position in our own words. Any record whose reasoning rests on
  counsel carries `privileged: true`.
- **Extracts:** never share the repo outside the company. Sharing outside waives privilege, and
  anonymising doesn't fix that. An extract for the lender or an auditor is built from the action list
  and requirements, leaving out `counsel/` and every `privileged: true` record. A person checks it
  before it leaves. A script flag for this can be added when the first extract is needed.

## 9. Layout

```
CLAUDE.md               how a Claude session navigates and changes the repo; read first
SPEC.md                 this file
README.md               the entry point for people: how to find an answer, how to make a change
LESSONS.md              numbered rules carried over from legal-os (L1–L14), extended
states.yaml             licence, serving and research status, tier
sources/<ST>/           verbatim law, one file per section, versions kept
provisions/<ST>/        one file per topic or loan stage: the provisions, with dispositions,
                        plus chapter-notes.md
requirements/<ST>/      one file per loan stage (cancellation.md, payoff-refund.md …) and company.md
interpretations/<ST>/
rules/                  business rules
decisions/              decision records (set points and other choices)
actions/loan/           one file per loan stage
actions/company/
forms/                  form records; files/ holds the current versions, hashed
questions/              open and answered questions by loan state or global/<domain>/, one file per
                        jurisdiction (questions/README.md)
negative/               verified absences
procedures/             step-by-step manual procedures for work not yet built
todo/                   action items by loan state or global/<domain>/ (todo/README.md) and workstream
                        briefs (workstreams.md)
counsel/                privileged; full text
views/                  generated, committed: one page per loan stage, company, forms, not built,
                        no proof, open questions, decisions needed, action items, mail
                        requirements, coverage, needs review; views/README.md indexes them
tools/corpus.py
runs/                   dated research runs, as today
```

**Record format.** A source is one file with a YAML header and the verbatim text as its body. Every
other record lives in a Markdown file that holds several records, each written as:

````
## TX-Q-0000 NOITC gives at least 10 days

```yaml
provisions: [TX-P-0000, TX-P-0001]
topic: cancellation.noitc.min_days
value: 10
effective: {from: 2005-04-01, applies_to_loans: new}
```

Plain-English explanation for a reader with no context.
````

The heading carries the ID and a short title. The YAML block holds the fields the script checks. The
prose below it is for people.

Later: `taxonomy.yaml` and a state-matrix view (Florida), `views/values.json` (once product code reads
it), `tools/` fetchers and `ground_truth/` (first re-fetch), and `licensing/` from legal-os.

## 10. The script

One Python file, `tools/corpus.py`, standard library plus PyYAML. Two commands:

| Command | Does |
|---|---|
| `check` | IDs unique and well-formed; every link resolves; every quote appears in its cited source version; disposition coverage per section 4.2 (step 1 rules until step 2 is done); set-point values within their bounds; form links both ways; provisional status consistent with open questions; printed citations match sources (warning); verified absences past `recheck_by` (warning); needs-review list after a source change; views current. Exits non-zero on any failure. |
| `build` | Regenerates `views/`: one page per loan stage (law → requirement → rule → action), company actions, forms status, not built, no proof, open questions, needs review. |

The views are **committed**, so they can be read on GitHub with nothing to run, and a commit diff shows how a
rule change moves the action list. `check` fails if they're stale.

The legal-os export is a one-off script kept in `runs/`, not part of `corpus.py`.

## 11. How a reader uses it

- **A developer changing NOITC timing:**
  1. Open `views/stage-cancellation.md` and find the NOITC action.
  2. Follow it to its rule and decision record, which holds the current value and the legal bound
     (10 days minimum under §651.161(b) and 28 TAC §25.58).
  3. If the code change moves the action, add a superseding decision to the corpus with the code change.
- **Ops checking whether something is required:** search the stage page, or ask Claude, which answers
  from the files and cites IDs.
- **The true-up:** for each action, take the loans it `applies_to` that were in force on their dates,
  and look for the `proof`.

## 12. Moving over from legal-os and the earlier work

**From legal-os** (`Rstup28/bridgeline-compliance-agent`, last commit e71ac62; check the PC copy for
uncommitted work first):

| Carry over | To | When |
|---|---|---|
| `counsel_guidance/TX.md` (Pipkin, 2025-12-29 to 2026-01-13, twelve issues) | `counsel/`, split into issues; one interpretation per servicing issue | First |
| `negative_findings/` (Arkansas) | `negative/` | First |
| `LESSONS.md` L1–L14 (keep the numbers) | `LESSONS.md` | First |
| `business_profile.md` scoping (commercial only) | `README.md` and the provision rules | First |
| `forms/` (PFA 2026.08.03, NOPFA, NOITC, NOC) | `forms/files/` | With section C |
| FL, IL, GA, TN text | fetched fresh into `sources/` | With each state; "not yet researched" until then |
| Fetchers, sources registries, ground-truth tests | `tools/`, `ground_truth/` | At the first re-fetch |
| `licensing/`, `_playbook`, skills `add-state`, `license-application`, `counsel-memo` | `licensing/`, `.claude/skills/` | Later; licensing isn't servicing |
| `outputs/` (TX crosscheck answers, counsel memo work, the 14-state survey) | `runs/`, as dated research. **Leads, not authority.** | First |

**No database export.** The Texas texts already in
`runs/2026-12-10-texas-premium-finance-obligations/primary/` were fetched on 2026-12-10 from the
Legislature's file server and the Cornell LII copy of the TAC, which is newer than the legal-os
database (June to August 2026). Every other state is fetched fresh when it is added, with legal-os's
fetchers. So the database isn't exported; legal-os stays on GitHub for reference.

**Retired:** the Supabase database, the `ask`/`interpret`/`compare` commands and the MCP server.
Claude reads the files instead. Retire them when Tripp is ready; nothing here depends on them.

**From the earlier servicing work** (`obligations-work/`): Texas is re-read fresh from the source
text. The settled decisions (the settled ledger, catalogue v1, the verified statutes and rules) are
imported with their provenance and `legacy_ids`, as interpretations, decision records and open
questions. Catalogue v1 is a draft to check against the new records, not a source.

## 13. Build order

1. **Skeleton:** layout, `states.yaml`, `LESSONS.md`, README, `corpus.py check`/`build`.
2. **Bring in** the Texas text (split per section from the 2026-12-10 fetch), counsel (split into issues), the Arkansas negative and the legal-os
   outputs as runs.
3. **Texas loan actions end to end**, one stage at a time: origination, funding, servicing,
   delinquency, cancellation, payoff and refund. For each stage, in order:
   - the provisions it rests on, dispositioned;
   - requirements;
   - interpretations;
   - rules, with decision records for the set points;
   - actions, each with `applies_to`, build status, where and proof.

   Every other Texas chapter gets its one-line "read, not relevant" note.
4. **Texas coverage completed:** every remaining provision dispositioned.
5. Texas company actions (section B), then forms (section C).
6. Florida: its sources, then the shared requirement slots (`taxonomy.yaml`) drawn from the two real
   states, then the state matrix.
7. The non-licensing states, one at a time, each researched first and tiered in `states.yaml`.

**Progress (2026-12-13):** steps 1-5 are done for Texas (coverage enforced, forms checked). Florida
(step 6) is next, after the four servicing workstreams in `todo/workstreams.md`.

## 14. Decisions made (2026-12-12)

| Topic | Decision |
|---|---|
| Reader | Claude first; generated pages for people |
| Home | This repo; it replaces legal-os. No pointers or PRs in the product repos yet |
| Coverage | Loan-action provisions first, then every provision; coarse where the law plainly doesn't touch us |
| Counsel | Full text in a labelled folder; counsel's words only there; never shared outside |
| Values | Held in requirements and decision records; a machine-readable export once code reads it |
| No-statute states | Each researched and tiered first; the computed house default fills only verified-empty slots |
| Governing state | The insured's home state (settled) |
| IDs | Permanent ID plus the printed current citation |
| Upkeep | Claude drafts, Tripp approves by merging (amended 2026-12-13: Tripp decides in the record; commits go straight to `main`) |
| Rule scope | Behaviour, not wording |
| Migration | Fresh read of Texas; import earlier decisions with provenance; bring legal-os in |
| Interpretations | Separate records |
| Sources | Statutes and government rules only; federal only where an action needs it |
| Summaries | Committed; `check` fails if stale |
| Change ripple | Fingerprints on source versions and provision passages; dependants listed |
| Law changes | Supersede, never edit; effective dates; new loans only unless decided |
| Set points | One decision record each, holding the value and its legal bound |
| Priorities | Legal compliance is absolute; then, as a general ranking weighed with judgment, financial protection (lender relationships), the agency, the insured |
| Decider | Tripp, all rules |
| Code links | System and job, plus a build status |
| Evidence | Every action names its proof, or `none` as a finding |
| First slice | Texas loan actions end to end |
| Page organisation | By stage of the loan |
| Unclear provisions | Open question plus a conservative reading; dependent actions provisional (derived) |
| AI check | Quote check plus a second reader; Tripp resolves the flags |
| Shared slots | Built at Florida, from two real states |

## 15. Alternatives considered

- **Export legal-os's database.** Rejected: the 2026-12-10 Texas fetch is newer, and other states are fetched fresh when added.
- **Keep legal-os's database and cite into it.** Rejected: readers would need Supabase, which pauses
  when idle, and two homes drift.
- **One file per stage with everything inline (requirements, rules and actions together, no separate
  interpretation or decision records).** It was the lightest option. Rejected, at Tripp's call,
  because separate interpretations and decision records keep the reasoning findable when counsel or a
  decision changes it. Stage files keep most of its readability.
- **Fingerprints on every link, with a `stamp` command.** Rejected: it flagged too much (a
  renumbering or one changed word flagged whole chains), and it made every edit a two-step ritual.
  Fingerprinting source versions and provision passages gives the same signal.
- **Every provision dispositioned before any action.** Rejected as an order, not as a goal: it
  delayed the action list by weeks. Full coverage remains step 4.
- **The cross-state taxonomy up front.** Deferred: slots designed from one state get reworked. Drawn
  up at Florida.
- **A review date on every record instead of fingerprints.** Rejected: a mid-year change in the law
  would go unnoticed.

## 16. Open items

1. **Private rule sets (NACHA and similar):** a constraint inside a business rule with
   `last_verified`. The field exists but no rule uses one yet; revisit when an ACH rule needs it.
2. **The repo's home:** Tripp's personal GitHub for now. Move it to the Crosstimbers-Capital org
   later, together with the pointers from the product repos' CLAUDE.md files.
