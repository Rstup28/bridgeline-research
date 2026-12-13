/**
 * PFA legal copy — the words the generator prints.
 *
 * Transcribed from counsel's **Premium Finance Agreement_2026.08.03** template
 * (`test-fixtures/pfa-template-2026-08-03/`, where the .docx is authoritative). Held apart from
 * `ipfa-pdf.service.ts` so the legal prose can be read and diffed on its own, without pdf-lib
 * coordinate math interleaved. Layout stays in the service; this file holds copy only.
 *
 * BRI-289 task 1 — see docs/plans/2026-08-23-pfa-template-refresh.md. **19 clauses**, down from the
 * pre-refresh 20: `APPLICATION OF FUNDS` deleted outright, `PREPAYMENT` moved into the page-1 box
 * only, `AMENDMENT` renamed to `ADDITIONAL PREMIUM`, and `INSUFFICIENT FUNDS (NSF) CHARGES` added
 * at #9. Nine changes alter legal meaning — they are enumerated in the plan's §5 for counsel.
 *
 * CLAUSE 11 IS THE ONE DYNAMIC CLAUSE. Counsel replaces its compensation sentence with four
 * BRACKETED (conditionally included) clauses A-D, assembled per deal — BRI-289 task 2. The clause
 * text lives in `COMPENSATION_CLAUSES` below; which of them prints is decided by
 * `assembleCompensationDisclosure` (../compensation-disclosure.ts) and appended to
 * `CLAUSE_11_LEAD_IN` when the PDF is generated. The `clauses` array below therefore holds only the
 * lead-in for clause 11 — everything in that array is identical on every PFA.
 * **Never render counsel's bracket characters or an unfilled placeholder onto a signed contract.**
 *
 * WHAT IS IN SCOPE HERE (page 1 prose + clauses + representations):
 *   page1.securityDisclosure / lateChargesDisclosure / prepaymentDisclosure
 *                          - the three disclosure sentences in the page-1 box
 *   page1.appendixANotice  - the Schedule-of-Policies pointer
 *   page1.directiveParagraph
 *                          - the INSURED's directive to pay premiums ("Subject to collection of the
 *                            down payment...")
 *   page1.noticeBox        - the four-part borrower NOTICE (A-D)
 *   page1.agentNotice      - the Agent/Broker representations pointer
 *   clauses                - the 19 numbered legal clauses, rendered in array order
 *   representations        - the page-6 Agent/Broker Representations paragraph, items (1)-(15)
 *
 * WHAT DELIBERATELY STAYS INLINE IN THE SERVICE (labels and fixed identifiers, not prose - each is
 * bound to layout arithmetic: width measurement, column headers, row geometry). This list is the
 * reconciliation checklist for a template refresh, so it must stay exhaustive:
 *   - the bold box labels 'Security: ', 'Late Charges: ', 'Prepayment: ' (their measured widths
 *     set the wrap origin of the disclosure sentences above)
 *   - the A/B/C row labels and descriptions in drawABCSection. **Counsel's template words these
 *     differently** ('TOTAL PREMIUMS, TAXES, AND FEES' / 'DOWNPAYMENT' /
 *     'PRINCIPAL BALANCE(A MINUS B)') - left as-is pending a decision, plan §5
 *   - the TILA box titles and descriptions, and the payment-schedule column headers, including
 *     the 'YOUR PAYMENT SCHEDULE WILL BE' box title
 *   - the LENDER letterhead block in drawPage1: 'Bridgeline Premium Finance', the street address,
 *     the mailing PO box, the phone number and the processing email address
 *   - page/section titles ('PREMIUM FINANCE AGREEMENT', 'AGENT/BROKER REPRESENTATIONS',
 *     'SIGNATURES', 'Appendix A - Schedule of Policies'), signature-line captions, and the
 *     Appendix A table headers
 *

 * PAGE REFERENCES DEVIATE FROM COUNSEL, DELIBERATELY. Counsel's copy cites "pages 3, 4, and 5"
 * for the provisions and "page 6" for the representations, which assumed three clause pages. The
 * clauses are now packed onto as few pages as they fit (`computeClausePageRanges`) to remove the
 * large blank areas three pages left behind, so they occupy pages 3-4 and the representations fall
 * on page 5. The two sentences below say so. A contract that cites pages not holding what it claims
 * is worse than one that deviates from a draft, and the rendered-PDF tests assert these numerals
 * against the actual pagination — change the layout and they fail until the prose is corrected.
 * Page references are literal numerals, not computed at render time — and TWO OF THEM DEVIATE FROM
 * COUNSEL (see the paragraph above): the copy says "pages 3 and 4" and "page 5" where counsel wrote
 * "pages 3, 4, and 5" and "page 6", because the clauses now pack onto two pages. Do not "restore"
 * counsel's numerals without also changing the pagination — the contract would then cite pages
 * that do not hold what it claims. `pfa-rendered-pdf.test.ts` asserts these numerals against the
 * real pagination, so that mistake fails loudly rather than shipping.
 * Counsel's text drops every `paragraph N` cross-reference the pre-refresh copy carried (one of
 * which was already wrong in production); do not reintroduce one.
 */

