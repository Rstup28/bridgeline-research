"""One-off import: Tex. Ins. Code §§4005.003, 4005.054 and 550.001 from the 2026-12-14 agency fee run.

Reads runs/2026-12-14-agency-fee-limits/primary/IN.4005.htm and IN.550.htm (official HTML,
tcss.legis.texas.gov) and writes sources/TX/IN4005/ and sources/TX/IN550/. Only the sections that
limit what an agent may charge a client are held. Reuses the 2026-12-10 splitter so the text is
extracted the same way. Run from the repo root:

    python3 tools/import/split_tx_2026_12_14.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import split_tx_2026_12_10 as base  # noqa: E402

KEEP = {"4005.003", "4005.054", "550.001"}

base.RUN = base.ROOT / "runs/2026-12-14-agency-fee-limits/primary"
base.RETRIEVED = "2026-12-14"
base.CODES = {"IN.4005": ("IN", "Tex. Ins. Code"), "IN.550": ("IN", "Tex. Ins. Code")}

_write = base.write


def write_kept(path, header, body):
    if path.stem in KEEP:
        _write(path, header, body)
        print(f"wrote {path.relative_to(base.ROOT)}")


base.write = write_kept

if __name__ == "__main__":
    base.split_statute("IN.4005")
    base.split_statute("IN.550")
