"""Proposal: finance an additional premium on a live loan by amending it in place (the amendment flow).

Block: TC 100 (ADVANCEPRINCIPAL) of X, TC 110 (Precomputed Interest) of C, and a new installment for every
installment NLS has not yet billed. C and the new installment come from spreading X over the k unbilled
installments at the loan's APR, first period one month: dP = PMT(APR/12, k, X), C = k*dP - X.

Findings that shaped it (NLS TEST, 2026-12-14, AMTEST-20261214-*):
- TC 310 (Unearned Addon Interest Addition) raises the unearned balance but not Addonint_Total, so NLS's
  schedule never collects it (final payment short by exactly C), and it posts no GL entry. Use TC 110.
- Without PaymentAmount NLS keeps the installment and puts the whole increase in the final payment.
- PaymentAmount applies to installments not yet billed; one already billed stays at the old amount.
"""
NAME = 'amendment'
STATES = ['current', 'billed', 'delinquent', 'last', 'prepaid', 'first']
X = 1500.00
ALLOWED = {'Current_Principal_Balance', 'Current_Payoff_Balance', 'Current_Note_Amount', 'Addonint_Total',
           'Addonint_Remaining', 'Next_Payment_Total_Amount', 'Amortized_Payment_Amount',
           # NLS re-spreads earned interest when Addonint_Total changes
           'Current_Interest_Balance'}


def figures(apr, k, X):
    r = apr / 100 / 12
    dp = round(X * r / (1 - (1 + r) ** -k), 2)
    return dp, round(k * dp - X, 2)


def build(lab, loan, before, eff=None):
    eff = eff or lab_today()
    u = lab.unbilled(before); k = len(u)
    dp, C = figures(lab.apr, k, X)
    new = round(before['Amortized_Payment_Amount'] + dp, 2)
    ref = f'{loan}-amd'
    xml = f'''<?xml version="1.0" encoding="utf-8"?>
<NLS CommitBlock="1" EnforceTagExistence="1">
  <TRANSACTIONS>
    <ADVANCEPRINCIPAL LoanNumber="{loan}" EffectiveDate="{eff}" Amount="{X:.2f}" PaymentMethodReference="{ref}-p" />
    <TRANSACTIONCODE TransactionCode="110" LoanNumber="{loan}" EffectiveDate="{eff}" Amount="{C:.2f}" PaymentMethodReference="{ref}-i" />
  </TRANSACTIONS>
  <LOAN UpdateFlag="1" LoanNumber="{loan}" PaymentAmount="{new:.2f}" />
</NLS>'''
    return xml, dict(k=k, dp=dp, C=C, new=new, ref=ref, eff=eff)


def lab_today():
    from nls_lab import TODAY
    return TODAY


def expect(lab, loan, b, a, ctx):
    k, dp, C, new = ctx['k'], ctx['dp'], ctx['C'], ctx['new']
    ub, ua = lab.unbilled(b), lab.unbilled(a)
    return [
        ('principal +X', abs(a['Current_Principal_Balance'] - b['Current_Principal_Balance'] - X) < 0.006, ''),
        ('Addonint_Total +C and Addonint_Remaining +C',
         abs(a['Addonint_Total'] - b['Addonint_Total'] - C) < 0.006 and abs(a['Addonint_Remaining'] - b['Addonint_Remaining'] - C) < 0.006, f'C={C}'),
        ('unbilled installments collect old + X + C', abs(lab.unbilled_sum(a) - round(lab.unbilled_sum(b) + X + C, 2)) < 0.011,
         f'{lab.unbilled_sum(a)} vs {round(lab.unbilled_sum(b) + X + C, 2)}'),
        ('every unbilled installment is the new amount, the last within k cents',
         all(abs(r['pay'] - new) < 0.006 for r in ua[:-1]) and abs(ua[-1]['pay'] - new) <= 0.01 * k, [r['pay'] for r in ua]),
        ('same number of installments, same dates', [r['date'] for r in ua] == [r['date'] for r in ub], ''),
        ('reference findable on the loan', sum(1 for t in a['tx'] if t['ref'].startswith(ctx['ref'])) == 2, ''),
        ('TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120',
         {(t['code'], t['dr'], t['cr']) for t in a['tx'] if t['ref'].startswith(ctx['ref'])} == {(100, '1200', '1022'), (110, '1250', '2120')}, ''),
    ]


