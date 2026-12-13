import re,sys,os,unicodedata
D='/tmp/claude-0/s/290584658222/scratchpad/td0005/'
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    for a,b in [('‘',"'"),('’',"'"),('“','"'),('”','"'),('–','-'),('—','-'),(' ',' '),('**','')]:
        s=s.replace(a,b)
    return re.sub(r'\s+',' ',s).strip().lower()
rows=[l for l in open(D+'ledger-for-review.md') if l.startswith('| ') and re.match(r'\| [A-Z]',l) and not l.startswith('| #')]
for l in rows:
    c=[x.strip() for x in l.strip().strip('|').split(' | ')]
    rid,quote,files=c[0],c[4],c[5]
    fl=[f.strip() for f in files.split(',') if f.strip().endswith('.txt')]
    if not fl: print(rid,'NOFILE'); continue
    txt=' '.join(norm(open(D+'primary/'+f,errors='replace').read()) for f in fl)
    frags=[q.strip().strip('"') for q in re.split(r'"\s*/\s*"',quote)]
    for q in frags:
        n=norm(q)
        ok=n in txt
        if not ok:
            # find longest prefix match
            k=len(n)
            while k>10 and n[:k] not in txt: k-=5
            print(rid,'MISS',repr(q[:80]),'prefix ok to',k,'of',len(n))
        else: print(rid,'OK',len(n))
