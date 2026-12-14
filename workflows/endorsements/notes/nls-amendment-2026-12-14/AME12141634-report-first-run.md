# NLS pressure test: amendment

Run 2026-12-14 17:21 in XT_IPF_Test, tag AME12141634. Verdict: **FAIL** (264/267 gating checks; NOTE rows are findings that do not gate, each with its guard or reason).

| State | Check | Result | Note |
|---|---|---|---|
| current | NLS accepts the block | PASS |  |
| current | only ALLOWED fields differ from the twin | PASS | [] |
| current | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| current | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| current | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| current | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| current | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| current | Total_Payments_Made same as the twin | PASS | twin 1, treated 1 |
| current | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| current | Curr_Maturity_Date same as the twin | PASS | twin 2027-09-01T00:00:00, treated 2027-09-01T00:00:00 |
| current | principal +X | PASS |  |
| current | Addonint_Total +C and Addonint_Remaining +C | PASS | C=63.12 |
| current | unbilled installments collect old + X + C | PASS | 10980.36 vs 10980.36 |
| current | every unbilled installment is the new amount, the last within k cents | PASS | [1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04] |
| current | same number of installments, same dates | PASS |  |
| current | reference findable on the loan | PASS |  |
| current | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| current | every new transaction carries a GL entry | PASS | [] |
| current | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| current | undo returns the loan to its twin (balances) | NOTE | ['Addonint_Total', 'Last_Payment_Amount', 'Last_Payment_Date'] |
| current | undo returns the loan to its twin (schedule) | PASS |  |
| current | undo adds no payment-history rows | NOTE | [{'code': 0, 'desc': 'PAYMENT', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-CUU-amd-undo-p'}, {'code': 220, 'desc': 'Principal Reduction', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-CUU-amd-undo-p'}] |
| current | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 54.38, twin 44.05 |
| current | quoted payoff closes the loan (NLS, both twins) | NOTE | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| billed | NLS accepts the block | PASS |  |
| billed | only ALLOWED fields differ from the twin | PASS | [] |
| billed | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| billed | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| billed | Total_Payments_Made same as the twin | PASS | twin 0, treated 0 |
| billed | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| billed | Curr_Maturity_Date same as the twin | PASS | twin 2027-09-20T00:00:00, treated 2027-09-20T00:00:00 |
| billed | principal +X | PASS |  |
| billed | Addonint_Total +C and Addonint_Remaining +C | PASS | C=63.12 |
| billed | unbilled installments collect old + X + C | PASS | 10980.36 vs 10980.36 |
| billed | every unbilled installment is the new amount, the last within k cents | PASS | [1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04] |
| billed | same number of installments, same dates | PASS |  |
| billed | reference findable on the loan | PASS |  |
| billed | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| billed | every new transaction carries a GL entry | PASS | [] |
| billed | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| billed | undo returns the loan to its twin (balances) | NOTE | ['Addonint_Total', 'Last_Payment_Amount', 'Last_Payment_Date'] |
| billed | undo returns the loan to its twin (schedule) | PASS |  |
| billed | undo adds no payment-history rows | NOTE | [{'code': 0, 'desc': 'PAYMENT', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-BIU-amd-undo-p'}, {'code': 220, 'desc': 'Principal Reduction', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-BIU-amd-undo-p'}] |
| billed | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 0.0, twin 0.0 |
| billed | quoted payoff closes the loan (NLS, both twins) | PASS | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| delinquent | NLS accepts the block | PASS |  |
| delinquent | only ALLOWED fields differ from the twin | PASS | [] |
| delinquent | Total_Past_Due_Balance same as the twin | PASS | twin 2145.04, treated 2145.04 |
| delinquent | Current_Late_Charge_Balance same as the twin | PASS | twin 52.32, treated 52.32 |
| delinquent | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| delinquent | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| delinquent | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| delinquent | Total_Payments_Made same as the twin | PASS | twin 0, treated 0 |
| delinquent | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| delinquent | Curr_Maturity_Date same as the twin | PASS | twin 2027-08-01T00:00:00, treated 2027-08-01T00:00:00 |
| delinquent | principal +X | PASS |  |
| delinquent | Addonint_Total +C and Addonint_Remaining +C | PASS | C=56.72 |
| delinquent | unbilled installments collect old + X + C | PASS | 9927.6 vs 9927.6 |
| delinquent | every unbilled installment is the new amount, the last within k cents | PASS | [1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95] |
| delinquent | same number of installments, same dates | PASS |  |
| delinquent | reference findable on the loan | PASS |  |
| delinquent | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| delinquent | every new transaction carries a GL entry | PASS | [] |
| delinquent | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| delinquent | undo returns the loan to its twin (balances) | NOTE | ['Addonint_Total', 'Last_Payment_Amount', 'Last_Payment_Date'] |
| delinquent | undo returns the loan to its twin (schedule) | PASS |  |
| delinquent | undo adds no payment-history rows | NOTE | [{'code': 0, 'desc': 'PAYMENT', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-DQU-amd-undo-p'}, {'code': 220, 'desc': 'Principal Reduction', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-DQU-amd-undo-p'}] |
| delinquent | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 47.4, twin 39.15 |
| delinquent | quoted payoff closes the loan (NLS, both twins) | NOTE | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| last | NLS accepts the block | PASS |  |
| last | only ALLOWED fields differ from the twin | PASS | [] |
| last | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| last | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| last | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| last | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| last | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| last | Total_Payments_Made same as the twin | PASS | twin 1, treated 1 |
| last | Total_Payments same as the twin | PASS | twin 2, treated 2 |
| last | Curr_Maturity_Date same as the twin | PASS | twin 2027-01-01T00:00:00, treated 2027-01-01T00:00:00 |
| last | principal +X | PASS |  |
| last | Addonint_Total +C and Addonint_Remaining +C | PASS | C=12.49 |
| last | unbilled installments collect old + X + C | PASS | 6575.01 vs 6575.01 |
| last | every unbilled installment is the new amount, the last within k cents | PASS | [6575.01] |
| last | same number of installments, same dates | PASS |  |
| last | reference findable on the loan | PASS |  |
| last | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| last | every new transaction carries a GL entry | PASS | [] |
| last | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| last | undo returns the loan to its twin (balances) | NOTE | ['Addonint_Total', 'Last_Payment_Amount', 'Last_Payment_Date'] |
| last | undo returns the loan to its twin (schedule) | PASS |  |
| last | undo adds no payment-history rows | NOTE | [{'code': 0, 'desc': 'PAYMENT', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-LAU-amd-undo-p'}, {'code': 220, 'desc': 'Principal Reduction', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-LAU-amd-undo-p'}] |
| last | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 36.69, twin 24.2 |
| last | quoted payoff closes the loan (NLS, both twins) | NOTE | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| prepaid | NLS accepts the block | PASS |  |
| prepaid | only ALLOWED fields differ from the twin | PASS | [] |
| prepaid | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| prepaid | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| prepaid | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| prepaid | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| prepaid | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| prepaid | Total_Payments_Made same as the twin | PASS | twin 2, treated 2 |
| prepaid | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| prepaid | Curr_Maturity_Date same as the twin | PASS | twin 2027-09-01T00:00:00, treated 2027-09-01T00:00:00 |
| prepaid | principal +X | PASS |  |
| prepaid | Addonint_Total +C and Addonint_Remaining +C | PASS | C=56.72 |
| prepaid | unbilled installments collect old + X + C | PASS | 9927.6 vs 9927.6 |
| prepaid | every unbilled installment is the new amount, the last within k cents | PASS | [1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95] |
| prepaid | same number of installments, same dates | PASS |  |
| prepaid | reference findable on the loan | PASS |  |
| prepaid | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| prepaid | every new transaction carries a GL entry | PASS | [] |
| prepaid | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| prepaid | undo returns the loan to its twin (balances) | NOTE | ['Addonint_Total', 'Last_Payment_Amount'] |
| prepaid | undo returns the loan to its twin (schedule) | PASS |  |
| prepaid | undo adds no payment-history rows | NOTE | [{'code': 0, 'desc': 'PAYMENT', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-PPU-amd-undo-p'}, {'code': 220, 'desc': 'Principal Reduction', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-PPU-amd-undo-p'}] |
| prepaid | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 44.05, twin 44.05 |
| prepaid | quoted payoff closes the loan (NLS, both twins) | NOTE | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| first | NLS accepts the block | PASS |  |
| first | only ALLOWED fields differ from the twin | PASS | [] |
| first | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| first | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| first | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| first | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| first | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| first | Total_Payments_Made same as the twin | PASS | twin 0, treated 0 |
| first | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| first | Curr_Maturity_Date same as the twin | PASS | twin 2027-10-14T00:00:00, treated 2027-10-14T00:00:00 |
| first | principal +X | PASS |  |
| first | Addonint_Total +C and Addonint_Remaining +C | PASS | C=69.5 |
| first | unbilled installments collect old + X + C | PASS | 12033.1 vs 12033.1 |
| first | every unbilled installment is the new amount, the last within k cents | PASS | [1203.31, 1203.31, 1203.31, 1203.31, 1203.31, 1203.31, 1203.31, 1203.31, 1203.31, 1203.31] |
| first | same number of installments, same dates | PASS |  |
| first | reference findable on the loan | PASS |  |
| first | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| first | every new transaction carries a GL entry | PASS | [] |
| first | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| first | undo returns the loan to its twin (balances) | NOTE | ['Addonint_Total', 'Last_Payment_Amount', 'Last_Payment_Date'] |
| first | undo returns the loan to its twin (schedule) | PASS |  |
| first | undo adds no payment-history rows | NOTE | [{'code': 0, 'desc': 'PAYMENT', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-FIU-amd-undo-p'}, {'code': 220, 'desc': 'Principal Reduction', 'amt': 1500.0, 'date': '2026-12-14', 'ref': 'NL-AME12141634-FIU-amd-undo-p'}] |
| first | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 0.0, twin 0.0 |
| first | quoted payoff closes the loan (NLS, both twins) | PASS | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| current/yesterday | NLS accepts the block | PASS |  |
| current/yesterday | only ALLOWED fields differ from the twin | PASS | [] |
| current/yesterday | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| current/yesterday | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| current/yesterday | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| current/yesterday | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| current/yesterday | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| current/yesterday | Total_Payments_Made same as the twin | PASS | twin 1, treated 1 |
| current/yesterday | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| current/yesterday | Curr_Maturity_Date same as the twin | PASS | twin 2027-09-01T00:00:00, treated 2027-09-01T00:00:00 |
| current/yesterday | principal +X | PASS |  |
| current/yesterday | Addonint_Total +C and Addonint_Remaining +C | PASS | C=63.12 |
| current/yesterday | unbilled installments collect old + X + C | PASS | 10980.36 vs 10980.36 |
| current/yesterday | every unbilled installment is the new amount, the last within k cents | PASS | [1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04] |
| current/yesterday | same number of installments, same dates | PASS |  |
| current/yesterday | reference findable on the loan | PASS |  |
| current/yesterday | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| current/yesterday | every new transaction carries a GL entry | PASS | [] |
| current/yesterday | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| current/yesterday | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 54.38, twin 44.05 |
| current/yesterday | quoted payoff closes the loan (NLS, both twins) | NOTE | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| billed/yesterday | NLS accepts the block | PASS |  |
| billed/yesterday | only ALLOWED fields differ from the twin | PASS | [] |
| billed/yesterday | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/yesterday | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/yesterday | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/yesterday | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/yesterday | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| billed/yesterday | Total_Payments_Made same as the twin | PASS | twin 0, treated 0 |
| billed/yesterday | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| billed/yesterday | Curr_Maturity_Date same as the twin | PASS | twin 2027-09-20T00:00:00, treated 2027-09-20T00:00:00 |
| billed/yesterday | principal +X | PASS |  |
| billed/yesterday | Addonint_Total +C and Addonint_Remaining +C | PASS | C=63.12 |
| billed/yesterday | unbilled installments collect old + X + C | PASS | 10980.36 vs 10980.36 |
| billed/yesterday | every unbilled installment is the new amount, the last within k cents | PASS | [1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04] |
| billed/yesterday | same number of installments, same dates | PASS |  |
| billed/yesterday | reference findable on the loan | PASS |  |
| billed/yesterday | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| billed/yesterday | every new transaction carries a GL entry | PASS | [] |
| billed/yesterday | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| billed/yesterday | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 0.0, twin 0.0 |
| billed/yesterday | quoted payoff closes the loan (NLS, both twins) | PASS | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| delinquent/yesterday | NLS accepts the block | PASS |  |
| delinquent/yesterday | only ALLOWED fields differ from the twin | PASS | [] |
| delinquent/yesterday | Total_Past_Due_Balance same as the twin | PASS | twin 2145.04, treated 2145.04 |
| delinquent/yesterday | Current_Late_Charge_Balance same as the twin | PASS | twin 52.32, treated 52.32 |
| delinquent/yesterday | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| delinquent/yesterday | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| delinquent/yesterday | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| delinquent/yesterday | Total_Payments_Made same as the twin | PASS | twin 0, treated 0 |
| delinquent/yesterday | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| delinquent/yesterday | Curr_Maturity_Date same as the twin | PASS | twin 2027-08-01T00:00:00, treated 2027-08-01T00:00:00 |
| delinquent/yesterday | principal +X | PASS |  |
| delinquent/yesterday | Addonint_Total +C and Addonint_Remaining +C | PASS | C=56.72 |
| delinquent/yesterday | unbilled installments collect old + X + C | PASS | 9927.6 vs 9927.6 |
| delinquent/yesterday | every unbilled installment is the new amount, the last within k cents | PASS | [1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95] |
| delinquent/yesterday | same number of installments, same dates | PASS |  |
| delinquent/yesterday | reference findable on the loan | PASS |  |
| delinquent/yesterday | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| delinquent/yesterday | every new transaction carries a GL entry | PASS | [] |
| delinquent/yesterday | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| delinquent/yesterday | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 47.4, twin 39.15 |
| delinquent/yesterday | quoted payoff closes the loan (NLS, both twins) | NOTE | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| billed/before-bill | NLS accepts the block | PASS |  |
| billed/before-bill | only ALLOWED fields differ from the twin | PASS | [] |
| billed/before-bill | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/before-bill | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/before-bill | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/before-bill | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/before-bill | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| billed/before-bill | Total_Payments_Made same as the twin | PASS | twin 0, treated 0 |
| billed/before-bill | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| billed/before-bill | Curr_Maturity_Date same as the twin | PASS | twin 2027-09-20T00:00:00, treated 2027-09-20T00:00:00 |
| billed/before-bill | principal +X | PASS |  |
| billed/before-bill | Addonint_Total +C and Addonint_Remaining +C | PASS | C=63.12 |
| billed/before-bill | unbilled installments collect old + X + C | PASS | 10980.36 vs 10980.36 |
| billed/before-bill | every unbilled installment is the new amount, the last within k cents | PASS | [1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04] |
| billed/before-bill | same number of installments, same dates | PASS |  |
| billed/before-bill | reference findable on the loan | PASS |  |
| billed/before-bill | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| billed/before-bill | every new transaction carries a GL entry | PASS | [] |
| billed/before-bill | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| billed/before-bill | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 0.0, twin 0.0 |
| billed/before-bill | quoted payoff closes the loan (NLS, both twins) | PASS | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| current/before-payment | NLS accepts the block | PASS |  |
| current/before-payment | only ALLOWED fields differ from the twin | PASS | [] |
| current/before-payment | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| current/before-payment | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| current/before-payment | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| current/before-payment | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| current/before-payment | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| current/before-payment | Total_Payments_Made same as the twin | PASS | twin 1, treated 1 |
| current/before-payment | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| current/before-payment | Curr_Maturity_Date same as the twin | PASS | twin 2027-09-01T00:00:00, treated 2027-09-01T00:00:00 |
| current/before-payment | principal +X | PASS |  |
| current/before-payment | Addonint_Total +C and Addonint_Remaining +C | PASS | C=63.12 |
| current/before-payment | unbilled installments collect old + X + C | PASS | 10980.36 vs 10980.36 |
| current/before-payment | every unbilled installment is the new amount, the last within k cents | PASS | [1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04] |
| current/before-payment | same number of installments, same dates | PASS |  |
| current/before-payment | reference findable on the loan | PASS |  |
| current/before-payment | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| current/before-payment | every new transaction carries a GL entry | PASS | [] |
| current/before-payment | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| current/before-payment | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 54.38, twin 44.05 |
| current/before-payment | quoted payoff closes the loan (NLS, both twins) | NOTE | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| prepaid/before-payment | NLS accepts the block | PASS |  |
| prepaid/before-payment | only ALLOWED fields differ from the twin | PASS | [] |
| prepaid/before-payment | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| prepaid/before-payment | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| prepaid/before-payment | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| prepaid/before-payment | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| prepaid/before-payment | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| prepaid/before-payment | Total_Payments_Made same as the twin | PASS | twin 2, treated 2 |
| prepaid/before-payment | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| prepaid/before-payment | Curr_Maturity_Date same as the twin | PASS | twin 2027-09-01T00:00:00, treated 2027-09-01T00:00:00 |
| prepaid/before-payment | principal +X | PASS |  |
| prepaid/before-payment | Addonint_Total +C and Addonint_Remaining +C | PASS | C=56.72 |
| prepaid/before-payment | unbilled installments collect old + X + C | PASS | 9927.6 vs 9927.6 |
| prepaid/before-payment | every unbilled installment is the new amount, the last within k cents | PASS | [1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95, 1240.95] |
| prepaid/before-payment | same number of installments, same dates | PASS |  |
| prepaid/before-payment | reference findable on the loan | PASS |  |
| prepaid/before-payment | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| prepaid/before-payment | every new transaction carries a GL entry | PASS | [] |
| prepaid/before-payment | no new rows in payment history (the borrower portal reads it) | PASS | [] |
| prepaid/before-payment | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 44.05, twin 44.05 |
| prepaid/before-payment | quoted payoff closes the loan (NLS, both twins) | NOTE | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| billed/late-payment | NLS accepts the block | PASS |  |
| billed/late-payment | only ALLOWED fields differ from the twin | PASS | [] |
| billed/late-payment | Total_Past_Due_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/late-payment | Current_Late_Charge_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/late-payment | Current_Suspense same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/late-payment | Current_Fees_Balance same as the twin | PASS | twin 0.0, treated 0.0 |
| billed/late-payment | Current_Interest_Rate same as the twin | PASS | twin 9.99, treated 9.99 |
| billed/late-payment | Total_Payments_Made same as the twin | PASS | twin 1, treated 1 |
| billed/late-payment | Total_Payments same as the twin | PASS | twin 10, treated 10 |
| billed/late-payment | Curr_Maturity_Date same as the twin | PASS | twin 2027-09-20T00:00:00, treated 2027-09-20T00:00:00 |
| billed/late-payment | principal +X | PASS |  |
| billed/late-payment | Addonint_Total +C and Addonint_Remaining +C | PASS | C=63.12 |
| billed/late-payment | unbilled installments collect old + X + C | PASS | 10980.36 vs 10980.36 |
| billed/late-payment | every unbilled installment is the new amount, the last within k cents | PASS | [1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04, 1220.04] |
| billed/late-payment | same number of installments, same dates | PASS |  |
| billed/late-payment | reference findable on the loan | PASS |  |
| billed/late-payment | TC 100 books DR 1200 / CR 1022 and TC 110 DR 1250 / CR 2120 | PASS |  |
| billed/late-payment | every new transaction carries a GL entry | FAIL | [(214, 'NONE', 'NONE'), (10, 'NONE', 'NONE')] |
| billed/late-payment | no new rows in payment history (the borrower portal reads it) | FAIL | [{'code': 0, 'desc': 'PAYMENT', 'amt': 1046.36, 'date': '2026-12-13', 'ref': 'NL-AME12141634-BITD4-late'}, {'code': 202, 'desc': 'Interest Payment', 'amt': 84.29, 'date': '2026-12-13', 'ref': 'NL-AME12141634-BITD4-late'}, {'code': 200, 'desc': 'Principal Payment', 'amt': 962.07, 'date': '2026-12-13' |
| billed/late-payment | quoted payoff ends the treated loan the way it ends the twin | PASS | principal left: treated 0.0, twin 0.0 |
| billed/late-payment | quoted payoff closes the loan (NLS, both twins) | PASS | the twin stays open too: NLS payoff behaviour (TD-0032), not the block |
| all | a block with one bad attribute is refused and posts nothing | PASS | [] |
| all | NLS refuses the same block twice | FAIL | NLS accepted it twice: the code must look for its references before posting |
| all | NLS refuses: zero principal | NOTE | accepted: the code must refuse it (listed as a guard) |
| all | NLS refuses: negative principal | PASS | API error 400: {'status': {'code': 400, 'message': 'Validation Error', 'executionTime': 186}, 'errors': [{'path': 'Body', 'code': 100, 'message': 'ADVANCEPRINCI |
| all | NLS refuses: negative interest | PASS | API error 400: {'status': {'code': 400, 'message': 'Validation Error', 'executionTime': 247}, 'errors': [{'path': 'Body', 'code': 100, 'message': 'TRANSACTIONCO |
| all | NLS refuses: installment "abc" | NOTE | accepted: the code must refuse it (listed as a guard) |
| all | NLS refuses: installment 0 | NOTE | accepted: the code must refuse it (listed as a guard) |
| all | NLS refuses: effective date in the future | PASS | API error 400: {'status': {'code': 400, 'message': 'Validation Error', 'executionTime': 796}, 'errors': [{'path': 'Body', 'code': 100, 'message': 'TRANSACTIONCO |
| all | NLS refuses: effective date before origination | PASS | API error 400: {'status': {'code': 400, 'message': 'Validation Error', 'executionTime': 968}, 'errors': [{'path': 'Body', 'code': 100, 'message': 'ADVANCEPRINCI |
| all | NLS refuses: unknown loan number | PASS | API error 400: {'status': {'code': 400, 'message': 'Validation Error', 'executionTime': 794}, 'errors': [{'path': 'Body', 'code': 100, 'message': 'ADVANCEPRINCI |

**Undo is partial:** NLS has no reversal for TC 100 or TC 110 (101/111 cannot be posted; no REVERSE* element). TC 220 + TC 308 + the old installment restore principal, unearned interest, payoff and what the schedule collects, but Addonint_Total stays raised (so NLS earns the interest in a different pattern) and the TC 220 shows in payment history as a PAYMENT. A wrong posting is corrected this way and then by Nortridge; so the code must make a wrong posting impossible (guards) rather than rely on undo.

## Guards the code must enforce (NLS does not)

- Search the loan's transactions for the block's references (Payment_Method_Reference) before posting; NLS posts a repeat.
- Refuse before posting: zero principal.
- Refuse before posting: installment "abc".
- Refuse before posting: installment 0.

## Watch list: re-check after each date with `python3 watch.py AME12141634-watch.json`

- NL-AME12141634-CUT: after 2026-12-22, NLS should bill 1220.04
- NL-AME12141634-BIT: after 2027-01-10, NLS should bill 1220.04
- NL-AME12141634-DQT: after 2026-12-22, NLS should bill 1240.95
- NL-AME12141634-LAT: after 2026-12-22, NLS should bill 6575.01
- NL-AME12141634-PPT: after 2027-01-22, NLS should bill 1240.95
- NL-AME12141634-FIT: after 2027-01-04, NLS should bill 1203.31
- NL-AME12141634-CUTD1: after 2026-12-22, NLS should bill 1220.04
- NL-AME12141634-BITD1: after 2027-01-10, NLS should bill 1220.04
- NL-AME12141634-DQTD1: after 2026-12-22, NLS should bill 1240.95
- NL-AME12141634-BITD2: after 2027-01-10, NLS should bill 1220.04
- NL-AME12141634-CUTD3: after 2026-12-22, NLS should bill 1220.04
- NL-AME12141634-PPTD3: after 2027-01-22, NLS should bill 1240.95
- NL-AME12141634-BITD4: after 2027-01-10, NLS should bill 1220.04
