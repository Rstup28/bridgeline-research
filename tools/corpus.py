#!/usr/bin/env python3
"""Check the servicing knowledge corpus and build its summary pages.

    python3 tools/corpus.py check     # exit 1 on any error; warnings are printed but don't fail
    python3 tools/corpus.py build     # regenerate views/

Format (SPEC.md section 9): a source is one file with a YAML header and the verbatim law as its body.
Every other record is a `## <ID> <title>` heading in a Markdown file, followed by a ```yaml block of
fields, followed by prose for people. Any YAML string value that looks like an ID is a link and must
resolve.
"""
import datetime as dt
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
VIEWS = ROOT / "views"

# prefix pattern -> (record type, directory it must live in)
ID_TYPES = [
    (r"[A-Z]{2}-S-[A-Za-z]+[\d.]+[A-Za-z]?", "source", "sources"),
    (r"[A-Z]{2}-P-\d{4}", "provision", "provisions"),
    (r"[A-Z]{2}-Q-\d{4}", "requirement", "requirements"),
    (r"[A-Z]{2}-I-\d{4}", "interpretation", "interpretations"),
    (r"[A-Z]{2}-N-\d{4}", "negative", "negative"),
    (r"COUNSEL-[A-Z]{2}-\d{4}-\d{2}-\d{2}#\d+", "counsel", "counsel"),
    (r"BR-\d{4}", "rule", "rules"),
    (r"DEC-\d{4}", "decision", "decisions"),
    (r"LA-\d{4}", "loan_action", "actions"),
    (r"CA-\d{4}", "company_action", "actions"),
    (r"FORM-[A-Z]{2}-[A-Z0-9-]+", "form", "forms"),
    (r"OQ-\d{4}", "question", "questions"),
    (r"TD-\d{4}", "todo", "todo"),
]
ID_RE = re.compile(r"^(?:%s)$" % "|".join(p for p, _, _ in ID_TYPES))
ID_IN_TEXT = re.compile(r"\b(?:%s)\b" % "|".join(p for p, _, _ in ID_TYPES))
RECORD_DIRS = ["todo", "provisions", "requirements", "interpretations", "negative", "counsel", "rules",
               "decisions", "actions", "forms", "questions"]

DISPOSITIONS = {"loan_obligation", "company_obligation", "form_requirement", "pricing_constraint",
                "third_party_duty", "definition", "not_applicable", "unclear"}
BUILD = {"built", "partial", "differs", "not_built", "manual"}
STAGES = ["origination", "funding", "servicing", "delinquency", "cancellation", "payoff-refund"]


def norm(text):
    return " ".join(str(text).split())


def id_type(rid):
    for pat, kind, folder in ID_TYPES:
        if re.fullmatch(pat, rid):
            return kind, folder
    return None, None


