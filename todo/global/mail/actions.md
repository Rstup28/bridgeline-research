# Action items: Global: mail

See [todo/README.md](../../README.md) for how this folder is organised.

## TD-0005 Research the Certificate of Mailing: what it is, who issues it, and which mail vendors provide it

```yaml
owner: Claude
kind: research
status: open
for: [OQ-0007, OQ-0016, TX-I-0001]
```

Feeds the mail vendor choice (views/mail-requirements.md) and DEC-0002.

First pass, 2026-12-13 (USPS sources: postalpro.usps.com/com, DMM revision in Postal Bulletin 22431):
a Certificate of Mailing is a USPS receipt, postmarked by USPS when the mail is handed over. It proves
the piece was presented for mailing on that date to that address; it does not prove delivery. USPS
keeps no copy, so we must keep ours. Forms: PS 3817 for one or two pieces at a retail counter; PS 3665
(a "firm sheet" listing each piece and address) for three or more, which can be submitted
electronically through PostalOne! with an EPS account. PS 3606-D (bulk) only counts identical pieces
and does not prove mailing to a particular address, so it is not enough for us. A mail vendor would
have to present our pieces on a 3665 firm sheet and return the stamped sheet, or an electronic
equivalent USPS issues, for each piece. Still to check: which vendors do this and in what form.

Researched and reviewed 2026-12-13: findings and a recommendation under OQ-0016 in questions/TX.md; sources
in runs/2026-12-13-certificate-of-mailing/. Left open for Tripp to close.
