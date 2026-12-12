# Multi-state rule modelling for a premium finance lender: shared taxonomy, defaults, overrides, governing jurisdiction

Research date: 2026-12-12. About 16 search and fetch calls. Statute text was checked against the primary source where it is marked **[verified]**. Items marked **[unverified]** come from training knowledge or secondary sources and need checking before anyone relies on them.

## Q1. How 50-state law survey products structure state-by-state comparisons

### Takeaway
The commercial survey tools all use the same shape: a fixed topic → subtopic taxonomy crossed with jurisdictions, with one cell per (topic, state) that holds a short answer plus a citation. I found no public documentation of how they label "no law" cells or how often they update. Treat the shape as the transferable pattern and the vendor details as gaps.

### Cited Findings
- Wolters Kluwer's VitalLaw "Covenants Not to Compete Jurisdictional Compare Smart Chart" is "arranged alphabetically by topic, subtopic, and then by state," and the vendor says it covers statutes and case law in all 50 states. — [Wolters Kluwer](https://wolterskluwer.com/en/solutions/vitallaw-law-firms/labor-and-employment-law/covenants-not-to-compete-compare-smartchart)
- Law library guides list the main multi-jurisdiction comparison products as VitalLaw Smart Charts (Wolters Kluwer), Bloomberg Law Chart Builders, Westlaw Quick Compare charts (Thomson Reuters) and the Lexis+ State Law Comparison Tool. Free sources include Justia's 50-state surveys and NCSL bill-tracking databases. — [Georgetown Law Library guide](https://guides.ll.georgetown.edu/statelegalresearch/multijurisdictional); [Justia 50-State Surveys](https://justia.com/50-state-surveys)
- Thomson Reuters publishes "Multi-State Charts Toolkits" by practice area. These are pre-built topic-by-state charts. — [TR multi-state charts toolkit PDF](https://legal.thomsonreuters.com/content/dam/ue/en-us/documents/legal/pdf/multi-state-charts-toolkit.pdf)
- Avalara (tax content, an analogous product) says 113 tax content professionals maintain its content, which it describes as 60,000 regulatory sources and more than 900,000 taxability rules. It offers email alerts when laws or rates change. Higher tiers keep history, so you can see the rule that applied on a transaction's date. These are vendor claims. — [Avalara Tax Research](https://www.avalara.com:443/us/en/products/avalara-tax-research.html)

### Inferences
- The common survey grain is **(topic, subtopic, jurisdiction) → {answer, citation, notes, last-reviewed date}**. Bridgeline's "requirement types" map directly onto topic/subtopic, and each state supplies one cell per requirement type.
- Good surveys keep three different empty states apart: "statute addresses it, here is the answer", "statute exists but is silent on this subtopic", and "no statute at all". A rules matrix needs the same three explicitly. In this design that means `regulated_value`, `statute_silent → house default`, and `state_not_regulated → house default` (with a reason code), so that "no data entered" never looks the same as "law says nothing".
- Survey products are research aids. They are not authoritative and they lag legislation. They are useful to seed and cross-check a matrix, but each cell should still cite the primary statute.

### Gaps
- I found no public documentation of the "no law / not addressed" legend in Wolters Kluwer, Practical Law, Lexis State Net or NMLS, and none of their update cadences.
- I found no public premium-finance-specific 50-state survey from AIPFA, NAPFC, or the Texas or Florida associations. These may exist behind membership walls.
- I did not research the NMLS Resource Center state licensing requirement checklists. They are a likely model for licensing fields (license type, bond, fees, renewal date).

## Q2. How multi-state engines model rules

### Takeaway
The proven pattern, seen in tax engines and in Rules-as-Code (OpenFisca), has five parts:
1. A shared parameter or rule taxonomy.
2. Values keyed by jurisdiction **and effective date**.
3. Legal citation metadata on every value.
4. A base or default layer that jurisdictions override.
5. History kept, so you can reproduce "what rule applied on date X".

### Cited Findings
- OpenFisca parameters hold a `values` block keyed by date: undefined before the first date, then each value applies from its date onward. "The ordering of the dates has no effect." Metadata includes `reference` (link to the legal source; "It is recommended to add legislative references for every value") and `unit` (currency, year, `/1` for rates). Scales use brackets (`marginal_rate`, `single_amount`, ...). A value can be set to `None` from a date onward, which effectively ends the parameter. Parameters can be indexed by a categorical variable (e.g. `housing_benefit[zone]`), and sibling nodes must be homogeneous. — [OpenFisca legislation parameters](https://openfisca.org/doc/coding-the-legislation/legislation_parameters.html)
- OpenFisca handles legislative change through separate "reforms" and "legislation evolutions" mechanisms. I did not fetch those pages. — same source
- Avalara supports custom tax matrices and taxability decision trees, predefined product tax codes mapped to taxability by state, and historical rules by transaction date. — [Avalara Tax Research](https://www.avalara.com:443/us/en/products/avalara-tax-research.html); [Avalara MatrixMaster](https://www.avalara.com/us/en/products/sales-and-use-tax/document-management/matrix-master.html)

### Inferences
These come from the sources plus general knowledge of tax engines. **[unverified]** where they go beyond the sources.
- **Taxonomy first, values second.** In tax engines the product tax code (the requirement type) is global and stable. Jurisdictions only supply taxability and rate for that code. For Bridgeline, `requirement_type` (e.g. `NOI_CURE_DAYS`, `INSURER_CANCEL_NOTICE`, `UNEARNED_RETURN_DAYS_INSURER`, `UNEARNED_REFUND_DAYS_LENDER`, `MAX_SERVICE_CHARGE`, `ADDITIONAL_CHARGE_CAP`, `LATE_CHARGE_CAP`, `REFUND_METHOD`, `PFA_FORM_ELEMENTS`, `LICENSE_RENEWAL`, `RECORD_RETENTION`) is fixed. Each state row supplies a typed value: days, money, percent, enum, recipient list or form id.
- **Layering.** Resolve in this order: house default → state override → effective-date selection → loan-level fact (personal vs commercial, policy type, admitted vs surplus lines). Tax engines layer state → county → city → special district in the same way. The resolved value should carry its *provenance*: which layer won and which citation backs it.
- **Explicit "not regulated" rows.** For states without a premium finance act, write a row per requirement type with status `no_statute`, the house default value, and the general-law fallback (usury, UCC, contract) as a citation. Do not leave the cells empty. This makes coverage testable: every (state, requirement type) pair must resolve to a row.
- **Effective dating.** Store `effective_from` and an optional `effective_to` per value, OpenFisca-style. Resolve a loan's obligations as of the relevant event date, such as the PFA signature date or the default date. A statute amendment then never silently changes an old loan's history.
- **Stricter-of rule.** Where more than one state could govern (Q4), a common compliance-engine tactic is to compute obligations for every candidate state and apply the most protective, e.g. the longest cure period or the lowest cap. This is a design choice, not a legal requirement.

### Gaps
- I did not obtain primary documentation of the Vertex or ADP/Symmetry data models, loan-origination-system state rate/fee matrices (e.g. nCino, MeridianLink), or insurance form-filing systems (e.g. SERFF, Wolters Kluwer Insurance Compliance) beyond the Avalara and OpenFisca material.
- I did not research Catala, Blawx or the OECD OPSI Rules-as-Code literature this session.

## Q3. Premium finance specifics: who regulates, common statutory elements, FL Part XV

### Takeaway
Premium finance is regulated state by state, with **no NAIC model act located**. Statutes share a stable skeleton:
- license
- form and disclosure filing
- charge caps
- delinquency charges
- notice of intent to cancel (NOI) with a cure period
- cancellation request to the insurer
- the insurer's deadline to return unearned premium
- the lender's deadline to refund any surplus
- prepayment refund method
- records and examinations

The values differ widely by state, which makes this a good fit for a requirement-type matrix.

### Cited Findings

**Florida, ch. 627 Part XV [verified section list]**

Sections:
- 627.826 "Premium finance company" defined
- 627.827 PFA defined
- 627.828 License required
- 627.8281 Levy upon deposit
- 627.829 Approval/renewal
- 627.832 Grounds for refusal/suspension/revocation
- 627.833 Administrative fine
- 627.834 Examinations
- 627.835 Excessive charge; penalty
- 627.836 Books and records; reports
- 627.838 Filing and approval of forms; service charges
- 627.839 Form and content of PFAs
- 627.840 Limitation on service and other charges
- 627.8405 Prohibited acts
- 627.841 Delinquency, collection, cancellation, and check return charges; attorney's fees
- 627.842 Restrictions on PFAs
- 627.843 Delivery of copy of PFA
- 627.844 Assignment
- 627.845 Statement of account; receipts
- 627.847 Extensions or deferrals
- 627.848 Cancellation upon default
- 627.849 Fees

Source: [Fla. Stat. Part XV index](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0600-0699/0627/0627PartXVContentsIndex.html)

**FL 627.848 [verified]**
- "Not less than 10 days' written notice shall be mailed to each insured shown on the premium finance agreement." Paying within that period cures the default.
- After that period, the company "shall mail to the insurer a request for cancellation," stating the effective date and unpaid balance, with a copy to the insured.
- The insurer "shall, within 30 days of the cancellation date, return the unpaid balance due under the finance contract," and send any remaining unearned premium to the agent, the insured, or both.
- The finance company refunds an overpayment within 15 days (through the agent where applicable).

Source: [Fla. Stat. 627.848](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0600-0699/0627/Sections/0627.848.html)

**FL 627.840 [verified]**
- Service charge capped at $12 per $100 per year, plus an additional charge of at most $20. The additional charge is not refundable on prepayment and may be charged only once per customer per 12 months, unless the policy was cancelled for nonpayment in the prior 12 months.
- The charge is computed on the balance after the down payment, from the coverage effective date through the final payment date.
- The service charge is all-inclusive.
- Prepayment refund uses the "Rule of 78ths" or another method at least as beneficial that the office approves. A refund under $1 need not be paid if the agreement says so.
- Only one minimum charge per agreement. Agents may not split agreements to collect several minimums.
- The section draws no commercial/personal distinction.

Source: [Fla. Stat. 627.840](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0600-0699/0627/Sections/0627.840.html)

**FL licensing**
- Licenses expire October 1 (Fla. Admin. Code R. 69O-136.050). — [Cornell LII](https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-69O-136-050)

**Texas, Ins. Code 651.161 [verified]**
- The NOI must give the insured a chance to cure. The stated time "may not be earlier than the 10th day after the date the notice is mailed."
- A copy of the NOI goes to the agent or broker.
- After the cure period, the company may cancel "by mailing a notice of cancellation to the insurer," and notifies the insured and the agent or broker.
- Where a statute or rule requires notice to a governmental agency, mortgagee or other third party, the insurer must give it "on or before the second business day after the date the insurer receives the notice of cancellation."

Source: [Tex. Ins. Code 651.161](https://texas.public.law/statutes/tex._ins._code_section_651.161)

**Texas, other**
- TDI requires premium finance companies to file annually by April 1. — secondary: [Dyad](https://dyadtech.com/education/commercial-insurance-premium-financing/)
- I could not fetch the rest of ch. 651: charge caps, late charge, insurer return deadline, refunds and territorial scope. **[unverified]**

**Pennsylvania, Insurance Premium Finance Company Act, 1984 P.L. 1182 No. 224 [verified], a useful third data point**
- License required (§3(a)). Solicitations that originate out of state and are received by a PA resident are "construed as doing business within this Commonwealth."
- Exempt: banks, S&Ls, credit unions, licensed consumer discount, sales finance and secondary mortgage companies, and insurers financing their own policies.
- Rate cap tied to the retail installment sales rate, plus a $10 service charge (§8(c)). The parties may set the rate for policies that are not for personal, family or household purposes, i.e. commercial.
- Late charge: minimum $1, maximum 5% of the installment, once the installment is 5+ days in default (§9).
- NOI: "not less than 15 days" (§10(b)).
- Insurer returns gross unearned premium within 60 days of the cancellation's effective date. The company refunds any surplus within 10 days, unless under $1 (§11).
- Prepayment refund uses the actuarial method (§8(d)).
- Form: dated and signed by the insured and the agent, 8-point type, named parties, description of the insurance, premium amount, and TILA compliance (§7(a)).

Source: [PA Act 224 of 1984](https://www.legis.state.pa.us/WU01/LI/LI/US/HTM/1984/0/0224..HTM)

**Other states seen**
- Minnesota ch. 59A: licensed by the commissioner, records kept at least 3 years, 8-point type. — [Minn. Stat. 59A (2026)](https://www.revisor.mn.gov/statutes/2026/cite/59A/full)
- New York regulates "premium finance agencies" under Banking Law Art. 12-B through NMLS. — [NY DFS](https://www.dfs.ny.gov/apps_and_licensing/premium_finance_agencies)
- A 2011 NY DFS OGC opinion concluded Ins. Law §3428(b)–(c) applies only to authorized insurers. An excess-line insurer could therefore accept premium from, and honor a cancellation by, a finance company not licensed in NY. The opinion did not decide whether that company may operate in NY. — [NY OGC Op. 11-08-02](https://www.dfs.ny.gov/insurance/ogco2011/rg110802.htm)
- Licensing regimes were also found in:
  - Virginia (SCC certificate of authority) — [VA SCC](https://www.scc.virginia.gov/media/sccvirginiagov-home/regulated-industries/insurance/insurance-companies/for-companies/company-licensing-and-amendments--/premfin.pdf)
  - North Carolina (A/B license types, branch licenses) — [NC Gen. Stat. 58 Art. 35](https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_58/Article_35.html)
  - Washington (business entity license for resident and non-resident companies) — [WA OIC](https://www.insurance.wa.gov/producers-adjusters/licensing/get-licensed/premium-finance-companies)
  - Alabama ($35,000 bond) — [AL DOI](https://aldoi.gov/PDF/Companies/PremiumFinanceApp.pdf)
  - California (DFPI, no reciprocity) — secondary: [taxsharkinc](https://taxsharkinc.com/how-to-fill-out-california-dfpi-premium-finance-company-license-faqs/)
- Massachusetts: a secondary source says the Division of Banks licenses premium finance companies but does not regulate commercial-lines rates. **[unverified]** — [agencychecklists](https://agencychecklists.com/mass-insurance-checklists/premium-finance-checklist/)
- Missouri: a law-firm note says "the majority of states" regulate insurance premium financing. — [Womble Bond Dickinson](https://www.womblebonddickinson.com/us/insights/insights/102nd34/insurance-premium-finance-exemptionmissouri-commercial-finance-disclosure-legisl)
- A search for an NAIC premium finance model act returned only NAIC credit insurance models (#360–375 series). No premium finance model was found. — [NAIC model law TOC](https://content.naic.org/sites/default/files/legacy/documents/legal_mod_law_toc.pdf)

### Inferences
**The same requirement types already show material variance across three states:**

| Requirement | FL | TX | PA |
|---|---|---|---|
| NOI cure period | 10 days | ≥10 days after mailing | 15 days |
| Insurer's unearned premium return | 30 days | not verified | 60 days |
| Lender's surplus refund | 15 days | not verified | 10 days |
| Prepayment refund method | Rule of 78ths or better | not verified | actuarial |
| Charge cap | $12 per $100 per year + $20 | not verified | RISA rate + $10; commercial rates freely set |

This variance is exactly what a typed `requirement_type` + state override design absorbs.

**Requirement types need qualifiers, not just values:**
- day counts measured from *mailing* vs *receipt* vs *cancellation date*
- business days vs calendar days
- recipients (insured, agent/broker, insurer, mortgagee or governmental third party via the insurer)
- personal vs commercial applicability (PA lets commercial rates float)
- de minimis thresholds (refunds under $1)

Suggested fields: `value`, `unit`, `day_basis` (calendar/business), `anchor_event`, `recipients[]`, `applies_to` (personal/commercial/both), `de_minimis`, `citation`, `effective_from`.

**House default.** Where no statute exists, a defensible default is the *strictest commonly seen* value: e.g. 15-day NOI, notice to insured + agent + insurer, refund within 10 days, actuarial refund. Alternatively the lender can adopt its home-state (Texas) rules as the house standard. Either way, document the choice as a policy decision with a reason, not as law.

**Licensing scope trap.** PA treats out-of-state solicitation received by a resident as "doing business" there. Other states may too, so "a state that doesn't regulate" must be verified per state, not assumed.

### Gaps
- **The authoritative 2026 list of states with no premium finance statute was not found.** No source named them. Each of the roughly 12 target states must be checked against its insurance and banking codes, and the NMLS and state DOI sites. Do not populate `no_statute` rows from memory.
- Texas ch. 651 beyond §651.161 not fetched: charge caps, late charges (believed to be §651.158 area **[unverified]**), insurer refund deadline, form filing with TDI, and applicability or territorial scope.
- FL 627.839 (form contents), 627.841 (delinquency charge amounts) and 627.826 (scope) were not fetched.
- I found no AIPFA or state association survey materials publicly.

## Q4. Choice of law and governing jurisdiction for premium finance agreements

### Takeaway
I found no court decision squarely deciding which state's premium finance act governs a multistate PFA. The working answer comes from three sources:
- the statutes' own reach clauses (e.g. PA: solicitation received by a resident = doing business in PA)
- general Restatement (Second) §187 choice-of-law doctrine, under which a contractual clause is honored unless it offends a fundamental policy of a state with a materially greater interest
- for commercial loans, courts' general willingness to enforce chosen law on usury, Florida included

Regulatory licensing and notice statutes of the insured's state are likely to apply regardless of the contract clause.

### Cited Findings
- PA: an out-of-state solicitation "forwarded to and received in Pennsylvania by a resident of Pennsylvania shall be construed as doing business within this Commonwealth." — [PA Act 224](https://www.legis.state.pa.us/WU01/LI/LI/US/HTM/1984/0/0224..HTM)
- Maine (1970s act): payments under a PFA must be payable at the office of a premium finance company authorized to do business in the State. — [Maine PL 1975 c.429](https://lldc.mainelegislature.org/Open/Laws/1975/1975_PL_c429.pdf)
- Florida Supreme Court, 1981: Florida courts will recognize a choice-of-law provision in an interstate *commercial* loan where usury is implicated, so long as the chosen state has a substantial connection. Usury laws are generally not so distinctive a part of public policy as to override it. Cases applying a usury public-policy exception mostly involve individual or consumer borrowers. — [Justia (search summary; page returned 403)](https://law.justia.com/cases/florida/supreme-court/1981/53490-0.html). I believe the case is *Continental Mortgage Investors v. Sailboat Key, Inc.*, 395 So. 2d 507 (Fla. 1981). **[case name unverified]**
- Contrary §187 results:
  - NY, *Samson Lending LLC v. Greenfield Mgt.* (2023): refused a Virginia clause on a 34% loan as contrary to NY criminal-usury policy. — [NY Courts](https://nycourts.gov/reporter/3dseries/2023/2023_23267.htm)
  - CA, *Brack v. Omni Loan*: refused a Nevada clause in consumer finance-lender loans. — (search summary)
  - WA, *O'Brien v. Shearson Hayden Stone*: treated Washington's usury statute as a §187 "fundamental policy." — [vLex](https://case-law.vlex.com/vid/brien-v-shearson-hayden-894492501)
- NY DFS OGC (2011): for surplus/excess lines, NY's insurer-side cancellation rules (§3428) bind only authorized insurers. So for non-admitted policies the insurer-facing mechanics of a state's statute may not apply in the same way. — [NY OGC Op. 11-08-02](https://www.dfs.ny.gov/insurance/ogco2011/rg110802.htm)

### Inferences
**Candidate connecting factors** to capture per loan as facts:
- insured's principal place of business or residence
- insured's mailing address for notices
- state where the PFA was solicited and signed
- location of the risk
- state of policy issuance
- surplus lines home state (NRRA concept)
- the agent's state
- the lender's licensing state

The engine should resolve the **set** of states whose statute could reach the loan, not a single state.

**Practical resolution rule.** This is a design proposal for counsel to confirm.
- Governing state for regulatory obligations (license, form, NOI, cure, charge caps) = the insured's state, as the statutes' reach clauses key on residents and solicitation received there.
- The contractual choice-of-law clause (e.g. Texas) governs general contract questions and, for commercial borrowers, likely usury in Florida-type courts.
- Where multiple states plausibly apply (multi-state risk, a different notice address), apply the stricter value per requirement type and record why.

**No-statute states.**
- With no premium finance act, the loan falls back to general usury law (often with commercial-loan exemptions or higher caps), UCC Article 9 (assignment of unearned premium as collateral), and contract law. The *power to cancel the policy* typically comes from the power of attorney in the PFA. Insurer cooperation then depends on the insurer and its state's cancellation statutes. **[unverified, from general knowledge]**
- This is why the house default should replicate statutory-style protections. It keeps insurer acceptance and court enforceability strong.
- The matrix should carry a per-state `usury_cap_commercial` and an "insurer cancellation honored under POA" note even where `premium_finance_act = none`.

**Licensing caution.** Choice-of-law clauses do not avoid another state's licensing requirement. A licensing determination belongs in the matrix as its own requirement type (`LICENSE_REQUIRED`, with citation), separate from governing-law resolution.

### Gaps
- No premium-finance-specific choice-of-law case was found.
- Texas ch. 651's applicability or territorial scope clause was not verified.
- Florida's 627.826/627.827 scope (whether it reaches agreements with Florida insureds by out-of-state lenders) was not verified.
- Surplus lines home-state relevance to premium finance was not researched.

## Q5. Keeping the matrix current and auditable

### Takeaway
Vendors keep content current with dedicated content teams, change alerts and historical, effective-dated rules. Rules-as-Code adds a citation on every value and version control. Together these give the audit model: every resolved obligation should be reproducible as of a date, with its citation and its approver.

### Cited Findings
- Avalara: a dedicated content team, change-notification emails, and historical rule retrieval by transaction date. — [Avalara Tax Research](https://www.avalara.com:443/us/en/products/avalara-tax-research.html)
- OpenFisca: date-keyed values, and a recommendation that every value carry a legislative reference. Parameters live in version-controlled YAML. — [OpenFisca](https://openfisca.org/doc/coding-the-legislation/legislation_parameters.html)
- Statutes impose dated administrative obligations that belong in the same calendar: FL license expiry October 1 ([69O-136.050](https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-69O-136-050)), TX annual filing April 1 ([Dyad, secondary](https://dyadtech.com/education/commercial-insurance-premium-financing/)), MN record retention of at least 3 years ([Minn. Stat. 59A](https://www.revisor.mn.gov/statutes/2026/cite/59A/full)).

### Inferences
- **Storage.** Store the matrix as reviewed data: version-controlled files or an append-only table. Each row carries `requirement_type`, `state`, `value + qualifiers`, `status` (statute / statute_silent / no_statute / house_default), `citation` (URL + section), `effective_from/to`, `verified_by`, `verified_on` and `next_review_by`.
- **Change control.** Changes go through PR or approval. Rows are never edited in place, only superseded, as the effective-dated design requires.
- **Monitoring.** Watch legislative sessions per state (NCSL or State Net style bill tracking, or DOI bulletins), plus an annual full re-verification. Each state's legislative calendar drives the review date.
- **Tests.**
  - Every (state in footprint × requirement type) resolves to exactly one row for any date.
  - No `no_statute` row exists without a citation showing the search was done.
  - Golden examples: TX 10-day NOI, FL 10-day NOI / 30-day insurer return / 15-day refund, as cross-checks against the primary text.
- **Loan-level audit.** Each generated action on a loan stores the rule row id and version it came from. A later change never rewrites history.

### Gaps
- I found no public description of how premium finance lenders specifically maintain state matrices (e.g. vendor platforms used by the industry, or AIPFA compliance services).
- The Wolters Kluwer, TR and Lexis update cadences are not documented publicly.
