import os, sys
sys.path.insert(0, os.environ.get("MAP_WORKFLOW_SCRIPTS", os.path.expanduser("~/.claude/skills/map-workflow/scripts")))  # the map-workflow skill's diagram_kit.py
from diagram_kit import process_flow, decision_tree
here = os.path.dirname(os.path.abspath(__file__))

lanes = ["Agency or wholesaler", "Bridgeline ops", "MT and NLS", "Insured"]
steps = {
    "fwd":   dict(lane="Agency or wholesaler", col=0, title="Sends the paperwork", sub="Endorsement and credit", kind="manual"),
    "log":   dict(lane="Bridgeline ops", col=1, title="Confirm and log", sub="Amount, payer, deadlines", kind="required"),
    "fig":   dict(lane="Bridgeline ops", col=2, title="Work out the offer", sub="Payoff less expected refund", kind="required"),
    "mail":  dict(lane="Insured", col=3, title="Gets one email", sub="Agency copied; the offer", kind="required"),
    "pay":   dict(lane="Insured", col=4, title="Pays the offer", sub="By ACH, not the portal", kind="required"),
    "post1": dict(lane="MT and NLS", col=4, title="Payment posted", sub="Effective the day received", kind="required"),
    "ap":    dict(lane="Insured", col=5, title="Turns off autopay", sub="Ops checks the day before", kind="required"),
    "ref":   dict(lane="Agency or wholesaler", col=6, title="Pays the refund", sub="Insurer's day 60", kind="required"),
    "close": dict(lane="MT and NLS", col=6, title="Refund posted", sub="Loan closed", kind="required"),
    "tail":  dict(lane="Bridgeline ops", col=7, title="Settle any difference", sub="Chase the commission", kind="required"),
}
edges = [("fwd", "log"), ("log", "fig"), ("fig", "mail"),
         ("mail", "pay", dict(dashed=True)), ("pay", "post1", dict(money=True, dashed=True)),
         ("pay", "ap", dict(dashed=True)),
         ("ref", "close", dict(money=True, dashed=True)), ("close", "tail", dict(dashed=True))]
process_flow(lanes, steps, edges, os.path.join(here, "flow.png"), col_w=14.6, lane_h=22, fs=6.8)

tree = dict(q="Offer paid by its date?", branches=[
    ("Yes", dict(q="Refund received?", branches=[
        ("As expected", dict(text="Close the loan", sub="Write off finance charge since the payment", kind="required"), dict(money=True)),
        ("More", dict(text="Close; refund the excess", sub="$1 or more, 20 days (BR-0063)", kind="required"), dict(money=True)),
        ("Less", dict(text="Insured owes the difference", sub="Billed by email", kind="required")),
        ("Not by day 60", dict(text="Chase the payer; schedule continues", sub="Notices on a missed installment (Q2)", kind="required")),
    ])),
    ("No", dict(q="Installments paid?", branches=[
        ("Yes", dict(text="Refund credited when it lands", sub="BR-0062; exact balance sent", kind="required"), dict(money=True)),
        ("No", dict(text="Standard notices: NOITC, NOC, acceleration", sub="Counsel; shortfall demanded (BR-0010)", kind="required")),
    ])),
])
decision_tree(tree, os.path.join(here, "tree.png"), fs=6.8)
print("ok")
