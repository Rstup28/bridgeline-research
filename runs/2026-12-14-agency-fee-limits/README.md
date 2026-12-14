# 2026-12-14 Agency fee limits

**Question:** an agency partner said states limit the fees agents may charge. What are the limits in
Texas, which statute sets them, and do other states cap agency fees?

**Answer, in short:** Texas sets no numeric cap. An agent fee must be on 550.001's list, a service fee
must be reasonable (MVR and photo costs at actual cost), and the client must be told and consent in
writing first; an agent paid commission may take an extra fee only on those terms (TX-P-0157 to
TX-P-0161). Florida reads as barring any charge above the filed premium except surplus lines fees
(FL-P-0001 to FL-P-0003, OQ-0022). A handful of states have numeric caps, mostly on surplus lines fees
(`survey.md`). Follow-up: TD-0032. Not legal advice.

| File | What it is |
|---|---|
| `primary/IN.4005.htm`, `primary/IN.550.htm` | Official HTML, tcss.legis.texas.gov, retrieved 2026-12-14. Cut into `sources/TX/IN4005/` and `sources/TX/IN550/` by `tools/import/split_tx_2026_12_14.py` (only 4005.003, 4005.054 and 550.001 are held) |
| `primary/FS.626.916.html`, `primary/FS.626.9541.html` | Official HTML, www.leg.state.fl.us (2026 Florida Statutes), retrieved 2026-12-14. Cut into `sources/FL/FS626/` by `tools/import/split_fl_2026_12_14.py` |
| `notes/build_provisions.py` | Writes TX-P-0157 to 0161 and FL-P-0001 to 0003, slicing every quote out of a source file |
| `survey.md` | The multistate survey, as a research agent reported it. Not loaded into the corpus |

Texas 4005.004 (disclosure of compensation from insurers and third parties) is cited by 4005.054 but was
not loaded; it is a disclosure rule, not a fee limit.
