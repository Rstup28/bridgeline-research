import html,sys,importlib
E=html.escape
# Builds the workflow page from ../cards.yaml and ../decisions.yaml. Usage: python3 page/build.py <out.html>
import os, yaml
from types import SimpleNamespace as NS
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); sys.path.insert(0,HERE)
_c=yaml.safe_load(open(os.path.join(ROOT,'cards.yaml'))); _d=yaml.safe_load(open(os.path.join(ROOT,'decisions.yaml')))
flow=NS(**_c['flow']); exec1=NS(**_c['cards']); decisions1=NS(SETTLED=_d['settled'],OPEN=_d['open'],TODO=_d['todo'])
import chart as chartmod
# Phase 2: the error-case, hold and manual-path cards are drawn from model.yaml, so they have one source.
_m=yaml.safe_load(open(os.path.join(ROOT,'model.yaml')))
def _st(status,ui=None):
    a='tripp' if str(status).startswith('tripp') else 'draft'
    b={'exists':'today','partial':'change'}.get(str(ui).split()[0],'notbuilt') if ui else None
    return a+('+'+b if b else '')
def _act(items): return {'kind':'act','items':items,'kids':[]}
_scr={x['id']:x for x in _m['screens']}; _hold={h['id']:h for h in _m['holds']}
_ec=[]
for e in _m['error_cases']:
    h=_hold[e['hold']]; it=[[E(e['resolution']),_st(e['status'])]]
    if e.get('today'): it.append(['Today: '+E(e['today']),'today'])
    it.append([f"Worked from {h['id']} on the {E(_scr[h['screen']]['name'])} screen",_st(e['status'],h['ui'])])
    _ec.append({'kind':'br','t':e['id'],'trig':E(e['what']),'st':_st(e['status']),'cls':'err','kids':[_act(it)]})
_who=[]
for who,label in (('ops','Ops'),('agency','The agency'),('insured','The insured')):
    hs=[h for h in _m['holds'] if h['who']==who]
    if not hs: continue
    order=[];[order.append(h['screen']) for h in hs if h['screen'] not in order]
    sb=[]
    for sid in order:
        sc=_scr[sid]; it=[]
        for h in hs:
            if h['screen']!=sid: continue
            tail=f" <span class=\"k\">({E(str(h['note']))})</span>" if h.get('note') else ''
            it.append([f"<b>{h['id']}</b> {E(h['what'])}: {E(h['resolution'])}{tail}",_st(h.get('status','draft'))+'+'+{'exists':'today','partial':'change'}.get(str(h['ui']).split()[0],'notbuilt')])
        trig=E(sc['where'])+('. Today: '+E(sc['today']) if sc.get('today') else '')
        sb.append({'kind':'br','t':sc['name'],'trig':trig,'st':'draft+'+{'exists':'today','partial':'change'}.get(sc['status'],'notbuilt'),'cls':'','kids':[_act(it)]})
    _who.append({'kind':'br','t':label,'trig':f"{len(hs)} hold{'s' if len(hs)>1 else ''}",'st':'tripp' if all(h.get('status')=='tripp' for h in hs) else 'draft','cls':'','kids':[{'kind':'q','t':'Which screen?','kids':sb}]})
_mp=[{'kind':'br','t':f"{x['id']} {x['what']}",'trig':E(x.get('when','') or ('Today: '+x['today'])),'st':_st(x['status']),'cls':'',
      'kids':[_act([[E(x['how']),_st(x['status'])],['Today: '+E(x['today']),'today'],[f"Recorded on the {E(_scr[x['screen']]['name'])} screen",_st(x['status'],'partial' if _scr[x['screen']]['status']=='partial' else _scr[x['screen']]['status'])]])]} for x in _m['manual_paths']]
