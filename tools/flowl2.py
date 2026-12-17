import json,re
W,H=1928,960
BW,BH=176,60
def cx(i): return 64+232*i
STY={'w':'background: #ffffff; border: 1px solid #D6D4CB; color: #171716','d':'background: #03473F; color: #ffffff','l':'background: #CAED4F; color: #171716',
'm':'background: #EAF3EE; border: 1px solid #BFD8CE; color: #03473F','k':'background: #171716; color: #ffffff','r':'background: #FBE4DF; border: 1px solid #E8B4AA; color: #7A1E10'}
out=[];arrows=[];n=[0]
def box(x,y,t,sub,s='w'):
    out.append(f'<div style="position: absolute; top: {y}px; left: {x}px; width: {BW}px; height: {BH}px; box-sizing: border-box; padding: 6px; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 13px; line-height: 18px; border-radius: 12px; {STY[s]}"><span><b>{t}</b><br>{sub}</span></div>')
def lab(x,y,t,w=220,bold=False):
    out.append(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; font-size: 13px; line-height: 16px; color: #4F5652{"; font-weight: 600" if bold else ""}">{t}</div>')
def path(pts,head=True,aria=None,dash=False):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; x0,y0=min(xs)-4,min(ys)-4; w=max(xs)-x0+4; h=max(ys)-y0+4
    P=[(x-x0,y-y0) for x,y in pts]
    if head:
        (ax,ay),(bx,by)=P[-2],P[-1]
        if ax==bx: by+= -4 if by>ay else 4
        else: bx+= -4 if bx>ax else 4
        P[-1]=(bx,by)
    d='M '+' L '.join(f'{x} {y}' for x,y in P)
    n[0]+=1; mid=f'dc-arrow-head-filled-{n[0]}'
    defs=f'<defs><marker id="{mid}" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible"><path d="M0 0 L4 2 L0 4 Z" fill="#7C847F" stroke="none" style="stroke: none; fill: #7C847F; fill: context-stroke"/></marker></defs>' if head else ''
    role=f'role="img" aria-label="{aria}"' if aria else 'aria-hidden="true"'
    arrows.append(f'<svg {role} width="{w}" height="{h}" viewBox="0 0 {w} {h}" preserveAspectRatio="none" style="position: absolute; left: {x0}px; top: {y0}px; width: {w}px; height: {h}px; overflow: visible; fill: none; stroke: #7C847F; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round{"; stroke-dasharray: 5 5" if dash else ""}">{defs}<path d="{d}"{f" marker-end=\"url(#{mid})\"" if head else ""}></path></svg>')
def right(y,i,j,aria): path([(cx(i)+BW,y+30),(cx(j),y+30)],aria=aria)
# main lesson row
y=230
lab(cx(0),y-48,'One lesson · same 4 stages every time',w=500,bold=True)
row=[('S03 Home / S66','first day: empty route','d'),('S50 Route map','streak · S65 all axes','l'),('S52 شوف','guess first · 1st time: tip','w'),('S53 فهم','rule + diagram + audio','w'),('S54 طبّق','order the cars · or S67 sort','w'),('S55 علاش؟','pick the reason','w'),('S56 Old-lesson question','mixed review','w'),('S57 Lesson done','rule stamped','m')]
for i,(t,s,c) in enumerate(row):
    box(cx(i),y,t,s,c)
    if i: right(y,i-1,i,f'{row[i-1][0]} to {t}')
# stage bracket
path([(cx(2),y-14),(cx(5)+BW,y-14)],head=False); lab(cx(2)+200,y-34,'stages 1–4 · mistakes allowed · no fuel',w=320)
# next lesson loop
path([(cx(7)+88,y),(cx(7)+88,y-70),(cx(1)+120,y-70),(cx(1)+120,y)],aria='Lesson done back to route map'); lab(cx(5),y-90,'next lesson (الدرس الجاي)',w=260)
# retry loop on S54
path([(cx(4)+140,y+60),(cx(4)+140,y+92),(cx(4)+36,y+92),(cx(4)+36,y+60)],aria='wrong order, try again'); lab(cx(4)+40,y+98,'wrong → retry · after 2 tries: show answer',w=260)
# spaced dashed from S57 to S29
path([(cx(7)+88,y+60),(cx(7)+88,y+120),(cx(3)+88,y+120),(cx(3)+88,405)],dash=True,aria='Rule comes back later in review'); lab(cx(5),y+126,'comes back after 3 days, then 1 week',w=300)
# trunk from S50
TX=cx(1)+60
path([(TX,y+60),(TX,685)],head=False); lab(TX+8,y+70,'from S50',w=80)
# row: rule book
y2=405
path([(TX,y2+30),(cx(2),y2+30)],aria='Route map to rule book'); box(cx(2),y2,'S58 Rule book','filters · also from S57')
box(cx(3),y2,'S60 Review','flip · knew / forgot','m'); right(y2,2,3,'Rule book to review'); box(cx(4),y2,'S50 Route map','memory bars updated','l'); right(y2,3,4,'Review to done')
lab(cx(2)+4,y2+66,'tap a rule → S61 rule card → S60',w=230)
# row: fuel station
y3=530
path([(TX,y3+30),(cx(2),y3+30)],aria='Route map to fuel station'); box(cx(2),y3,'Fuel station','review stop on the road','k')
path([(cx(2)+BW,y3+30),(cx(3)+88,y3+30),(cx(3)+88,y2+60)],aria='Fuel station to daily review')
# row: checkpoint
y4=655
path([(TX,y4+30),(cx(2),y4+30)],aria='Route map to checkpoint'); box(cx(2),y4,'S59 Checkpoint','every 4 lessons · 10 Q','d')
box(cx(3),y4,'S62 Checkpoint question','no timer · answers at end'); right(y4,2,3,'Checkpoint to questions')
box(cx(5),y4,'S63 Passed · 8+','next part + 1 fuel','m'); path([(cx(3)+BW,y4+30),(cx(5),y4+30)],aria='questions to passed'); lab(cx(4)+10,y4+8,'8 or more',w=100)
box(cx(6),y4,'S50 Route map','next part unlocked','l'); right(y4,5,6,'passed to route map')
path([(cx(4)+60,y4+30),(cx(4)+60,y4+155),(cx(5),y4+155)],aria='questions to failed'); lab(cx(4)+70,y4+100,'under 8',w=80)
box(cx(5),y4+125,'S64 Not yet · under 8','weak lessons, no fuel lost','r'); box(cx(6),y4+125,'S52 → S56','redo the weak lesson'); right(y4+125,5,6,'failed to weak lesson')
head='<div style="position: absolute; left: 64px; top: 40px; font-size: 30px; font-weight: 600; color: #171716">User flow · Learning v2 (طريق التعلم)</div>\n<div style="position: absolute; left: 64px; top: 84px; width: 1800px; font-size: 15px; color: #4F5652">Separate from the main flow. From the التمارين tab: lessons along the road, the rule book and review, and a checkpoint every 4 lessons.</div>'
foot='<div style="position: absolute; left: 64px; top: 890px; width: 1800px; font-size: 13px; line-height: 18px; color: #4F5652">✕ on a stage opens S68 (progress saved, resume from that stage). No intro screen: “بدا الدرس” opens S52 directly (S51 is now the Lesson structure system rule). Lessons and review cost no fuel; only the checkpoint gives +1 fuel when passed (proposal). Every rule you understand is added to the rule book and comes back in review before you forget it.</div>'
body=f'<div style="position: relative; width: {W}px; height: {H}px; background: #F5F4EE; font-family: \'Readex Pro\', sans-serif; color: #171716">\n'+'\n'.join(arrows+out)+'\n'+head+'\n'+foot+'\n</div>'
src=open('/home/claude/work/live2/FlowL2.dc.html').read()
a=src.index('<div style="position: relative; width: '); b=src.index('</x-dc>')
src=src[:a]+body+'\n'+src[b:]
src=re.sub(r'"\$preview":\{"width":\d+,"height":\d+\}',f'"$preview":{{"width":{W},"height":{H}}}',src)
src=re.sub(r'<title>[^<]*</title>','<title>User flow · Learning v2</title>',src)
open('/home/claude/work/live2/FlowL2.dc.html','w').write(src)
print('ok')