export interface LegalClause {
  title: string
  content: string
}

/**
 * Clause 11's opening, verbatim from counsel. Ends at the first bracketed compensation clause.
 */
export const CLAUSE_11_LEAD_IN =
  'INSURED agrees that the insurance agent or broker soliciting the policies or through whom the policies were issued is not the agent of LENDER; and the agent or broker named on the front of this Agreement is neither authorized by LENDER to receive installment payments under this Agreement nor to make representations, orally or in writing, to the INSURED on LENDER\'S behalf (except to the extent expressly required by applicable law).'

/**
 * The four conditional compensation clauses from counsel's clause 11, verbatim (BRI-289 task 2).
 *
 * Counsel brackets each one to mean "included when it applies". Which prints is decided per deal by
 * `assembleCompensationDisclosure` from the PRD's truth table; at most one agency clause (A|C) and
 * one wholesaler clause (B|D) ever appear, and they print in template order A-B-C-D.
 *
 * C and D hold counsel's `[__]%` placeholder as `{pct}`. That is deliberate: no bracket character
 * exists anywhere in this file, so counsel-style placeholder text cannot leak onto a signed contract
 * through a missed substitution. The figure is that party's own dollar compensation over the amount
 * financed, to 2 decimals — never the `agency_spread` RATE (see the PRD; a rate-based version of
 * this disclosure shipped once and was withdrawn as a wrong legal reading).
 */
export const COMPENSATION_CLAUSES = {
  /** Agency, existence only — fires when 0 < agency$ / financed < 2%. */
  A: 'LENDER will compensate your Agent/Broker for assisting in arranging the financing of your insurance premiums.',
  /** Wholesaler, existence only — wholesaler channel and 0 < wholesaler$ / financed < 2%. */
  B: 'LENDER will compensate the wholesale broker through which your coverage was placed for assisting in arranging the financing of your insurance premiums.',
  /** Agency, with the figure — fires when agency$ / financed >= 2%. */
  C: 'Your Agent/Broker will receive compensation from LENDER equal to {pct}% of the amount financed for assisting in arranging the financing of your insurance premiums.',
  /** Wholesaler, with the figure — wholesaler channel and wholesaler$ / financed >= 2%. */
  D: 'The wholesale broker through which your coverage was placed will receive compensation from LENDER equal to {pct}% of the amount financed for assisting in arranging the financing of your insurance premiums.',
} as const

