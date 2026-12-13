import re, json, sys, os
D='/tmp/claude-0/s/290584658222/scratchpad/td0005'
P=D+'/primary/'
def norm(s): return ' '.join(s.split())
cache={}
def text(f):
    if f not in cache:
        cache[f]=norm(open(P+f,encoding='utf-8').read())
    return cache[f]
def q(f,start,end=None):
    t=text(f); s=norm(start)
    i=t.find(s)
    if i<0: raise SystemExit(f'START NOT FOUND in {f}: {start!r}')
    if end is None: return t[i:i+len(s)]
    e=norm(end); j=t.find(e,i)
    if j<0: raise SystemExit(f'END NOT FOUND in {f}: {end!r}')
    out=t[i:j+len(e)]
    if len(out)>900: raise SystemExit(f'TOO LONG {f} {start!r}')
    return out
exec(open(D+'/bin/rows.py',encoding='utf-8').read())
# build quotes
built=[]
for r in ROWS:
    qs=[]
    for spec in r.get('q',[]):
        qs.append((spec[0], q(*spec)))
    built.append((r,qs))
json.dump([{'n':r['n'],'quotes':[[f,s] for f,s in qs]} for r,qs in built],open(D+'/quotes.json','w'),indent=1,ensure_ascii=False)
# render
def esc(s): return s.replace('|','\\|').replace('\n',' ')
out=[]
cur=None
for r,qs in built:
    if r['sec']!=cur:
        cur=r['sec']; out.append(f"\n### {cur}\n")
        out.append('| # | Claim | Source (tier) | Locator | Exact quote | Source file in primary/ | Source date | Grade |')
        out.append('|---|---|---|---|---|---|---|---|')
    quotes=' / '.join('"'+esc(s)+'"' for f,s in qs) if qs else esc(r.get('noquote','(none)'))
    files=', '.join(sorted({f for f,s in qs})) if qs else esc(r.get('files','-'))
    out.append(f"| {r['n']} | {esc(r['claim'])} | {esc(r['src'])} | {esc(r['loc'])} | {quotes} | {files} | {esc(r['date'])} | {r['grade']} |")
open(D+'/ledger.md','w').write('\n'.join(out)+'\n')
print('rows',len(built))
