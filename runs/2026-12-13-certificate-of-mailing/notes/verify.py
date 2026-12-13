import json,os,re
D='/tmp/claude-0/s/290584658222/scratchpad/td0005'
def norm(s): return ' '.join(s.split())
rows=json.load(open(D+'/quotes.json'))
findings=norm(open(D+'/findings.md',encoding='utf-8').read())
ok=bad=0
for r in rows:
    for f,s in r['quotes']:
        raw=open(D+'/primary/'+f,encoding='utf-8').read()
        hdr=raw.split('\n')[:2]
        assert hdr[0].startswith('URL: ') and hdr[1]=='RETRIEVED: 2026-12-13', f
        in_file = norm(s) in norm(raw)
        in_find = norm(s).replace('|','\\|') in findings
        if in_file and in_find: ok+=1
        else: bad+=1; print('FAIL',r['n'],f,in_file,in_find,s[:80])
print(f'quotes checked: {ok+bad}; present in source file AND in findings.md: {ok}; failures: {bad}')
t=open(D+'/primary/tx-ins-651.txt',encoding='utf-8').read().lower()
print('T3 term counts in tx-ins-651.txt:',{w:t.count(w) for w in ['certif','registered','proof of mail','postmark','electronic']})
l=open(D+'/primary/lob-help-llms-full.txt',encoding='utf-8').read().lower()
print('B1 Lob help counts:',{w:l.count(w) for w in ['certificate of mailing','3817','3665','affidavit']})