exec1.TREES['Error cases']={'kind':'q','t':'Which error case?','kids':_ec}
exec1.TREES['Ops holds and their screens']={'kind':'q','t':'Who resolves it?','kids':_who}
exec1.TREES['Manual paths']={'kind':'q','t':'Done outside the system','kids':_mp}
out=sys.argv[1]
ST={"known":("Handled","ok"),"partial":("Partly handled","pt"),"none":("No handling","no")}
pe=[e for e in flow.E if e[3]=="proper"]
er=''.join(f'<tr><td class="n"><span class="eb">{e[0]}</span></td><td><b>{E(e[1])}</b></td><td>{E(e[2])}</td><td>{E(e[4])}</td><td><span class="st {ST[e[5]][1]}">{ST[e[5]][0]}</span></td></tr>' for e in pe)
wv=''
for w in flow.W:
    ce=[e for e in flow.E if e[3]==w[0]]
    lst=''.join(f'<li><span class="eb">{e[0]}</span> {E(e[1])} <span class="k">({E(e[4])})</span></li>' for e in ce)
    wv+=f'<tr><td class="n">{w[0]}</td><td><b>{E(w[1])}</b><span class="k">{E(w[2])}</span></td><td>{E(w[3])}</td><td><ul class="el">{lst}</ul></td></tr>'
SP={"tripp":("Tripp","tp"),"today":("Today","cd"),"change":("Change","ch"),"notbuilt":("Not built","nb"),"restructure":("Restructure","rs"),"draft":("Draft: confirm","dr"),"open":("Open","op")}
def pill(st): return ''.join(f'<span class="sp {SP[x][1]}">{SP[x][0]}</span>' for x in st.split("+"))
def li(items): return ''.join(f'<li>{E(a)}</li>' for a in items)
def card_of(a): return 'Flow' if not any(a.startswith(t) for t in exec1.TREES) else next(t for t in exec1.TREES if a.startswith(t))
def logs(card):
    s=[x for x in decisions1.SETTLED if card_of(x[2])==card]; o=[x for x in decisions1.OPEN if card_of(x[2])==card]
    s.sort(key=lambda x:int(x[0][1:])); o.sort(key=lambda x:int(x[0][1:]))
    st=''.join(f'<tr><td class="n">{i}</td><td>{d}</td><td class="k">{E(a)}</td><td class="k">{E(src)}</td></tr>' for i,d,a,src in s)
    ot=''.join(f'<tr><td class="n">{i}</td><td>{d}</td><td class="k">{E(a)}</td><td class="k">{r}</td></tr>' for i,d,a,r in o)
    h=''
    if st: h+=f'<h4 class="lg">Settled decisions</h4><div class="scroll"><table class="dl"><thead><tr><th>#</th><th>Decision</th><th>Applies to</th><th>Source</th></tr></thead><tbody>{st}</tbody></table></div>'
    if ot: h+=f'<h4 class="lg">Open decisions</h4><div class="scroll"><table class="dl"><thead><tr><th>#</th><th>Question</th><th>Applies to</th><th>Where it stands</th></tr></thead><tbody>{ot}</tbody></table></div>'
    t=[x for x in getattr(decisions1,'TODO',[]) if card_of(x[2])==card]
    tt=''.join(f'<tr><td class="n">{i}</td><td>{d}</td><td class="k">{E(a)}</td></tr>' for i,d,a in t)
    if tt: h+=f'<h4 class="lg">To do</h4><div class="scroll"><table class="dl"><thead><tr><th>#</th><th>Item</th><th>Applies to</th></tr></thead><tbody>{tt}</tbody></table></div>'
    return h
def node(n):
    k=n["kind"]
    if k=="q": box=f'<div class="nd q">{E(n["t"])}</div>'
    elif k=="br": box=f'<div class="nd br {n["cls"]}"><b>{E(n["t"])}</b><span class="tl">Trigger {pill(n["st"])}</span><span class="tg">{n["trig"]}</span></div>'
    else: box='<div class="nd act"><span class="tl">Actions</span><ul>'+''.join(f'<li>{x} {pill(st)}</li>' for x,st in n["items"])+'</ul></div>'
    kids=''.join(f'<li>{node(c)}</li>' for c in n["kids"])
    return box+(f'<ul>{kids}</ul>' if kids else '')
