#!/usr/bin/env bash
# Cross-check CR-UW-001 assertions against the TX corpus.
# Each item names the policy location it is testing.
set -u
cd "/c/Users/TrippStup/Projects/Bridgeline/compliance-agent"
PY=.venv/Scripts/python.exe
OUT=outputs/TX/crosscheck

run () {  # run <file> <verb> <prompt>
  local f="$1"; shift
  local verb="$1"; shift
  echo "=== $f :: $verb ===" >&2
  timeout 600 "$PY" cli.py "$verb" --jurisdiction TX "$@" > "$OUT/$f" 2>&1
  echo "--- done $f (exit $?) ---" >&2
}

run 02_late_charge.txt interpret \
"Bridgeline assesses a late charge equal to 5.00% of the unpaid installment on a COMMERCIAL premium finance agreement, imposed on the eleventh day after the installment due date, one charge per delinquent installment. Is the 5% amount and the 11-day timing permitted? Quote the operative text and state the maximum permitted late charge."

run 03_nsf_fee.txt interpret \
"Bridgeline charges the insured a \$30 returned-item fee, described in the premium finance agreement as an insufficient funds (NSF) charge, when a check or ACH debit is dishonored on a COMMERCIAL premium finance agreement. Is a returned-item or NSF charge a permitted default charge? Quote the text that permits or prohibits it, and state any dollar cap."

run 04_default_charges.txt ask \
"Under Tex. Ins. Code 651.159 and any related provision, what charges may an insurance premium finance company impose on a COMMERCIAL premium finance agreement in the event of default? List each permitted charge with the quoted authorizing text, and state whether the list is exclusive."

run 05_post_cancel_interest.txt ask \
"After a financed policy is cancelled for non-payment, may an insurance premium finance company continue to accrue interest on the unpaid balance of a COMMERCIAL premium finance agreement in Texas? At what rate, and under what authority? Quote 28 TAC 25.54 and any related statute."

run 06_refund_method.txt ask \
"How must an insurance premium finance company calculate the refund of unearned finance charge on prepayment or cancellation of a COMMERCIAL premium finance agreement in Texas? Quote Tex. Ins. Code 651.158 and the Finance Code subchapter it incorporates. Is there a statutory minimum refund amount below which no refund need be made?"

run 07_notice_of_pfa.txt ask \
"What notice must an insurance premium finance company send to the insurer after accepting a premium finance agreement, within what period, and what is the consequence of failing to send it? Quote Tex. Ins. Code 651.160 verbatim."

run 08_cancellation_notices.txt ask \
"State the complete notice sequence and timing an insurance premium finance company must follow to cancel a financed policy for non-payment in Texas. Quote Tex. Ins. Code 651.161 and 28 TAC 25.58 and 25.59 verbatim, including who must receive each notice and any evidence-of-mailing requirement."

run 09_tila_applicability.txt ask \
"To what extent do the federal Truth in Lending Act and Regulation Z apply to a COMMERCIAL insurance premium finance agreement in Texas? Identify every place the Texas premium finance act incorporates a TILA-derived definition or requirement, and state clearly which TILA obligations do NOT attach."

run 10_recordkeeping.txt ask \
"What books, records and files must a licensed insurance premium finance company maintain in Texas, for how long, and where must they be kept? Quote every applicable statute and 28 TAC rule, including any requirement relating to the origination file or the premium finance agreement itself."

run 11_pfa_form_content.txt ask \
"What must a premium finance agreement contain, and what form requirements apply, for a COMMERCIAL premium finance agreement in Texas? Quote Tex. Ins. Code 651.152 through 651.157 and any 28 TAC form-filing or approval requirement."

run 12_down_payment_term.txt interpret \
"Bridgeline requires a minimum down payment equal to the greater of 10% of gross premium or the weighted minimum earned premium less 10 percentage points, and finances the balance over a maximum of 11 monthly installments, on COMMERCIAL premium finance agreements. Does Texas law impose any minimum down payment, maximum term, or maximum amount financed on commercial premium finance? Quote any constraint, or state that the statute is silent."

echo "ALL DONE" >&2