const PAGE_1_COPY = {
  securityDisclosure: 'You are giving a security interest in the unearned premiums refunds due and other amounts under the policies. See page 3 for more detail.',
  lateChargesDisclosure: 'A late charge will be imposed on any installment in default 10 days or more. This late charge will be 5.00% of the installment due or the maximum amount permitted by law.',
  prepaymentDisclosure: 'If you pay your account off early, you may be entitled to a refund of a portion of the finance charge. INSURED shall have the right to prepayment without penalty, and upon prepayment shall be entitled to a refund of the unearned finance charge computed in accordance with applicable law. No refund of less than $5.00, or the minimum amount permitted by law, shall be made.',
  appendixANotice: 'See Schedule of Policies in Appendix A',
  directiveParagraph: 'Subject to collection of the down payment (whether by LENDER or by the Agent/Broker on the INSURED\'S behalf and its remittance as required), the undersigned INSURED directs BRIDGELINE PREMIUM FINANCE (herein, "LENDER") to pay the premiums on the policies described in the Schedule of Policies in Appendix A. In consideration of such premium payments, and subject to the provisions set forth herein, the INSURED promises to pay LENDER, as directed by LENDER, the amount stated as Total of Payments in accordance with the Payment Schedule, in each case as shown in the above Loan Disclosure, and any other amounts permitted under this Agreement. The named INSURED(s), on a joint and several basis if more than one, hereby agree to the foregoing and the following provisions set forth on pages 3 and 4 of this Agreement:',
  noticeBox: 'NOTICE: A. Do not sign this agreement before you read it or if it contains any blank space. B. You are entitled to a completely filled in copy of this Agreement. C. Under the law, you have the right to pay in advance the full amount due and under certain conditions to obtain a partial refund of the finance charge. D. Keep your copy of this Agreement to protect your legal rights.',
  agentNotice: 'The undersigned Agent/Broker hereby warrants and agrees to Agent/Broker\'s Representations set forth on page 5',
}

