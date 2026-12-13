import re,html,sys
src,url,out=sys.argv[1:4]
t=open(src,errors='replace').read()
t=re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>',' ',t)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'[ \t\r\f\v]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
open(out,'w').write('URL: '+url+'\nRETRIEVED: 2026-12-13\n\n'+t.strip()+'\n')