class Corpus:
    def __init__(self):
        self.records = {}          # id -> dict(fields..., _file, _title, _prose, _type)
        self.errors, self.warnings = [], []
        self.states = yaml.safe_load((ROOT / "states.yaml").read_text()) or {}
        self._load_sources()
        self._load_records()

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def _add(self, rid, rec):
        if rid in self.records:
            self.err(f"{rid}: duplicate ID in {rec['_file']} and {self.records[rid]['_file']}")
            return
        kind, folder = id_type(rid)
        if not kind:
            self.err(f"{rid}: not a valid ID ({rec['_file']})")
            return
        if not rec["_file"].startswith(folder + "/"):
            self.err(f"{rid}: a {kind} must live under {folder}/ (found in {rec['_file']})")
        rec["_type"] = kind
        self.records[rid] = rec

    def _load_sources(self):
        for f in sorted((ROOT / "sources").rglob("*.md")):
            raw = f.read_text()
            if not raw.startswith("---\n"):
                self.err(f"{f.relative_to(ROOT)}: source file has no YAML header")
                continue
            _, head, body = raw.split("---\n", 2)
            meta = yaml.safe_load(head) or {}
            rec = dict(meta, _file=str(f.relative_to(ROOT)), _title=meta.get("title") or "",
                       _prose="", _body=body.strip())
            self._add(meta.get("id", f"(no id) {f}"), rec)

    def _load_records(self):
        head_re = re.compile(r"^## (\S+)[ \t]*(.*)$", re.M)
        for d in RECORD_DIRS:
            for f in sorted((ROOT / d).rglob("*.md")):
                if f.name == "README.md":
                    continue
                text = f.read_text()
                heads = list(head_re.finditer(text))
                for i, h in enumerate(heads):
                    rid, title = h.group(1), h.group(2).strip()
                    if not ID_RE.match(rid):
                        continue  # an ordinary heading, not a record
                    end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
                    chunk = text[h.end():end]
                    fields, prose = {}, chunk
                    m = re.search(r"```yaml\n(.*?)```", chunk, re.S)
                    if m:
                        try:
                            fields = yaml.safe_load(m.group(1)) or {}
                        except yaml.YAMLError as e:
                            self.err(f"{rid}: YAML does not parse: {e}")
                        prose = chunk[:m.start()] + chunk[m.end():]
                    elif d != "counsel":
                        self.err(f"{rid}: no ```yaml block ({f.relative_to(ROOT)})")
                    rec = dict(fields, _file=str(f.relative_to(ROOT)), _title=title,
                               _prose=prose.strip())
                    self._add(rid, rec)

    # ---- links -----------------------------------------------------------------------------

    def links(self, rid):
        """IDs this record links to, from its YAML fields."""
        out = []

        def walk(v):
            if isinstance(v, str):
                if ID_RE.match(v):
                    out.append(v)
            elif isinstance(v, dict):
                for x in v.values():
                    walk(x)
            elif isinstance(v, list):
                for x in v:
                    walk(x)
        for k, v in self.records[rid].items():
            if not k.startswith("_") and k not in ("id", "legacy_ids"):
                walk(v)
        return out

    def dependants(self):
        dep = defaultdict(set)
        for rid in self.records:
            for t in self.links(rid):
                dep[t].add(rid)
        return dep

    def upward(self, start, dep):
        """Every record that depends on `start`, directly or through others."""
        seen, todo = set(), [start]
        while todo:
            for d in dep.get(todo.pop(), ()):
                if d not in seen:
                    seen.add(d)
                    todo.append(d)
        return seen

    def downward(self, start):
        seen, todo = set(), [start]
        while todo:
            for t in self.links(todo.pop()):
                if t in self.records and t not in seen:
                    seen.add(t)
                    todo.append(t)
        return seen

    def of_type(self, kind):
        return {k: v for k, v in self.records.items() if v["_type"] == kind}

    def current_source_text(self, sid):
        s = self.records.get(sid)
        return norm(s["_body"]) if s else ""

    # ---- checks ----------------------------------------------------------------------------

    def check(self):
        dep = self.dependants()
        for rid in self.records:
            for t in self.links(rid):
                if t not in self.records:
                    self.err(f"{rid}: links to {t}, which doesn't exist")
        self.needs_review = {}
        self._check_provisions(dep)
        self._check_requirements()
        self._check_rules()
        self._check_interpretations(dep)
        self._check_decisions()
        self._check_actions()
        self._check_forms()
        self._check_negatives()
        self._check_questions()
        self._check_todos()
        self._check_superseded_links()
        self._check_printed_citations()
        self._check_coverage()

    def _check_provisions(self, dep):
        for pid, p in self.of_type("provision").items():
            disp = p.get("disposition")
            if disp not in DISPOSITIONS:
                self.err(f"{pid}: disposition must be one of {sorted(DISPOSITIONS)}")
            if disp == "not_applicable" and not p.get("reason"):
                self.err(f"{pid}: not_applicable needs a reason")
            if disp == "unclear" and not p.get("question"):
                self.err(f"{pid}: unclear needs a question (OQ-)")
            if p.get("scope") == "rest_of_chapter":
                if not p.get("chapter") or not p.get("reason") or not p.get("read_on"):
                    self.err(f"{pid}: a rest_of_chapter note needs chapter, reason and read_on")
                continue
            src = p.get("source")
            if not src or src not in self.records:
                self.err(f"{pid}: needs a source that exists")
                continue
            quote = p.get("quote")
            if not quote:
                self.err(f"{pid}: needs the quoted text it covers")
                continue
            if norm(quote) not in self.current_source_text(src):
                ups = sorted(self.upward(pid, dep))
                self.needs_review[pid] = ups
                self.err(f"{pid}: its quote is not in {src} as it now reads. Needs review: "
                         + (", ".join([pid] + ups)))

    def _check_requirements(self):
        for qid, q in self.of_type("requirement").items():
            if not q.get("provisions"):
                self.err(f"{qid}: a requirement must cite provisions")
            if not q.get("topic"):
                self.err(f"{qid}: needs a topic")
            self._check_effective(qid, q)

    def _check_superseded_links(self):
        """A live record must not still build on a replaced one (consistency audit, CLAUDE.md)."""
        for rid, r in self.records.items():
            if r.get("superseded_by") or r.get("status") in ("answered", "done", "superseded"):
                continue
            for t in self.links(rid):
                tr = self.records.get(t)
                if t != r.get("superseded_by") and tr and tr.get("superseded_by"):
                    self.err(f"{rid}: still links {t}, which {tr['superseded_by']} superseded")

    def _check_interpretations(self, dep):
        for iid, i in self.of_type("interpretation").items():
            if i.get("status") not in ("working", "counsel-confirmed", "superseded"):
                self.err(f"{iid}: status must be working, counsel-confirmed or superseded")
            if i.get("status") == "superseded":
                if not i.get("superseded_by"):
                    self.err(f"{iid}: superseded needs superseded_by")
                stale = [d for d in self.upward(iid, dep)
                         if self.records[d].get("status") != "superseded"
                         and not self.records[d].get("superseded_by")]
                if stale:
                    self.needs_review[iid] = sorted(stale)
                    self.warn(f"{iid} is superseded; still built on it: {', '.join(sorted(stale))}")
            if i.get("counsel") and not i.get("privileged"):
                self.err(f"{iid}: rests on counsel, so it must carry privileged: true")
            if "'" in str(i.get("reading", "")) and i.get("counsel"):
                pass  # quoting counsel is caught by review, not by the script

    def _check_rules(self):
        expect = {"requirements": "requirement", "decisions": "decision", "provisions": "provision",
                  "interpretations": "interpretation", "rules": "rule", "questions": "question"}
        for rid, r in self.records.items():
            if r["_type"] == "source":
                continue
            for field, kind in expect.items():
                v = r.get(field)
                vals = [x for xs in v.values() for x in (xs if isinstance(xs, list) else [xs])] \
                    if isinstance(v, dict) else (v if isinstance(v, list) else [v] if v else [])
                for t in vals:
                    if t in self.records and self.records[t]["_type"] != kind:
                        self.err(f"{rid}: {field} lists {t}, which is a {self.records[t]['_type']}")
        for bid, b in self.of_type("rule").items():
            self._check_effective(bid, b)
            if not b.get("requirements"):
                self.err(f"{bid}: a rule names the requirements it satisfies, by state")

    def _check_effective(self, rid, rec):
        eff = rec.get("effective")
        if rec.get("superseded_by"):
            if rec["superseded_by"] not in self.records:
                self.err(f"{rid}: superseded_by {rec['superseded_by']} does not resolve")
            if not isinstance(eff, dict) or not eff.get("to"):
                self.err(f"{rid}: superseded, so effective needs a to: date")
        if not isinstance(eff, dict) or "from" not in eff:
            self.err(f"{rid}: needs effective: {{from: <date>, applies_to_loans: new|all}}")
        elif eff.get("applies_to_loans") not in ("new", "all"):
            self.err(f"{rid}: effective.applies_to_loans must be new or all")

    def _check_decisions(self):
        for did, d in self.of_type("decision").items():
            self._check_effective(did, d)
            if "value" not in d:
                self.err(f"{did}: a decision record holds the value")
            for state, b in (d.get("bound") or {}).items():
                req = self.records.get(b.get("requirement")) if isinstance(b, dict) else None
                if not req:
                    self.err(f"{did}: bound for {state} needs a requirement that exists")
                    continue
                lim, val, direction = req.get("value"), d.get("value"), b.get("direction")
                try:
                    ok = (direction == "min" and float(val) >= float(lim)) or \
                         (direction == "max" and float(val) <= float(lim))
                except (TypeError, ValueError):
                    self.err(f"{did}: value and the bound's value must be numbers to compare")
                    continue
                if not ok:
                    self.err(f"{did}: value {val} breaks the {state} bound ({direction} {lim}, "
                             f"{b.get('requirement')})")

    def provisional(self, aid):
        """An action is provisional if anything beneath it rests on an open question."""
        for t in self.downward(aid):
            r = self.records[t]
            if r["_type"] == "question" and r.get("status") != "answered":
                return True
        return False

    def _check_actions(self):
        for kind in ("loan_action", "company_action"):
            for aid, a in self.of_type(kind).items():
                self._check_effective(aid, a)
                for f in ("what", "to_whom", "when", "applies_to", "rules", "where"):
                    if not a.get(f):
                        self.err(f"{aid}: needs {f}")
                if a.get("build") not in BUILD:
                    self.err(f"{aid}: build must be one of {sorted(BUILD)}")
                proof = a.get("proof")
                if proof == "none":
                    if not a.get("superseded_by"):
                        self.warn(f"{aid}: leaves no proof (finding)")
                elif not (isinstance(proof, dict) and {"system", "table", "field"} <= set(proof)):
                    self.err(f"{aid}: proof must be {{system, table, field}} or none")
                if kind == "loan_action" and a.get("stage") not in STAGES:
                    self.err(f"{aid}: stage must be one of {STAGES}")

    def _check_forms(self):
        import hashlib
        reached = set()
        for fid, f in self.of_type("form").items():
            reqs = f.get("requirements") or {}
            for qid, verdict in reqs.items():
                reached.add(qid)
                if verdict not in ("meets", "does_not_meet", "not_checked"):
                    self.err(f"{fid}: {qid} must be meets, does_not_meet or not_checked")
            path = f.get("file")
            if path:
                fp = ROOT / path
                if not fp.exists():
                    self.err(f"{fid}: file {path} is missing")
                elif f.get("sha256") != hashlib.sha256(fp.read_bytes()).hexdigest():
                    self.warn(f"{fid}: {path} has changed since it was last checked; re-check it")
        for qid, q in self.of_type("requirement").items():
            disps = {self.records[p].get("disposition") for p in q.get("provisions") or []
                     if p in self.records}
            if "form_requirement" in disps and qid not in reached:
                self.warn(f"{qid}: rests on a form_requirement but no form record lists it")

    def _check_negatives(self):
        today = dt.date.today()
        for nid, n in self.of_type("negative").items():
            for f in ("finding", "method", "scope", "verified", "provenance", "governs_instead",
                      "recheck_by"):
                if not n.get(f):
                    self.err(f"{nid}: needs {f}")
            rb = n.get("recheck_by")
            if isinstance(rb, dt.date) and rb < today and n.get("status") != "withdrawn":
                self.warn(f"{nid}: past its recheck_by date ({rb})")

    def _check_questions(self):
        for oid, o in self.of_type("question").items():
            if o.get("status") not in ("open", "answered"):
                self.err(f"{oid}: status must be open or answered")
            if o.get("status") == "open" and not o.get("meanwhile"):
                self.err(f"{oid}: an open question states the conservative reading we follow meanwhile")
            if o.get("status") == "answered" and not o.get("answered_by"):
                self.err(f"{oid}: an answered question names the record that answered it")

    def _check_todos(self):
        for tid, t in self.of_type("todo").items():
            if t.get("status") not in ("open", "done"):
                self.err(f"{tid}: status must be open or done")
            if not t.get("owner"):
                self.err(f"{tid}: an action item names its owner")
            if not t.get("for"):
                self.err(f"{tid}: an action item names the records it serves (for:)")
            if t.get("kind") not in (None, "research"):
                self.err(f"{tid}: kind, if set, is research")
            if t.get("status") == "done" and not t.get("done"):
                self.err(f"{tid}: a done action item gives the date (done:)")

    def _check_printed_citations(self):
        pat = re.compile(r"\b([A-Z]{2}-P-\d{4}) \((§[^)]*)\)")
        for rid, r in self.records.items():
            for pid, printed in pat.findall(r.get("_prose", "")):
                p = self.records.get(pid)
                src = self.records.get(p.get("source")) if p else None
                if src:
                    sec = re.sub(r"\(.*", "", printed.lstrip("§")).strip()
                    if sec and sec not in src.get("citation", ""):
                        self.warn(f"{rid}: prints {pid} as {printed}, but it is in "
                                  f"{src.get('citation')}")

    def _check_coverage(self):
        """Step 1 of SPEC.md 4.2: every source is cited by a provision or its chapter is noted."""
        cited = {p.get("source") for p in self.of_type("provision").values()}
        noted = {p.get("chapter") for p in self.of_type("provision").values()
                 if p.get("scope") == "rest_of_chapter"}
        self.uncovered = defaultdict(list)
        for sid, s in self.of_type("source").items():
            if sid not in cited and s.get("chapter") not in noted:
                self.uncovered[sid.split("-")[0]].append(sid)
        for st, ids in self.uncovered.items():
            enforced = (self.states.get(st) or {}).get("coverage_enforced")
            msg = f"{st}: {len(ids)} sources not yet read into provisions or chapter notes"
            (self.err if enforced else self.warn)(msg)


