# 2026-12-13 Certificate of Mailing (TD-0005)

**Question:** what a USPS Certificate of Mailing is, who issues it, which mail vendors provide it, and (for
OQ-0016) how long a vendor takes to mail a NOITC and whether postal delivery time must be added.

**Reviewed findings and the recommendation:** `questions/TX.md`, under OQ-0016, "Research findings (TD-0005,
2026-12-13)". Only claims that survived review are there.

| File | What it is |
|---|---|
| `ledger.md` | The researcher's claim ledger (claim, source tier, locator, exact quote, source file, date, grade), vendor caveats, "looked for, not found" |
| `review.md` | The independent review: a grade per row (VERIFIED, CORRECTED, REPORTED, FAILED), new authority N1-N6, the reviewer's own short answers and confidence. The reviewer saw only the claims and the sources |
| `primary/` | Raw text of every source quoted, first line `URL:`, second `RETRIEVED: 2026-12-13`. `IN.35.htm` is the official HTML from which `sources/TX/IN35/` was cut (`tools/import/split_tx_2026_12_13.py`) |
| `notes/build_findings.py` | Writes the findings and TX-P-0154 to 0156, slicing every quote out of a source file |
| `notes/*.py`, `notes/review-scripts/` | The researcher's and reviewer's fetch and quote-check scripts (they used scratch paths) |

**Corrections the review made** (the ledger rows stand as the researcher wrote them; read them with
`review.md`): U12, L7, L12 relabelled INFERRED; U16 superseded by Postal Bulletin 22717; T7 (BankDirect)
narrowed to the time-period holding; T8 (Sudduth) the receipt was an insured-mail form; T10 (Reyna) the jury
declined to find mailing; T14 (INAC) narrowed to the address point. No row failed.

**Recheck by:** the next USPS price change (usually January) for fees; 2027-01-17, when the DMM should
carry Postal Bulletin 22717. Case law has had no citator check; run Westlaw or Lexis before relying on it.
