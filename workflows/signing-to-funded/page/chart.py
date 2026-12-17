# Flowchart for flow 1, the proper case (no waivers). Hand-laid, left to right; returns an SVG string.
# Green text under a step: its resolution cases (the gate waits until they are resolved).
# Red markers: error cases (a conflict across gates), keyed to the error table.
import html
E=html.escape
W,H=2250,1010
def chart():
    o=[];A=o.append
    A(f'<svg viewBox="0 0 {W} {H}" class="fc" role="img" aria-label="Flowchart of the proper case: the insured signs, pays the down payment and the agency countersigns; then eight conditions (down payment, draw, countersignature, OFAC, documents, policies, payees, payee accounts) each feed one gate; past the gate each payout is created, approved and paid, and each insurer is mailed its NOPFA, by day 25 at the latest. Under each step, what resolves it when it waits; red markers show where error cases cross a gate.">')
    A('<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9fbfb3"/></marker><marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#c9a24a"/></marker></defs>')
    A(f'<rect width="{W}" height="{H}" fill="#0b2420"/>')
    def head(x,w,t): A(f'<rect x="{x}" y="14" width="{w}" height="30" rx="4" class="ph"/><text x="{x+w/2}" y="34" class="pht" text-anchor="middle">{E(t)}</text>')
    def chip(x,y,s): A(f'<circle cx="{x}" cy="{y}" r="10" class="chip"/><text x="{x}" y="{y+4}" text-anchor="middle" class="chipt">{E(s)}</text>')
    def badge(x,y,s): A(f'<circle cx="{x}" cy="{y}" r="11" class="bad"/><text x="{x}" y="{y+4}" text-anchor="middle" class="badt">{E(s)}</text>')
    def txt(x,y,lines,cls,anchor="middle"):
        for i,l in enumerate(lines.split('\n')): A(f'<text x="{x}" y="{y+i*14}" text-anchor="{anchor}" class="{cls}">{E(l)}</text>')
    def box(x,y,w,h,t,cls="b",sub=None,res=None,stage=None):
        A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" class="{cls}"/>')
        ls=t.split('\n');n=len(ls)
        for i,l in enumerate(ls): A(f'<text x="{x+w/2}" y="{y+h/2+5+(i-(n-1)/2)*16}" text-anchor="middle" class="{"et" if cls=="hold" else ("stt" if cls=="stg" else "bt")}">{E(l)}</text>')
        yy=y+h+16
        if sub: txt(x+w/2,yy,sub,"sub");yy+=14*len(sub.split('\n'))
        if res: txt(x+w/2,yy,res,"rs")
        if stage: chip(x,y,stage)
    def dia(cx,cy,t,w=118,h=64):
        A(f'<path d="M{cx-w/2} {cy}L{cx} {cy-h/2}L{cx+w/2} {cy}L{cx} {cy+h/2}Z" class="b"/>')
        ls=t.split('\n')
        for i,l in enumerate(ls): A(f'<text x="{cx}" y="{cy+5+(i-(len(ls)-1)/2)*15}" text-anchor="middle" class="bt">{E(l)}</text>')
    def line(pts,cls="ln",mk="a",lab=None,lx=None,ly=None):
        A(f'<path d="M'+" L".join(f"{x} {y}" for x,y in pts)+f'" class="{cls}" marker-end="url(#{mk})"/>')
        if lab: A(f'<text x="{lx}" y="{ly}" class="lab">{E(lab)}</text>')
    def lane(x,y,t): A(f'<text x="{x}" y="{y}" class="lane">{E(t)}</text>')
    G=1350;P=G+30
    head(14,506,"Signing");head(528,P+620-528,"Executed: after milestone 3, the agency countersigns");head(P+628,W-14-(P+628),"Funded: after milestone 6")
    # signing row
    Y=300
    box(20,Y-22,140,44,"Insured signs",res="if not: reminders;\nvoid and resend, or end",stage="1")
    line([(160,Y),(184,Y)])
    box(186,Y-22,150,44,"Down payment\nsubmitted",res="if not: daily reminders,\nops alerted at 3 days;\nif returned: the insured\npays again",stage="2")
    line([(336,Y),(360,Y)])
    box(362,Y-26,150,52,"Agency\ncountersigns","bf",sub="day 0: both clocks start",res="if not: daily reminders,\nops alerted at 3 days",stage="3");badge(512,Y-26,"E1")
    # trunk
    T=578
    A(f'<path d="M512 {Y} L{T} {Y}" class="ln"/><path d="M{T} 110 L{T} 800" class="ln"/><circle cx="{T}" cy="{Y}" r="4" fill="#9fbfb3"/>')
    bx=T+26  # first box column
    # Executed section: one lane per gate 4 condition, each ending in its condition pill at the gate (S24, S33)
    CX=G-176
    def cond(y,t):
        A(f'<rect x="{CX}" y="{y-14}" width="166" height="28" rx="14" class="cnd"/><text x="{CX+83}" y="{y+4}" text-anchor="middle" class="cdt">{E(t)}</text>')
        line([(CX+166,y),(G-2,y)])
    # money
    lane(bx+16,76,"Money")
    line([(T,112),(bx-2,112)]);box(bx,92,170,40,"Down payment settles",sub="PFA accepted once countersigned too")
    badge(bx+170,92,"E3")
    line([(bx+170,112),(CX-2,112)]);cond(112,"down payment settled")
    line([(T,190),(bx-2,190)]);box(bx,170,170,40,"Warehouse draw\nsettles",sub="requested when the down payment\nis submitted",res="if it fails: urgent alert to ops");badge(bx+170,170,"E4")
    line([(bx+170,190),(CX-2,190)]);cond(190,"warehouse draw settled")
    # countersignature: milestone 3 is itself a condition
    lane(bx+16,286,"Agency")
    line([(T,Y),(CX-2,Y)]);A(f'<text x="{bx+230}" y="{Y-8}" class="lab">milestone 3, already met</text>');cond(Y,"agency countersigned")
    # compliance
    lane(bx+16,346,"Compliance")
    line([(T,374),(bx-2,374)]);box(bx,354,200,40,"Insured and every\npayee screened",sub="behind a switch, off on day 1;\nnot built",res="if flagged: compliance clears it")
    line([(bx+200,374),(CX-2,374)]);cond(374,"OFAC (deferred, off)")
    # each policy
    lane(bx+16,458,"Each policy")
    line([(T,490),(bx-2,490)]);box(bx,470,190,40,"Documents it needs",sub="quote: the binder; split: the invoice too;\nbinder, gross: nothing",res="if missing: payout documents request\neach weekday")
    line([(bx+190,490),(CX-2,490)]);cond(490,"all documents collected")
    jx=bx+290;A(f'<circle cx="{jx}" cy="490" r="4" fill="#9fbfb3"/>')
    mcx=jx+110
    line([(jx,494),(jx,590),(mcx-54,590)],lab="as each comes in",lx=jx+8,ly=540);dia(mcx,590,"Figures\nagree?",104,52)
    line([(mcx+52,590),(CX-2,590)],lab="yes",lx=mcx+62,ly=582);cond(590,"all policies confirmed")
    line([(mcx,616),(mcx,640)],lab="no",lx=mcx+8,ly=634)
    box(mcx-95,644,190,40,"Agency picks the figure","hold",res="financed, binder or invoice; higher or\nlower: the PFA or schedule amended (open)")
    line([(mcx+95,664),(mcx+150,664),(mcx+150,594)])
    badge(mcx+95,644,"E5");badge(mcx+121,644,"E6")
    # each payee: one lane, two conditions. The account is known at countersignature (gross) or when the invoice is read (split)
    lane(bx+16,716,"Each payee")
    py=800;dx=bx+60;c2=bx+130
    line([(T,py),(dx-60,py)]);dia(dx,py,"Gross or\nsplit?")
    line([(dx,py-32),(dx,748),(c2-2,748)],lab="gross",lx=dx+10,ly=742);box(c2,730,150,36,"Payee frozen at\ncountersignature")
    line([(dx,py+32),(dx,852),(c2-2,852)],lab="split",lx=dx+10,ly=868);box(c2,834,150,36,"Invoice read")
    bus=c2+172;k=bus+24
    A(f'<path d="M{c2+150} 748 L{bus} 748 M{c2+150} 852 L{bus} 852 M{bus} 748 L{bus} 900" class="ln"/>')
    line([(bus,770),(k-2,770)]);box(k,750,150,40,"Agency confirms\nthe payouts",res="an edit or new account alerts ops");badge(k+150,750,"E7")
    line([(k+150,770),(CX-2,770)]);cond(770,"payouts confirmed")
    line([(bus,900),(k-2,900)]);box(k,880,200,40,"Each account verified\nby an independent call",res="if not: contact the payee\nto confirm the account")
    line([(k+200,900),(CX-2,900)]);cond(900,"payee accounts verified")
    # gate
    A(f'<rect x="{G}" y="96" width="30" height="830" rx="4" class="gate"/><text x="{G+15}" y="90" text-anchor="middle" class="lane">Gate 4</text>')
    txt(G+15,946,"every\ncondition\ntrue","sub")
    # paying row (notes above the boxes; the line to the NOPFA leaves from below)
    line([(G+30,Y),(P+22,Y)])
    box(P+24,Y-23,140,46,"Payout orders\ncreated same day",stage="4");badge(P+164,Y-23,"E8")
    txt(P+94,Y-72,"if Modern Treasury\nrejects it: retried,\nops alerted","rs")
    line([(P+164,Y),(P+188,Y)]);box(P+190,Y-23,140,46,"Approved in\nModern Treasury",stage="5")
    txt(P+260,Y+38,"NLS 24; each payee told\nits payment is on the way","sub");txt(P+260,Y-72,"if not in a day:\nescalate; if denied:\na new order","rs")
    line([(P+330,Y),(P+354,Y)]);box(P+356,Y-23,110,46,"Each payout\npaid");txt(P+411,Y-58,"if it fails:\na new order","rs");badge(P+466,Y-23,"E9")
    line([(P+466,Y),(P+490,Y)]);box(P+492,Y-27,120,54,"Payout orders\npaid","bf",stage="6");badge(P+612,Y-27,"E10")
    line([(P+612,Y),(P+652,Y)]);box(P+654,Y-22,130,44,"Loan Funded","stg",sub="servicing carries on\n(flow 2)")
    # NOPFA
    lane(P+280,512,"Every insurer, at once")
    line([(P+552,Y+27),(P+552,518)]);box(P+452,520,210,46,"NOPFAs sent",sub="earlier of Funded and day 25;\nevery insurer at once; to the TDI address",res="if address or fields missing: ops enters them",stage="N")
    A(f'<path d="M437 {Y-26} L437 60 L{P+820} 60 L{P+820} 543 L{P+664} 543" class="lng" marker-end="url(#ag)"/>')
    txt(620,55,"day 25 if not yet Funded: send every NOPFA anyway (TBD numbers, expected payee); alerts from day 20; escalate day 27","dl","start")
    # E11: cancellation between execution and funding, across the whole settling section
    badge(G-40,84,"E11")
    A('</svg>')
    return '\n'.join(o)