cards='';rest=''
for chip,title,where,met,res,err,notes in sorted(exec1.EXEC,key=lambda e:0 if e[1].startswith('Gate') else 1):
    if title in exec1.TREES:
        ch=f'<span class="kc">{chip}</span>' if chip else ''
        tr=exec1.TREES[title]
        t='</div></div><div class="tw"><div class="dt">'.join(f'<ul class="rt"><li>{node(x)}</li></ul>' for x in (tr if isinstance(tr,list) else [tr]))
        nts=''.join(f'<li>{x}</li>' for x in exec1.TREE_NOTES.get(title,[]))
        gm=exec1.GATE_MATRIX.get(title)
        def cells(x):
            if isinstance(x,str): return f'<td colspan="4" class="mx">{x}</td>'
            if len(x)==2: return ''.join(f'<td colspan="2" class="mx">{v}</td>' for v in x)
            return ''.join(f'<td class="mx">{v}</td>' for v in x)
        gch=('<h4 class="lg">Its conditions, and what each needs by case</h4><p class="k">A loan is gross or split; each of its policies was financed off a quote or a binder, so one loan can mix. A cell spanning columns means the condition does not branch there. A per-policy condition is true when every policy is.</p><div class="scroll"><table class="dl mxt"><thead><tr class="stg"><th colspan="3"></th><th colspan="2" class="sb">Gross</th><th colspan="2" class="sb">Split</th><th colspan="2"></th></tr><tr><th>Condition</th><th>Read for</th><th>Branches on</th><th>Quote</th><th>Binder</th><th>Quote</th><th>Binder</th><th>Waiting on</th><th></th></tr></thead><tbody>'+''.join(f'<tr><td>{E(c)}</td><td class="k">{E(per)}</td><td class="k">{E(br)}</td>{cells(x)}<td class="k">{E(w)}</td><td>{pill(st)}</td></tr>' for c,per,br,x,w,st in gm)+'</tbody></table></div>') if gm else ''
        cards+=f'<section class="card"><h3>{ch}{E(title)}</h3><p class="k">{E(where)}. Waiver branches left out.</p><div class="tw"><div class="dt">{t}</div></div>{gch}<ol class="tnotes">{nts}</ol>{logs(title)}</section>'
        continue
    ch=f'<span class="kc">{chip}</span>' if chip else ''
    m=''.join(f'<li>{E(t)} {pill(st)}</li>' for t,st in met)
    r=''.join(f'<li><b>{E(c)}</b> {pill(st)}<ul>{li(a)}</ul></li>' for c,a,st in res) or '<li class="k">None</li>'
    e=''.join(f'<li><span class="eb">{i}</span> <b>{E(c)}</b> {pill(st)}<ul>{li(a)}</ul></li>' for i,c,a,st in err) or '<li class="k">None on the proper path</li>'
    n=''.join(f'<p class="nt">{x}</p>' for x in notes)
    rest+=f'<section class="card"><h3>{ch}{E(title)}</h3><p class="k">{E(where)}</p><div class="cg"><div><h4>When it is met</h4><ul>{m}</ul></div><div><h4>Resolution cases</h4><ul>{r}</ul></div><div><h4>Error cases</h4><ul>{e}</ul></div></div>{n}</section>'
