"""Write the TD-0018 findings under OQ-0001 in questions/TX.md, every quote sliced from a source file by script.

Run once from the repo root:  python3 runs/2026-12-13-county-mutual-authorization/notes/build_findings.py
Each quote is found by a unique start anchor and an end anchor in the whitespace-normalised text; the
script stops if an anchor is missing or the start is not unique. OCR'd historical files keep their OCR
spelling (e.g. "man- aging", "clarity" for "clarify"); the findings say so.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUN = "runs/2026-12-13-county-mutual-authorization/primary"
S = "sources/TX"


def text(rel):
    raw = (ROOT / rel).read_text(errors="replace")
    raw = raw.split("---\n", 2)[2] if rel.startswith("sources/") else raw.split("\n", 3)[3]
    return " ".join(raw.split())


def q(rel, start, end):
    t = text(rel)
    i = t.find(start)
    if i < 0 or t.find(start, i + 1) >= 0:
        sys.exit(f"start anchor missing or not unique in {rel}: {start!r}")
    j = t.find(end, i)
    if j < 0:
        sys.exit(f"end anchor missing in {rel}: {end!r}")
    return t[i:j + len(end)]


Q = {
    "b": q(f"{S}/IN651/651.165.md", "(b) An insurance premium finance company shall notify and fund", "managing general agent."),
    "c": q(f"{S}/IN651/651.165.md", "(c) Notice required under this section", "insurance premium finance company."),
    "r": q(f"{S}/TAC25/25.64.md", "Accordingly, notice to an insurance agent", "notify an agent or managing general agent."),
    "frm": q(f"{S}/IN651/651.151.md", "(a) A premium finance agreement must be in writing", "approved by the commissioner."),
    "nop": q(f"{S}/TAC25/25.31.md", "(e) The format of the Notice of Premium Finance Agreement form", "Person to whom the funds were paid."),
    "f": q(f"{S}/IN651/651.162.md", "(f) If the insurance premium finance company failed to comply", "to the producing agent."),
    "five": q(f"{S}/TAC25/25.44.md", "Reasonable time for processing", "within five working days after acceptance."),
    "old": q(f"{RUN}/Court_ServiceFinance_v_Adriatic_46SW3d436_Waco2001.txt", "Accordingly, notice to an insurance agent", "Insurance Code, Article 24.22."),
    "1989": q(f"{RUN}/SB1302_71R_1989_SessionLaw_ch690_OCR.txt", "Provided, however, the premium finance company shall notify", "managing general agent."),
    "sra": q(f"{RUN}/SB1302_71R_1989_SRC_enrolled_bill_analysis_OCR.txt", "unless authorized in writing by the county mutual to notify", "appointed by the county mutual insurance company."),
    "1994": q(f"{RUN}/TexReg_19TexReg9276_1994-11-22_ch25_proposal_OCR.txt", "Accordingly, Notice to an insurance agent", "Insurance Code, Article 24.22."),
    "1995": q(f"{RUN}/TexReg_20TexReg3335-3343_1995-05-05_ch25_adoption_OCR.txt", "The premium finance company may", "only if authorized in writing by county mutuals."),
}


def s(k):
    return f'"{Q[k]}"'


FINDINGS = f"""
### Research findings (TD-0018, 2026-12-13)

Researched and then reviewed by a separate pass that saw only the claims and their sources. Only claims
that survived review are below; the claim ledger, the review and every source text are in
`runs/2026-12-13-county-mutual-authorization/`. Grades: VERIFIED (re-opened at the source and quote
confirmed), CORRECTED (narrowed by the reviewer; the narrowed claim is what is stated), INFERRED (our
reading, labelled). The 1989 and 1994-95 documents are scans read by OCR, and their quotes keep the OCR
spelling. Not legal advice.

**The text**

1. The exception turns on one condition: §651.165(b) (TX-P-0051): {s("b")} *Reviewer: VERIFIED.*
2. Nothing in ch. 651, 28 TAC ch. 25, Ins. Code ch. 912 (county mutuals) or ch. 4053 (MGAs) sets a form,
   scope, duration, naming or revocation rule for the authorization, or asks for one per agreement, per
   policy or per agent. "County mutual" appears in ch. 651 only in §651.165(b), and in ch. 25 only in
   §25.64. *Reviewer: VERIFIED (verified absence, re-checked).*
3. Where the law wants a prescribed form or per-agreement contents, it says so: §651.151(a): {s("frm")}
   and §25.31(e): {s("nop")} Reading the authorization's silence as deliberate is our inference.
   *Reviewer: CORRECTED (contrast labelled INFERRED).*
