"""Write the TD-0005 findings into the corpus, with every quote sliced out of a source file by script.

Writes:
  - provisions TX-P-0154..0156 (Tex. Ins. Code 35.001(2), 35.004(b), 35.004(l)) into provisions/TX/cancellation.md
  - a "Research findings" section under OQ-0016 in questions/TX.md
Run once from the repo root:  python3 runs/2026-12-13-certificate-of-mailing/notes/build_findings.py
Each quote is located by a start and an end anchor in the whitespace-normalised source text; the
script stops if an anchor is missing or the start anchor is not unique.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUN = "runs/2026-12-13-certificate-of-mailing/primary"


def text(rel):
    raw = (ROOT / rel).read_text(errors="replace")
    if rel.startswith("sources/"):
        raw = raw.split("---\n", 2)[2]
    else:  # run files: drop the URL / RETRIEVED header lines
        raw = raw.split("\n", 3)[3]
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


S = "sources/TX"
DMM = f"{RUN}/usps-dmm-503.txt"
Q = {
    # Texas statute and rules (held in sources/)
    "651b": q(f"{S}/IN651/651.161.md", "The stated time may not", "the notice is mailed."),
    "2558": q(f"{S}/TAC25/25.58.md", "provide evidence to an examiner", "the notice was mailed."),
    "2584": q(f"{S}/TAC25/25.84.md", "The individual's file shall contain", "cancellation notices."),
    "2585": q(f"{S}/TAC25/25.85.md", "These documents shall be retained", "final entry is made thereon."),
    "35_1": q(f"{S}/IN35/35.001.md", '(2) "Regulated entity" means', "regulated by the department"),
    "35_b": q(f"{S}/IN35/35.004.md", "(b) Delivery of a written communication", "or certified mail."),
    "35_l": q(f"{S}/IN35/35.004.md", "(l) A notice of the cancellation", "another nonelectronic form."),
    # USPS
    "dmm1": q(DMM, "may be presented only at the time of mailing and provide evidence that individual", "does not retain copies of either form."),
    "dmm2": q(DMM, "specify only the number of identical-weight pieces", "mailed to a particular address."),
    "pb17": q(f"{RUN}/usps-pb22717.txt", "Although this revision will not be published", "the standard is effective immediately."),
    # Texas courts
    "bd1": q(f"{RUN}/txcourt-bankdirect.txt", "BankDirect missed a statutory", "not a manner-of-service requirement."),
    "sud": q(f"{RUN}/txcase-sudduth-1970.txt", "Although the postal receipt tends", "notice of cancellation was mailed on April 11."),
    "sud2": q(f"{RUN}/txcase-sudduth-1970.txt", "is some evidence that no such letter was mailed", "no such letter was mailed"),
    "hc": q(f"{RUN}/txcase-harcon-1988.txt", "The return receipt in this case proves only", "does not prove the mailing of the notice."),
    "th": q(f"{RUN}/txcase-thomas-1994.txt", "When a letter, properly addressed", "duly received by the addressee."),
    # Vendor (LetterStream's own help pages)
    "ls1": q(f"{RUN}/letterstream-755.txt", "Certificate of Mailing is not available through the API", "in the LetterStream portal"),
    "ls2": q(f"{RUN}/letterstream-755.txt", "An additional $24.95 per job", "plus $2.45 per recipient."),
    "ls3": q(f"{RUN}/letterstream-450.txt", "Most mailings are fulfilled and mailed within 2 business days", "within 2 business days"),
    "ls4": q(f"{RUN}/letterstream-450.txt", "Jobs submitted during off-hours", "on the next business day"),
    "ls5": q(f"{RUN}/letterstream-695.txt", "Sent to a pre-sort company each evening.", "processing center that night."),
}


def show(k):
    return f'"{Q[k]}"'


PROVISIONS = f"""
## TX-P-0154 Ins. Code ch. 35: who is a "regulated entity" for electronic delivery

```yaml
source: TX-S-IN35.001
quote: '{Q["35_1"]}'
disposition: definition
flagged: Added 2026-12-13 from the TD-0005 review. The list that follows does not name premium finance
  companies; whether "person ... regulated by the department" reaches a licensed premium finance company
  is unresolved (OQ-0016 research findings).
```

Defines who may use ch. 35's electronic-delivery route. Whether it covers us is open.

