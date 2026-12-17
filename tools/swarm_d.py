import sys,os; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
F={}
conf=''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{c}" transform="rotate({r} {x} {y})"/>' for x,y,w,h,c,r in [(20,30,10,5,'#CAED4F',20),(300,40,12,5,'#F08A24',-25),(60,140,8,8,'#fff',0),(330,150,10,5,'#CAED4F',40),(40,230,12,5,'#FFC531',-15),(310,240,8,8,'#fff',30),(150,20,10,5,'#FFC531',60),(240,15,8,8,'#CAED4F',0)])
stats=''.join(f'<div style="background:#0A5A4F;border-radius:14px;padding:10px 2px"><div style="font-size:18px;font-weight:700;color:#CAED4F">{a}</div><div style="font-size:11px;color:#BFD8CE">{b}</div></div>' for a,b in [('6','دروس'),('6','طراف'),('42','دقيقة'),('92%','صحاح')])
F['CourseDone.dc.html']=HEAD.format(title='Course done')+ROOT.format(bg='#03473F')+f'''
  <div style="position:relative;flex:1;padding:40px 22px 28px;display:flex;flex-direction:column;align-items:center;gap:10px;color:#fff;text-align:center">
    <svg aria-hidden="true" width="390" height="280" viewBox="0 0 390 280" style="position:absolute;top:0;left:0">{conf}</svg>
    <svg role="img" aria-label="ميدالية" width="140" height="160" viewBox="0 0 140 160" style="position:relative"><path d="M40 0h22l14 50H54z" fill="#CAED4F"/><path d="M100 0H78L64 50h22z" fill="#0A5A4F" stroke="#CAED4F" stroke-width="2"/><circle cx="70" cy="100" r="52" fill="#FFC531"/><circle cx="70" cy="100" r="40" fill="#F0A818"/><path d="M70 74l8 16 18 3-13 12 3 18-16-9-16 9 3-18-13-12 18-3z" fill="#fff"/></svg>
    <div style="position:relative;font-size:13px;font-weight:600;background:#CAED4F;color:#171716;border-radius:8px;padding:4px 10px">المحور 1 من 6 كمل</div>
    <h1 style="position:relative;margin:2px 0 0;font-size:24px;font-weight:600;line-height:1.4">المبادئ الأولية في السلامة الطرقية</h1>
    <div style="width:100%;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:6px">{stats}</div>
    <div style="width:100%;box-sizing:border-box;background:#0A5A4F;border-radius:16px;padding:12px 14px;display:flex;align-items:center;gap:10px;font-size:15px">
      <svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17l6-6 4 4 8-8M15 7h6v6"/></svg>
      <span style="flex:1;text-align:right">الجاهزية</span><span dir="ltr" style="unicode-bidi:isolate;color:#BFD8CE">61%</span><span style="color:#BFD8CE">←</span><span dir="ltr" style="unicode-bidi:isolate;font-weight:700;color:#CAED4F">68%</span>
    </div>
    <a href="CourseMap.dc.html" style="width:100%;box-sizing:border-box;background:#fff;color:#171716;border-radius:16px;padding:12px 14px;display:flex;align-items:center;gap:12px;text-decoration:none;text-align:right">
      <svg aria-hidden="true" width="40" height="40" viewBox="0 0 48 48"><rect x="2" y="2" width="44" height="44" rx="12" fill="#EAF3EE"/><circle cx="24" cy="24" r="13" fill="none" stroke="#03473F" stroke-width="5"/><circle cx="24" cy="24" r="4" fill="#03473F"/><path d="M11 22h9M28 22h9M24 28v9" stroke="#03473F" stroke-width="4" stroke-linecap="round"/></svg>
      <div style="flex:1"><div style="font-size:12px;color:#4F5652">المحور الجاي</div><div style="font-size:16px;font-weight:600">السائق · 4 دروس</div></div>
      <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="2.4" stroke-linecap="round"><path d="M15 6l-6 6 6 6"/></svg>
    </a>
    <a href="ExamStart.dc.html" style="margin-top:auto;width:100%;height:58px;border-radius:18px;background:#CAED4F;color:#171716;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">جرّب امتحان تجريبي</a>
    <a href="LearnHome.dc.html" style="font-size:15px;color:#BFD8CE;text-decoration:none;padding:4px">رجع للتمارين</a>
  </div>
</div>
'''+tail()
les=''.join(f'''      <a href="BiteCard.dc.html" style="display:flex;align-items:center;gap:12px;padding:12px 14px;text-decoration:none;color:#171716;{"border-top:1px solid #EEF0EA" if i else ""}">
        <span style="width:36px;height:36px;border-radius:10px;background:#EAF3EE;display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg></span>
        <span style="flex:1"><span style="display:block;font-size:15px;font-weight:600">{t}</span><span style="font-size:12px;color:#4F5652">{n} طراف · محمّل</span></span>
        <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="#03473F"><path d="M8 5v14l11-7z"/></svg>
      </a>
''' for i,(t,n) in enumerate([('قواعد الأسبقية',4),('السرعة',7)]))
F['NoInternet.dc.html']=HEAD.format(title='No internet')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="flex:1;padding:44px 20px 16px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center;overflow:hidden">
    <svg role="img" aria-label="ماكاينش الأنترنيت" width="150" height="120" viewBox="0 0 150 120"><circle cx="75" cy="60" r="58" fill="#EAF3EE"/><path d="M45 82h58a18 18 0 0 0 2-36 26 26 0 0 0-50-6 20 20 0 0 0-10 42z" fill="#fff" stroke="#03473F" stroke-width="4" stroke-linejoin="round"/><path d="M40 28l70 66" stroke="#B8321F" stroke-width="6" stroke-linecap="round"/></svg>
    <h1 style="margin:4px 0 0;font-size:24px;font-weight:600">ماكاينش الأنترنيت</h1>
    <div style="font-size:15px;line-height:1.7;color:#4F5652">الطراف المحمّلين خدامين عادي. البنزين والمراجعة اليومية كيتسناو حتى ترجع متصل.</div>
    <div style="width:100%;text-align:right;font-size:14px;font-weight:600;margin-top:6px">موجودين دابا</div>
    <div style="width:100%;background:#fff;border-radius:18px;display:flex;flex-direction:column;text-align:right">
{les}    </div>
    <a href="Downloads.dc.html" style="margin-top:auto;width:100%;height:56px;border-radius:18px;background:#03473F;color:#fff;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">شوف الدروس المحمّلة</a>
    <button onClick="{{{{retry}}}}" style="border:0;background:transparent;font-size:15px;color:#03473F;padding:4px;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2.2" stroke-linecap="round"><path d="M4 12a8 8 0 0 1 14-5M20 12a8 8 0 0 1-14 5"/><path d="M18 3v4h-4M6 21v-4h4"/></svg>{{{{retryLabel}}}}</button>
  </div>
{nav('practice')}</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { busy: false }; }
  renderVals() {
    return { retryLabel: this.state.busy ? 'كنقلبو...' : 'عاود جرّب',
      retry: () => { if (this.state.busy) return; this.setState({ busy: true }); setTimeout(() => this.setState({ busy: false }), 1500); } };
  }
}''')
os.chdir('/home/claude/work/canvas/project')
for k,v in F.items(): open(k,'w').write(v)
