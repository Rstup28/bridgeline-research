import re,sys,unicodedata
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    for a,b in [('‘',"'"),('’',"'"),('“','"'),('”','"'),('–','-'),('—','-'),(' ',' ')]: s=s.replace(a,b)
    return re.sub(r'\s+',' ',s).strip().lower()
Q=[('tx-ins-35.txt','"Regulated entity" means each insurer, organization, person, or program regulated by the department, including:'),
('tx-ins-35.txt','Delivery of a written communication in compliance with this section is equivalent to any delivery method required by law, including delivery by first class mail, first class mail, postage prepaid, or certified mail.'),
('tx-ins-35.txt','A notice of the cancellation or termination of a policy to which this section applies must be: (1) a written communication; and (2) delivered to a party: (A) by electronic means; and (B) in paper or another nonelectronic form.'),
('tac-28-25-84.txt','The individual\'s file shall contain copies of premium finance agreements, memoranda, notices of intent to cancel or computer printouts of such notices, and cancellation notices.'),
('tac-28-25-85.txt','These documents shall be retained for a period of four years from the date a final entry is made thereon.'),
('usps-pb22717.txt','Although this revision will not be published in the DMM until January 17, 2027, the standard is effective immediately.'),
('usps-pb22717.txt','Prior to use, mailers must send a sample of their privately printed form to the local postmaster or manager, Business Mail Entry, for review and approval of the form in writing.'),
('usps-pb22717.txt','Product Classification, Product Solutions, 12-10-26'),
('usps-dmm-503-live.txt','Prior to use, mailers must send a sample of their privately printed form to com_facsimile@usps.gov for review and approval.'),
('usps-dmm-503-live.txt','Mailers using Form 3606-D with a permit imprint mailing also may pay certificate of mailing fees, at the time of mailing, using the same permit imprint.'),
('usps-dmm-archive-20041209-s914.txt','A certificate of mailing cannot be issued for a bulk mailing paid with a permit imprint.'),
('usps-dmm-archive-20041209-s914.txt','Mailers using Form 3877 with a permit imprint mailing can pay certificate of mailing fees with permit imprint.'),
('txcase-harcon-1988.txt','The return receipt in this case proves only that some item was received at the address shown on the policy, and does not prove the mailing of the notice.'),
('txcase-harcon-1988.txt','757 S.W.2d 153'),
('txcase-rhymes-1975.txt','Testimony that the letter was not received by the insured is only evidence that the notice may never have in fact been mailed.'),
('txcase-thomas-1994.txt','When a letter, properly addressed and postage prepaid, is mailed, there exists a presumption that the notice was duly received by the addressee.'),
('txcase-thomas-1994.txt','This presumption may be rebutted by an offer of proof of nonreceipt.'),
('../primary/txcourt-bankdirect.txt','BankDirect missed a statutory time-period requirement, not a manner-of-service requirement.'),
('../primary/txcourt-bankdirect.txt','Roccaforte concerned the manner of timely notice, not the'),
('../primary/txcourt-bankdirect.txt','ON PETITION FOR REVIEW FROM THE COURT OF APPEALS FOR THE THIRD DISTRICT OF TEXAS'),
('../primary/txcase-sudduth-1970.txt','Post Office Department form showing that an item of insured mail addressed to plaintiffs'),
('../primary/txcase-sudduth-1970.txt','The receipt is not signed, moreover'),
('../primary/txcase-reyna-1973.txt','The jury by its answer did not find that the notice of cancellation'),
('../primary/txcourt-inac.txt','may use the same methods of mailing the notice to the insurer that are available to the insured'),
]
for f,q in Q:
    print('OK ' if norm(q) in norm(open(f,errors='replace').read()) else 'MISS',f,q[:60])