# ---- views -----------------------------------------------------------------------------------

def cite(c, rid):
    r = c.records.get(rid)
    if not r:
        return rid
    if r["_type"] == "provision" and r.get("source") in c.records:
        return f"{rid} ({c.records[r['source']].get('citation')})"
    return f"{rid} {r['_title']}".strip()


def live(rec):
    """False for a requirement, rule, decision or action that a later record replaced."""
    return not rec.get("superseded_by")


def render_views(c):
    pages = {}
    banner = "<!-- Generated by tools/corpus.py build. Do not edit by hand. -->\n\n"

    actions = {k: v for k, v in c.of_type("loan_action").items() if live(v)}
    for stage in STAGES:
        rows = [(aid, a) for aid, a in sorted(actions.items()) if a.get("stage") == stage]
        out = [banner, f"# Loan stage: {stage}\n"]
        procs = sorted((ROOT / "procedures").glob(f"*-{stage}.md"))
        if procs:
            out.append("\nManual procedure: " + ", ".join(f"[{q.stem}](../procedures/{q.name})" for q in procs) + "\n")
        if not rows:
            out.append("\nNo actions written for this stage yet.\n")
        for aid, a in rows:
            prov = " **(provisional: rests on an open question)**" if c.provisional(aid) else ""
            out.append(f"\n## {aid} {a['_title']}{prov}\n")
            out.append(f"- **What:** {norm(a.get('what', ''))}\n- **To whom:** {norm(a.get('to_whom', ''))}\n"
                       f"- **When:** {norm(a.get('when', ''))}\n- **Applies to:** {norm(a.get('applies_to', ''))}\n"
                       f"- **Built:** {a.get('build')} ({norm(a.get('where', ''))})\n")
            proof = a.get("proof")
            out.append("- **Proof:** " + ("none (finding)" if proof == "none" else
                       f"{proof.get('system')} / {proof.get('table')} / {proof.get('field')}"
                       if isinstance(proof, dict) else "missing") + "\n")
            for br in a.get("rules") or []:
                r = c.records.get(br, {})
                out.append(f"\n**Rule {cite(c, br)}**\n")
                for did in r.get("decisions") or []:
                    d = c.records.get(did, {})
                    out.append(f"- Decision {cite(c, did)}: value **{d.get('value')}**\n")
                for st, reqs in (r.get("requirements") or {}).items():
                    for qid in reqs if isinstance(reqs, list) else [reqs]:
                        q = c.records.get(qid, {})
                        out.append(f"- {st} requirement {cite(c, qid)}\n")
                        for pid in q.get("provisions") or []:
                            p = c.records.get(pid, {})
                            out.append(f"  - {cite(c, pid)}: \"{norm(p.get('quote', ''))}\"\n")
        pages[f"stage-{stage}.md"] = "".join(out)

    comp = {k: v for k, v in c.of_type("company_action").items() if live(v)}
    out = [banner, "# Company actions\n"]
    for aid, a in sorted(comp.items()):
        out.append(f"\n- **{aid}** {a['_title']}: {norm(a.get('when', ''))}; built: {a.get('build')}\n")
    pages["company.md"] = "".join(out)

    out = [banner, "# Forms\n"]
    for fid, f in sorted(c.of_type("form").items()):
        out.append(f"\n## {fid} {f['_title']}\n")
        for qid, v in (f.get("requirements") or {}).items():
            out.append(f"- {cite(c, qid)}: {v}\n")
    pages["forms.md"] = "".join(out)

    allact = {**actions, **comp}
    pages["not-built.md"] = banner + "# Not built or not fully built\n\n" + "".join(
        f"- {aid} {a['_title']}: {a.get('build')} ({norm(a.get('where', ''))})\n"
        for aid, a in sorted(allact.items()) if a.get("build") != "built")
    pages["no-proof.md"] = banner + "# Actions that leave no proof\n\n" + "".join(
        f"- {aid} {a['_title']}\n" for aid, a in sorted(allact.items()) if a.get("proof") == "none")
    def area(r, top):
        # The loan state or global domain a todo or question is filed under (its folder below top/).
        parts = Path(r["_file"]).parts[1:-1]
        return "/".join(parts) or top
    AREA_ORDER = ["signing", "executed", "funded"]
    def area_key(a):
        return (AREA_ORDER.index(a) if a in AREA_ORDER else len(AREA_ORDER), a)
    def area_title(a):
        return a.split("/", 1)[1].replace("-", " ").capitalize() + " (global)" if a.startswith("global/") else a.capitalize()
    oq = [(oid, o) for oid, o in sorted(c.of_type("question").items()) if o.get("status") == "open"]
    qv = [banner, "# Open questions\n\n", "By the loan state each bears on (`questions/`), then questions that "
          "span states, by domain.\n"]
    for a in sorted({area(o, "questions") for _, o in oq}, key=area_key):
        qv.append(f"\n## {area_title(a)}\n\n")
        qv += [f"- **{oid}** {o['_title'].rstrip('.')}{'' if o['_title'].endswith('?') else '.'} "
               f"Meanwhile: {norm(o.get('meanwhile', ''))}\n" for oid, o in oq if area(o, "questions") == a]
    pages["open-questions.md"] = "".join(qv)
    # Decisions needed: anything drafted but not decided, plus open questions, by stage.
    def stages_of(rid):
        hits = {a.get("stage") or "company" for aid, a in allact.items()
                if rid == aid or rid in c.downward(aid)}
        return ", ".join(sorted(h for h in hits if h)) or "no action yet"
    dn = [banner, "# Decisions needed\n\n",
          "Drafted records waiting for Tripp (`status: proposed`), then open questions. Each line names "
          "the loan stages whose actions depend on it.\n\n## Proposed\n\n"]
    prop = [(rid, r) for rid, r in sorted(c.records.items()) if r.get("status") == "proposed" and live(r) and not r.get("deferred_to")]
    dn += [f"- **{rid}** {r['_title']}" + (f" (value {r['value']})" if "value" in r else "")
           + f". Stages: {stages_of(rid)}. `{r['_file']}`\n" for rid, r in prop] or ["Nothing.\n"]
    dfr = [(rid, r) for rid, r in sorted(c.records.items()) if r.get("deferred_to") and live(r)]
    if dfr:
        dn.append("\n## Deferred to other workstreams\n\n")
        dn += [f"- **{rid}** {r['_title']}. To: {r['deferred_to']}. `{r['_file']}`\n" for rid, r in dfr]
    dn.append("\n## Open questions\n\n")
    dn += [f"- **{oid}** {o['_title'].rstrip('.')}{'' if o['_title'].endswith('?') else '.'} "
           f"Stages: {stages_of(oid)}.\n"
           for oid, o in sorted(c.of_type("question").items()) if o.get("status") == "open"]
    pages["decisions-needed.md"] = "".join(dn)

    # Action items: open to-dos by owner, each with what it serves.
    ai = [banner, "# Action items\n\n", "Open to-dos (`todo/`), by the loan state each changes, then work "
          "that spans states, by domain. Done items stay in the file with their date.\n"]
    todos = [(t, r) for t, r in sorted(c.of_type("todo").items()) if r.get("status") == "open"]
    research = [(t, r) for t, r in todos if r.get("kind") == "research"]
    if research:
        ai.append("\n## Research queue\n\n")
        ai += [f"- **{tid}** {r['_title']} ({r['owner']}). For: {', '.join(r['for'])}.\n" for tid, r in research]
    todos = [(t, r) for t, r in todos if r.get("kind") != "research"]
    for a in sorted({area(r, "todo") for _, r in todos}, key=area_key):
        ai.append(f"\n## {area_title(a)}\n\n")
        for tid, r in todos:
            if area(r, "todo") != a:
                continue
            after = f" After {', '.join(r['after'])}." if r.get("after") else ""
            ai.append(f"- **{tid}** {r['_title']} ({r['owner']}). For: {', '.join(r['for'])}.{after}\n")
    if not todos:
        ai.append("\nNothing open.\n")
    pages["action-items.md"] = "".join(ai)

    # What any mail vendor must support: every action sent by mail, with what it must prove.
    mr = [banner, "# Mail requirements\n\n",
          "Every action delivered by mail (`channel: mail` or `mail_tracking`), whatever vendor prints it. "
          "A vendor must give, for each piece and each recipient, the mailing date and proof of mailing "
          "kept as evidence; for `mail_tracking`, the delivery date.\n"]
    for aid, a in sorted(allact.items()):
        if a.get("channel") not in ("mail", "mail_tracking"):
            continue
        reqs = sorted({q for br in a.get("rules") or [] if br in c.records
                       for qs in (c.records[br].get("requirements") or {}).values() for q in qs})
        mr.append(f"\n## {aid} {a['_title']}\n\n- **Channel:** {a['channel']}\n"
                  f"- **To:** {norm(a.get('to_whom', ''))}\n- **When:** {norm(a.get('when', ''))}\n"
                  f"- **Proof recorded:** {a.get('proof') if a.get('proof') == 'none' else '/'.join(a['proof'].values())}\n"
                  f"- **Requirements:** " + "; ".join(cite(c, q) for q in reqs) + "\n")
    pages["mail-requirements.md"] = "".join(mr)

    pages["needs-review.md"] = banner + "# Needs review\n\n" + ("".join(
        f"- {k}: {', '.join(v) or '(nothing built on it yet)'}\n"
        for k, v in sorted(c.needs_review.items())) or "Nothing.\n")
    cov = [banner, "# Coverage: sources not yet read into provisions\n"]
    for st, ids in sorted(c.uncovered.items()):
        by_ch = defaultdict(int)
        for sid in ids:
            by_ch[c.records[sid].get("chapter")] += 1
        cov.append(f"\n## {st}\n\n" + "".join(f"- {ch}: {n} sections\n" for ch, n in sorted(by_ch.items())))
    pages["coverage.md"] = "".join(cov)

    index = [banner, "# Corpus summaries\n\n",
             "New here? Read [CLAUDE.md](../CLAUDE.md) for how the corpus fits together.\n\n",
             "Loan stages (each action with its rule, decision, requirement and the law's words):\n\n"]
    index += [f"- [{s}](stage-{s}.md)\n" for s in STAGES]
    index += ["\nOther views:\n\n"
              "- [company actions](company.md): what XT IPF does as a licensee\n"
              "- [forms](forms.md): each form and whether it meets the law\n"
              "- [not built](not-built.md): actions not built, partly built or built differently\n"
              "- [no proof](no-proof.md): actions that leave no evidence they happened\n"
              "- [open questions](open-questions.md): open questions and the position we follow meanwhile\n"
              "- [decisions needed](decisions-needed.md): proposed rules and decisions waiting for Tripp, and deferred ones\n"
              "- [action items](action-items.md): work by owner, and the research queue\n"
              "- [mail requirements](mail-requirements.md): every mailed item and its proof\n"
              "- [needs review](needs-review.md): records whose source text changed\n"
              "- [coverage](coverage.md): sources not yet read\n\n"
              "Manual procedures: " + (", ".join(f"[{q.stem}](../procedures/{q.name})" for q in sorted((ROOT / "procedures").glob("*.md"))) or "none") + ". "
              "Workstream briefs: [todo/workstreams.md](../todo/workstreams.md). "
              "Counsel issues by file: [counsel/README.md](../counsel/README.md).\n\n",
              f"Records: " + ", ".join(f"{k} {n}" for k, n in sorted(
                  ((k, sum(1 for r in c.records.values() if r['_type'] == k))
                   for k in {r['_type'] for r in c.records.values()}))) + "\n"]
    pages["README.md"] = "".join(index)
    return pages


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    c = Corpus()
    c.check()
    pages = render_views(c)
    if cmd == "build":
        VIEWS.mkdir(exist_ok=True)
        for old in VIEWS.glob("*.md"):
            if old.name not in pages:
                old.unlink()
        for name, text in pages.items():
            (VIEWS / name).write_text(text)
        print(f"built {len(pages)} pages in views/")
    elif cmd == "check":
        stale = [n for n, t in pages.items()
                 if not (VIEWS / n).exists() or (VIEWS / n).read_text() != t]
        if stale:
            c.err("views are out of date (run: python3 tools/corpus.py build): " + ", ".join(stale))
    else:
        sys.exit(__doc__)
    for w in c.warnings:
        print("warning:", w)
    for e in c.errors:
        print("ERROR:", e)
    print(f"{len(c.records)} records; {len(c.errors)} errors; {len(c.warnings)} warnings")
    sys.exit(1 if c.errors and cmd == "check" else 0)


if __name__ == "__main__":
    main()
