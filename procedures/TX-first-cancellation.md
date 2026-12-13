# Procedure: cancelling a Texas loan by hand, until the system does it

For the first cancellations, while the approval queue, the notice gating and the vendor swap are not
built. It follows the cancellation stage of the corpus (`views/stage-cancellation.md`); each step names
the action it carries out. Where the corpus says "proposed", the step uses the cautious value.

Written 2026-12-12; brought up to date 2026-12-13 (BR-0011). Two loans are delinquent today (BPF-7664806, BPF-4232738).

## Before the notice of intent to cancel

1. **Confirm the ground** (BR-0003). An installment (principal and finance charge) is unpaid or short.
   Not a late fee, NSF fee or other charge, and not the down payment. In NLS, check that a payment was
   not applied to fees first, leaving the installment short only because of a fee.
2. **Check the loan file.** The NOPFA went to each insurer (not the agent or MGA), with its mailing
   date: without it, unearned premium paid to the agent may be lost (TX-Q-0012). Note which policies are
   surplus lines (TX-Q-0013) and whether any is TMLIUA (TX-Q-0008).
3. **No approval needed** (BR-0018). Once steps 1 and 2 check out, send the notice. Only the
   cancellation itself (step 8) needs Tripp's approval.

## Notice of intent to cancel (LA-0022, LA-0023)

4. **Generate it the day you will mail it.** Title "Notice of Intent to Cancel". It must show the
   insured's and agent's names and mailing addresses, the date of mailing, the date of cancellation,
   the policy numbers, the payment due, and the late payment if more than ten days past due
   (TX-Q-0004).
5. **Set the printed cancellation date** to the later of the due date plus 16 and the day it will
   actually be mailed plus 11 (DEC-0002, meanwhile). If the piece will not go out today, regenerate it
   with a later date. Send it as soon as the loan is past due, even if that is weeks after the due date
   because a payment came back (DEC-0001).
6. **Mail two pieces the same day:** the insured at the PFA mailing address and the agent named in the
   PFA (TX-Q-0002, TX-Q-0003). First-class mail with a Certificate of Mailing (OQ-0007).
   Email copies are a courtesy only. A TMLIUA policy gets a third copy to TMLIUA.
7. **Keep the evidence** in the loan's Dropbox folder: the notice as mailed, and for each recipient
   the vendor's proof of mailing (job number, tracking number, mailed-on date, proof PDF). Record the
   mailed-on date; the cure period runs from it.

## The cure date passes

8. **On the day after the printed date,** check NLS. If the installment is paid, stop and record it.
   If not, Tripp approves the cancellation in writing (LA-0004).
9. **Check the day-16 email** (LA-0010). It may say we intend to cancel, never that the policy is
   cancelled before the notice of cancellation is mailed (BR-0005). Read what the pipeline sent.

## Notice of cancellation (LA-0005, LA-0006)

10. **Only after the printed date on the notice of intent** and with proof that it went to both the
    insured and the agent (TX-Q-0005).
11. **Content:** title "Notice of Cancellation"; insured's, agent's and insurer's names and mailing
    addresses; date of mailing; date of cancellation; policy numbers (TX-Q-0007). State that the insurer
    has 60 days from the policy cancellation date to return the gross unearned premium.
12. **Printed cancellation date:** the mailing date plus 5 days (DEC-0003).
13. **Mail, the same day:** each insurer, the insured at its last known address, and the agent; keep a
    copy in the loan file (TX-Q-0006). TMLIUA policies: a copy of the request to TMLIUA. Keep the proof
    of mailing for every piece, as in step 7.
14. **Record when the insurer received it** (LA-0008), from tracking or the insurer. The policy is
    cancelled on the later of the day after receipt and the printed date (TX-Q-0009). Ask the insurer if
    there is no delivery date after 7 days.

## After cancellation

15. **NLS** (LA-0009): mark the loan cancelled and accelerated from the cancellation date. Interest
    after acceleration at the PFA rate, never above 18% a year (BR-0011).
16. **Unearned premium** (LA-0011): a tracker per policy with the insurer's receipt date, the
    cancellation date and, for surplus lines, the surplus lines agent's notice. Remind at day 45;
    written demand citing 651.162(b) at day 60 on the earlier clock (DEC-0004). Payment through an
    agent's account current does not count. If the insurer paid the producing agent: agent by day 90,
    insurer by day 120.
17. **Unearned commission** (LA-0012): remind the agent at day 80, demand at day 91, then the insurer
    at day 121 (DEC-0007).
18. **Post every receipt in NLS effective the day it arrived** (LA-0013).
19. **Surplus:** refund by ACH to the insured's account on file within 20 days of receipt, if $5 or
    more (LA-0014, DEC-0005). **Shortfall:** close out in NLS and send the insured a written demand,
    copy to the agent, within 30 days of the last expected returned premium (LA-0015, DEC-0006).
20. **Log every collection contact** throughout: date, method, who, who started it, what was said
    (28 TAC 25.61). An emailed reminder counts. Keep it in a sheet for now; it will live on the loan in
    the admin portal (BR-0016, TD-0010).