## TX-P-0155 Ins. Code ch. 35: compliant electronic delivery equals a required mail method

```yaml
source: TX-S-IN35.004
quote: '{Q["35_b"]}'
disposition: unclear
question: OQ-0016
flagged: Added 2026-12-13 from the TD-0005 review. If ch. 35 reaches premium finance companies and the
  NOITC, it bears on TX-I-0001 (email is a courtesy only). Not decided; for Tripp, then counsel.
```

Read with TX-P-0154 and TX-P-0156. Nothing in the corpus relies on it yet.

## TX-P-0156 Ins. Code ch. 35: a cancellation notice still needs a paper copy

```yaml
source: TX-S-IN35.004
quote: '{Q["35_l"]}'
disposition: unclear
question: OQ-0016
flagged: Added 2026-12-13 from the TD-0005 review. Whether a NOITC or a premium finance NOC is "a notice
  of the cancellation or termination of a policy to which this section applies" is unresolved.
```

Even where ch. 35 applies, a cancellation notice goes on paper as well. It says nothing about proof of mailing.
"""

FINDINGS = f"""
### Research findings (TD-0005, 2026-12-13)

Also serves OQ-0007 (answered) and TX-I-0001. Researched and then reviewed by a separate pass that saw only
the claims and their sources. Only claims that survived review are below; the claim ledger, the review,
the corrections and every source text are in `runs/2026-12-13-certificate-of-mailing/`. Grades: VERIFIED
(re-opened at the source and quote confirmed), CORRECTED (narrowed by the reviewer; the narrowed claim is
what is stated), INFERRED (reasoning, inputs shown). Not legal advice.

**What a Certificate of Mailing is**

1. USPS issues it, postmarked at acceptance, on PS 3817 (one or two pieces at a counter) or a PS 3665 firm
   sheet (three or more). It proves presentation for mailing on that date to the listed address, not
   delivery, and USPS keeps no copy. DMM 503.5.1.1: {show("dmm1")} *Reviewer: VERIFIED.*
2. The bulk form PS 3606-D does not give per-recipient evidence, so it does not meet TX-I-0001.
   DMM 503.5.2.1: {show("dmm2")} *Reviewer: VERIFIED.*
3. USPS has also published an electronic Certificate of Mailing: a PS 3665 uploaded through PostalOne!,
   cleared by Business Mail Entry, returned as a signed PDF. It is built from the mailer's list, not from
   barcode scans. *Reviewer: VERIFIED (the "not from scans" part INFERRED).*
4. Postal Bulletin 22717 (12-10-26) changed who approves privately printed certificate forms: {show("pb17")}
   The online DMM did not yet show the change on 2026-12-13. *Reviewer: CORRECTED (new authority).*

**What Texas law requires and accepts**

5. The 10 days run from the actual mailing date. §651.161(b) (TX-P-0003): {show("651b")} The Supreme Court
   of Texas held a NOITC mailed a day after its printed date void: BankDirect Capital Finance, LLC v.
   Plasma Fab, LLC, No. 15-0635 (Tex. 2017). The holding is limited to the time period: {show("bd1")}
   Whether a defect in the manner of mailing can be cured was left open. *Reviewer: CORRECTED (narrowed).*
6. No Texas text requires a Certificate of Mailing. Ch. 651 contains no "certif", "registered",
   "postmark", "proof of mail" or "electronic" (scripted count, re-run by the reviewer). 25.58(a) asks only
   for records that {show("2558")} *Reviewer: VERIFIED.*
7. A certificate is evidence of mailing, not conclusive proof, and proves nothing about contents.
   Sudduth v. Commonwealth County Mutual Ins. Co., 454 S.W.2d 196 (Tex. 1970): {show("sud")} The Court
   also held that an addressee's denial of receipt {show("sud2")}. Har-Con Corp. v. Aetna Cas. & Sur. Co., 757 S.W.2d 153
   (Tex. App.—Houston [1st Dist.] 1988), a corporate insured, applied the same reasoning to a certified-mail
   green card: {show("hc")} Proof of mailing also starts a presumption of receipt, Thomas v. Ray, 889
   S.W.2d 237 (Tex. 1994): {show("th")} These are insurer-cancellation cases, not ch. 651 cases, read on
   unofficial hosts with no citator check. *Reviewer: CORRECTED (Sudduth's receipt was an insured-mail
   form, not a PS 3817; decided on summary judgment).*
