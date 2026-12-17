# OFAC screening scope for Bridgeline premium finance loans

Research memo, 2026-12-17. Internal; not legal advice. Prepared to inform the sanctions-screening milestones in the flow design (ipf-portal `docs/plans/2026-12-15-operating-model.md`, M78a to M78e, M69, M80).

Labels used throughout:
- **[LAW]** primary law: statute or regulation text.
- **[OFAC]** OFAC guidance: FAQs, the Framework, enforcement releases. Not binding law, but it is how OFAC says it will enforce.
- **[EXAM]** bank examiner guidance (FFIEC). Binds banks, not Bridgeline.
- **[PRACTICE]** industry or market practice.
- **[INTERNAL]** what our own repos say today.

---

## 1. Short answer

Bridgeline must screen the **insured (borrower)**, not only the parties it pays. OFAC's blocking rules do not depend on cash reaching a person. They prohibit any dealing in a blocked person's "property and interests in property", and that phrase expressly includes contracts, debts, obligations, insurance policies and services. They also prohibit providing funds, goods or **services** "to or for the benefit of" a blocked person, and receiving funds from one [LAW]. Extending credit to a blocked insured and paying its premium on its behalf benefits that insured. So does holding its policy rights as collateral and collecting its installments. Each step is a prohibited dealing, and liability is strict [LAW, OFAC]. OFAC's own enforcement record includes an insurer penalised for doing exactly the borrower-side half of this: collecting premium payments from a blocked policyholder ([PURE, 2023](https://ofac.treasury.gov/media/932486/download)) [OFAC].

The parties Bridgeline pays also need screening before each payout: the retail agency, and any wholesaler, MGA or billing company. Paying a blocked person is the most direct violation there is. Three groups are a risk-based call rather than a bright line:
- carriers;
- the agency's individual agents;
- the insured's beneficial owners, which matter because of OFAC's 50 percent rule.

Bridgeline is not a BSA "financial institution" under FinCEN's rules today, so there is no BSA/AML program duty. OFAC applies regardless.

---

## 2. Reasoning and sources

### 2.1 What OFAC prohibits [LAW]

