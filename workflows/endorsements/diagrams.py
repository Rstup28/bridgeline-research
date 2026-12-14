import os, sys
sys.path.insert(0, os.environ.get("MAP_WORKFLOW_SCRIPTS", os.path.expanduser("~/.claude/skills/map-workflow/scripts")))  # the map-workflow skill's diagram_kit.py
from diagram_kit import process_flow, decision_tree
here = os.path.dirname(os.path.abspath(__file__))

lanes = ["Insurer or wholesaler", "Agency", "Bridgeline ops", "MT and NLS", "Insured"]
steps = {
    "endt": dict(lane="Insurer or wholesaler", col=0, title="Policy endorsed", sub="Sent to the agent", kind="manual"),
    "mail": dict(lane="Agency", col=0, title="Emails Tripp", sub="Asks to finance it", kind="manual"),
    "ask":  dict(lane="Bridgeline ops", col=1, title="Asks for the papers", sub="Tripp, by email", kind="manual"),
    "out":  dict(lane="Bridgeline ops", col=2, title="Declines to finance", sub="No MOA, no rail", kind="manual"),
    "paid": dict(lane="Insured", col=2, title="Told to pay via Ascend", sub="Paid? UNKNOWN", kind="open"),
    "req":  dict(lane="Agency", col=3, title="Requests in portal", sub="Decided 12-13; not built", kind="required"),
    "price": dict(lane="Bridgeline ops", col=3, title="Prices it", sub="Unbilled payments", kind="required"),
    "moa":  dict(lane="Insured", col=4, title="Signs the MOA", sub="With the agent", kind="required"),
    "amend": dict(lane="MT and NLS", col=5, title="Amends loan A", sub="One NLS block", kind="required"),
    "pay":  dict(lane="MT and NLS", col=6, title="Pays the increase only", sub="Release gate (spec 2)", kind="required"),
    "tell": dict(lane="Insured", col=7, title="Told the new schedule", sub="Same day (BR-0029)", kind="required"),
}
edges = [("endt", "mail"), ("mail", "ask"), ("ask", "out"), ("out", "paid", dict(money=True, dashed=True)),
         ("req", "price", dict(dashed=True)), ("price", "moa", dict(dashed=True)),
         ("moa", "amend", dict(dashed=True)), ("amend", "pay", dict(dashed=True, money=True)),
         ("pay", "tell", dict(dashed=True))]
process_flow(lanes, steps, edges, os.path.join(here, "flow.png"), col_w=12.6, lane_h=22, fs=6.8)

tree = dict(q="Does the insured want to finance it?", branches=[
    ("No", dict(text="Paid outright, or the insurer bills", sub="Out of scope (pay-in-full rail)", kind="outcome")),
    ("Yes", dict(q="Is loan A current and live? (Q4)", kind="open", branches=[
        ("No", dict(text="Refuse, or finance anyway?", sub="v4 D22 refuses (Q4)", kind="open")),
        ("Yes", dict(q="MOA signed before the next bill? (K1)", branches=[
            ("No", dict(text="Re-price over one fewer installment", sub="New MOA (Q7)", kind="open")),
            ("Yes", dict(q="Spread or next payment? (Q1)", kind="open", branches=[
                ("Spread", dict(text="Amend loan A in NLS", sub="TC 100, TC 110, new payment; tested", kind="required"), dict(money=True)),
                ("Next payment", dict(text="No NLS way found", sub="Form needs a schedule line", kind="open")),
            ])),
        ])),
    ])),
])
decision_tree(tree, os.path.join(here, "tree.png"), fs=6.8)
print("ok")