4. The rule repeats the condition for notice only. §25.64(b) (TX-P-0035): {s("r")} The rule's silence on
   "fund" neither narrows nor adds to the statute. *Reviewer: VERIFIED.*
5. The 31-day deadline attaches to the notice, not to the authorization: {s("c")} Funding has its own
   clock, §25.44: {s("five")} *Reviewer: VERIFIED.*

**How the clause came about**

6. Before 1989, notice to an agent or MGA never counted. The old rule (former 28 TAC §25.509, 1986, as
   quoted in Service Finance v. Adriatic, 46 S.W.3d 436 (Tex. App.—Waco 2001)): {s("old")} *Reviewer:
   VERIFIED (new authority).*
7. Acts 1989, 71st Leg., ch. 690 (S.B. 1302), added the county-mutual exception in a Senate committee
   substitute: {s("1989")} The Senate bill analysis described the payees as {s("sra")} That phrase is in
   the analysis, not the statute. The clause was carried without change of substance through H.B. 1632
   (1997) and the nonsubstantive 2003 recodification into §651.165. *Reviewer: VERIFIED.*
8. TDI's 1994 proposal of §25.64(b) had no county-mutual sentence ({s("1994")}); TDI added it at
   adoption in answer to comment, saying {s("1995")} (20 TexReg 3341, 1995). Neither preamble discusses
   blanket or per-agreement authorizations. *Reviewer: VERIFIED (1994 text is new authority).*

**What is not there**

9. No Texas court decision, attorney general opinion, TDI bulletin or commissioner's order construes the
   clause. Southern County Mutual Ins. Co. v. Surety Bank, 270 S.W.3d 684 (Tex. App.—Fort Worth 2008),
   involved a premium finance company that funded a managing agent and gave notice to the insurer, but
   the court did not discuss the clause or whether a written authorization existed, so it is not
   authority that funding an MGA was allowed. *Reviewer: CORRECTED (narrowed).*

**What is at stake**

10. If we did not comply with §651.165, the insurer may refund the unearned premium to the agent instead
    of us. §651.162(f): {s("f")} The risk is to recovering unearned premium and to examination findings,
    not to the loan's validity. *Reviewer: VERIFIED.*

**Limits the text itself puts on an authorization** (our readings, INFERRED, which the reviewer reached
independently):
- It must be given by the county mutual. A writing signed by an MGA in its own name, the MGA's contract
  with the county mutual, or the MGA's powers under ch. 4053 do not qualify on their face.
- It covers only the acts it names ("notify or fund" is either/or). If it covers funding only, notice
  still goes to the county mutual.
- It covers only the agents or MGAs within its terms. The text does not require them to be named.
- It must be in effect and received before the agent or MGA is notified or funded.
- The text says nothing about revocation; read in the present tense, a revoked writing stops covering
  later acts.

**For counsel (ambiguous, not clear text):**
- Can an MGA sign as the county mutual's agent when it is also the payee?
- Does "agent" mean only agents the county mutual appointed (as the 1989 analysis says)?
- Is a writing that names no agents ("any of our agents") enough?
- What does a revocation do to loans accepted but not yet funded?
- Does an electronic signature satisfy "in writing"? Probably yes, but not verified.

**Reviewer's confidence:** medium-high. The text is short, the absence of any per-loan or form
requirement was checked across chs. 651, 912, 4053 and 28 TAC ch. 25, and the history from 1986 to 1995 is
consistent. Not high, because nothing construes the clause and the signatory questions are open.

**Recommendation (for Tripp to accept or reject):** answer OQ-0001 yes. One standing written
authorization per county mutual is enough under §651.165(b), so BR-0022's "written authorization on
file" can be one document per county mutual. No change to BR-0022 is needed. Record for each authorization
who signed for the county mutual, which agents or MGAs it covers, whether it covers notice, funding or
both, its effective date and any revocation. Have the payout gate and the NOPFA routing check the act and
the payee against it. Ask for authorizations signed by a county mutual officer, naming the MGA or agents
and covering both acts. That keeps us clear of the open signatory and naming questions without asking
counsel first. Take the five counsel questions to counsel only if a county mutual will sign only through its
MGA or refuses to name payees.
"""


def main():
    qf = ROOT / "questions/TX.md"
    qt = qf.read_text()
    if "Research findings (TD-0018" not in qt:
        marker = "\n## OQ-0002 "
        if qt.count(marker) != 1:
            sys.exit("OQ-0002 heading not found exactly once")
        qt = qt.replace(marker, "\n" + FINDINGS.strip("\n") + "\n" + marker)
        qf.write_text(qt)
    flat = " ".join(qf.read_text().split())
    for k, v in Q.items():
        assert v in flat, k
    print(f"{len(Q)} quotes placed and re-checked")


if __name__ == "__main__":
    main()