sd=''.join(f'<tr><td class="n">{i}</td><td>{d}</td><td class="k">{E(a)}</td><td class="k">{E(src)}</td></tr>' for i,d,a,src in decisions1.SETTLED)
od=''.join(f'<tr><td class="n">{i}</td><td>{d}</td><td class="k">{E(a)}</td><td class="k">{r}</td></tr>' for i,d,a,r in decisions1.OPEN)
vo=''.join(f'<li style="margin-left:{d*22}px"><b>{E(t)}</b>{"<span class=gd>└ </span>" if False else ""} {x}</li>' for t,d,k,x in flow.VOCAB if k=='obj')
vl=''.join(f'<li><b>{E(t)}</b> {x}</li>' for t,d,k,x in flow.VOCAB if k=='lang')
voc=f'<div class="gl2"><div><h4>The objects</h4><p class="k">Each is built from the one below it: a stage reads its milestones, a milestone is met when its gate opens, a gate reads its conditions, and a condition carries a status.</p><p class="chain">Stage ← Milestone ← Gate ← Condition ← Status (true · false · waived)</p><ul class="gt">{vo}</ul></div><div><h4>The language</h4><p class="k">General words for what happens to the objects.</p><ul class="gt">{vl}</ul></div></div>'
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(flow.TITLE)}</title>
<meta name="claude:search" content="A process flow for a premium finance loan, set out in three parts: a flowchart of the tracks and the gate, a table of every condition that must hold at each stage, and the error states derived from those conditions with their resolution paths.">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0b1f1c);--ink:light-dark(#0F3B35,#e6f2ec);--body:light-dark(#263E39,#cfe2da);--quiet:light-dark(#4A6A62,#93AFA3);--mist:light-dark(#EEF7F1,#12302b);--rule:light-dark(#D3E3D9,#24453f);--gap:light-dark(#8a2b1f,#ff9b8a);--gapbg:light-dark(#fbefec,#2d1a17);--gold:#B8913A}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--body);font:16px/1.55 Switzer,Inter,system-ui,sans-serif;overflow-x:clip}}
main{{max-width:1320px;margin:0 auto;padding:28px 20px 60px}}h1{{font-size:38px;line-height:1.08;font-weight:500;color:var(--ink);margin:0 0 8px}}
h2{{font-size:24px;font-weight:500;color:var(--ink);margin:44px 0 6px;display:flex;gap:12px;align-items:center}}h2 i{{font-style:normal;background:var(--ink);color:var(--bg);border-radius:50%;width:30px;height:30px;display:grid;place-items:center;font-size:15px}}
p{{max-width:78ch}}.lead{{font-size:18px}}
.panel{{overflow-x:auto;border-radius:14px;background:#0b2420;margin-top:16px}}
{chartmod.CSS}
.scroll{{overflow-x:auto;margin-top:12px;border:1px solid var(--rule);border-radius:12px}}
table{{border-collapse:collapse;width:100%}}th,td{{text-align:left;vertical-align:top;padding:8px 10px;border-top:1px solid var(--rule);font-size:14px}}
thead th{{color:var(--quiet);font-weight:600;font-size:13px;border-top:0;background:var(--bg);position:sticky;top:0}}
.cs{{min-width:1180px}}.cs td b{{color:var(--ink);font-weight:500}}.n{{color:var(--quiet);font-variant-numeric:tabular-nums;width:44px}}.ap{{color:var(--quiet);font-size:13px;width:200px}}
.sh{{text-align:center;width:84px;font-size:12px}}.sh span{{display:block;margin:0 auto 3px;background:var(--ink);color:var(--bg);border-radius:50%;width:24px;height:24px;line-height:24px;font-size:12px}}
td.m{{text-align:center;color:var(--ink);font-size:15px;background:light-dark(#f7fbf8,#0e2723)}}td.m:empty{{background:none}}
.w{{display:inline-block;margin-left:8px;font-size:11.5px;color:var(--gold);border:1px solid var(--gold);border-radius:999px;padding:0 7px}}
tr.acts td{{background:var(--mist);border-top:2px solid var(--ink)}}tr.acts td.act{{font-size:12.5px;color:var(--ink)}}
.key{{display:flex;flex-wrap:wrap;gap:6px 22px;font-size:14px;color:var(--quiet);margin-top:8px}}
.er{{min-width:1060px}}.er td b{{color:var(--ink);font-weight:500;display:block}}.k{{font-size:12px;color:var(--quiet)}}.ct{{color:var(--ink);width:24%;background:light-dark(#f7fbf8,#0e2723)}}
tr.first td{{border-top:2px solid var(--rule)}}tr.gap td:not(.n):not(.ct){{background:var(--gapbg)}}.gl{{display:block;color:var(--gap);font-weight:600;font-size:13px;margin-top:3px}}
.gaps td b{{color:var(--gap);font-weight:500}}
.kpi{{display:flex;gap:28px;flex-wrap:wrap;margin:10px 0 0}}.kpi div b{{font-size:30px;font-weight:500;color:var(--ink);display:block;line-height:1}}.kpi div span{{font-size:14px;color:var(--quiet)}}.kpi .bad b{{color:var(--gap)}}
.gl2{{display:grid;grid-template-columns:1.4fr 1fr;gap:28px;margin-top:6px}}@media(max-width:900px){{.gl2{{grid-template-columns:1fr}}}}.gl2 h4{{margin:8px 0 2px;font-size:15px;color:var(--ink);font-weight:600}}.chain{{font-size:14px;color:var(--ink);font-weight:600;margin:6px 0 8px}}ul.gt{{list-style:none;padding:0;margin:0;font-size:14px}}ul.gt li{{margin:0 0 8px;padding-left:10px;border-left:2px solid var(--rule)}}ul.gt li b{{color:var(--ink);font-weight:600;margin-right:4px}}
.voc{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin-top:22px}}.v{{border:1px solid var(--rule);border-radius:12px;padding:12px 14px}}.v b{{color:var(--ink);font-weight:600}}.v p{{margin:4px 0 0;font-size:14px}}
.eb{{display:inline-block;background:#c2412f;color:#fff;border-radius:999px;font-size:11px;font-weight:700;padding:1px 7px}}.kc{{display:inline-grid;place-items:center;width:18px;height:18px;border-radius:50%;background:var(--ink);color:var(--bg);font-size:11px;font-weight:700}}
.kg{{color:light-dark(#1f7a55,#7fd1ae)}}.kd{{color:var(--gold);font-weight:700}}
.ec,.wv{{min-width:1000px}}.ec td b,.wv td b{{color:var(--ink);font-weight:500;display:block}}.st{{font-size:12px;border-radius:999px;padding:2px 9px;white-space:nowrap}}.st.ok{{background:var(--mist);color:var(--ink)}}.st.pt{{background:light-dark(#fbf3e2,#2e2614);color:light-dark(#7a5a12,#e3c27a)}}.st.no{{background:var(--gapbg);color:var(--gap)}}
ul.el{{margin:0;padding:0;list-style:none}}ul.el li{{margin:0 0 6px}}
.tag{{font-size:12px;border-radius:999px;padding:2px 9px;white-space:nowrap}}.tag.rc{{background:var(--mist);color:var(--ink)}}.tag.ec{{background:var(--gapbg);color:var(--gap)}}
.q{{border:1px solid var(--gold);border-radius:12px;padding:14px 16px;max-width:900px}}.q b{{color:var(--ink);font-weight:600}}.q p{{margin:6px 0 0}}tr.un td{{background:light-dark(#fbf3e2,#2e2614)}}tr.un .k{{display:block}}
.stg th{{border-top:0;padding-bottom:0;position:static}}.sb{{text-align:center;font-size:12px;color:var(--ink);border-bottom:2px solid var(--ink)}}.sb.fn{{color:var(--quiet);border-bottom-color:var(--rule);font-weight:500}}
.card{{border:1px solid var(--rule);border-radius:14px;padding:14px 18px;margin-top:14px}}.card h3{{margin:0;font-size:19px;font-weight:500;color:var(--ink);display:flex;gap:10px;align-items:center}}.card h3 .kc{{width:24px;height:24px;font-size:12px}}
.cg{{display:grid;grid-template-columns:1fr 1.3fr 1.3fr;gap:18px;margin-top:8px}}@media(max-width:900px){{.cg{{grid-template-columns:1fr}}}}.cg h4{{margin:0 0 4px;font-size:13px;color:var(--quiet);font-weight:600}}.cg ul{{margin:0;padding-left:18px;font-size:14px}}.cg li{{margin:0 0 6px}}.cg li ul{{margin-top:3px;padding-left:16px;color:var(--body)}}.cg li ul li{{margin:0 0 2px}}.cg b{{color:var(--ink);font-weight:500}}
.sp{{font-size:11px;border-radius:999px;padding:1px 7px;white-space:nowrap;font-weight:600}}.sp.tp{{background:var(--ink);color:var(--bg)}}.sp.rs{{background:light-dark(#efe8f7,#251d33);color:light-dark(#5b3d8a,#c9b3ec)}}.sp.nb{{background:light-dark(#eceef0,#22282c);color:light-dark(#4a5560,#b8c2cc);border:1px dashed light-dark(#9aa6b2,#6b7785)}}.sp.ch{{background:light-dark(#fbf3e2,#2e2614);color:light-dark(#7a5a12,#e3c27a)}}.sp+.sp{{margin-left:3px}}.sp.cd{{background:light-dark(#e3eefb,#16263a);color:light-dark(#1d4f8a,#9cc3f0)}}.sp.dr{{background:var(--mist);color:var(--quiet)}}.sp.op{{background:var(--gapbg);color:var(--gap)}}
.nt{{font-size:14px;margin:8px 0 0;padding:8px 12px;border-left:3px solid var(--gold);background:light-dark(#fbf8ef,#1d241a);max-width:none}}.nt b{{color:var(--ink);font-weight:600}}

.tw{{overflow-x:auto;margin-top:12px;padding-bottom:6px}}
.dt ul{{list-style:none;margin:0;padding:0 0 0 30px;display:flex;flex-direction:column;justify-content:center;position:relative}}
.dt ul::before{{content:"";position:absolute;left:0;top:50%;width:15px;border-top:2px solid var(--quiet)}}
.dt li{{display:flex;align-items:center;position:relative;padding:7px 0 7px 15px}}
.dt li::before{{content:"";position:absolute;left:0;top:50%;width:15px;border-top:2px solid var(--quiet)}}
.dt li::after{{content:"";position:absolute;left:0;top:0;bottom:0;border-left:2px solid var(--quiet)}}
.dt li:first-child::after{{top:50%}}.dt li:last-child::after{{bottom:50%}}.dt li:only-child::after{{display:none}}
.dt ul.rt{{padding:0}}.dt ul.rt::before,.dt ul.rt>li::before,.dt ul.rt>li::after{{display:none}}.dt ul.rt>li{{padding:0}}
.nd{{flex:none;border:1.5px solid var(--rule);border-radius:10px;padding:8px 12px;font-size:13.5px;background:var(--bg);color:var(--body)}}
.nd.q{{background:var(--ink);color:var(--bg);border-color:var(--ink);font-weight:600;max-width:150px;border-radius:999px;text-align:center}}
.nd.br{{width:205px;border-width:2px}}.nd.br b{{display:block;font-size:15px;color:var(--ink);font-weight:600}}.nd.br.yes{{border-color:#2f8a63}}.nd.br.yes b{{color:#2f8a63}}.nd.br.no,.nd.br.err{{border-color:var(--gap)}}.nd.br.no b,.nd.br.err b{{color:var(--gap)}}
.nd .tl{{display:block;font-size:11.5px;color:var(--quiet);font-weight:600;margin-top:4px}}.nd .tg{{display:block;font-size:13px}}
.nd.act{{width:290px;background:light-dark(#f7fbf8,#0e2723)}}.nd.act ul{{margin:2px 0 0;padding-left:16px;display:block;list-style:disc}}.nd.act ul::before{{display:none}}.nd.act li{{display:list-item;padding:0;margin:0 0 3px}}.nd.act li::before,.nd.act li::after{{display:none}}
ol.tnotes{{font-size:13.5px;margin:12px 0 0;padding-left:20px;max-width:110ch}}ol.tnotes li{{margin:0 0 5px}}ol.tnotes b{{color:var(--ink);font-weight:600}}
code{{font-size:12.5px;background:var(--mist);padding:0 4px;border-radius:4px}}
.dl{{min-width:900px}}.mxt{{min-width:1180px}}td.mx{{border-left:1px solid var(--rule);background:light-dark(#f7fbf8,#0e2723);font-size:13px}}.mxt tbody td:first-child{{font-weight:500}}h4.lg{{margin:22px 0 0;font-size:16px;color:var(--ink);font-weight:600}}h3.fw{{margin:26px 0 2px;font-size:18px;color:var(--ink);font-weight:500}}.dl td:nth-child(2){{color:var(--ink)}}
details.ref{{margin-top:44px;border-top:1px solid var(--rule)}}details.ref>summary{{cursor:pointer;font-size:20px;color:var(--ink);padding:14px 0}}
</style></head><body><main>
<h1>{E(flow.TITLE)}</h1><p class="lead">{E(flow.PURPOSE)}</p>
<div class="kpi"><div><b>8</b><span>gate 4 conditions</span></div><div><b>{len(decisions1.SETTLED)}</b><span>decisions settled</span></div><div class="bad"><b>{len(decisions1.OPEN)}</b><span>still open</span></div><div><b>{len(decisions1.TODO)}</b><span>to do</span></div><div><b>{len(pe)}</b><span>error cases on the proper path</span></div></div>
<h3 class="fw">Glossary</h3>{voc}
<h2><i>1</i>The flow, proper case</h2>
<p>Every gate enforced, nothing waived. Green text under a step is how it resolves when it waits. A red marker is an error case: a place where something that already passed a gate can come back after a later step happened.</p>
<div class="key"><span><span class="kc">1</span> milestone, as in the table</span><span><b style="color:var(--ink)">Signing, Executed, Funded</b> the stage of the loan, across the top</span><span><span class="kg">if not: …</span> resolution case</span><span><span class="eb">E3</span> error case</span><span><span class="kd">- - -</span> the NOPFA deadline</span></div>
<div class="panel">{chartmod.chart()}</div>
<h3 class="fw">Decisions for the whole flow</h3><p class="k">Decisions that belong to one step sit on that step's card.</p>
{logs('Flow')}
<h2><i>2</i>The Executed stage: gate 4, its conditions, milestones 5 and 6, and the NOPFAs</h2>
<p>Gate 4 first: its conditions, and its one reaction when it opens (the payout orders). Then one card per condition, then milestones 5 (the orders approved) and 6 (paid), then the NOPFAs: its trigger sets the condition true or false, plus whatever else that condition needs. No condition card checks the gate (S21). Proper path only; waiver branches wait for the waiver.</p>
<p class="k">Tags: <span class="sp tp">Tripp</span> decided by Tripp · <span class="sp dr">Draft: confirm</span> our proposal · <span class="sp op">Open</span> no answer yet. And: <span class="sp cd">Today</span> how the code works now · <span class="sp ch">Change</span> different behaviour · <span class="sp rs">Restructure</span> the gate redesign (S21, S27): nobody sees a difference · <span class="sp nb">Not built</span>. A Today line still needs a decision.</p>
{cards}
<h2><i>3</i>Steps not yet worked through</h2>
<p>Drafted from today's rules and code, in the older layout, until each gets its decision tree.</p>
{rest}
<details class="ref"><summary>Reference: error cases and waivers</summary><p class="k">Kept for the IDs the cards cite. The condition and resolution tables that used to sit here were replaced by gate 4's cards and the decision logs (S48).</p>
<h2><i>A</i>Error cases on the proper path</h2>
<p>Conflicts across gates that can happen even with every gate enforced. They come from four places: an ACH payment can be returned after it settles; the NOPFA has a deadline that can arrive before the binder; the draw is requested before the down payment clears; and things outside the loan move (a payee's bank details, the insured's policy, the carrier). Handling is listed as it stands today; designing it is the next step.</p>
<div class="scroll"><table class="ec"><thead><tr><th>#</th><th>What happens</th><th>What had already happened</th><th>Handling today</th><th></th></tr></thead><tbody>{er}</tbody></table></div>
<h2><i>B</i>Waivers, and the error cases each creates</h2>
<p>Switches that let a loan past a gate with a condition unmet. None is on the chart. Which to build, and the handling for each error case it creates, is decided separately.</p>
<div class="scroll"><table class="wv"><thead><tr><th>#</th><th>Waiver</th><th>What it lets through</th><th>Error cases it creates</th></tr></thead><tbody>{wv}</tbody></table></div>
</details>
</main></body></html>'''
open(out,'w').write(page)
print(len(decisions1.SETTLED),'settled',len(decisions1.OPEN),'open',len(decisions1.TODO),'to do')