const CLAUSES: LegalClause[] = [
  {
    title: 'SECURITY',
    content: 'To secure payment of all amounts due under this Agreement, INSURED assigns LENDER a security interest in all right, title and interest to the scheduled policies, including (but only to the extent permitted by applicable law): (a) all money that is or may be due INSURED because of a loss under any such policy that reduces the unearned premiums (subject to the interest of any applicable mortgagee or loss payee), (b) any unearned premium under each such policy, (c) any credits generated by the policies, (d) dividends which may become due INSURED in connection with any such policy and (e) interests arising under a state guaranty fund.',
  },
  {
    title: 'POWER OF ATTORNEY',
    content: 'INSURED irrevocably appoints LENDER as INSURED\'S attorney-in-fact, coupled with an interest, with full power of substitution and full authority upon default to cancel all policies above identified, receive all sums assigned to LENDER or in which it has granted LENDER a security interest and to execute and deliver on behalf of the INSURED documents, instruments, forms and notices relating to the listed insurance policies in furtherance of this Agreement.',
  },
  {
    title: 'EFFECTIVE DATES',
    content: 'This Agreement shall be effective when written acceptance is sent to the INSURED by LENDER. The finance charge begins to accrue from the earliest policy effective date and shall continue to accrue until the balance due LENDER is paid in full (including post-judgment) or until such other date as required by law, notwithstanding any cancellation of coverage. Notwithstanding the foregoing, where the Agent/Broker (rather than LENDER) collected the down payment from the INSURED, LENDER\'S acceptance of this Agreement is given in reliance on the Agent/Broker\'s and INSURED\'S representations regarding collection of the down payment, and LENDER may rescind or void its acceptance, and decline or reverse any disbursement, if such representations prove untrue. Where applicable law requires LENDER to disburse within a specified period following acceptance of this Agreement, LENDER will disburse within the period so required.',
  },
  {
    title: 'ADDITIONAL PREMIUM',
    content: 'Should additional premium become due as a result of changes in INSURED\'S policy (or policies) or adjustments of the rates classifications during the term of this Agreement, INSURED, or Agent/Broker with INSURED\'s express authorization, may request that LENDER pay the additional premium. If LENDER agrees, LENDER shall amend this Agreement accordingly to incorporate the payment of additional premium and any additional finance charge on the additional advanced amount. Such additions shall be accomplished by LENDER furnishing INSURED and INSURED\'S Agent/Broker with a written Memorandum of Agreement prior to the 1st scheduled payment date of the amended transaction. INSURED agrees to pay the additional amounts and acknowledges that LENDER maintains its security interest in the policies with full authority to cancel the policies and receive all amounts assigned by INSURED to LENDER in this Agreement.',
  },
  {
    title: 'DEFAULT AND DELINQUENT PAYMENTS',
    content: 'Any of the following shall constitute a default by the INSURED: (a) a payment is not made when it is due, (b) a proceeding in bankruptcy, receivership, insolvency or similar proceeding is instituted by or against INSURED, or (c) INSURED fails to keep any promise the INSURED makes in this Agreement; provided, however, that, to the extent required by applicable law, INSURED may be held to be in default only upon the occurrence of an event described in clause (a) above. The acceptance by LENDER of one or more late payments from the INSURED shall not estop LENDER or be a waiver of the rights of LENDER to exercise all of its rights hereunder or under applicable law in the event of any subsequent late payment.',
  },
  {
    title: 'CANCELLATION',
    content: 'LENDER may cancel the scheduled policies after providing at least 10 days\' notice of its intent to cancel if the INSURED does not pay any installment according to the terms of this Agreement and the unpaid balance due to LENDER shall be immediately due and payable by the INSURED. LENDER at its option may enforce payment of this debt without recourse to the security given to LENDER.',
  },
  {
    title: 'CANCELLATION CHARGES',
    content: 'If cancellation occurs, the INSURED agrees to pay a finance charge on the outstanding indebtedness at a rate not to exceed the maximum rate permitted by applicable law in effect on the date of cancellation until the outstanding indebtedness is paid in full or until such other date as required by law.',
  },
  {
    title: 'MONEY RECEIVED AFTER CANCELLATION',
    content: 'Any payments made to LENDER after LENDER\'S Notice of Cancellation of the insurance policy(ies) has been mailed may be credited to the INSURED\'S account without any obligation on the part of LENDER to request reinstatement of any policy. Any money LENDER receives from an insurance company shall be credited to the balance due LENDER with any surplus refunded to whomever is entitled to the money subject to applicable law. In the event that LENDER does request a reinstatement of the policy(ies) on behalf of the INSURED, such a request does not guarantee that coverage under the policy(ies) will be reinstated or continued. Only the insurance company has authority to reinstate the policy(ies). The INSURED agrees that LENDER has no liability to the INSURED if the policy(ies) is not reinstated and LENDER may charge a reinstatement fee where permitted up to the maximum amount allowed by law.',
  },
  {
    title: 'INSUFFICIENT FUNDS (NSF) CHARGES',
    content: 'If INSURED\'S check or electronic funding is dishonored for any reason, INSURED agrees to pay to LENDER a fee of $30 or the maximum amount permitted by law, whichever is less.',
  },
  {
    title: 'ASSIGNMENT',
    content: 'The INSURED agrees not to assign this Agreement or any policy listed hereon or any interest therein (except for the interest of mortgagees or loss payees), without the written consent of LENDER, and that LENDER may sell, transfer and assign its rights hereunder or under any policy without the consent of the INSURED, and that all agreements made by the INSURED hereunder and all rights and benefits conferred upon LENDER shall inure to the benefit of LENDER\'S successors and assigns (and any assignees thereof).',
  },
  {
    title: 'INSURANCE AGENT OR BROKER',
    // Lead-in only: the per-deal compensation disclosure is appended at generation time by
    // resolveClauses in ipfa-pdf.service.ts. Keeping this array static is what lets the copy suite
    // compare it against counsel’s fixture at all.
    content: CLAUSE_11_LEAD_IN,
  },
  {
    title: 'FINANCING NOT A CONDITION',
    content: 'INSURED acknowledges that a premium finance agreement is not required for the purchase of insurance.',
  },
  {
    title: 'COLLECTION COSTS',
    content: 'INSURED agrees to pay attorney fees and other collection costs to LENDER to the extent permitted by law if this Agreement is referred to an attorney or collection agency who is not a salaried employee of LENDER, to collect any money INSURED owes under this Agreement.',
  },
  {
    title: 'LIMITATION OF LIABILITY; DAMAGES WAIVER; INDEMNITY',
    content: 'In no event shall LENDER be liable for indirect, incidental, consequential, special, exemplary, or punitive damages. Except in the event of LENDER\'s gross negligence or willful misconduct, INSURED shall indemnify and hold LENDER harmless from losses, claims, damages, and expenses (including reasonable attorneys\' fees) arising out of INSURED\'s breach of this Agreement or any misstatement by INSURED. LENDER\'S liability to the INSURED for breach of this Agreement or the wrongful exercise of its powers shall be limited to the amount of the principal balance outstanding, except in the event of LENDER\'S gross negligence or willful misconduct. LENDER is a lender only and not an insurer.',
  },
  {
    title: 'CLASSIFICATION AND FORMATION OF AGREEMENT',
    content: 'This Agreement is and will be a general intangible and not an instrument (as those terms are used in the Uniform Commercial Code) for all purposes. Any electronic signature or electronic record may be used in the formation of this Agreement, and the signatures of the INSURED and agent and the record of this Agreement may be in electronic form (as those terms are used in the Uniform Electronic Transactions Act). A photocopy, a facsimile or other paper or electronic record of this Agreement shall have the same legal effect as a manually signed copy.',
  },
  {
    title: 'REPRESENTATIONS AND WARRANTIES',
    content: 'The INSURED represents and warrants that (a) the INSURED is not insolvent or presently the subject of any insolvency proceeding (or if the INSURED is a debtor of bankruptcy, the bankruptcy court has authorized this transaction), (b) if the INSURED is not an individual, that the signatory is authorized to sign this Agreement on behalf of the INSURED, (c) all parties responsible for payment of the premium are named and have signed this Agreement, (d) there is no term or provision in any of the scheduled policies that would require LENDER to notify or get the consent of any third party to effect cancellation of any such policy, and (e) any funds financed by LENDER to INSURED under this Agreement shall be used solely for commercial purposes and are not intended for personal, family or household purposes. Additionally, to the extent the down payment shown in Box B is collected by the Agent/Broker rather than by LENDER, INSURED further represents and covenants that (f) INSURED has paid, or shall pay, that down payment to the Agent/Broker in immediately available funds; and (g) INSURED acknowledges that LENDER\'S payment of the premiums and disbursement of the amount financed are contingent upon collection and remittance of that down payment.',
  },
  {
    title: 'CREDIT/OFAC AND INFORMATION RIGHTS',
    content: 'INSURED authorizes LENDER to obtain credit reports and make inquiries it deems necessary to evaluate, administer, and enforce this Agreement; to share information with insurers, general agents, servicers, assignees, and participants; and represents that it is not a sanctioned person or subject to trade restrictions.',
  },
  {
    title: 'ENTIRE DOCUMENT / GOVERNING LAW; VENUE; JURY-TRIAL WAIVER',
    content: 'This document is the entire Agreement between LENDER and the INSURED and can only be changed in writing and signed by both parties except that the INSURED authorizes LENDER to insert or correct on this Agreement, if omitted or incorrect, the insurer\'s name and the policy number(s). LENDER is also authorized to correct patent errors and omissions in this Agreement. This Agreement is governed by the laws of the state in which the INSURED is located, as shown by the INSURED\'s address set forth in this Agreement, without regard to conflicts of law principles. The parties submit to the exclusive jurisdiction and venue of state or federal courts located in Harris County, Texas. TO THE FULLEST EXTENT PERMITTED BY LAW, EACH PARTY WAIVES ANY RIGHT TO A TRIAL BY JURY AND TO PARTICIPATE IN A CLASS ACTION. In the event that any provision of this Agreement is found to be illegal or unenforceable, it shall be deemed severed from the remaining provisions, which shall remain in full force and effect.',
  },
  {
    title: 'AUTHORIZATION',
    content: 'The insurance company(ies) and their agents, any intermediaries and the agent / broker named in this Agreement and their successors and assigns are hereby authorized and directed by INSURED to provide LENDER with full and complete information regarding all financed insurance policy(ies), including without limitation the status and calculation of unearned premiums, and LENDER is authorized and directed to provide such parties with full and complete information and documentation regarding the financing of such insurance policy(ies), including a copy of this Agreement and any related notices.',
  },
]

