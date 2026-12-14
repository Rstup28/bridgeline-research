import os, sys
sys.path.insert(0, os.environ.get("MAP_WORKFLOW_SCRIPTS", os.path.expanduser("~/.claude/skills/map-workflow/scripts")))  # the map-workflow skill's diagram_kit.py
from diagram_kit import process_flow, decision_tree
here = os.path.dirname(os.path.abspath(__file__))

lanes = ["Insurer or wholesaler", "Agency", "Bridgeline ops", "MT and NLS", "Insured"]
steps = {
    "chg":  dict(lane="Insurer or wholesaler", col=0, title="Policy cut or cancelled", sub="Invoice sent to the agent", kind="manual"),
    "fwd":  dict(lane="Agency", col=0, title="Forwards the paperwork", sub="Email to Tripp", kind="manual"),
    "adv":  dict(lane="Bridgeline ops", col=1, title="Advises the agency", sub="Tripp, by email", kind="manual"),
    "rec":  dict(lane="Bridgeline ops", col=2, title="Record the expected return", sub="LA-0011", kind="required"),
    "pay":  dict(lane="Insurer or wholesaler", col=3, title="Collects, then pays us", sub="ACH, per our 12/08 email", kind="manual"),
    "land": dict(lane="MT and NLS", col=3, title="Cash lands", sub="No system picks it up", kind="manual"),
    "match":dict(lane="Bridgeline ops", col=4, title="Match to the loan", sub="Against the expected return", kind="required"),
    "post": dict(lane="MT and NLS", col=5, title="Post in NLS", sub="Effective receipt date (BR-0062)", kind="required"),
    "tell": dict(lane="Insured", col=6, title="Told new figures", sub="Same day (BR-0029)", kind="required"),
    "ref":  dict(lane="Insured", col=7, title="Surplus refunded", sub="ACH, 20 days (BR-0063)", kind="required"),
    "short":dict(lane="Bridgeline ops", col=6, title="Shortfall billed or closed", sub="Q1, Q9", kind="open"),
}
edges = [("chg", "fwd"), ("fwd", "adv"), ("adv", "rec", dict(dashed=True)),
         ("pay", "land", dict(money=True)), ("land", "match", dict(dashed=True)),
         ("match", "post", dict(dashed=True)),
         ("post", "tell", dict(dashed=True)), ("tell", "ref", dict(money=True, dashed=True)),
         ("post", "short", dict(dashed=True))]
process_flow(lanes, steps, edges, os.path.join(here, "flow.png"), col_w=14.6, lane_h=22, fs=6.8)

tree = dict(q="Anything still owed on the loan?", branches=[
    ("No: paid off first", dict(text="Whole amount is surplus: refund by ACH", sub="20 days, ≥ $1 (BR-0063, DEC-0017)", kind="required"), dict(money=True)),
    ("Yes", dict(q="Reached us, or held by the agent?", branches=[
        ("Held by the agent", dict(text="Ask the agent to forward it", sub="10 business days (11/25 guidance); TX-P-0035", kind="outcome")),
        ("Reached us", dict(q="More than the balance?", branches=[
            ("Yes", dict(text="Pay off the loan; refund the excess", sub="Post effective receipt date; 20 days, ≥ $1", kind="required"), dict(money=True)),
            ("No", dict(q="Any financed policy still in force?", branches=[
                ("Yes", dict(text="Credit; every remaining installment falls", sub="BR-0062; schedule emailed same day (BR-0029)", kind="required")),
                ("No: every policy cancelled", dict(q="Keep billing or accelerate? (Q1)", kind="open", branches=[
                    ("Keep billing", dict(text="Credit; insured pays on to the shortfall", sub="LA-0035; practice on BPF-7410346", kind="open")),
                    ("Accelerate", dict(text="Status 26; bill or close out the shortfall", sub="Credit Loss Policy; LA-0015, DEC-0006", kind="open")),
                ])),
            ])),
        ])),
    ])),
])
decision_tree(tree, os.path.join(here, "tree.png"), fs=6.8)
print("ok")
