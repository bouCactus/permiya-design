import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
import os; os.chdir('/home/claude/work/canvas/project')
# ---- ExamHistory
scores=[24,27,31,33,27,35]
W,H,P=310,120,14
def X(i): return P+i*(W-2*P)/5
def Y(v): return H-10-(v-20)/(40-20)*(H-24)
pts=' '.join(f'{X(i):.0f},{Y(v):.0f}' for i,v in enumerate(scores))
dots=''.join(f'<circle cx="{X(i):.0f}" cy="{Y(v):.0f}" r="{5 if i==5 else 4}" fill="{"#CAED4F" if v>=32 else "#fff"}" stroke="{"#03473F" if v>=32 else "#B8321F"}" stroke-width="2.5"/>' for i,v in enumerate(scores))
py=Y(32)
chart=f'''<svg role="img" aria-label="آخر 6 نتائج" width="100%" height="{H}" viewBox="0 0 {W} {H}" preserveAspectRatio="none"><line x1="0" y1="{py:.0f}" x2="{W}" y2="{py:.0f}" stroke="#03473F" stroke-width="1.5" stroke-dasharray="5 5" opacity=".5"/><polyline points="{pts}" fill="none" stroke="#03473F" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>{dots}</svg>'''
exams=[(6,'اليوم',35,'24 دقيقة'),(5,'البارح',27,'26 دقيقة'),(4,'14 دجنبر',33,'25 دقيقة'),(3,'12 دجنبر',31,'27 دقيقة'),(2,'9 دجنبر',27,'28 دقيقة'),(1,'5 دجنبر',24,'29 دقيقة')]
# note: spec said 4 passed; scores give 2 passes at >=32 — subtitle follows data
rows=''
for n,d,s,t in exams:
    ok=s>=32
    pill=f'<span style="font-size:12px;font-weight:600;border-radius:8px;padding:4px 9px;{"background:#CAED4F;color:#03473F" if ok else "background:#FBE4DF;color:#B8321F"}">{"ناجح" if ok else "ما نجحتيش"}</span>'
    rows+=f'''      <a href="{"Results.dc.html" if ok else "ResultsFail.dc.html"}" style="background:#fff;border-radius:16px;padding:11px 12px;display:flex;align-items:center;gap:12px;text-decoration:none;color:#171716">
        <span style="width:40px;height:40px;border-radius:12px;background:{"#EAF3EE" if ok else "#FBE4DF"};color:{"#03473F" if ok else "#B8321F"};font-size:16px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none">{n}</span>
        <span style="flex:1;min-width:0;display:flex;flex-direction:column;gap:2px"><span style="font-size:15px;font-weight:600">{s} من 40</span><span style="font-size:12px;color:#4F5652">{d} · {t}</span></span>
        {pill}
        <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#9AA09C" stroke-width="2.4" stroke-linecap="round"><path d="M15 6l-6 6 6 6"/></svg>
      </a>
'''
npass=sum(1 for e in exams if e[2]>=32)
F={}
F['ExamHistory.dc.html']=HEAD.format(title='Exam history')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 8px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='ExamStart.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">الامتحانات ديالي</div><div style="font-size:13px;color:#4F5652">6 امتحانات · نجحتي ف {npass}</div></div>
  </div>
  <div style="flex:1;padding:4px 20px 12px;display:flex;flex-direction:column;gap:10px;overflow:hidden">
    <div style="background:#fff;border-radius:20px;padding:14px 14px 10px">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px"><span style="font-size:14px;font-weight:600">آخر 6 نتائج</span><span style="font-size:12px;color:#03473F;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="18" height="4"><line x1="0" y1="2" x2="18" y2="2" stroke="#03473F" stroke-width="1.5" stroke-dasharray="4 3"/></svg>32 باش تنجح</span></div>
      {chart}
      <div style="display:flex;justify-content:space-between;font-size:11px;color:#8A8F8B;padding:0 6px" dir="ltr"><span>1</span><span>2</span><span>3</span><span>4</span><span>5</span><span>6</span></div>
    </div>
{rows}  </div>
{nav('exam')}</div>
'''+tail()
# ---- Readiness
CHK='<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>'
crit=[('آخر 3 امتحانات فوق 32','2 من 3',False),('كل المحاور فوق 70%','4 من 6',False),('الإشارات','12 من 12',True),('سلسلة 7 أيام','7 من 7',True)]
cl=''
for i,(t,v,ok) in enumerate(crit):
    ic=f'<span style="width:28px;height:28px;border-radius:50%;background:#CAED4F;display:flex;align-items:center;justify-content:center;flex:none">{CHK}</span>' if ok else '<span style="width:28px;height:28px;border-radius:50%;border:2.5px solid #C9CDC6;box-sizing:border-box;flex:none"></span>'
    cl+=f'<div style="display:flex;align-items:center;gap:12px;padding:10px 0;{"border-top:1px solid #EEF0EA;" if i else ""}">{ic}<span style="flex:1;font-size:15px">{t}</span><span style="font-size:13px;font-weight:600;color:{"#03473F" if ok else "#4F5652"}">{v}</span></div>'
import math
r=92; cxg,cyg=120,112; pct=.68
ex=cxg-r*math.cos(math.pi*pct); ey=cyg-r*math.sin(math.pi*pct)
gauge=f'''<svg role="img" aria-label="الجاهزية 68%" width="240" height="126" viewBox="0 0 240 126"><path d="M{cxg-r} {cyg} A{r} {r} 0 0 1 {cxg+r} {cyg}" fill="none" stroke="#0A5A4F" stroke-width="18" stroke-linecap="round"/><path d="M{cxg-r} {cyg} A{r} {r} 0 0 1 {ex:.1f} {ey:.1f}" fill="none" stroke="#CAED4F" stroke-width="18" stroke-linecap="round"/></svg>'''
F['Readiness.dc.html']=HEAD.format(title='Readiness')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 8px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='HomeV3.dc.html')}
    <div style="flex:1;font-size:20px;font-weight:600">واش واجد للامتحان؟</div>
  </div>
  <div style="flex:1;padding:4px 20px 0;display:flex;flex-direction:column;gap:10px;overflow:hidden">
    <div style="background:#03473F;border-radius:24px;padding:16px 16px 14px;display:flex;flex-direction:column;align-items:center;color:#fff">
      <div style="position:relative;width:240px;height:126px">{gauge}
        <div style="position:absolute;left:0;right:0;bottom:2px;text-align:center"><div style="font-size:38px;font-weight:700;line-height:1">68%</div><div style="font-size:14px;color:#CAED4F;font-weight:600;margin-top:4px">قريب</div></div>
      </div>
      <div style="font-size:13px;color:#BFD8CE;margin-top:8px;text-align:center">خاصك 3 امتحانات متتابعين فوق 32</div>
    </div>
    <div style="background:#fff;border-radius:18px;padding:4px 14px">{cl}</div>
    <div style="background:#FBE4DF;border-radius:18px;padding:12px 14px;display:flex;align-items:center;gap:12px">
      <svg aria-hidden="true" width="36" height="36" viewBox="0 0 48 48" style="flex:none"><rect x="12" y="8" width="24" height="32" rx="4" fill="#fff" stroke="#B8321F" stroke-width="2"/><path d="M17 16 H31 M17 21 H31 M17 26 H25" stroke="#B8321F" stroke-width="2.5" stroke-linecap="round"/><circle cx="30" cy="32" r="5" fill="#B8321F"/></svg>
      <div style="flex:1;min-width:0"><div style="font-size:12px;color:#7A1E10">أضعف محور</div><div style="font-size:15px;font-weight:600;color:#7A1E10">المخالفات والعقوبات · 0%</div></div>
      <a href="BiteCard.dc.html" style="height:38px;padding:0 14px;border-radius:12px;background:#B8321F;color:#fff;font-size:14px;font-weight:600;display:flex;align-items:center;text-decoration:none;white-space:nowrap">بدا طرف</a>
    </div>
  </div>
  <div style="padding:10px 20px 26px;display:flex;flex-direction:column;gap:8px;align-items:center">
    <a href="ExamStart.dc.html" style="width:100%;height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">دوز امتحان تجريبي</a>
    <div style="font-size:12px;color:#4F5652;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#4F5652" stroke-width="2.2" stroke-linecap="round"><path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>الامتحان الحقيقي كيدوز فمركز نارسا</div>
  </div>
</div>
'''+tail()
for k,v in F.items(): open(k,'w').write(v)
print('ok',npass)
