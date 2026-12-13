import json,os,re,subprocess
D='/tmp/claude-0/s/290584658222/scratchpad/td0018'
R=json.load(open(D+'/ledger.json'))
names={'A':'A. Texas statute and rule text','B':'B. History (session laws, art. 24.22, bill analyses, Texas Register)','C':'C. County mutual / MGA / agent law','D':'D. TDI guidance and commissioner\'s orders','E':'E. Courts'}
esc=lambda s: s.replace('|','\\|')
out=[open(D+'/scripts/prose_top.md').read(),'## Claim ledger\n\nColumns: # | Claim | Source (tier) | Locator | Exact quote | Source file (in `primary/`) | Source date | Grade\n']
for sec in 'ABCDE':
    out.append(f'\n### {names[sec]}\n\n| # | Claim | Source (tier) | Locator | Exact quote | Source file | Source date | Grade |\n|---|---|---|---|---|---|---|---|')
    for i,r in enumerate(R,1):
        if r['sec']!=sec: continue
        out.append(f"| {i} | {esc(r['claim'])} | {esc(r['tier'])} | {esc(r['loc'])} | \"{esc(r['quote'])}\" | {r['file']} | {r['date']} | {r['grade']} |")
out.append('\n'+open(D+'/scripts/prose_bottom.md').read())
# sources list
src=[]
for f in sorted(os.listdir(D+'/primary')):
    u=open(D+'/primary/'+f,encoding='utf-8',errors='replace').readline().strip()[5:]
    src.append(f'- `{f}` -> {u}')
out.append('\n## Sources (file in `'+D+'/primary/` -> URL)\n\n'+'\n'.join(src))
v=subprocess.run(['python3','-I',D+'/scripts/verify.py'],capture_output=True,text=True).stdout.strip()
out.append('\n## Quote verification\n\n`python3 -I '+D+'/scripts/verify.py` re-reads each cited file, collapses whitespace, and checks that each ledger quote appears verbatim. Result:\n\n```\n'+v+'\n```\n')
open(D+'/findings.md','w').write('\n'.join(out))
print(len('\n'.join(out)))
