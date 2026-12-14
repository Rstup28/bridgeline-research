"""One-off import: Fla. Stat. §§626.916 and 626.9541 from the 2026-12-14 agency fee run.

Reads runs/2026-12-14-agency-fee-limits/primary/FS.626.*.html (official HTML, www.leg.state.fl.us,
2026 Florida Statutes) and writes sources/FL/FS626/. Each numbered subdivision (subsection,
paragraph, subparagraph, sub-subparagraph) goes on its own line, its number first, as the
legislature prints it; the history note goes last. Run from the repo root:

    python3 tools/import/split_fl_2026_12_14.py
"""
import html, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import split_tx_2026_12_10 as base  # noqa: E402

RUN = base.ROOT / "runs/2026-12-14-agency-fee-limits/primary"
RETRIEVED = "2026-12-14"
URL = ("https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute"
       "&URL=0600-0699/0626/Sections/0626.{sec}.html")
BREAK = re.compile(r'<div class="(?:Subsection|Paragraph|SubParagraph|SubSubParagraph|History)">')


def clean(fragment):
    t = re.sub(r"<[^>]+>", "", fragment)
    t = html.unescape(t).replace(" ", " ").replace("\xa0", " ")
    return re.sub(r"[ \t]+", " ", t).strip()


def split(sec):
    raw = (RUN / f"FS.626.{sec}.html").read_text(errors="replace")
    start = raw.find('<div class="Section">')
    end = raw.find('<div class="Copyright"', start)
    end = raw.find("</body>", start) if end < 0 else end
    if start < 0:
        sys.exit(f"HALT 626.{sec}: no Section div")
    chunk = raw[start:end]
    lines = [clean(p) for p in BREAK.split(chunk)]
    body = "\n".join(l for l in lines if l)
    body = re.sub(r"\s*Copyright ©.*$", "", body, flags=re.S)
    if not body.startswith(f"626.{sec} "):
        sys.exit(f"HALT 626.{sec}: body does not start with the section number")
    title = re.match(r"626\.\d+ (.*?)\.\s*—", body)
    base.write(base.ROOT / f"sources/FL/FS626/626.{sec}.md", {
        "id": f"FL-S-FS626.{sec}",
        "citation": f"Fla. Stat. §626.{sec}",
        "title": title.group(1) if title else None,
        "chapter": "FS626",
        "url": URL.format(sec=sec),
        "retrieved": RETRIEVED,
        "fetched_via": "official HTML, www.leg.state.fl.us (2026 Florida Statutes)",
        "last_amended_effective": None,
        "in_force_to": None,
        "fingerprint": base.fingerprint(body),
    }, body)
    print(f"wrote sources/FL/FS626/626.{sec}.md ({len(body)} chars)")


if __name__ == "__main__":
    split("916")
    split("9541")
