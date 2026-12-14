"""Write the agency fee provisions, with every quote sliced out of a source file by script.

Writes TX-P-0157..0161 (Tex. Ins. Code 4005.003, 4005.054, 550.001) at the end of
provisions/TX/origination.md, and FL-P-0001..0003 (Fla. Stat. 626.9541(1)(o)2, 626.916(2)-(3)) into
provisions/FL/origination.md. Each quote is located by a start and an end anchor in the
whitespace-normalised source text; the script stops if an anchor is missing or not unique.
Run once from the repo root:  python3 runs/2026-12-14-agency-fee-limits/notes/build_provisions.py
"""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]


def text(sid):
    st = sid.split("-S-")[0]
    for p in (ROOT / "sources" / st).rglob("*.md"):
        if f'id: "{sid}"' in p.read_text():
            return " ".join(p.read_text().split("---\n", 2)[2].split())
    sys.exit(f"HALT: no source {sid}")


def q(sid, start, end):
    t = text(sid)
    i = t.find(start)
    if i < 0 or t.find(start, i + 1) >= 0:
        sys.exit(f"HALT {sid}: start anchor missing or not unique: {start!r}")
    j = t.find(end, i)
    if j < 0:
        sys.exit(f"HALT {sid}: end anchor missing: {end!r}")
    return t[i:j + len(end)]


def block(pid, heading, fields, note):
    y = yaml.safe_dump(fields, sort_keys=False, width=105, allow_unicode=True).rstrip()
    return f"## {pid} {heading}\n\n```yaml\n{y}\n```\n\n{note}\n"


TX = [
    ("TX-P-0157", "An agent's fee for a motor vehicle record or property photograph is capped at the agent's cost",
     {"source": "TX-S-IN4005.003",
      "quote": q("TX-S-IN4005.003", "(a) A general property", "actual costs to the agent."),
      "disposition": "third_party_duty"},
     "The only numeric limit Texas puts on an agent's fee: actual cost, for these two items only."),
    ("TX-P-0158", "An agent may charge a reasonable service fee",
     {"source": "TX-S-IN4005.003",
      "quote": q("TX-S-IN4005.003", "(b) For services provided", "on behalf of the client."),
      "disposition": "third_party_duty"},
     "No dollar or percentage cap; the standard is \"reasonable\". The list is examples, not a limit."),
    ("TX-P-0159", "An agent's fee needs the client's notice and written consent before the expense",
     {"source": "TX-S-IN4005.003",
      "quote": q("TX-S-IN4005.003", "(c) A property and casualty agent", "for each fee to be charged."),
      "disposition": "third_party_duty"},
     "Written consent for each fee, obtained before the agent incurs the expense. Binds the agent, not us.\n"
     "If an agent fee is ever carried in the amount we finance, this is the consent the agent must hold."),
    ("TX-P-0160", "An agent paid commission may not take an extra fee for the same services, except listed, disclosed fees",
     {"source": "TX-S-IN4005.054",
      "quote": q("TX-S-IN4005.054", "Sec. 4005.054.", "Section 4005.003 or Section 4005.004."),
      "disposition": "third_party_duty"},
     "An agent fee on top of commission is lawful only if it is a fee 550.001 or 4005.003 describes and it was\n"
     "disclosed under 4005.003 (TX-P-0159) or 4005.004."),
    ("TX-P-0161", "What an insurer or agent may collect with an application or policy",
     {"source": "TX-S-IN550.001",
      "quote": q("TX-S-IN550.001", "(a) An insurer or an insurer's agent", "membership dues in a sponsoring organization."),
      "disposition": "third_party_duty"},
     "The closed list of charges an agent may collect with a policy. \"An agent fee\" and \"a service fee\" are on\n"
     "it; neither is capped here. A finance charge is listed too, but ours is governed by ch. 651, not this\n"
     "section. Subsections (b)-(d) (sponsoring organizations, criminal penalties) do not bear on a loan action."),
]

FL = [
    ("FL-P-0001", "No charge above the filed premium, except surplus lines taxes and fees and credit card fees",
     {"source": "FL-S-FS626.9541",
      "quote": q("FL-S-FS626.9541", "2. Knowingly collecting as a premium or charge for insurance any sum in excess",
                 "in addition to the premium required by the insurer."),
      "disposition": "unclear",
      "flagged": "Added 2026-12-14 from the agency fee survey, before Florida research started. Read on its face it "
                 "leaves no room for an agent fee on an admitted policy; not yet checked against Florida's rules, "
                 "case law or OIR guidance, nor against what our PFA finances."},
     "An unfair practice under 626.9541(1)(o)2. The exceptions name surplus lines taxes and 626.916(2) fees, and card fees."),
    ("FL-P-0002", "The filing surplus lines agent may charge a reasonable per-policy fee, itemized before purchase",
     {"source": "FL-S-FS626.916",
      "quote": q("FL-S-FS626.916", "(2) A reasonable per-policy fee", "enumerated in the policy."),
      "disposition": "third_party_duty"},
     "No cap; reasonable, itemized to the customer before purchase, and enumerated in the policy."),
    ("FL-P-0003", "A retail agent may charge a reasonable per-policy fee for placing a surplus lines policy",
     {"source": "FL-S-FS626.916",
      "quote": q("FL-S-FS626.916", "(3) A retail agent may charge", "itemized separately to the customer before purchase."),
      "disposition": "third_party_duty"},
     "No cap; reasonable and itemized before purchase. Read with FL-P-0001: the fee route the statute names is E&S."),
]

tx = ROOT / "provisions/TX/origination.md"
s = tx.read_text().rstrip() + "\n\n"
s += "\n".join(block(*r) + ("\n" if k < len(TX) - 1 else "") for k, r in enumerate(TX))
tx.write_text(s)

fl = ROOT / "provisions/FL/origination.md"
fl.parent.mkdir(parents=True, exist_ok=True)
head = ("# Florida provisions: origination stage\n"
        "Florida research has not started (states.yaml). These are the agent fee sections pulled in on 2026-12-14\n"
        "for the agency fee survey (`runs/2026-12-14-agency-fee-limits/`). Quotes are taken from `sources/FL/` by\n"
        "script, never retyped.\n\n")
fl.write_text(head + "\n".join(block(*r) for r in FL))
print("ok")
