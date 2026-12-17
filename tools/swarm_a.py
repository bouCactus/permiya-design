import sys,os; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
Q01='/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5'
F={}
seg=''.join(f'<span style="flex:1;height:4px;border-radius:2px;background:{"#fff" if i<3 else "rgba(255,255,255,.3)"}"></span>' for i in range(5))
F['VideoBite.dc.html']=HEAD.format(title='Video bite')+'<div dir="rtl" style="position:relative;width:390px;height:844px;overflow:hidden;font-family:\'Readex Pro\',sans-serif;color:#fff;background:#03473F;display:flex;flex-direction:column">'+f'''
  <div style="padding:16px 16px 0;display:flex;gap:4px">{seg}</div>
  <div style="padding:12px 16px 0;display:flex;align-items:center;gap:10px">
    <a href="CourseMap.dc.html" aria-label="سد" style="width:40px;height:40px;border-radius:12px;background:rgba(255,255,255,.12);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></a>
    <div style="flex:1;font-size:13px;color:#BFD8CE">قواعد الأسبقية · طرف 3</div>
    <span style="font-size:12px;font-weight:600;background:rgba(255,255,255,.12);border-radius:9px;padding:6px 10px">فيديو نارسا</span>
  </div>
  <div style="flex:1;padding:22px 20px 0;display:flex;flex-direction:column;gap:16px">
    <div style="position:relative;height:300px;border-radius:28px;overflow:hidden;background:#0A5A4F url({Q01}) center/cover">
      <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.55))"></div>
      <button onClick="{{{{toggle}}}}" aria-label="{{{{playLabel}}}}" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:76px;height:76px;border-radius:50%;border:0;background:rgba(255,255,255,.92);display:flex;align-items:center;justify-content:center">
        <sc-if value="{{{{paused}}}}" hint-placeholder-val="{{{{ true }}}}"><svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="#03473F"><path d="M8 5v14l11-7z"/></svg></sc-if>
        <sc-if value="{{{{playing}}}}" hint-placeholder-val="{{{{ false }}}}"><svg aria-hidden="true" width="28" height="28" viewBox="0 0 24 24" fill="#03473F"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg></sc-if>
      </button>
      <div style="position:absolute;left:14px;right:14px;bottom:14px;display:flex;flex-direction:column;gap:8px">
        <div dir="ltr" style="height:5px;border-radius:3px;background:rgba(255,255,255,.35)"><div style="{{{{barStyle}}}}"></div></div>
        <div style="display:flex;justify-content:space-between;align-items:center">
          <span dir="ltr" style="font-size:13px;font-weight:600;unicode-bidi:isolate">{{{{time}}}} / 0:40</span>
          <button onClick="{{{{toggleCc}}}}" style="{{{{ccStyle}}}}">ترجمة بالدارجة</button>
        </div>
      </div>
    </div>
    <sc-if value="{{{{cc}}}}" hint-placeholder-val="{{{{ true }}}}">
      <div style="background:rgba(0,0,0,.25);border-radius:14px;padding:10px 14px;font-size:14px;line-height:1.6;color:#D3E4DB;text-align:center">«شوف على ليمنك قبل ما تدخل للملتقى»</div>
    </sc-if>
    <div style="font-size:24px;font-weight:700;line-height:1.45;text-align:center">بلا إشارات؟ الأسبقية للي جاي من ليمن</div>
    <div style="font-size:12px;color:#8FB5A8;text-align:center">من درس «قواعد الأسبقية» · نارسا</div>
  </div>
  <div style="padding:0 20px 28px">
    <a href="QuickCheck.dc.html" style="width:100%;height:56px;border-radius:18px;background:#CAED4F;color:#171716;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">التالي</a>
  </div>
</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { playing: false, cc: true }; }
  renderVals() {
    const p = this.state.playing, cc = this.state.cc;
    return { paused: !p, playing: p, cc,
      playLabel: p ? 'وقف الفيديو' : 'شغّل الفيديو',
      toggle: () => this.setState({ playing: !p }),
      toggleCc: () => this.setState({ cc: !cc }),
      time: p ? '0:26' : '0:18',
      barStyle: 'height:5px;border-radius:3px;background:#CAED4F;width:' + (p ? '65%' : '45%'),
      ccStyle: 'height:30px;padding:0 10px;border-radius:9px;border:0;font-size:12px;font-weight:600;' + (cc ? 'background:#CAED4F;color:#171716' : 'background:rgba(255,255,255,.2);color:#fff') };
  }
}''')
# Progress
days=['ن','ث','ر','خ','ج','س','ح']; mins=[4,6,2,8,5,0,3]; today=6
bars=''.join(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;justify-content:flex-end;height:100%"><span style="font-size:11px;color:#4F5652">{m}</span><div style="width:100%;max-width:26px;height:{max(m*10,4)}px;border-radius:7px;background:{"#CAED4F" if i==today else ("#03473F" if m else "#E1DFD6")}"></div><span style="font-size:12px;{"font-weight:700;color:#03473F" if i==today else "color:#4F5652"}">{d}</span></div>' for i,(d,m) in enumerate(zip(days,mins)))
axes=[('المبادئ الأولية',100),('السائق',50),('المركبة',15),('الطريق',30),('قواعد السير',44),('المخالفات والعقوبات',0)]
ax=''.join(f'<a href="CourseMap.dc.html" style="display:flex;align-items:center;gap:10px;text-decoration:none;color:#171716;padding:5px 0"><span style="width:118px;font-size:13px;flex:none">{n}</span><div style="flex:1;height:8px;border-radius:4px;background:#EEF0EA"><div style="width:{p}%;height:8px;border-radius:4px;background:{"#B8321F" if p==0 else "#03473F"}"></div></div><span style="width:38px;font-size:12px;color:#4F5652;text-align:left">{p}%</span></a>' for n,p in axes)
tiles=''.join(f'<div style="background:#fff;border-radius:16px;padding:10px 6px;text-align:center"><div style="font-size:20px;font-weight:700;color:#03473F">{v}</div><div style="font-size:12px;color:#4F5652">{l}</div></div>' for v,l in [('18','طراف هاد السيمانة'),('28','دقايق'),('86%','صحاح')])
F['Progress.dc.html']=HEAD.format(title='My progress')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 8px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='Account.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">التقدم ديالي</div><div style="font-size:13px;color:#4F5652">هاد السيمانة</div></div>
  </div>
  <div style="flex:1;padding:4px 20px 12px;display:flex;flex-direction:column;gap:10px;overflow:hidden">
    <div style="background:#fff;border-radius:18px;padding:12px 14px">
      <div style="font-size:13px;color:#4F5652;margin-bottom:6px">دقايق ديال التعلم كل نهار</div>
      <div style="height:118px;display:flex;gap:8px;align-items:flex-end">{bars}</div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px">{tiles}</div>
    <div style="background:#fff;border-radius:18px;padding:10px 14px">
      <div style="font-size:14px;font-weight:600;padding:2px 0 4px">الجاهزية حسب المحاور</div>
      {ax}
    </div>
    <div style="background:#FBE4DF;border-radius:18px;padding:12px 14px;display:flex;align-items:center;gap:12px">
      <svg aria-hidden="true" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="#B8321F" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/></svg>
      <div style="flex:1"><div style="font-size:15px;font-weight:600;color:#7A1E10">نقطة ضعيفة: المخالفات</div><div style="font-size:12px;color:#7A1E10">مازال ما بديتيهاش</div></div>
      <a href="BiteCard.dc.html" style="height:40px;padding:0 14px;border-radius:12px;background:#B8321F;color:#fff;font-size:14px;font-weight:600;display:flex;align-items:center;text-decoration:none">بدا طرف</a>
    </div>
  </div>
{nav('account')}</div>
'''+tail()
os.chdir('/home/claude/work/canvas/project')
for k,v in F.items(): open(k,'w').write(v)
