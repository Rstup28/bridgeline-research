import sys, html
from html.parser import HTMLParser
BLOCK={'p','div','br','li','tr','h1','h2','h3','h4','h5','h6','table','section','article','dt','dd','td','th','blockquote','pre','ul','ol','header','footer','title'}
SKIP={'script','style','noscript','svg','head'}
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in SKIP: s.skip+=1
        elif t in BLOCK: s.out.append('\n')
    def handle_endtag(s,t):
        if t in SKIP: s.skip=max(0,s.skip-1)
        elif t in BLOCK: s.out.append('\n')
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
p=P(); p.feed(open(sys.argv[1],encoding='utf-8',errors='replace').read())
txt=''.join(p.out)
lines=[' '.join(l.split()) for l in txt.split('\n')]
res=[];blank=0
for l in lines:
    if l: res.append(l); blank=0
    elif not blank: res.append(''); blank=1
print('\n'.join(res).strip())
