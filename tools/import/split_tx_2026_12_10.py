"""One-off import: split the 2026-12-10 Texas and federal fetch into per-section source files.

Reads runs/2026-12-10-texas-premium-finance-obligations/primary/ and writes sources/TX/ and
sources/US/. Statute text comes from the official HTML (it keeps Texas's two spaces after a full
stop); the TAC comes from the Cornell LII text files (the SOS viewer was unreachable on the day);
federal sections from the eCFR and LII text files. Run from the repo root:

    python3 tools/import/split_tx_2026_12_10.py
"""
import hashlib, html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "runs/2026-12-10-texas-premium-finance-obligations/primary"
RETRIEVED = "2026-12-10"

CODES = {  # file stem: (code key, code name)
    "IN.651": ("IN", "Tex. Ins. Code"),
    "FI.302": ("FI", "Tex. Fin. Code"),
    "FI.303": ("FI", "Tex. Fin. Code"),
    "FI.306": ("FI", "Tex. Fin. Code"),
    "FI.342": ("FI", "Tex. Fin. Code"),
    "PR.72": ("PR", "Tex. Prop. Code"),
    "PR.74": ("PR", "Tex. Prop. Code"),
    "BC.3": ("BC", "Tex. Bus. & Com. Code"),
}


def fingerprint(text):
    return hashlib.sha256(" ".join(text.split()).encode()).hexdigest()[:16]


def last_effective(text):
    dates = re.findall(r"eff\. ([A-Z][a-z]+ \d{1,2}, \d{4})", text)
    return dates[-1] if dates else None


def p_text(fragment):
    frag = re.sub(r"<br\s*/?>", "\n", fragment)
    frag = re.sub(r"<[^>]+>", "", frag)
    return html.unescape(frag).replace("\r", "").replace("\xa0", " ").strip("\n")


def write(path, header, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["---"]
    for k, v in header.items():
        if v is None:
            lines.append(f"{k}: null")
        else:
            v = str(v).replace('"', '\\"')
            lines.append(f'{k}: "{v}"')
    lines += ["---", "", body.rstrip() + "\n"]
    path.write_text("\n".join(lines))


def split_statute(stem):
    code, code_name = CODES[stem]
    chapter = stem.split(".")[1]
    raw = (RUN / f"{stem}.htm").read_text(errors="replace")
    # Each section starts at <a name="CHAPTER.SECTION">.
    pat = re.compile(r'<a name="(%s\.\d+[A-Za-z]?)"></a>' % re.escape(chapter))
    marks = list(pat.finditer(raw))
    out = 0
    for i, m in enumerate(marks):
        sec = m.group(1)
        end = marks[i + 1].start() if i + 1 < len(marks) else len(raw)
        chunk = raw[m.start():end]
        paras = []
        for pm in re.finditer(r"<p([^>]*)>(.*?)</p>", chunk, re.S):
            attrs, inner = pm.groups()
            t = p_text(inner)
            if not t.strip():
                continue
            if 'class="center"' in attrs or re.match(r"\s*(SUBCHAPTER|CHAPTER|TITLE|SUBTITLE) ", t):
                continue  # headings belong to the code, not the section
            paras.append(t)
        body = "\n".join(paras)
        if not body.startswith("Sec. "):
            print(f"HALT {stem} {sec}: body does not start with 'Sec.'", file=sys.stderr)
            continue
        title = re.match(r"Sec\. [\w.]+\.\s+(.*?)\.\s", body)
        sid = f"TX-S-{code}{sec}"
        write(ROOT / f"sources/TX/{code}{chapter}/{sec}.md", {
            "id": sid,
            "citation": f"{code_name} §{sec}",
            "title": title.group(1) if title else None,
            "chapter": f"{code}{chapter}",
            "url": f"https://tcss.legis.texas.gov/resources/{code}/htm/{stem}.htm#{sec}",
            "retrieved": RETRIEVED,
            "fetched_via": "official HTML, tcss.legis.texas.gov (file server behind statutes.capitol.texas.gov)",
            "last_amended_effective": last_effective(body),
            "in_force_to": None,
            "fingerprint": fingerprint(body),
        }, body)
        out += 1
    return out


def split_tac():
    out = 0
    for f in sorted((RUN / "tac_html").glob("25.*.txt"), key=lambda p: float(p.stem.split(".", 1)[1].replace("-", "."))):
        rule = f.stem  # 25.58
        body = f.read_text().strip()
        if not body:
            print(f"HALT TAC {rule}: empty", file=sys.stderr)
            continue
        write(ROOT / f"sources/TX/TAC25/{rule}.md", {
            "id": f"TX-S-TAC{rule}",
            "citation": f"28 Tex. Admin. Code §{rule}",
            "title": None,
            "chapter": "TAC25",
            "url": f"https://www.law.cornell.edu/regulations/texas/28-Tex-Admin-Code-SS-{rule}",
            "retrieved": RETRIEVED,
            "fetched_via": "Cornell LII republication of the SOS TAC (SOS viewer unreachable 2026-12-10)",
            "last_amended_effective": None,
            "in_force_to": None,
            "fingerprint": fingerprint(body),
        }, body)
        out += 1
    return out


def split_federal():
    out = 0
    fed = RUN / "federal"
    for f in sorted(fed.glob("*.txt")):
        stem = f.stem
        body = f.read_text().strip()
        if stem == "15usc1603":
            sid, cit, url = "US-S-USC15.1603", "15 U.S.C. §1603", "https://www.law.cornell.edu/uscode/text/15/1603"
            via, chap = "Cornell LII", "USC15"
        else:
            part = stem.split(".")[0]
            sid, cit = f"US-S-CFR{stem}", f"12 C.F.R. §{stem}"
            url = f"https://www.ecfr.gov/api/versioner/v1/full/2026-12-08/title-12.xml?part={part}&section={stem}"
            via, chap = "eCFR versioner API, up to date as of 2026-12-08", f"CFR{part}"
        write(ROOT / f"sources/US/{chap}/{stem}.md", {
            "id": sid, "citation": cit, "title": None, "chapter": chap, "url": url,
            "retrieved": RETRIEVED, "fetched_via": via, "last_amended_effective": None,
            "in_force_to": None, "fingerprint": fingerprint(body),
        }, body)
        out += 1
    return out


if __name__ == "__main__":
    total = 0
    for stem in CODES:
        n = split_statute(stem)
        print(f"{stem}: {n} sections")
        total += n
    n = split_tac(); print(f"28 TAC ch. 25: {n} rules"); total += n
    n = split_federal(); print(f"federal: {n} sections"); total += n
    print(f"total: {total}")