UNDO_PARTIAL = ('NLS has no reversal for TC 100 or TC 110 (101/111 cannot be posted; no REVERSE* element). '
                'TC 220 + TC 308 + the old installment restore principal, unearned interest, payoff and what the '
                'schedule collects, but Addonint_Total stays raised (so NLS earns the interest in a different pattern) '
                'and the TC 220 shows in payment history as a PAYMENT. A wrong posting is corrected this way and then '
                'by Nortridge; so the code must make a wrong posting impossible (guards) rather than rely on undo.')


def undo(lab, loan, b, a, ctx):
    """Best undo found (AMTEST-20261214-EE5): TC 220 takes the principal back, TC 308 the unearned interest."""
    return f'''<?xml version="1.0" encoding="utf-8"?>
<NLS CommitBlock="1" EnforceTagExistence="1">
  <TRANSACTIONS>
    <TRANSACTIONCODE TransactionCode="220" LoanNumber="{loan}" EffectiveDate="{lab_today()}" Amount="{X:.2f}" PaymentMethodReference="{ctx['ref']}-undo-p" />
    <TRANSACTIONCODE TransactionCode="308" LoanNumber="{loan}" EffectiveDate="{lab_today()}" Amount="{ctx['C']:.2f}" PaymentMethodReference="{ctx['ref']}-undo-i" />
  </TRANSACTIONS>
  <LOAN UpdateFlag="1" LoanNumber="{loan}" PaymentAmount="{b['Amortized_Payment_Amount']:.2f}" />
</NLS>'''


import re


def _sub(xml, attr_prefix, new):
    return re.sub(rf'({attr_prefix}[^>]*?Amount=")[^"]*(")', rf'\g<1>{new}\2', xml, count=1)


def _attr(name, value):
    return lambda x: re.sub(rf'{name}="[^"]*"', f'{name}="{value}"', x)


PROBES = {
    'zero principal': lambda x: _sub(x, '<ADVANCEPRINCIPAL', '0.00'),
    'negative principal': lambda x: _sub(x, '<ADVANCEPRINCIPAL', '-1500.00'),
    'negative interest': lambda x: _sub(x, 'TransactionCode="110"', '-10.00'),
    'installment "abc"': _attr('PaymentAmount', 'abc'),
    'installment 0': _attr('PaymentAmount', '0.00'),
    'effective date in the future': _attr('EffectiveDate', '12/31/2099'),
    'effective date before origination': _attr('EffectiveDate', '01/01/2020'),
    'unknown loan number': _attr('LoanNumber', 'NLSLAB-NOPE'),
}


# ---------------------------------------------------------------- dating
# NLS refuses an effective date after today, so production posts each block on or after its effective date
# (the day we pay the billing party, §25.52), and NLS processes the loan nightly in between. These scenarios
# post the same block with the effective date behind the posting date, across the events that can sit between.
import datetime as _dt


def _d(s): return _dt.datetime.strptime(s, '%m/%d/%Y').date()
def _m(d): return d.strftime('%m/%d/%Y')
def _yesterday(lab, loan, b): return _m(_dt.date.today() - _dt.timedelta(days=1))


def _before_bill(lab, loan, b):
    """Two days before NLS generated the bill now outstanding (bills go out 10 days before the due date)."""
    nxt = str(b['Next_Principal_Payment_Date'])[:10]
    billed = max(_d(r['date']) for r in b['schedule'] if r['n'] > 0 and _d(r['date']).isoformat() < nxt)
    return _m(billed - _dt.timedelta(days=12))


def _before_payment(lab, loan, b):
    """The day before the loan's last payment."""
    pays = [_d(t['eff'][:10].replace('-', '/')) if '-' not in t['eff'][:10] else _dt.date.fromisoformat(t['eff'][:10])
            for t in b['tx'] if 200 <= t['code'] <= 209]
    return _m(max(pays) - _dt.timedelta(days=1))


def _late_payment(lab, loan, b):
    """The billed installment, at its old amount, posted after the block with yesterday's date (a payment that
    settles today for a debit that started before the amendment)."""
    lab.payment(loan, _m(_dt.date.today() - _dt.timedelta(days=1)), b['Amortized_Payment_Amount'], f'{loan}-late')


DATINGS = {
    'yesterday': dict(states=['current', 'billed', 'delinquent'], eff=_yesterday,
                      desc='effective yesterday, posted today (the usual production case: paid one day, posted the next)'),
    'before-bill': dict(states=['billed'], eff=_before_bill,
                        desc='effective before NLS generated the bill now outstanding'),
    'before-payment': dict(states=['current', 'prepaid'], eff=_before_payment,
                           desc='effective before a payment NLS already applied'),
    'late-payment': dict(states=['billed'], eff=_yesterday, after=_late_payment,
                         desc='a payment dated before the block posts after it'),
}
