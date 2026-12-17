import json
W,H=3560,2215
BW,BH=176,60
def cx(i): return 1456+232*i
STY={'w':'background: #ffffff; border: 1px solid #D6D4CB; color: #171716','d':'background: #03473F; color: #ffffff','l':'background: #CAED4F; color: #171716',
'm':'background: #EAF3EE; border: 1px solid #BFD8CE; color: #03473F','k':'background: #171716; color: #ffffff','r':'background: #FBE4DF; border: 1px solid #E8B4AA; color: #7A1E10'}
out=[];arrows=[];n=[0];OFF=[0]
def box(x,y,t,sub,s='w'):
    y+=OFF[0]
    out.append(f'<div style="position: absolute; top: {y}px; left: {x}px; width: {BW}px; height: {BH}px; box-sizing: border-box; padding: 6px; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 13px; line-height: 18px; border-radius: 12px; {STY[s]}"><span><b>{t}</b><br>{sub}</span></div>')
def lab(x,y,t,w=220,bold=False):
    y+=OFF[0]
    out.append(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; font-size: 13px; line-height: 16px; color: #4F5652{"; font-weight: 600" if bold else ""}">{t}</div>')
def path(pts,head=True,aria=None,dash=False):
    pts=[(x,y+OFF[0]) for x,y in pts]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; x0,y0=min(xs)-4,min(ys)-4; w=max(xs)-x0+4; h=max(ys)-y0+4
    # shorten last segment by 4 for the head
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
def right(x,y,i,j,aria):  # from col i box to col j box on row y
    path([(cx(i)+BW,y+30),(cx(j),y+30)],aria=aria)
# --- entry row
entry=[('S01 Splash','logo + start','w'),('S02 Onboarding','licence type + language','w'),('S02b How fuel works','5 fuel · refills online','w'),('S14 Sign in','phone + code','w'),('S23 Notifications','allow reminders','w'),('S03 Home','readiness, streak, fuel','d')]
EY=525
for k,(t,s,c) in enumerate(entry):
    box(64+232*k,EY,t,s,c)
    if k: path([(64+232*k-56,EY+30),(64+232*k,EY+30)],aria=f'From {entry[k-1][0][4:]} to {t[4:]}')
# spine
D=375
LANES={'exam':275,'ready':650,'learn':400+D,'eve':1150+D,'mist':1275+D,'sign':1400+D,'acc':1525+D}
path([(1400,EY+30),(1428,EY+30)],head=False)
path([(1428,LANES['exam']+30),(1428,LANES['acc']+30)],head=False)
for k,y in LANES.items(): path([(1428,y+30),(1456,y+30)],aria='From Home to '+k)
# exam lane
y=275; lab(1456,y-22,'Exam tab · الامتحان',bold=True)
box(cx(0),y,'S03.1 Exam start','40 Q · pass 32','d'); box(cx(2),y,'S04 Exam question','next question until 40'); box(cx(4),y,'S06 Exam results','passed · 32 or more'); box(cx(5),y,'S07 Answer review','tap a number in S06')
right(0,y,0,2,'Exam start to question'); right(0,y,2,4,'question 40 to results'); right(0,y,4,5,'results to review')
box(cx(2),150,'S19 Quit? · S20 Time up','✕ tapped · timer ends','k'); path([(cx(2)+88,y),(cx(2)+88,210)],aria='Exam question to quit or time up'); lab(cx(2)+100,235,'✕ / 0:00',80)
box(cx(2),400,'S45 Video question','plays once'); path([(cx(2)+88,335),(cx(2)+88,400)],head=False,dash=True); lab(cx(2)+98,353,'or',40)
path([(cx(3)+88,305),(cx(3)+88,430),(cx(4),430)],aria='question 40 to failed results'); lab(cx(3)+98,353,'under 32',90)
box(cx(4),400,'S06b Results · failed','27 of 40','r'); box(cx(5),400,'S46 Exam mistakes','by topic'); box(cx(6),400,'S26 Bite card','2-min fix per topic'); right(0,400,4,5,'failed to mistakes'); right(0,400,5,6,'mistakes to bite')
path([(cx(0)+88,335),(cx(0)+88,555),(cx(1),555)],aria='Exam start to history'); box(cx(1),525,'S47 Exam history','6 mock exams + chart'); box(cx(2),525,'S06 · S06b','open a past exam'); right(0,525,1,2,'history to results')
y=650; lab(1456,y-22,'Home card · الجاهزية',bold=True)
box(cx(0),y,'S48 Readiness','ready for the real exam?','l'); box(cx(1),y,'S03.1 Exam start','mock exam','d'); right(0,y,0,1,'readiness to exam'); box(cx(2),y,'S26 Bite card','weakest axis'); path([(cx(0)+88,y+60),(cx(0)+88,y+90),(cx(2)+88,y+90),(cx(2)+88,y+60)],aria='readiness to bite')
OFF[0]=D
# learning main
y=400; lab(1456,y-22,'Learning tab · التمارين (NARSA courses)',w=400,bold=True)
L=[('S24 Learn home','today’s bite + review','l'),('S25 Course map','55 NARSA lessons','w'),('S26 Bite card','2-min swipe cards','w'),('S30 Spot it','tap the photo','w'),('S27 Quick check','true / false · no fuel','w'),('S28 Bite done','streak kept','w'),('S22 Daily streak','once a day','w')]
for i,(t,s,c) in enumerate(L):
    box(cx(i),y,t,s,c)
    if i: right(0,y,i-1,i,f'{L[i-1][0]} to {t}')
# card variant
box(cx(3),525,'S36 Video card','NARSA video'); path([(cx(3)+88,460),(cx(3)+88,525)],head=False,dash=True); lab(cx(3)+98,478,'or',40)
# lesson end
box(cx(5),525,'S31 Match pairs','last bite of a lesson'); path([(cx(5)+88,460),(cx(5)+88,525)],aria='Bite done to match pairs (last bite)')
box(cx(6),525,'S32 Lesson done','recap + badge','m'); right(0,525,5,6,'Match to lesson done')
box(cx(7),525,'S11 Practice question','5 exam questions'); right(0,525,6,7,'Lesson done to 5 questions')
box(cx(6),650,'S42 Course complete','whole NARSA axis','m'); path([(cx(6)+88,585),(cx(6)+88,650)],aria='Lesson done to course complete'); lab(cx(6)+98,603,'last lesson',100)
box(cx(7),650,'S03.1 Exam start','try a mock exam','d'); right(0,650,6,7,'Course complete to exam')
# learn-home trunk
TX=cx(0)+BW+28
path([(cx(0)+88,460),(cx(0)+88,490),(TX,490),(TX,1055)],head=False)
rows=[(650,'S29 Daily review','5 flashcards','m','S33 Review done','what comes back tomorrow'),(775,'S34 Saved cards','bookmarked cards','w','S26 Bite card','opens the card'),(900,'S41 Search','lessons, signs, cards','w','S26 · S21','bite or sign'),(1025,'S43 No internet','offline state','r','S39 Offline lessons','downloaded bites')]
lab(TX+10,500,'from S24',90)
for ry,a,asub,ac,b,bsub in rows:
    path([(TX,ry+30),(cx(1),ry+30)],aria='Learn home to '+a); box(cx(1),ry,a,asub,ac); box(cx(2),ry,b,bsub); right(0,ry,1,2,a+' to '+b)
# evening
y=1150; lab(1456,y-22,'Evening reminder (no bite yet)',w=300,bold=True)
box(cx(0),y,'S35 Streak rescue','1-minute bite','k'); box(cx(1),y,'S26 Bite card','3 easy cards'); right(0,y,0,1,'rescue to bite'); box(cx(2),y,'S28 Bite done','streak saved'); right(0,y,1,2,'bite to done')
# mistakes
y=1275; lab(1456,y-22,'Home tile · الأخطاء ديالي',bold=True)
box(cx(0),y,'S17 My mistakes','wrong answers by topic','l'); box(cx(1),y,'S07 Answer review','why it was wrong'); right(0,y,0,1,'mistakes to review')
# signs
y=1400; lab(1456,y-22,'Home tile · الإشارات',bold=True)
box(cx(0),y,'S18 Road signs','12 signs · 3 fading','l'); box(cx(1),y,'S21 Sign detail','meaning + Darija audio'); box(cx(2),y,'S11 Practice question','practise this sign'); right(0,y,0,1,'signs to detail'); right(0,y,1,2,'detail to practice')
# account
y=1525; lab(1456,y-22,'Account tab · الحساب',bold=True)
box(cx(0),y,'S13 Account','licence, language, logout','l'); box(cx(1),y,'S14 Sign in','after logout'); right(0,y,0,1,'account to sign in')
acc=[('S37 My progress','week · weak spot'),('S38 Badges','5 of 12 earned'),('S39 Offline lessons','download courses'),('S40 Reminder time','daily notification')]
BY=1615
path([(cx(0)+88,1585),(cx(0)+88,BY),(cx(len(acc))+88,BY)],head=False)
for i,(t,s) in enumerate(acc):
    box(cx(i+1),1650,t,s); path([(cx(i+1)+88,BY),(cx(i+1)+88,1650)],aria='Account to '+t)
# headings
head=f'<div style="position: absolute; left: 64px; top: 40px; font-size: 30px; font-weight: 600; color: #171716">User flow</div>\n<div style="position: absolute; left: 64px; top: 84px; width: 2400px; font-size: 15px; color: #4F5652">Start → how fuel works → sign in → notifications → Home, then paths from the bottom tabs, the Home cards and the evening reminder.</div>'
foot='<div style="position: absolute; left: 64px; top: 2145px; width: 3300px; font-size: 13px; line-height: 18px; color: #4F5652">Exam: forward only, no answers shown until the end; the review opens only from the numbers on the results. Learning: bites cost no fuel, one bite a day keeps the streak, card types mix (S30 spot it, S36 video, S27 true/false, S31 match). Practice questions (S11) use 1 fuel per wrong answer; fuel refills only online. Offline lessons are optional (S39).</div>'
body=f'<div style="position: relative; width: {W}px; height: {H}px; background: #F5F4EE; font-family: \'Readex Pro\', sans-serif; color: #171716">\n'+'\n'.join(arrows+out)+'\n'+head+'\n'+foot+'\n</div>'
src=open('/home/claude/work/canvas/project/Flow.dc.html').read()
src=src.replace('"$preview":{"width":3560,"height":2215}','"$preview":{"width":3560,"height":1840}')
a=src.index('<div style="position: relative; width: '); b=src.index('</x-dc>')
src=src[:a]+body+'\n'+src[b:]
src=src.replace('"$preview":{"width":3560,"height":1840}',f'"$preview":{{"width":{W},"height":{H}}}')
open('/home/claude/work/canvas/project/Flow.dc.html','w').write(src)
c=json.load(open('/home/claude/work/canvas/project/canvas.json'))
f=c['boards']['Flow.dc.html']; oldend=f['y']+f['h']; delta=H-f['h']; f['w']=W; f['h']=H
for k,v in c['boards'].items():
    if k!='Flow.dc.html' and v['y']>=oldend: v['y']+=delta
for k,v in c['notes'].items():
    if v.get('y') is not None and v['y']>=oldend: v['y']+=delta
json.dump(c,open('/home/claude/work/canvas/project/canvas.json','w'),ensure_ascii=False)
print('delta',delta)
