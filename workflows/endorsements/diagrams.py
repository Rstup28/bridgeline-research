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
    "paid": dict(lane="Insured", col=3, title="Told to pay via Ascend", sub="Paid? UNKNOWN", kind="open"),
    "req":  dict(lane="Agency", col=2, title="Requests in portal", sub="Decided 12-13; not built", kind="required"),
    "moa":  dict(lane="Insured", col=4, title="Chooses, signs MOA", sub="Agent signs too", kind="required"),
    "disc": dict(lane="Bridgeline ops", col=4, title="Prices, sends 11 figures", sub="Before first new payment", kind="required"),
    "book": dict(lane="MT and NLS", col=5, title="Book loan B", sub="TC 500 at signing (v4 D1)", kind="required"),
    "dp":   dict(lane="Insured", col=6, title="Pays down payment", sub="On loan B (change 4)", kind="required"),
    "pay":  dict(lane="MT and NLS", col=7, title="Pays the increase only", sub="Release gate (spec 2)", kind="required"),
    "tell": dict(lane="Insured", col=8, title="Told the new schedule", sub="Same day (BR-0029)", kind="required"),
}
edges = [("endt", "mail"), ("mail", "ask"), ("ask", "out"), ("out", "paid", dict(money=True, dashed=True)),
         ("req", "disc", dict(dashed=True)), ("disc", "moa", dict(dashed=True)),
         ("moa", "book", dict(dashed=True)), ("book", "dp", dict(dashed=True)),
         ("dp", "pay", dict(dashed=True, money=True)), ("pay", "tell", dict(dashed=True))]
process_flow(lanes, steps, edges, os.path.join(here, "flow.png"), col_w=12.6, lane_h=22, fs=6.8)

tree = dict(q="Premium up or down?", branches=[
    ("Lowers it", dict(text="Return premium flow: credit loan A", sub="BR-0062 (branch); TD-0021", kind="outcome")),
    ("Raises it", dict(q="Does the insured want to finance it?", branches=[
        ("No", dict(text="Paid outright, or the insurer bills", sub="Out of scope (pay-in-full rail)", kind="outcome")),
        ("Yes", dict(q="Is loan A current and live? (Q4)", kind="open", branches=[
            ("No", dict(text="Refuse, or finance anyway?", sub="v4 D22 refuses (Q4)", kind="open")),
            ("Yes", dict(q="Spread or next payment? (Q2)", kind="open", branches=[
                ("Spread", dict(text="Loan B over loan A's remaining term", sub="MOA; v4 D5", kind="open"), dict(money=True)),
                ("Next payment", dict(text="Loan B with one installment", sub="MOA; form needs a schedule line", kind="open"), dict(money=True)),
            ])),
        ])),
    ])),
])
decision_tree(tree, os.path.join(here, "tree.png"), fs=6.8)
print("ok")