The Ukraine-/Russia-related regulations at 31 CFR Part 589 are the example used here. The other list-based programs, such as Part 510 (North Korea), Part 594 (SDGT) and Part 587 (Russia, E.O. 14024), use materially the same structure. Sources: eCFR, as fetched through the eCFR API on 2026-12-17, [Part 589](https://www.ecfr.gov/current/title-31/subtitle-B/chapter-V/part-589) and [Part 501](https://www.ecfr.gov/current/title-31/subtitle-B/chapter-V/part-501).

- **Blocking.** [§ 589.201(a)](https://www.ecfr.gov/current/title-31/section-589.201): the property and interests in property of a listed person that are "or come within the possession or control of any U.S. person … are blocked and may not be transferred, paid, exported, withdrawn, or otherwise dealt in."
- **Funds, goods or services, in either direction.** § 589.201(b) says the prohibition includes:
  - "(1) The making of any contribution or provision of funds, goods, or services by, to, or for the benefit of any person whose property and interests in property are blocked"; and
  - "(2) The receipt of any contribution or provision of funds, goods, or services from" such a person.
- **Services.** [§ 589.405(b)](https://www.ecfr.gov/current/title-31/section-589.405): the prohibitions apply to services performed by U.S. persons "on behalf of or for the benefit of" a blocked person, or "with respect to property interests of" a blocked person. Paragraph (d) gives "financial" services as an example.
- **Property is defined broadly.** [§ 589.331](https://www.ecfr.gov/current/title-31/section-589.331) defines "property" and "property interest" to include "debts, indebtedness, obligations, notes, guarantees … liens or other rights in the nature of security … powers of attorney … insurance policies … services of any nature whatsoever, contracts of any nature whatsoever, and any other property … present, future, or contingent." [§ 589.321](https://www.ecfr.gov/current/title-31/section-589.321): "interest" means "an interest of any nature whatsoever, direct or indirect."
- **"Transfer" is defined broadly.** [§ 589.337](https://www.ecfr.gov/current/title-31/section-589.337): any act whose effect is to "create, surrender, release, convey, transfer, or alter … any right, remedy, power, privilege, or interest with respect to any property." It names the making of an "agreement, contract", "the making of any payment", "the setting off of any obligation or credit", the "creation or transfer of any lien", and "the exercise of any power".
- **Extensions of credit.** [§ 589.324](https://www.ecfr.gov/current/title-31/section-589.324) defines "loans or other extensions of credit" as "any transfer or extension of funds or credit on the basis of an obligation to repay". The Part 589 definition is used for the sectoral directives, but it confirms that OFAC treats an extension of credit as a transaction in its own right.
- **Setoff.** [§ 589.410](https://www.ecfr.gov/current/title-31/section-589.410): "A setoff against blocked property … by a U.S. financial institution or other U.S. person, is a prohibited transfer."
- **The 50 percent rule.** [§ 589.411](https://www.ecfr.gov/current/title-31/section-589.411): an entity owned 50% or more, directly or indirectly and individually or in the aggregate, by blocked persons is itself blocked, "regardless of whether the name of the entity is incorporated into OFAC's … SDN List."

**Application to a PFA.** This is our reading; no OFAC text addresses premium finance specifically.

1. *Signing the PFA.* Signing creates a contract with the insured and a debt owed by the insured. Both are property interests of the insured.
2. *Funding.* Paying the agency or billing company is a "provision of funds … for the benefit of" the insured, because it discharges the insured's premium obligation. It is also a financial service performed on the insured's behalf. That no dollar reaches the insured does not matter: the test is "for the benefit of", not "to".
3. *Collateral and servicing.* Bridgeline takes a security interest in the unearned premium and a power of attorney to cancel. Both are interests in the insured's insurance policy, and "insurance policies", "liens" and "powers of attorney" are all listed as property. Once the insured is blocked, those interests are blocked property in Bridgeline's control.
4. *Installments.* Each payment received from the insured is a "receipt of … funds … from" a blocked person.

Steps 1 to 4 are prohibited for a blocked insured unless OFAC licenses them. The insured therefore has to be screened before signing and before funding.

**Comprehensive (country) programs.** Programs such as Iran (Part 560), Cuba (Part 515) and the occupied regions of Ukraine (§§ 589.206 to .208) prohibit exports of services to, and new investment in, the jurisdiction. An insured or obligor located there is a country-level prohibition whether or not it is listed. A Texas-registered business is unlikely to be one, but an address or ownership in such a jurisdiction should be part of the screen.

**Sectoral lists.** The Part 589 directives (§§ 589.202 to .205) restrict dealing in "new debt" of SSI-listed entities and of entities they own 50% or more, beyond set maturities. A 9- or 10-month PFA is "new debt". Screening only the SDN List would miss these, so screen OFAC's consolidated lists and read the directive on any SSI hit.

### 2.2 Strict liability and the risk-based approach [LAW, OFAC]

- **Civil liability is strict.** OFAC [FAQ 65](https://ofac.treasury.gov/faqs/65) (updated 2024-11-13) says civil penalties may be imposed on a strict liability basis. Knowledge is not required for civil liability; it raises the penalty.
- **The Enforcement Guidelines** ([31 CFR Part 501, App. A](https://www.ecfr.gov/current/title-31/part-501/appendix-Appendix%20A%20to%20Part%20501)) list "General Factors" for the penalty: willfulness or recklessness, awareness, harm, the person's characteristics, and, at factor E, "the existence, nature and adequacy of a Subject Person's risk-based OFAC compliance program at the time of the apparent violation." A program does not prevent liability. It reduces the response and the penalty, and its absence makes a violation look reckless.
- **[A Framework for OFAC Compliance Commitments](https://ofac.treasury.gov/media/16331/download?inline=)** (May 2019):
  - It sets out five components: management commitment, risk assessment, internal controls, testing/auditing and training.
  - It recommends that a risk assessment cover "customers, supply chain, intermediaries, and counter-parties."
  - At on-boarding, it recommends a sanctions risk rating for customers built from KYC/CDD information.
  - Its list of root causes of violations includes "Sanctions Screening Software or Filter Faults" (failing to update for list changes, missing alternative spellings) and "Improper Due Diligence on Customers/Clients (e.g., Ownership …)".
  - It speaks of customers *and* counterparties. Nothing in it limits screening to payees.
- **Recordkeeping.** [§ 501.601](https://www.ecfr.gov/current/title-31/section-501.601): keep a full record of each transaction for at least **10 years**. This was raised from 5 years by 89 FR 74834 (Sept. 13, 2024), matching the extended statute of limitations.

### 2.3 Insurance-specific OFAC guidance [OFAC]

OFAC has no FAQ or guidance on premium finance as such; I found none on ofac.treasury.gov. The insurance FAQs, substantially amended on 2024-11-13 per the FAQ pages and [Morgan Lewis's summary](https://www.morganlewis.com/pubs/2024/11/new-ofac-faqs-offer-guidance-on-insurers-ofac-compliance-obligations), are the closest analogue.

- **[FAQ 62](https://ofac.treasury.gov/faqs/62).** Participants "including underwriters, brokers, and agents" are responsible for compliance throughout their involvement with a policy. An insurer generally may not issue a policy to a blocked applicant. A deposit sent with an application by a blocked person must be blocked and reported within 10 business days. Insurers should not rely solely on banks to catch it.
- **[FAQ 63](https://ofac.treasury.gov/faqs/63).** If a policyholder or named beneficiary becomes blocked, block the policy (or the affected part), report within 10 business days, and put future premiums in a blocked interest-bearing account. Payments under the policy need a specific license.
- **[FAQ 64](https://ofac.treasury.gov/faqs/64)** (as amended, per Morgan Lewis). Premium payments made by or on behalf of a blocked person must be blocked.
- **[FAQ 65](https://ofac.treasury.gov/faqs/65).** Screen policies, policyholders, beneficiaries "and other counterparties". Consider screening at renewal, amendment, claim submission and payment, and when OFAC updates its lists. "Screening only at the point of policy issuance may expose insurers to sanctions risk."
- **[FAQ 68](https://ofac.treasury.gov/faqs/68) / [FAQ 69](https://ofac.treasury.gov/faqs/69).** The insurer may tell the policyholder the policy is blocked and that later premiums go to a blocked account. Unearned premiums that are blocked may be described as such.
- **FAQ 1199** (new 2024, per Morgan Lewis). Payments to innocent third parties under a blocked policy need authorization.

Three points carry over to premium finance:
1. OFAC's insurance guidance centres on the **policyholder**, the person who pays the premium and owns the contract. In a PFA that is our borrower.
2. OFAC treats a premium payment **by or on behalf of** a blocked person as blocked. Bridgeline's funding is a premium payment on the insured's behalf.
3. Any return of unearned premium on a blocked policy is blocked money.

[PURE enforcement release, 2023-12-21](https://ofac.treasury.gov/media/932486/download): a U.S. insurer paid $466,200 for 39 apparent violations of § 589.201.
- The violations were 38 premium payments collected and one claim paid, on policies held by a Panamanian company blocked only through the 50 percent rule.
- PURE had the shareholder information in a 2010 questionnaire but never loaded it into its systems.
- Lessons for us: (a) receiving premiums from a blocked customer is itself a violation; (b) the 50 percent rule and ownership data matter; (c) a customer can become blocked after on-boarding, here 8 years later.

### 2.4 FFIEC BSA/AML Examination Manual, OFAC section [EXAM]

Source: the FFIEC manual's OFAC overview as excerpted on OFAC's site ([PDF](https://ofac.treasury.gov/media/15666/download?inline=), 2007 pagination). The current [FFIEC online section](https://bsaaml.ffiec.gov/manual/OfficeOfForeignAssetsControl/01) refused automated access (HTTP 403). Later editions are understood to carry this language unchanged, but I could not confirm it against the current text.

- "All U.S. persons … must comply with OFAC's regulations." OFAC is not limited to banks.
- "New accounts should be compared with OFAC lists prior to being opened or shortly thereafter." Where the check runs after opening, no transactions other than initial deposits should occur until it completes.
- The extent to which "account parties other than accountholders (e.g., beneficiaries, guarantors, principals, beneficial owners, nominee shareholders, directors, signatories, and powers of attorney)" are screened "will depend on the bank's risk profile and available technology."
- Existing customers are re-checked "when there are additions or changes to the OFAC list". The frequency is risk-based; the example given is monthly or quarterly for low-risk banks.
- "Funds transfers … and noncustomer transactions should be checked against OFAC lists prior to being executed."
- A bank that uses a third party for OFAC checks "is ultimately responsible for that third party's compliance".

For banks, then, the **borrower** (the accountholder) is always screened; it is the baseline, not the optional tier. Guarantors, principals and beneficial owners are risk-based. Any bank or warehouse lender that applies its own standard to us will start from that baseline.

**Contractual pushdown [PRACTICE].** Warehouse and credit agreements typically include:
- a sanctions representation covering the borrower and its subsidiaries;
- a **use-of-proceeds** covenant not to make proceeds available, directly or indirectly, to or for the benefit of any Sanctioned Person.

Insureds are the people the warehouse proceeds are lent to, so a covenant in that form would require insured screening on its own terms, independent of OFAC. I have not seen Bridgeline's warehouse agreement; **check its sanctions and use-of-proceeds clauses.**

### 2.5 Does Bridgeline have a BSA/AML program duty? [LAW]

- **The statute.** [31 U.S.C. § 5312(a)(2)](https://www.law.cornell.edu/uscode/text/31/5312) lists "(P) a loan or finance company" (and "(M) an insurance company") as financial institutions. That listing has effect only when FinCEN implements it by rule.
- **FinCEN's rule.** [31 CFR § 1010.100(lll)](https://www.ecfr.gov/current/title-31/section-1010.100) defines "loan or finance company" only by its one implemented category, "residential mortgage lender or originator" (paragraph (2) is reserved). It states: "A loan or finance company is not a financial institution as defined in the regulations in this part at 1010.100(t)." A commercial premium finance lender is not a residential mortgage lender.
- **Conclusion.** On current regulations, Bridgeline has **no BSA/AML program, CIP, CDD/beneficial-ownership or SAR obligation as a non-bank premium finance company**. This is our reading of the text. A FinCEN rule extending coverage would change it; none was found.
- **Federal regulators view premium finance as low risk for money laundering.**
  - The interagency order of 2020-10-05 (issued by the OCC, FDIC, NCUA and Federal Reserve with FinCEN's concurrence; [FDIC copy](https://www.fdic.gov/board/board-cip-exemption-order-august-22-2018); [OCC Bulletin 2020-88](https://www.occ.gov/news-issuances/bulletins/2020/bulletin-2020-88.html)) exempts banks' premium finance loans to all customers from the CIP rule.
  - The order records FinCEN's view that such loans "present a low risk of money laundering because of the purpose for which the loans are extended and limitations on the ability of a customer to use such funds for any other purpose."
  - It notes that premium finance is exempt from the bank CDD **beneficial-ownership** rule (31 CFR 1010.230(h)), "notwithstanding the potential for cash refunds to the borrower" (FIN-2018-R001).
- **Why this matters.** These exemptions concern **BSA identification duties, not OFAC**. Nothing in them relieves anyone of OFAC. They explain why industry does not collect beneficial-ownership data for premium finance. They also mean the 50 percent rule risk (2.1) is not covered by any data-collection duty: Bridgeline would carry it unless it asks.

### 2.6 Industry practice and Texas law [PRACTICE, LAW]

- **Industry practice.** I found **no public compliance page** from IPFS/Imperial PFS, AFCO, First Insurance Funding or similar premium finance companies describing their screening scope. Searches turned up only licensing listings and vendor marketing. A sanctions-software vendor's blog says premium finance screening should cover the insured, agent and carrier ([ClearStaq](https://clearstaq.com/blog/sanctions-screening-software-for-insurance-premium-finance-companies)); that is marketing, not evidence of practice.
- **Bank affiliation.** Several of the largest premium finance companies are reported to be bank subsidiaries, which would put their lending under their parent banks' OFAC programs and the FFIEC baseline (borrower screened). I did not verify each affiliation.
- **Texas.** I found **no Texas statute or TDI rule requiring sanctions screening** by a premium finance company. Tex. Ins. Code ch. 651 and 28 TAC ch. 25 as captured in the corpus contain nothing on OFAC. The corpus's only "sanctions" hits are TDI's own disciplinary sanctions (§ 651.209), which are unrelated. OFAC preempts state insurance rules in any case ([FAQ 61](https://ofac.treasury.gov/faqs/search/61%2062%2063%2064%2065%2068%2069%20102%20103%20104)).

### 2.7 What our own repos say [INTERNAL]

- **The Texas PFA form** (`bridgeline-research/forms/files/TX-pfa-2026-08-03.ts`) has a "CREDIT/OFAC AND INFORMATION RIGHTS" clause in which the insured "represents that it is not a sanctioned person or subject to trade restrictions." A representation shifts contractual risk; it gives no OFAC defence, because liability is strict.
- **The ipf-portal operating model** (`docs/plans/2026-12-15-operating-model.md`, signed off 2026-12-15) already designs the scope this memo recommends:
  - M78a screens the insured on the application; M78b the payee (shared); M78c the funding record; M78d a new obligor.
  - Reasons `sanctions_match` and `sanctions_true_match`; OFAC report scopes M80 (insured) and M69 (payee).
  - The M78e 30-day re-screen window (G46 lists the 30 days as an open timer length).
  - C46 extends payee screening to agency comp payouts and refund send-backs; it notes that ipf-borrower's agency comp payouts do not check this yet.
- **The Flow 1 condition sets** (`docs/plans/2026-12-16-flow-1-condition-sets.md`):
  - They gate the insured's signature on screening.
  - They gate each payout on payee screening.
  - They flag an open gap: on a true payee match, "nothing says where the money goes instead."
- **The research corpus** (`bridgeline-research/`) has **no OFAC requirement, rule, decision or open question** today. OFAC is federal and outside its Texas-statute coverage.
- **Counsel.** The PFA review touched the credit/OFAC clause: COUNSEL-TX-2026-07-28#3. Refer to it by ID; not reproduced here.
- **Code.** No screening is implemented in the code as far as these docs show.

---

## 3. Recommended screening scope

The screen should cover OFAC's SDN List **and** the consolidated non-SDN lists (SSI and others). It should match on name, with fuzzy matching for aliases, plus address and country, and include a country check for comprehensively sanctioned jurisdictions. Use a vendor that loads list updates the same day.

### Who

| Party | Screen? | Basis |
|---|---|---|
| **Insured / borrower** (legal name, DBA, address) | **Required** | Credit, payment on its behalf, collateral and installments are all dealings in its property interests or services for its benefit (§§ 589.201(b), 589.405, 589.331). OFAC's policyholder FAQs and PURE are the closest analogues. |
| **Agency** (payee of commission or premium) | **Required** | Direct payment to it. |
| **Wholesaler / MGA / billing company** (payee) | **Required** | Direct payment to it. |
| **Any refund payee** (insured or other) | **Required, at payment** | Direct payment. |
| **Insured's beneficial owners** (≥ 25% or ≥ 50%, and controlling persons) | **Risk-based; recommended where cheap** | 50 percent rule (§ 589.411); PURE. No BSA duty to collect (2.5). At minimum collect the owner names the PFA or application already gives, and screen any foreign-owned, foreign-address or non-U.S.-incorporated insured more closely. |
| **Carriers** | **Risk-based; recommended** | Bridgeline's funds are ultimately for the carrier's premium, and paying a blocked carrier through an intermediary is still a dealing. Low risk for admitted U.S. carriers; higher for alien or non-admitted surplus lines insurers. A one-time screen of the carrier master record, re-screened on list updates, is cheap. |
| **Individual agents / producers** | **Optional / low** | Bridgeline does not pay them (it pays the agency) and does not extend them credit. Screen agency principals at agency on-boarding as part of counterparty due diligence. |
| **Guarantors, co-signers, assignees** (if any) | **Required** | Same reasoning as the borrower; they are the FFIEC's named account parties. |
| **New obligor** (assumption or merger) | **Required** | It becomes the borrower (M78d). |

### When

1. **Before the PFA is sent or signed (insured).** Screen at application. Re-check immediately before signature if more than a few days have passed. Never take a down payment before a clear result: a blocked person's down payment must be blocked, not returned.
2. **Before each payout (payee).** Screen at the moment of each money movement, and the insured as well at funding (M78c). Per the FFIEC language, transactions are checked "prior to being executed".
3. **Before any refund** of unearned premium or overpayment, screen the recipient, and screen the insured even when the money goes to someone else.
4. **Ongoing.** Re-screen the whole active book (insureds, payees, carriers) against every list update, as a vendor delta screen run daily, until the loan is paid off and any refund is settled.
   - OFAC FAQ 65 says screening only at issuance is a risk. A blocked insured continuing to pay installments is the PURE fact pattern.
   - The operating model's 30-day M78e timer (G46) is longer than this. Whatever its cadence, a screen at each money movement must also stand.
5. **On any change** of legal name, address, ownership, obligor or payee bank details.

### Action on a hit

1. **Possible match.**
   - Hold the step: no signature, no payout, no refund.
   - Compliance reviews it with OFAC's hit-evaluation steps (OFAC FAQs, https://ofac.treasury.gov/faqs/all-faqs), comparing identifiers, address, date of incorporation and ownership. Call the OFAC hotline if unresolved.
   - Document the clearance, keeping records 10 years (§ 501.601).
2. **True match, before any property is held** (no PFA signed, no money received). Do not proceed. Proceeding would violate, so file a **rejected transaction report within 10 business days** ([§ 501.604](https://www.ecfr.gov/current/title-31/section-501.604)).
3. **True match, once property is held**: a signed PFA, a down payment received, a security interest or power of attorney over the policy, installments, unearned premium.
   - **Block** it. Hold funds in a blocked interest-bearing account at a U.S. financial institution.
   - **Report within 10 business days** ([§ 501.603(b)(1)(i)](https://www.ecfr.gov/current/title-31/section-501.603)), then file the **annual report of blocked property** each year.
   - **Do not**: pay the agency or billing company; accept further installments into operating accounts; cancel the policy and apply the return premium to the balance; or set off. Each is a "transfer", "exercise of a power" or "setoff" (§§ 589.337, 589.410).
   - Get a **specific license** from OFAC ([§ 501.801](https://www.ecfr.gov/current/title-31/section-501.801)) before any of those steps.
   - The insured may be told the account is blocked, by analogy to FAQs 68 and 69.
4. **True match on a payee only.** Do not pay it. If the loan's funds are already in Bridgeline's hands **for that payee**, they are arguably blocked property and must be held and reported. Getting the premium to the carrier by another route needs analysis (the open gap in Flow 1); see section 4.
5. **Refunds of unearned premium to an insured.** Screen before paying. If the insured is blocked, the refund is blocked: hold it, report it, and pay nothing without a license (FAQ 63 and FAQ 69 by analogy).

---

## 4. What remains uncertain (for counsel)

1. **A blocked insured mid-loan.** Once Bridgeline holds a blocked insured's PFA, can it, without a license:
   - exercise its power of attorney to cancel;
   - receive the return premium from the carrier;
   - apply it to the outstanding balance?

   The text (§§ 589.337 "exercise of any power", 589.410 setoff) suggests a license is needed. OFAC sometimes treats a creditor's pre-existing security interest specially, but I found no general license covering it. A related question is whether installments already in flight must be blocked or rejected.
2. **A blocked payee when the insured is clean.** Are funds Bridgeline has earmarked for that payee "property in which the blocked person has an interest"? And can Bridgeline pay the carrier directly or through a substitute intermediary, given the blocked payee's commission or remittance interest? This affects Flow 1's "no complete path" case.
3. **Beneficial ownership.** How far Bridgeline should go to identify 50%-owned insureds, given there is no BSA collection duty. This is a risk-appetite decision, which counsel should confirm is defensible under the Enforcement Guidelines.
4. **Carriers.** Whether a blocked carrier, for example an alien insurer later designated, makes the financing itself prohibited even though Bridgeline pays only an intermediary. That is likely, under "indirectly" and "for the benefit of".
5. **Warehouse agreement.** Its sanctions representations, use-of-proceeds covenant and any notice obligations to the lender on a hit. Read the actual agreement.
6. **Re-screen cadence.** Whether the 30-day M78e window is adequate, or whether daily delta screening (which vendors make cheap) should be the standard. OFAC guidance favours screening at list updates.
7. **Comprehensive-jurisdiction exposure.** Whether financing a policy that covers risks or operations in a sanctioned jurisdiction raises facilitation issues (e.g. 31 CFR 560.208 for Iran). This is probably rare for Texas commercial insureds.
8. **Future FinCEN rulemaking.** Any rule implementing § 5312(a)(2)(P) beyond residential mortgage lenders would bring BSA duties. None found as of 2026-12-17.
9. **The PFA representation.** Its scope (it does not cover owners or the 50 percent rule expressly) and remedies (default, acceleration). This is already within COUNSEL-TX-2026-07-28#3's subject; confirm whether counsel wants changes.

**Suggested corpus follow-up.** Add an OFAC requirement and open question to `bridgeline-research` so the obligation appears in the views. The corpus currently has none.

---

## Sources

- 31 CFR Part 589 (§§ 589.201, .321, .324, .331, .337, .405, .410, .411) and Part 501 (§§ 501.601, .603, .604, .801; App. A): https://www.ecfr.gov (fetched via the eCFR versioner API, 2026-12-01 edition)
- 31 U.S.C. § 5312: https://www.law.cornell.edu/uscode/text/31/5312
- 31 CFR § 1010.100(t), (lll): https://www.ecfr.gov/current/title-31/section-1010.100
- OFAC, A Framework for OFAC Compliance Commitments (2019): https://ofac.treasury.gov/media/16331/download?inline=
- OFAC insurance FAQs 61 to 69, 102 to 104: https://ofac.treasury.gov/faqs/search/61%2062%2063%2064%2065%2068%2069%20102%20103%20104 ; https://ofac.treasury.gov/faqs/62 ; /63 ; /65 ; /69
- Morgan Lewis on the Nov. 2024 FAQ amendments: https://www.morganlewis.com/pubs/2024/11/new-ofac-faqs-offer-guidance-on-insurers-ofac-compliance-obligations
- OFAC enforcement release, PURE (2023-12-21): https://ofac.treasury.gov/media/932486/download
- FFIEC BSA/AML Manual, OFAC overview (as hosted by OFAC): https://ofac.treasury.gov/media/15666/download?inline= ; current online: https://bsaaml.ffiec.gov/manual/OfficeOfForeignAssetsControl/01
- Interagency premium finance CIP exemption order (2020-10-05): https://www.fdic.gov/board/board-cip-exemption-order-august-22-2018 ; OCC Bulletin 2020-88: https://www.occ.gov/news-issuances/bulletins/2020/bulletin-2020-88.html
