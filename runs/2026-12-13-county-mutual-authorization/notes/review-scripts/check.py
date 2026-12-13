import re,sys,os,html
D='/tmp/claude-0/s/290584658222/scratchpad/td0018/'
def norm(s):
    s=html.unescape(s)
    s=s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('\xa0',' ')
    return re.sub(r'\s+',' ',s).strip()
for line in open(D+'ledger-for-review.md'):
    if not re.match(r'\| \d+ \|',line): continue
    cells=[c.strip() for c in line.strip().strip('|').split(' | ')]
    if len(cells)<8: print('PARSE',cells[0],len(cells)); continue
    n,claim,src,loc,quote,f,date,g=cells[:8]
    q=quote[1:-1] if quote.startswith('"') and quote.endswith('"') else quote
    p=D+'primary/'+f
    if not os.path.exists(p): print(n,'NOFILE',f); continue
    t=open(p,errors='replace').read()
    raw=norm(t); 
    # also strip tags for htm
    st=norm(re.sub(r'<[^>]+>','',t))
    qq=norm(q)
    ok = qq in raw or qq in st
    if ok:
        print(n,'OK',f,'| URL:',t.splitlines()[0][:100])
    else:
        # find longest prefix match
        k=len(qq)
        while k>10 and qq[:k] not in raw and qq[:k] not in st: k-=10
        print(n,'MISS',f,'prefix-matched',k,'of',len(qq),'| next:',qq[k:k+80])
