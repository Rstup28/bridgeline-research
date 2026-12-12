#!/usr/bin/env bash
set -u
cd "/c/Users/TrippStup/Projects/Bridgeline/compliance-agent"
PY=.venv/Scripts/python.exe
OUT=outputs/TX/crosscheck

run () {
  local f="$1"; shift
  local verb="$1"; shift
  echo "=== $f ===" >&2
  timeout 900 "$PY" cli.py "$verb" --jurisdiction TX "$@" > "$OUT/$f" 2>&1
  echo "--- done $f ---" >&2
}

run 20_complaints.txt ask \
"What records must a licensed insurance premium finance company in Texas keep of complaints, and of contacts with the insured? Address separately: (1) any requirement to maintain a complaint record or complaint log, and to whom complaints must be reported; (2) the record-of-contacts requirement in 28 TAC 25.61, quoting it verbatim and stating exactly which contacts it covers; (3) whether any federal consumer complaint requirement attaches to a COMMERCIAL premium finance transaction. State clearly where there is no requirement."

run 21_training.txt ask \
"What training is a licensed insurance premium finance company in Texas required to provide to its personnel? Address separately: (1) any training requirement in the premium finance act or 28 TAC Chapter 25; (2) the GLBA Safeguards Rule security awareness training requirement at 16 CFR 314.4; (3) any licensing, continuing education or qualification requirement applying to the company's officers or employees. State clearly where there is no requirement."

run 22_applicability.txt ask \
"For a COMMERCIAL insurance premium finance company in Texas whose borrowers are always business entities and never consumers, state whether each of the following applies, and on what authority: RESPA; ECOA and Regulation B; FCRA; FDCPA; TCPA; SCRA; UDAAP under the FTC Act and under Dodd-Frank; HMDA; GLBA including the Safeguards Rule and the Privacy Rule; Regulation E and the EFTA; CAN-SPAM; OFAC sanctions requirements; and the Bank Secrecy Act and anti-money laundering rules. For each, say APPLIES, DOES NOT APPLY, or PARTIALLY APPLIES, and give the specific exclusion or inclusion reason. Be precise about which ones turn on the commercial-purpose exclusion and which do not."

echo "ALL DONE" >&2
