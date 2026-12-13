import json,re
P='/tmp/claude-0/s/290584658222/scratchpad/td0018/primary/'
R=json.load(open('/tmp/claude-0/s/290584658222/scratchpad/td0018/ledger.json'))
n=lambda s: re.sub(r'\s+',' ',s.replace('�','')).strip()
ok=bad=0
for i,r in enumerate(R,1):
    if not r['quote']: continue
    t=n(open(P+r['file'],encoding='utf-8',errors='replace').read())
    if n(r['quote']) in t: ok+=1
    else: bad+=1; print('FAIL row',i,r['file'])
for f in __import__('os').listdir(P):
    L=open(P+f,encoding='utf-8',errors='replace').read().split('\n')
    assert L[0].startswith('URL: ') and L[1]=='RETRIEVED: 2026-12-13' and L[2]=='', f
print(f'quotes checked: {ok+bad}; found verbatim (whitespace-normalised): {ok}; failed: {bad}; all primary files have URL/RETRIEVED/blank header')
