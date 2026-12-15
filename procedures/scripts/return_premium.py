#!/usr/bin/env python3
"""Return premium or an overcharge on a live loan (BR-0078): the figures and the NLS XML.

Computes, never posts. Run it, read the output, post the XML in NLS with a dry run first
(test_mode / CommitBlock check), then for real, then run the post-checks it prints.

The rule (BR-0078, which replaced BR-0062 and BR-0075 on 2026-12-15; 28 TAC 25.50(2), 25.52):
    k   = installments on the PFA schedule due after the day the return premium was received
    red = PMT(APR / 12, k, R)               rounded to the cent
    new installment = current installment - red
    C   = k * red - R                       the finance charge credit (TC 308)
which is the same as PMT(APR / 12, k, scheduled balance - R) when the scheduled balance is
taken at the APR. Installments already billed or past due keep their amount.

Usage:
    python3 procedures/scripts/return_premium.py --loan BPF-1234567 --received 12/13/2026 \
        --return 2500.00 --installment 1045.79 --apr 9.87 --first-due 12/01/2026 --term 10 \
        --unearned 345.64 --payoff 9066.47 [--next-billed] [--ref RP-2026-12-13]
    python3 procedures/scripts/return_premium.py --selftest
"""
import argparse
import sys
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")


def cents(x):
    return Decimal(x).quantize(CENT, ROUND_HALF_UP)


def pmt(rate, n, pv):
    """Level payment that repays pv over n periods at rate per period (Excel PMT, sign flipped)."""
    return pv * rate / (1 - (1 + rate) ** -n)


def add_months(d, m):
    y, mo = divmod(d.month - 1 + m, 12)
    y += d.year
    mo += 1
    last = [31, 29 if y % 4 == 0 and (y % 100 or y % 400 == 0) else 28, 31, 30, 31, 30,
            31, 31, 30, 31, 30, 31][mo - 1]
    return date(y, mo, min(d.day, last))


def remaining_installments(first_due, term, received):
    """Installments on the PFA schedule whose due date is after the day received."""
    due = [add_months(first_due, j) for j in range(term)]
    return sum(1 for d in due if d > received)


def compute(*, R, installment, apr, first_due, term, received, unearned, payoff,
            next_billed=False):
    R, P = cents(R), cents(installment)
    k = remaining_installments(first_due, term, received)
    stop = []
    # NLS validates almost nothing in this block (tested 2026-12-13, RPTEST-20261213-28): it accepted
    # PaymentAmount="abc" (installment set to 0.00), a TC 308 above the unearned interest (unearned went
    # negative) and a repeat of the same references. Every guard lives here.
    if R <= 0:
        stop.append(f"return premium must be positive, got {R}")
    if P <= 0:
        stop.append(f"installment must be positive, got {P}")
    if not (Decimal("0") < Decimal(str(apr)) <= Decimal("18")):
        stop.append(f"APR {apr} is outside 0-18%: check the PFA (the grid caps APR at 17.9%)")
    if cents(unearned) < 0:
        stop.append(f"unearned interest is negative ({cents(unearned)}): the loan needs fixing first")
    if received > date.today():
        stop.append("the day received is in the future")
    if stop:
        return {"k": k, "stop": stop}
    if k == 0:
        stop.append("no installment is due after the day received: the credit pays the loan off (BR-0078); its posting is not tested (TD-0044), take it to Tripp")
    if R >= cents(payoff):
        stop.append(f"the return ({R}) covers the payoff ({cents(payoff)}): it pays the loan off (BR-0078); "
                    "its posting is not tested (TD-0044), take it to Tripp")
    if stop:
        return {"k": k, "stop": stop}
    red = cents(pmt(Decimal(str(apr)) / 100 / 12, k, R))
    new = P - red
    C = k * red - R
    principal = R
    notes = []
    if new <= 0:
        return {"k": k, "stop": [f"new installment would be {new}: the credit pays the loan off (BR-0078); its posting is not tested (TD-0044), take it to Tripp"]}
    if C > cents(unearned):
        # Only possible in the last period or two. NLS cannot take more interest off than is unearned;
        # the rest of the credit comes off principal instead, so the insured is credited in full.
        notes.append(f"C {C} is more than the unearned interest {cents(unearned)}: TC 308 is capped "
                     f"and {C - cents(unearned)} is added to the TC 220")
        principal = R + C - cents(unearned)
        C = cents(unearned)
    schedule = [new] * k
    if next_billed and k >= 2:
        # NLS cannot change a bill it has already generated: that installment stays at the old amount
        # and the difference comes off the last installment (RPTEST-20261213-26).
        schedule[0] = P
        schedule[-1] = new - red
    elif next_billed:
        notes.append("the only remaining installment is already billed: NLS bills the old amount; "
                     "check the payoff instead")
    return {"k": k, "reduction": red, "new_installment": new, "C": C, "principal_credit": principal,
            "schedule": schedule, "still_owed_after": sum(schedule), "notes": notes, "stop": []}


