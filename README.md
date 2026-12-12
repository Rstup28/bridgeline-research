# Bridgeline research library

Every legal, regulatory and operations research run we do, kept so we never pay for the same research twice.

## Rules

1. **Search here first.** Before starting new research, search this repo (`grep -ri`) for the statute, rule or topic. Re-use a verified answer; only re-check it if the source may have changed since its retrieval date.
2. **One run, one folder:** `runs/YYYY-MM-DD-<topic>/` holding
   - `report.md` or the ledger(s): the answer in plain English;
   - a **ledger** for every claim: claim, citation, verdict (Confirmed / Confirmed with correction / Wrong / Not found / Can't verify), the exact words quoted from the primary source, source URL, retrieval date;
   - `notes/`: the working notes behind it;
   - `primary/`: the raw primary texts fetched (statutes, rules, regulations), so a quote can be re-checked offline.
3. **Never mark a claim Confirmed without quoting the primary text.** Secondary sources (blogs, summaries, our own memos) are leads, not authority.
4. **Counsel's word is its own source.** Record what counsel said, when, and the exact sentence; flag where it disagrees with the statute text.
5. **Open questions** live in `open-questions.md` until answered; when answered, link the run that answered them.
6. Add every new run to the index below.

## Index

| Date | Run | What it answers |
|---|---|---|
| 2026-12-10 | [agentic-servicing-ops-best-practices](runs/2026-12-10-agentic-servicing-ops-best-practices/report.md) | How to build supervised AI agents for servicing exceptions and graduate them to coded rules: approvals for money and notices, architecture, case records, escalation, failure modes, US regulatory view |
| 2026-12-10 | [texas-premium-finance-obligations](runs/2026-12-10-texas-premium-finance-obligations/) | Every Texas statute (Ins. Code ch. 651; Fin. Code chs. 302, 303, 306, 342; Prop. Code chs. 72, 74) and 28 TAC ch. 25 rule behind a premium finance loan's obligations, verified against official text; federal Reg Z / Reg B reach; counsel's positions; LetterStream proof-of-mailing options |
| 2026-12-12 | [regulatory-knowledge-corpus](runs/2026-12-12-regulatory-knowledge-corpus/report.md) | Best practice for a regulatory knowledge corpus: examiner expectations, legal-informatics standards (what to borrow, what to skip), obligation extraction and AI controls, traceability and decision records, multi-state rule modelling and choice of law |

## Not legal advice

These are working research notes. Anything that decides how we treat a customer goes to counsel.