CSS='''.fc{display:block;width:100%;min-width:1920px;height:auto;font-family:Switzer,Inter,system-ui,sans-serif}
.fc .ph{fill:#123a33}.fc .pht{fill:#e8f3ee;font-size:14px;font-weight:600}
.fc .b{fill:#0b2420;stroke:#e8f3ee;stroke-width:1.4}.fc .bf{fill:#174a41;stroke:#174a41}.fc .bt{fill:#f2f8f5;font-size:13px;font-weight:500}.fc .bt2{fill:#f2f8f5;font-size:12px;font-weight:600}
.fc .hold{fill:#0b2420;stroke:#7fd1ae;stroke-width:1.4;stroke-dasharray:5 4}.fc .et{fill:#9fe0c3;font-size:13px;font-weight:500}
.fc .ln{fill:none;stroke:#9fbfb3;stroke-width:1.4}.fc .lnd{fill:none;stroke:#9fbfb3;stroke-width:1.4;stroke-dasharray:4 4}
.fc .lng{fill:none;stroke:#c9a24a;stroke-width:1.4;stroke-dasharray:6 5}.fc .dl{fill:#c9a24a;font-size:12.5px}
.fc .lane{fill:#f2f8f5;font-size:13.5px;font-weight:600}.fc .lab{fill:#9fbfb3;font-size:12px}
.fc .sub{fill:#9fbfb3;font-size:11.5px}.fc .rs{fill:#7fd1ae;font-size:11.5px}
.fc .chip{fill:#e8f3ee}.fc .chipt{fill:#0b2420;font-size:11px;font-weight:700}
.fc .bad{fill:#c2412f;stroke:#0b2420;stroke-width:2}.fc .badt{fill:#fff;font-size:9.5px;font-weight:700}
.fc .gate{fill:#174a41}.fc .cnd{fill:#163f37;stroke:#7fd1ae;stroke-width:1.4}.fc .cdt{fill:#bfe8d6;font-size:12px;font-weight:600}.fc .stg{fill:#e8f3ee;stroke:#e8f3ee}.fc .stt{fill:#0b2420;font-size:13px;font-weight:600}'''