const REPRESENTATIONS = 'The Agent/Broker executing this Agreement represents, warrants and agrees: (1) the INSURED has received a copy of this Agreement; if the Agent/Broker has signed this Agreement on the INSURED\'S behalf, the INSURED has expressly authorized the Agent/Broker to sign this Agreement on its behalf or, if the INSURED has signed, to the best of the undersigned\'s knowledge and belief such signature is genuine, (2) the policies are in full force and effect and the information in the Schedule of Policies including the premium amounts is correct, (3) the policies can be cancelled by the INSURED or LENDER (or its successors and assigns) on 10 days\' notice, or as otherwise required by law, and the unearned premiums will be computed on the standard short rate or pro rata table, (4) none of the financed policies are subject to audit, reporting, minimum earned premiums, or retrospective rating provisions, unless disclosed in this Agreement; the deposit or provisional premiums are not less than anticipated to be earned for the full term of the financed policies, (5) there are no bankruptcy, receivership, or insolvency proceedings affecting the INSURED, (6) to hold LENDER, its successors and assigns harmless against any loss or expense (including attorney fees) resulting from these representations or from errors, omissions or inaccuracies of Agent/Broker in preparing this Agreement, (7) to pay the down payment and any funding amounts received from LENDER under this Agreement to the insurance company, general agent, or other intermediary designated by or at the direction of the carrier (including a wholesaler or managing general agent) (less any commissions where applicable), (8) to hold in trust for LENDER or its assigns any payments made or credited to the INSURED through or to Agent/Broker directly or indirectly, actually or constructively by the insurance companies and to pay the monies, as well as the unearned commissions, to LENDER or its assigns within 10 business days of receipt (via a payment method designated by LENDER) to satisfy the outstanding indebtedness of the INSURED, (9) all material information concerning the INSURED and the financed policies necessary for LENDER to cancel such policies and receive the unearned premium has been disclosed to LENDER, (10) no term or provision of any financed policy requires LENDER to notify or get the consent of any third party to effect cancellation of such policy, (11) it maintains errors and omissions coverage in commercially reasonable amounts; (12) it will reasonably cooperate with LENDER to effect cancellation and the prompt return of unearned premiums; (13) if executing this Agreement on behalf of INSURED, the Agent/Broker holds valid, enforceable, and unrevoked written authorization from INSURED (including, without limitation, a power of attorney, agency agreement, broker of record letter, or other documented grant of authority) authorizing such execution; (14) any funds financed by LENDER to INSURED under this Agreement shall be used solely for commercial purposes and are not intended for personal, family or household purposes; and (15) it has complied and will comply with all applicable producer-compensation, anti-rebating, and disclosure laws with respect to any compensation the Agent/Broker receives from LENDER in connection with this Agreement, and the Agent/Broker adopts as its own the compensation disclosure set forth in this Agreement and agrees that such disclosure satisfies its disclosure obligations with respect to that compensation; and (16) these obligations survive termination of this Agreement. To the extent the Agent/Broker collected the down payment shown in Box B from the INSURED, the Agent/Broker further represents, warrants and agrees that: (i) that down payment has been collected and received from the INSURED in immediately available funds prior to the Agent/Broker\'s execution of this Agreement; (ii) collection of the down payment from the INSURED is a condition on which LENDER relies in accepting this Agreement, and LENDER may rescind or void its acceptance, and decline or reverse any disbursement, if this representation proves untrue; and (iii) LENDER\'S acceptance is further contingent upon the timely remittance of the down payment and any amounts financed by LENDER to the insurance company, general agent, or other intermediary designated by or at the direction of the carrier (including a wholesaler or managing general agent) by the date required to keep each financed policy in force.'

export const PFA_TEMPLATE = {
  page1: PAGE_1_COPY,
  clauses: CLAUSES,
  representations: REPRESENTATIONS,
}
