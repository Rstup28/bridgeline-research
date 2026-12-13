"""One-off import: Tex. Ins. Code §§35.001 and 35.004 from the 2026-12-13 Certificate of Mailing run.

Reads runs/2026-12-13-certificate-of-mailing/primary/IN.35.htm (official HTML, tcss.legis.texas.gov)
and writes sources/TX/IN35/. Only the two sections the TD-0005 findings rely on are held. Reuses the
2026-12-10 splitter so the text is extracted the same way. Run from the repo root:

    python3 tools/import/split_tx_2026_12_13.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import split_tx_2026_12_10 as base  # noqa: E402

KEEP = {"35.001", "35.004"}

base.RUN = base.ROOT / "runs/2026-12-13-certificate-of-mailing/primary"
base.RETRIEVED = "2026-12-13"
base.CODES = {"IN.35": ("IN", "Tex. Ins. Code")}

_write = base.write


def write_kept(path, header, body):
    if path.stem in KEEP:
        _write(path, header, body)
        print(f"wrote {path.relative_to(base.ROOT)}")


base.write = write_kept

if __name__ == "__main__":
    base.split_statute("IN.35")