def xml(loan, received, r, ref):
    eff = received.strftime("%m/%d/%Y")
    return f"""<?xml version="1.0" encoding="utf-8"?>
<NLS CommitBlock="1" EnforceTagExistence="1">
  <TRANSACTIONS>
    <TRANSACTIONCODE TransactionCode="220" LoanNumber="{loan}" EffectiveDate="{eff}" Amount="{r['principal_credit']}" PaymentMethodReference="{ref}-principal" />
    <TRANSACTIONCODE TransactionCode="308" LoanNumber="{loan}" EffectiveDate="{eff}" Amount="{r['C']}" PaymentMethodReference="{ref}-interest" />
  </TRANSACTIONS>
  <LOAN UpdateFlag="1" LoanNumber="{loan}" PaymentAmount="{r['new_installment']}" />
</NLS>"""


def report(args):
    received = datetime.strptime(args.received, "%m/%d/%Y").date()
    first_due = datetime.strptime(args.first_due, "%m/%d/%Y").date()
    r = compute(R=args.ret, installment=args.installment, apr=args.apr, first_due=first_due,
                term=args.term, received=received, unearned=args.unearned, payoff=args.payoff,
                next_billed=args.next_billed)
    if r["stop"]:
        print("STOP:", *r["stop"], sep="\n  ")
        return 1
    print(f"installments remaining k     {r['k']}")
    print(f"reduction PMT(APR/12,k,R)    {r['reduction']}")
    print(f"new installment              {r['new_installment']}")
    print(f"finance charge credit C      {r['C']}  (TC 308)")
    print(f"principal credit             {r['principal_credit']}  (TC 220)")
    print(f"expected schedule            {', '.join(str(x) for x in r['schedule'])}")
    print(f"still owed on these          {r['still_owed_after']}  (plus anything already past due)")
    for n in r["notes"]:
        print("NOTE:", n)
    print()
    print(xml(args.loan, received, r, args.ref or f"RP-{received:%Y%m%d}"))
    print()
    print("Before posting:")
    print(f"  1. Search the loan's NLS transactions for PaymentMethodReference {args.ref or f'RP-{received:%Y%m%d}'}-principal")
    print("     or -interest. If either is there, STOP: it was already posted, and NLS does not refuse a repeat.")
    print("  2. Re-read Addonint_Remaining on the day you post; if it differs from --unearned, rerun this.")
    print("  3. The effective date may not be after NLS's own today. Post a dry run (test mode); it catches")
    print("     dates and misspelled attributes only, not wrong amounts.")
    print("After, check in NLS: next bill = new installment (or the old amount if it was already billed);")
    print(f"the sum of future scheduled payments = {r['still_owed_after']} plus any past-due amount;")
    print(f"unearned interest fell by exactly {r['C']}; principal fell by exactly {r['principal_credit']}.")
    print("Then: change the autopay subscription's monthly amount, and send the 25.50(3) notice with the")
    print("revised schedule (amount of the decrease, effective date, method).")
    return 0


