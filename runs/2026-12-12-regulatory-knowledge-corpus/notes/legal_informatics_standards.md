# Legal-informatics standards for storing, identifying, segmenting and versioning primary legal texts (judged for a small team on Markdown/YAML in git)

Scope note: about 17 tool calls. I read the primary specifications for Akoma Ntoso naming (OASIS AKN-NC), the USLM User Guide (the Office of the Law Revision Counsel's PDF, extracted locally) and the legislation.gov.uk URI developer page. Coverage of LegalRuleML, ELI, Catala, the DC Code on GitHub and the Texas/Florida sources comes from search results plus one fetch of the Texas statutes information page. Points marked "(background, unverified here)" are from prior knowledge, not a source I fetched this session. The report writer should treat them as such.

## 1. Akoma Ntoso / OASIS LegalDocML: core concepts, and what is cheap to borrow without the XML

### Takeaway
The useful part of Akoma Ntoso is its naming convention, not its XML. It keeps two identifiers per provision: a path-like **eId** that follows the current numbering and changes when the provision is renumbered, and a **wId** that never changes. It also has a FRBR IRI grammar (work, then `lang@version-date`, then format). Both ideas fit in a YAML front-matter field at no cost.

### Cited Findings
- **eId vs wId.** The eId is the Expression-level identifier. It is tied to the element's structural role and "must be updated when the element is renumbered or changes nature". The wId is the Work-level identifier: its value "never changes" and must be the same for the same element across all Expressions. A GUID is optional. — [OASIS Akoma Ntoso Naming Convention v1.0](https://docs.oasis-open.org/legaldocml/akn-nc/v1.0/os/akn-nc-v1.0-os.html)
- **eId syntax** is `[prefix "__"] element_ref ["_" number]`, using type abbreviations such as `art_`, `chp_`, `sec_` and `cl_`. Example: `book_I__chp_2`. The wId is carried whenever the eId changes between expressions, "which lets the same provision be tracked across versions". — [AKN-NC](https://docs.oasis-open.org/legaldocml/akn-nc/v1.0/os/akn-nc-v1.0-os.html)
- **FRBR IRIs:**
  - Work: `/akn/{country}/{type}/{subtype}/{author}/{date}/{number}`, e.g. `/akn/sl/act/2004-02-13/2`.
  - Expression: the Work IRI plus `/{lang}@{version-date}`, e.g. `/eng@2004-07-21`.
  - Manifestation: the Expression IRI plus `.{format}` (`.akn`, `.pdf`, `.xml`).
  - Portion: `~art_3`, or a range `~art_3->art_5`.
  - A bare `@` means the first version. Omitting the version means "the version in force when the IRI is resolved".
  — [AKN-NC](https://docs.oasis-open.org/legaldocml/akn-nc/v1.0/os/akn-nc-v1.0-os.html)
- **Akoma Ntoso and USLM are kept compatible.** USLM was "designed to be consistent with Akoma Ntoso to the extent practicable", shares many element and attribute names, and expects that an AKN rendition of the US Code could come "through a simple transformation". — [USLM User Guide §2.7](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)
- **Not fetched this session.** (Background, unverified here.) AKN's `<lifecycle>` element lists `eventRef`s with dates and sources. `<temporalData>`/`<temporalGroup>` attach `timeInterval start/end` (pointing at those events) to elements through `@period`. `<analysis>` holds `<activeModifications>` (what this act changes in others) and `<passiveModifications>` (what other acts changed in this one, as `textualMod` of type substitution/insertion/repeal, with source, destination and force/efficacy dates). The full abbreviation table, including `para_`, `subsec_` and `point_`, sat in the part of the AKN-NC page I did not read.

### Inferences
- **Cheap to borrow without XML:**
  1. **A two-ID rule.** Each provision carries a stable `id` that is never reused and never encodes a number, plus a `cite` that is the current display citation (for example `TX Ins 651.161(b)`) and is allowed to change.
  2. **FRBR-style version keys.** Key each layer-1 snapshot as `work@effective-date` (for example `us-tx/stat/ins/651@2025-09-01`). Keep the retrieval/manifestation file (`.html`/`.pdf` plus a sha256) as a separate leaf.
  3. **A passive-modifications list per provision.** Record `amended_by: [{act: "HB 1234 (89R)", effective: 2025-09-01, type: substitution}]`. This is the AKN `passiveModifications` idea expressed in YAML.
  4. **`lifecycle` events at document level.** An ordered list of dated events (enacted, amended, effective, repealed), with every version pointing to the event that started it.
- **What to skip:** AKN XML authoring, schema validation, `<meta>` boilerplate, manifestation-level XML, the full active-modification modelling of amending acts, and portion-range IRIs. None of these pays off at a few thousand provisions with no publishing obligation.

### Gaps
- I did not read the AKN vocabulary for `lifecycle`/`temporalData`/`passiveModifications` from the spec itself (AKN core vocabulary, docs.oasis-open.org/legaldocml/akn-core). The exact element names above need checking if they are quoted.

## 2. OASIS LegalRuleML: what it models, and whether anyone uses it in production

### Takeaway
LegalRuleML is an OASIS Standard (Core Specification v1.0, approved 30 August 2021). It models deontic operators, defeasibility, authority, jurisdiction and temporal validity of rules. All the use I found is academic or research; I found no production deployment. Skip the format. Borrow a handful of its metadata ideas as annotation fields.

### Cited Findings
- **Status and published artifacts.** LegalRuleML Core Specification V1.0 was approved as an OASIS Standard, with XSD, RelaxNG, XSLT and RDFS artifacts. — [OASIS announcement](https://www.oasis-open.org/?p=7617)
- **What it models.** Defeasible rules and defeasible logic; deontic operators (obligations, permissions, prohibitions, rights); "semantic management of negation". — [LegalRuleML specialisation (Interoperable Europe)](https://interoperable-europe.ec.europa.eu/sites/default/files/news/2024-07/A%20LegalRuleML%20specialisation.pdf); [OASIS ballot](https://www.oasis-open.org/committees/ballot.php?id=3641)
- **Research uses:**
  - A 2025 legal-coding experiment uses LegalRuleML as the framework-independent source for Deontic Defeasible Logic rules, run through the Houdini reasoner. — [arXiv 2505.01944](https://arxiv.org/html/2505.01944v1)
  - Lam and Hashmi transform LegalRuleML contracts into Modal Defeasible Logic. — [arXiv 1711.06128](https://arxiv.org/abs/1711.06128)
- **Statements of Use.** The standard's Statements of Use came from Livio Robaldo, Swansea University, CSIRO Data61 and CirSFID-AlmaAI, all academic or research groups. I found no commercial production system. — search summary of the [OASIS standard page](https://www.oasis-open.org/?p=7617) (I did not open the Statements of Use)
- **Not fetched.** (Background, unverified here.) LegalRuleML metadata includes `lrml:Authority`, `lrml:Jurisdiction`, `lrml:Source` (linking a rule to its legal source, often an AKN IRI) and temporal parameters (times of enforceability, efficacy and applicability). Rules can be tagged as obligations, permissions or prohibitions with bearers and auxiliary parties, plus `Override`/`Defeater` relations.

### Inferences
- **Cheap to borrow as annotation fields:**
  - `modality: obligation | prohibition | permission | definition | procedural`
  - `bearer:` (lender, agent, insured, commissioner)
  - `jurisdiction:`
  - `authority:` (statute, rule, credit facility, contract)
  - `overrides:` / `overridden_by:`, to capture "notwithstanding" and "except as provided in", which is defeasibility in plain words
  - `applies_from` / `applies_to`

  These map closely onto an obligations catalogue for a lender.
- **Not worth the cost:** writing rules in LegalRuleML XML, or running a defeasible reasoner. At a few hundred provisions per state, a person reading annotated text beats a formal logic engine. No production precedent exists to lean on.

### Gaps
- No evidence either way about commercial RegTech use (possibly proprietary). I would treat it as "no known production use".

## 3. Identifier schemes: ELI, USLM, legislation.gov.uk; US state citation and machine-readable availability (TX, FL); Open States and LegiScan

### Takeaway
The successful schemes (ELI, USLM, legislation.gov.uk) agree on one design: a hierarchical, human-readable path (jurisdiction/type/number/subdivision), plus an optional `@date` or `/date` suffix for point-in-time, plus a format suffix. No US state publishes its code in USLM or AKN. Texas offers zipped per-code HTML/PDF/Word, and Florida offers annual editions on the web. Both are scrape-and-hash jobs, not APIs. Open States and LegiScan track **bills, not codified statutes**.

### Cited Findings

**USLM**
- **Four identity attributes.** USLM separates `@id` (immutable, a GUID with an "id" prefix that "must be preserved" when an element moves and "should have no relation to the number that is subject to renumbering"), `@temporalId` (human-readable, "changes to reflect the current location and numbering", recomputed on every save, and uniqueness not enforced), `@name` and `@identifier` (the URL-style path on root and levels). — [USLM User Guide §12](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)
- **temporalId recipe.** `[parentId_][bigLevelPrefix]num`, with section numbers assumed unique so higher levels are dropped. Examples: "s1201_a_1_A" for 8 USC 1201(a)(1)(A), and "ch12_schII_ptIII". — [USLM §12.3](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)
- **Reference grammar** `[item][work][lang][portion][temporal][manifestation]`:
  - `/us/usc/t5/s1/a` is the current version.
  - `/us/usc/t5/s1/a@2013-05-02` is the version "in effect on May 2, 2013".
  - `.htm`/`.xml`/`.pdf` select the format.
  - The portion is "an easy mapping of the @temporalId". The grammar is explicitly based on FRBR.
  — [USLM §13](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)
- **Versions coexist in one document.** Alternate versions are bounded by `@startPeriod`/`@endPeriod`, inherited from ancestors when absent and open-ended when missing. The guide warns that these "may not correspond to an effective date or repeal date", and a separate `@status` records the version status. — [USLM §8.3–8.4](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)

**legislation.gov.uk**
- **Identifier vs document URIs.** Identifier URIs take the form `/id/{type}/{year}/{number}[/section/n]`. Document URIs add authority, extent (`/england+scotland`, `=` for exact) and a version:
  - no segment means current;
  - `/YYYY-MM-DD` means the point in time (the base date is 1 Feb 1991, and earlier dates redirect to it);
  - `/enacted` or `/made` means the original;
  - `/prospective` includes changes not yet in force.
  Subsections are addressed as `/section/1/1/ba`. Format comes from `/data.xml` or content negotiation. — [legislation.gov.uk URI docs](https://www.legislation.gov.uk/developer/uris)

**ELI**
- ELI is built on FRBRoo. — [IOS Press / JURIX paper on ELI](https://ebooks.iospress.nl/pdf/doi/10.3233/FAIA190016)
- Its ontology has `date_document` (adoption or signature, equivalent to `schema:legislationDate`), `in_force` (mapped to `schema:legislationLegalForce`: in force, not in force, partially in force), `first_date_entry_in_force` and `date_no_longer_in_force`. — [schema.org legislationDate](https://Schema.org/legislationDate); [schema.org legislationLegalForce](https://schema.org/legislationLegalForce); [ELI schema.org extension](https://interoperable-europe.ec.europa.eu/collection/eli-european-legislation-identifier/document/schemaorg-eli-legal-extension)
- I could not confirm `is_realized_by` from a source.

**Texas statutes** (Texas Legislative Council)
- The site is "current through the 89th 2nd Called Legislative Session, 2025". The Constitution is current through the November 2025 amendments.
- It offers a "Full Code PDF" and zipped per-code archives in HTML, PDF and Word. Individual chapters download from the viewer.
- The site is maintained "as a public service". I found no explicit official/unofficial statement and no update cadence.
- — [statutes.capitol.texas.gov/information](http://statutes.capitol.texas.gov/information/); [Download page](https://statutes.capitol.texas.gov/Download.aspx)
- The Legislative Council has asked data companies to stop data-mining the capitol.texas.gov bill site. That applies to the bill site, not the statutes site. — search summary citing [capitol.texas.gov FAQ](https://capitol.texas.gov/resources/faq.aspx)

**Texas Administrative Code** (Secretary of State)
- The TAC Viewer shows the code "as it is in effect today". A Texas Register tab shows each rule's filing history.
- Coverage starts from rules in effect or adopted since 1 January 1999.
- Annual "Index of Rules" PDFs list each TAC citation with its Register page and action type (proposed, adopted, withdrawn, emergency).
- I found no bulk dataset. Downloads are per chapter, subchapter or rule (emailed to agency liaisons).
- — [SOS TAC viewing guide](https://www.sos.texas.gov/texreg/guides/view-search-TAC.pdf); [SOS TAC index](https://www.sos.texas.gov/tac/index.shtml); [2016 Index of Rules](https://www.sos.texas.gov/texreg/16ai/Rules.pdf)

**Florida Statutes**
- Editions are adopted annually. The adoption act "prospectively adopts as an official document the edition… published following that session".
- Material enacted after the adopted edition "is only prima facie evidence", and "the enrolled act stands as the best evidence… and will prevail in the event of a conflict".
- Each section ends with a history note citing the session laws that created or amended it.
- — [Florida Statutes Preface](https://www.leg.state.fl.us/Statutes/Preface14.pdf)
- Year-stamped URLs on flsenate.gov (`/Laws/Statutes/2025/Chapter11/All`) give a free annual point-in-time series. — [flsenate.gov](https://www.flsenate.gov/Laws/Statutes/2025/Chapter11/All)
- AALL rates the official status of the online version "Maybe". — [AALL state online legal information: Florida](https://community.aallnet.org/digitalaccesstolegalinformationcommittee/stateonlinelegalinformation/florida)

**Florida Administrative Code** (flrules.org)
- Each rule ends with a history note: original date, then amendment dates, in a form like "History–New 8-10-78, … Repealed 5-14-2015".
- The site holds "the entire history of the rule, including the language of any earlier versions" for rules as of 6 January 2006 onward.
- The Florida Administrative Register publishes weekly effective-date tables.
- — [UF Law guide](https://guides.law.ufl.edu/floridaadminlaw/rules); [Cornell LII example](https://www.law.cornell.edu/regulations/florida/Fla-Admin-Code-Ann-R-62-210-990)

**Open States and LegiScan**
- Open States v3 is a free REST API with bulk data covering bills, legislators, committees and events in 50 states, DC and Puerto Rico. Bills and legislators are the mature parts. It does not cover codified statutes. — [Open States API v3 docs](https://docs.openstates.org/api-v3/); [Vaquill guide](https://www.vaquill.ai/blog/open-states-api-guide-state-legislature-data)
- I found no information on LegiScan pricing or coverage (see Gaps).

### Inferences
- **Recommended citation-ID grammar**, borrowing the USLM/legislation.gov.uk shape without the URL machinery:
  - a slug ID such as `us-tx/ins/651.161/b` (or `tx.ins.651.161.b`);
  - a display cite `Tex. Ins. Code § 651.161(b)`;
  - an `@YYYY-MM-DD` suffix only when a historical version is meant.

  Keep jurisdiction first so the Florida and federal corpora sort and namespace cleanly. Use the same grammar for the credit facility and the contract forms (for example `bridgeline/facility/2025/s7.2(c)`).
- **Florida gives the most free history**: annual edition URLs, plus flrules full rule history since 2006. Texas statutes are "current only" online. For Texas history, the session laws (enrolled bills on capitol.texas.gov) and the Texas Register are the trail. This makes the team's own hash-stamped snapshots the de facto Texas history.
- **Open States and LegiScan are useful only as a change radar** (bills touching chapter 651 or Fla. Stat. ch. 627 part XV) to trigger a re-fetch. They are not a text source.

### Gaps
- LegiScan API pricing and coverage were not retrieved.
- I did not verify whether flrules.org or the Texas SOS expose any machine-readable feed (RSS/XML).
- I did not verify the Florida Legislature's own bulk download options.
- I did not verify whether Florida § 11.2421 makes the online edition official.

## 4. FRBR applied to law; point-in-time (consolidated) law; effective dates, amendment, repeal and history

### Takeaway
Every mature system separates four things:
- the **work** (the provision as an abstract legal identity);
- the **expression** (its text as in force over a date interval);
- the **manifestation** (a particular file or format);
- the **item** (the copy you fetched).

Point-in-time is then modelled as dated expressions with start/end intervals, plus a list of amending sources. For a small team this reduces to: one file per provision version, or one provision file with a `versions:` list, each carrying `in_force_from` / `in_force_to` / `amended_by`. Layer-1 snapshots are the manifestation/item, carrying `retrieved_at` + `sha256`.

### Cited Findings
- **AKN and USLM.** AKN encodes expressions as `@version-date`, and the version omitted means "in force when resolved". — [AKN-NC](https://docs.oasis-open.org/legaldocml/akn-nc/v1.0/os/akn-nc-v1.0-os.html). USLM does the same with `@date` and keeps multiple versions side by side with `@startPeriod`/`@endPeriod`. — [USLM](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)
- **USLM separates version periods from legal effect.** Version periods "may not correspond to an effective date or repeal date". The time a text is valid as the consolidated text is distinct from when a provision takes legal effect or applies. — [USLM §8.4](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)
- **legislation.gov.uk** offers current, any date since the 1991 base date, enacted/made original, and `/prospective` (changes enacted but not yet in force). — [legislation.gov.uk URIs](https://www.legislation.gov.uk/developer/uris)
- **ELI** distinguishes adoption date (`date_document`), first entry into force, no-longer-in-force date and an in-force status, including "partially in force". — [schema.org ELI mappings](https://schema.org/legislationLegalForce)
- **Florida** splits edition from enrolled act: between editions the enrolled act controls. — [FL Preface](https://www.leg.state.fl.us/Statutes/Preface14.pdf)

### Inferences
- **Minimum date fields per provision version:**
  - `enacted` (or adopted)
  - `in_force_from`
  - `in_force_to` (null if current)
  - `applies_to` (a note for transition rules, e.g. "loans made on or after")
  - `status: in_force | repealed | prospective | expired`
  - `amended_by: [{source, effective}]`
  - `source_snapshot:` (the layer-1 file and its sha256)

  Keep `retrieved_at` **separate** from all legal dates. A fetch date is never an effective date. This is the single most common error in home-grown corpora (inference).
- **Add a `prospective` status.** Texas bills commonly take effect on 1 September after session, and Florida bills on 1 July or 1 October (background, unverified here). Enrolled but not yet effective text should live in the corpus as `status: prospective`, mirroring legislation.gov.uk.
- **For Florida, record the edition year and the session-law cite.** Because of the prima facie rule, record both `edition: 2025` and the session-law cite when the corpus text comes from an enrolled act newer than the adopted edition.
- **Use git for history, not as the model.** git history is excellent for "what changed in our copy and when". But dates in git are commit dates, not effective dates. Keep effective dates in data. The DC Code repository notes its history "may be rewritten". It is a convenience copy, so don't rely on git history as legal provenance (see §6).

### Gaps
- I did not retrieve legislation.gov.uk's "effects" / "changes to legislation" model (unapplied effects, which are the honest flag that a consolidation is behind). Background, unverified here: legislation.gov.uk shows a "changes not yet applied" warning. A small team should borrow it as a `consolidation_lag:` note.

## 5. Provision granularity, stable IDs across renumbering, definitions and cross-references

### Takeaway
Store **the section as the unit of source text**, and annotate at **the smallest citable unit that carries an independent rule**, usually the subsection, sometimes the paragraph. Use a derived citation path (temporalId/eId style) that may change, plus an opaque, never-reused stable ID (id/wId style). Treat definitions as first-class provisions, and cross-references as explicit, typed links.

### Cited Findings
- **Dual identity is the standard answer to renumbering.**
  - USLM: `@id` "must be preserved" when an element moves, and "should have no relation to the number that is subject to renumbering". `@temporalId` is recomputed from the current hierarchy on every save. — [USLM §12.2–12.3](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)
  - AKN: the eId changes on renumbering, and the wId "never changes". — [AKN-NC](https://docs.oasis-open.org/legaldocml/akn-nc/v1.0/os/akn-nc-v1.0-os.html)
- **USLM drops higher levels from the path when sections are unique.** It uses "s1" rather than "p1_d1_s1". That supports IDs keyed on section number, not chapter or subchapter. — [USLM §12.3](https://usc-cdn.house.gov/download/resources/USLM-User-Guide.pdf)
- **legislation.gov.uk addresses down to subsection and paragraph** (`/section/1/1/ba`) and returns 404 for nonexistent divisions. — [legislation.gov.uk URIs](https://www.legislation.gov.uk/developer/uris)

### Inferences
- **Granularity rule of thumb.** One annotation per subsection (`651.161(b)`). Split to paragraph only when paragraphs carry separate obligations, deadlines or numbers (for example a list of required notice contents). Don't split definitions lists item by item unless they are cited individually. "A few hundred provisions per state" is consistent with subsection-level annotation of the core chapters.
- **Stable-ID policy.**
  - `id` is opaque (e.g. a short ULID or `tx-ins-0041`), assigned once and never reused.
  - `cite` is the current citation.
  - `former_cites: [...]` records citations the provision used to have.
  - On renumbering, keep `id`, update `cite`, append to `former_cites`.
  - On substantive replacement, start a new version of the same `id`.
  - On repeal, keep `id` with `status: repealed`.
  - A replacement section with a new rule gets a new `id` with `supersedes:` pointing at the old one.

  Texas and Florida codes are rarely renumbered wholesale, so the citation-as-ID approach mostly works. The opaque ID is insurance for annotations, counsel memos and code references that must survive the edge cases.
- **Definitions.** Store each defined term as its own provision (`TX Ins 651.001(4) "premium finance agreement"`). In other provisions, link with `uses_terms: [...]`. This lets a definition change ripple to every dependent annotation, which is the review set to re-check.
- **Cross-references.** Use typed links in YAML: `refs: [{to: "tx.ins.651.162", type: cites | subject_to | notwithstanding | defines}]`. Resolve them by script. A dangling link means the target is missing or renumbered, and CI should fail on it. This is the USLM "resolver" idea reduced to a lint check.

### Gaps
- I found no published empirical study of renumbering frequency in the Texas Insurance Code or Florida Statutes.

## 6. Hashing and fingerprinting sources to detect change; diffing amended statutes

### Takeaway
None of the standards prescribes hashing. That is a practical layer the team adds. The working pattern is:
1. keep the raw fetched bytes;
2. hash a **normalized** text extraction, not the raw HTML or PDF, which change for cosmetic reasons;
3. re-fetch on a schedule or when a bill-tracking signal fires;
4. diff at the provision level.

### Cited Findings
- **The DC Council and Open Law Library run the official DC Code through git.** Their tools compile enacted laws into XML published on GitHub. — [Route Fifty](https://route-fifty.com/management/2018/12/dc-code-meets-open-government-on-github/303406); [DCCouncil GitHub](https://github.com/DCCouncil)
- **Each code-update instruction is a separate commit.** The update-chart project says this, while also warning that the repository's history may be rewritten and pointing data consumers to the canonical repository first. — [dc-code-update-chart](https://awesome.ecosyste.ms/projects/github.com%2Fjoshdata%2Fdc-code-update-chart)
- **A citizen-submitted correction to the DC Code was accepted via pull request** (2018). — [Ars Technica via Wayback](https://webcf.waybackmachine.org/web/20211001074126/https://arstechnica.com/tech-policy/2018/11/how-i-changed-the-law-with-a-github-pull-request)
- **Texas publishes no change log.** Its site states only a "current through" session marker. — [TX statutes information](http://statutes.capitol.texas.gov/information/). That marker is the cheapest change signal: when it moves, re-fetch.
- **Texas TAC and Florida FAC carry per-rule histories** (the Texas Register tab, and FAC history notes), which can be parsed as change signals. — [SOS guide](https://www.sos.texas.gov/texreg/guides/view-search-TAC.pdf); [UF guide](https://guides.law.ufl.edu/floridaadminlaw/rules)

### Inferences
- **Store two hashes per layer-1 snapshot:**
  - `sha256_raw` over the bytes fetched, for provenance;
  - `sha256_text` over normalized text, for change detection. Normalize by extracting text, applying Unicode NFC, collapsing whitespace, standardizing quotes and dashes, and stripping page headers, footers and "current through" banners.

  Hash per provision as well (`text_sha256` in each layer-2 file). An annotation then records the provision hash it was written against, and CI flags any annotation whose provision hash no longer matches. That is the "stale annotation" alarm, and it is the highest-value automation here.
- **Diffing.** A word-level diff (`git diff --word-diff`) of normalized provision text is enough at this scale. Statutory amendments are mostly substitutions and insertions inside a subsection.
- **Avoid hashing PDFs** (metadata and timestamps change), or hash them only as `raw`.

### Gaps
- I found no published normalization standard for legal text fingerprinting. The recipe above is an inference.

## 7. Real-world small-scale examples (Rules as Code, statutes in git, Catala) and lessons

### Takeaway
The working examples all keep **the verbatim legal text and the interpretation side by side, per article or section, in plain text under version control**. Catala's literate style (law text interleaved with code, annotated "article by article") and the DC Code in git are the clearest precedents. None needed AKN or LegalRuleML to be useful.

### Cited Findings
- **Catala annotates the legal text itself.** "By annotating each line of the legislative text with its meaning in terms of code…", the team then works "article by article, in your favorite text editor". The compiler produces a lawyer-readable PDF. Its default logic "mimics the logical structure of the law" (base case plus exceptions), and it was evaluated on parts of the US Internal Revenue Code and French family benefits. — [Catala GitHub](https://github.com/catalalang/catala); [Catala paper, arXiv 2103.03198](https://arxiv.org/abs/2103.03198v2); [Microsoft Research](https://www.microsoft.com/en-us/research/publication/catala-a-programming-language-for-the-law/)
- **DC Code.** The authoritative code is maintained as XML in git, and enacted laws are compiled into it by tooling. — [Route Fifty](https://route-fifty.com/management/2018/12/dc-code-meets-open-government-on-github/303406); [DCCouncil/law-html](https://github.com/DCCouncil/law-html)
- **The unofficial `openlawdc/simple` repository** shows a community copy can coexist with the official one, but it must be labelled unofficial. — [openlawdc/simple](https://github.com/openlawdc/simple)
- **Formal rule languages stay in research.** LegalRuleML's documented uses are academic (see §2). — [arXiv 2505.01944](https://arxiv.org/html/2505.01944v1)

### Inferences
- **Lessons for this corpus:**
  1. Keep verbatim text and annotation in the same unit, and keep the text immutable once captured (layer 1). Annotation edits must never touch layer-1 bytes.
  2. Label every file's authority honestly: `official: false` and `publisher: Texas Legislative Council, statutes site` vs `enrolled act`.
  3. Model exceptions explicitly (Catala's default logic). The plain-YAML version is an `exceptions:` / `overridden_by:` field.
  4. Let tooling, not people, maintain derived fields (cite paths, hashes, reverse links), as Open Law Library's compiler does.
  5. Git is the review surface (PRs on amendments), not the legal record.
- I found no small company publicly describing a premium-finance or insurance-regulation corpus. The closest precedents are government Rules-as-Code teams and Catala.

### Gaps
- I did not retrieve the US Code-in-git projects (for example unitedstates/uscode or GovTrack scripts) or specific Rules-as-Code team write-ups (NZ, NSW, OpenFisca). The lessons above rely on Catala and DC.

---

## Verdict: adopt / borrow the idea / skip (a few thousand provisions, plain files in git)

**Adopt (do this as-is)**
- **Dual identifiers per provision.** An opaque, permanent `id` plus a recomputable `cite`, with `former_cites`. This is the USLM `@id`/`@temporalId` and AKN wId/eId pattern.
- **A hierarchical, jurisdiction-first citation slug**, USLM/legislation.gov.uk style (`us-tx/ins/651.161/b`), with an optional `@YYYY-MM-DD` for historical versions.
- **Dated expressions** with `in_force_from` / `in_force_to` / `status` (`in_force | prospective | repealed | expired`) and `amended_by`. Keep these strictly separate from `retrieved_at`.
- **Two hashes per snapshot (raw bytes and normalized text) and a hash per provision.** Annotations pin the provision hash they were written against, and CI flags stale ones.
- **Typed cross-reference and definition links**, checked by a lint that fails on dangling targets.
- **Honest authority labels** (official vs unofficial publisher; Florida edition year vs enrolled act).

**Borrow the idea (in YAML, not the format)**
- The AKN FRBR split: work → expression `@date` → manifestation file.
- AKN `lifecycle` events and `passiveModifications`, as an `amended_by` list per provision.
- legislation.gov.uk `/enacted` and `/prospective`, and a "changes not yet applied" (`consolidation_lag`) flag.
- ELI's "partially in force" status and adoption vs entry-into-force dates.
- LegalRuleML's metadata: `modality`, `bearer`, `authority`, `jurisdiction`, `overrides`/`overridden_by`, and applicability periods.
- Catala's literate layout: verbatim text and annotation in one file per article.

**Skip (overkill here)**
- Akoma Ntoso or USLM XML authoring, schemas and resolvers.
- LegalRuleML XML and defeasible reasoners. There is no production precedent, and human annotation is cheaper at this size.
- The full ELI RDF ontology and triple store.
- Modelling amending acts' active modifications.
- Treating git history as legal provenance.
- Open States and LegiScan as text sources. Use them only as bill-change alerts, if at all.