8. What ties a certificate line to a specific notice is our own file, which the rules already require.
   25.84: {show("2584")} 25.85: {show("2585")} USPS keeps no copy (finding 1), so the certificate goes in
   this file for the same four years. *Reviewer: VERIFIED (new authority).*
9. Tex. Ins. Code ch. 35 may bear on delivery method; this is the one contrary authority the review found.
   §35.004(b): {show("35_b")} §35.004(l): {show("35_l")} Whether ch. 35 reaches a premium finance company
   (TX-P-0154) and a NOITC is unresolved (TX-P-0155, TX-P-0156). It does not undercut mailing on paper with
   a certificate, and it says nothing about proof of mailing. *Reviewer: VERIFIED (text); applicability open.*

**Vendors and the mailing lag (OQ-0016)** (vendor pages are the vendor's own claims)

10. LetterStream sells a real USPS certificate (PS 3665), web portal only: {show("ls1")} Price: {show("ls2")}
    It needs five or more First-Class recipients per job and must be added before payment.
    *Reviewer: VERIFIED.*
11. LetterStream's lag: {show("ls3")}; {show("ls4")}. Its mail is then {show("ls5")} So its "Mailed" status
    can come before USPS acceptance, and the certificate's postmark is the better mailing date.
    *Reviewer: VERIFIED (the last sentence INFERRED).*
12. Lob, Click2Mail and PostGrid offer their own mailing records, not a USPS certificate. No vendor checked
    offers a USPS certificate through an API. SimpleCertifiedMail, Certified Mail Labels and Stannp could
    not be checked. *Reviewer: VERIFIED (absence findings within the pages read).*
13. Postal delivery time: no Texas text counts from receipt (findings 5 and 6), so adding it is not
    required. It is only a buffer against a dispute over whether the notice was mailed (finding 7).
    *Reviewer: VERIFIED (text); the buffer point INFERRED.*

**Still open:**
- No Texas case after 2001 on proof of mailing under ch. 651 or former art. 24.17 was found in free sources;
  a Westlaw or Lexis check is still needed.
- Whether USPS will issue a certificate for LetterStream's presorted permit-imprint mail is unconfirmed
  (an old 2004 bar on bulk permit-imprint mail appears to be gone). Ask LetterStream or USPS.
- The rule text came from Cornell's copy (the Secretary of State's site was unreachable).
- Reviewer's confidence: medium-high on findings 5, 6 and 13 (plain text and a Supreme Court opinion read in
  full); medium overall (old case law without a citator check, Cornell copy of the rules, ch. 35 open).

**Recommendation (for Tripp to accept or reject):** answer OQ-0016 as follows. Postal delivery time is not
added. The 11 days in DEC-0002 count from the USPS postmark on the Certificate of Mailing, not from the
vendor's "Mailed" status, and the expected mailing date used to print the NOITC allows for LetterStream's
two business days plus the overnight presort hop. Because LetterStream offers the certificate only in its
portal, either the NOITC run goes through the portal or the vendor choice (views/mail-requirements.md)
weighs that gap. Keep the certificate and the notice copy in the account file for four years. Separately,
ask counsel whether ch. 35 applies to us (TX-P-0154).
"""


def main():
    prov = ROOT / "provisions/TX/cancellation.md"
    pt = prov.read_text()
    if "TX-P-0154" not in pt:
        prov.write_text(pt.rstrip("\n") + "\n" + PROVISIONS)
    qf = ROOT / "questions/TX.md"
    qt = qf.read_text()
    if "Research findings (TD-0005" not in qt:
        marker = "\n## OQ-0017 "
        if qt.count(marker) != 1:
            sys.exit("OQ-0017 heading not found exactly once")
        qt = qt.replace(marker, "\n" + FINDINGS.strip("\n") + "\n" + marker)
        qf.write_text(qt)
    # verify every quote is in its source once more, as written
    out = (ROOT / "questions/TX.md").read_text() + prov.read_text()
    flat = " ".join(out.split())
    for k, v in Q.items():
        assert v in flat, k
    print(f"{len(Q)} quotes placed and re-checked")


if __name__ == "__main__":
    main()
