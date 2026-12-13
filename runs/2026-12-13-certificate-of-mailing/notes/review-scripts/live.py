import re,html,sys,unicodedata
sys.path.insert(0,'')
def norm(s):
    s=html.unescape(re.sub(r'<[^>]+>',' ',s))
    s=unicodedata.normalize('NFKC',s)
    for a,b in [('‘',"'"),('’',"'"),('“','"'),('”','"'),('–','-'),('—','-'),(' ',' '),('**','')]:
        s=s.replace(a,b)
    return re.sub(r'\s+',' ',s).strip().lower()
f=sys.argv[1]; t=norm(open(f,errors='replace').read())
for q in sys.argv[2:]:
    print('OK ' if norm(q) in t else 'MISS', q[:70])