def selftest():
    # Cases run in NLS test on 2026-12-13 (workflows/return-premium/notes/nls-runs-2026-12-13.txt).
    base = dict(R="2500.00", installment="1045.79", apr="9.87", term=10)
    cases = [
        # loan 24: on schedule, installment 1 paid
        (dict(base, first_due=date(2026, 12, 1), received=date(2026, 12, 13), unearned="345.64",
              payoff="9066.47"), dict(k=9, new="756.46", C="103.97", owed="6808.14")),
        # loan 25: installment 1 past due (stays due), same figures for the rest
        (dict(base, first_due=date(2026, 12, 1), received=date(2026, 12, 13), unearned="345.64",
              payoff="10164.54"), dict(k=9, new="756.46", C="103.97", owed="6808.14")),
        # loan 26: next installment (12/20) already billed when the return arrived
        (dict(base, first_due=date(2026, 12, 20), received=date(2026, 12, 13), unearned="394.07",
              payoff="10063.82", next_billed=True),
         dict(k=10, new="784.34", C="114.50", owed="7843.40", first="1045.79", last="522.89")),
    ]
    ok = True
    for args, want in cases:
        r = compute(**args)
        got = dict(k=r["k"], new=str(r["new_installment"]), C=str(r["C"]),
                   owed=str(r["still_owed_after"]))
        if "first" in want:
            got.update(first=str(r["schedule"][0]), last=str(r["schedule"][-1]))
        good = got == want
        ok &= good
        print("ok  " if good else "FAIL", got)
    # bad inputs stop before any XML is built
    for bad in (dict(R="-1"), dict(installment="0"), dict(apr="98.7"), dict(unearned="-5")):
        a = dict(base, first_due=date(2026, 12, 1), received=date(2026, 12, 13), unearned="345.64",
                 payoff="9066.47"); a.update(bad)
        r = compute(**a)
        ok &= bool(r["stop"])
        print("ok  " if r["stop"] else "FAIL", "stops on", bad)
    # the credit is capped at the unearned interest
    r = compute(**dict(base, first_due=date(2026, 12, 1), received=date(2026, 12, 13), unearned="50.00",
                       payoff="9066.47"))
    good = r["C"] == Decimal("50.00") and r["principal_credit"] == Decimal("2553.97")
    ok &= good
    print("ok  " if good else "FAIL", "caps C at the unearned interest", r["C"], r["principal_credit"])
    # a return that covers the payoff stops
    r = compute(**dict(base, R="9100.00", first_due=date(2026, 12, 1), received=date(2026, 12, 13),
                       unearned="345.64", payoff="9066.47"))
    ok &= bool(r["stop"])
    print("ok  " if r["stop"] else "FAIL", "payoff case stops")
    return 0 if ok else 1


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--selftest", action="store_true")
    p.add_argument("--loan")
    p.add_argument("--received", help="MM/DD/YYYY the return premium was received")
    p.add_argument("--return", dest="ret", help="return premium R")
    p.add_argument("--installment", help="current regular installment")
    p.add_argument("--apr", help="the PFA's APR, e.g. 9.87")
    p.add_argument("--first-due", help="MM/DD/YYYY of the PFA's first installment")
    p.add_argument("--term", type=int, help="number of installments on the PFA")
    p.add_argument("--unearned", help="NLS Addonint_Remaining today")
    p.add_argument("--payoff", help="today's payoff figure (principal + full current period's interest)")
    p.add_argument("--next-billed", action="store_true",
                   help="the next installment due after the day received is already billed in NLS")
    p.add_argument("--ref", help="reference stem for PaymentMethodReference")
    a = p.parse_args()
    sys.exit(selftest() if a.selftest else report(a))
