import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
QAF='/_blob/a2e2765a6839e993cfcba573a759509d'; YLD='/_blob/3fa5d19270b4472c8e3c24a4e18425ca'; AMB='/_blob/5f0905176fae101990a5e8db60333a86'
F={}
# ---------- L1 Learn home
courses=[('المبادئ الأولية',6,6,100,'<circle cx="24" cy="24" r="12" fill="#03473F"/><path d="M24 15v10l6 4" stroke="#CAED4F" stroke-width="3" fill="none" stroke-linecap="round"/>'),
('السائق',4,2,50,'<circle cx="24" cy="24" r="13" fill="none" stroke="#03473F" stroke-width="5"/><circle cx="24" cy="24" r="4" fill="#03473F"/><path d="M11 22h9M28 22h9M24 28v9" stroke="#03473F" stroke-width="4" stroke-linecap="round"/>'),
('المركبة',6,1,15,'<path d="M14 22 L18 14 H30 L35 22 Z" fill="#CAED4F"/><rect x="7" y="21" width="34" height="11" rx="5" fill="#CAED4F"/><path d="M19 21 L21 16 H25 V21 Z M27 16 H29 L32 21 H27 Z" fill="#03473F"/><circle cx="15" cy="33" r="4.5" fill="#171716"/><circle cx="33" cy="33" r="4.5" fill="#171716"/>'),
('الطريق',16,5,30,'<path d="M18 40 L22 8 H26 L30 40 Z" fill="#3A3F3C"/><path d="M24 12 V16 M24 21 V26 M24 31 V37" stroke="#CAED4F" stroke-width="2" stroke-linecap="round"/>'),
('قواعد السير',16,7,44,'<rect x="16" y="6" width="16" height="34" rx="6" fill="#171716"/><circle cx="24" cy="14" r="4" fill="#E04B3A"/><circle cx="24" cy="23" r="4" fill="#FFC531"/><circle cx="24" cy="32" r="4" fill="#2FB36B"/>'),
('المخالفات والعقوبات',7,0,0,'<rect x="12" y="8" width="24" height="32" rx="4" fill="#fff" stroke="#B8321F" stroke-width="2"/><path d="M17 16 H31 M17 21 H31 M17 26 H25" stroke="#B8321F" stroke-width="2.5" stroke-linecap="round"/><circle cx="30" cy="32" r="5" fill="#B8321F"/>')]
tiles=''
for n,tot,done,pct,ic in courses:
    tiles+=f'''      <a href="CourseMap.dc.html" style="background:#fff;border-radius:18px;padding:12px;display:flex;flex-direction:column;gap:8px;text-decoration:none;color:#171716">
        <div style="display:flex;align-items:center;justify-content:space-between"><svg aria-hidden="true" width="40" height="40" viewBox="0 0 48 48"><rect x="2" y="2" width="44" height="44" rx="12" fill="#EAF3EE"/>{ic}</svg><span style="font-size:12px;color:#4F5652">{done}/{tot}</span></div>
        <span style="font-size:14px;font-weight:600;line-height:1.3;min-height:36px">{n}</span>
        <div style="height:5px;border-radius:3px;background:#EEF0EA"><div style="width:{pct}%;height:5px;border-radius:3px;background:#03473F"></div></div>
      </a>
'''
F['LearnHome.dc.html']=HEAD.format(title='Learn home')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="flex:1;padding:24px 20px 14px;display:flex;flex-direction:column;gap:12px;overflow:hidden">
    <div style="display:flex;align-items:center;justify-content:space-between">
      <h1 style="margin:0;font-size:26px;font-weight:600">التمارين</h1>
      <div style="height:36px;padding:0 12px;border-radius:12px;background:#fff;display:flex;align-items:center;gap:6px;font-size:14px;font-weight:600"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="#E8762D"><path d="M12 2c1 4 6 6 6 12a6 6 0 0 1-12 0c0-3 2-5 3-7 0 2 1 3 2 3 0-3 0-5 1-8z"/></svg>7 · خاصك طرف واحد اليوم</div>
    </div>
    <a href="BiteCard.dc.html" style="background:#03473F;border-radius:24px;padding:16px;display:flex;gap:14px;align-items:center;text-decoration:none;color:#fff">
      <div style="width:86px;height:86px;border-radius:18px;background:#0A5A4F;display:flex;align-items:center;justify-content:center;flex:none"><img src="{QAF}" alt="" style="width:64px;height:64px;object-fit:contain"></div>
      <div style="flex:1;display:flex;flex-direction:column;gap:6px">
        <span style="font-size:12px;font-weight:700;background:#CAED4F;color:#171716;border-radius:7px;padding:3px 8px;align-self:flex-start">2 دقايق</span>
        <span style="font-size:18px;font-weight:600;line-height:1.3">قواعد الأسبقية</span>
        <span style="display:flex;gap:4px;align-items:center"><span style="width:22px;height:5px;border-radius:3px;background:#CAED4F"></span><span style="width:22px;height:5px;border-radius:3px;background:#fff"></span><span style="width:22px;height:5px;border-radius:3px;background:#2F6F60"></span><span style="width:22px;height:5px;border-radius:3px;background:#2F6F60"></span><span style="font-size:12px;color:#BFD8CE;margin-right:6px">طرف 2 من 4</span></span>
      </div>
      <span style="width:48px;height:48px;border-radius:50%;background:#CAED4F;display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="#03473F"><path d="M8 5v14l11-7z"/></svg></span>
    </a>
    <a href="DailyReview.dc.html" style="background:#CAED4F;border-radius:18px;padding:12px 14px;display:flex;align-items:center;gap:12px;text-decoration:none;color:#171716">
      <svg aria-hidden="true" width="40" height="40" viewBox="0 0 40 40"><rect x="8" y="6" width="22" height="28" rx="5" fill="#03473F" transform="rotate(-10 19 20)"/><rect x="12" y="8" width="22" height="28" rx="5" fill="#fff" stroke="#03473F" stroke-width="2"/><path d="M18 18h10M18 23h7" stroke="#03473F" stroke-width="2.5" stroke-linecap="round"/></svg>
      <div style="flex:1"><div style="font-size:16px;font-weight:600">مراجعة سريعة · 5 بطاقات</div><div style="font-size:13px;color:#33403A">حوايج قريب تنساهم · دقيقة وحدة</div></div>
      <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="2.4" stroke-linecap="round"><path d="M15 6l-6 6 6 6"/></svg>
    </a>
    <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:2px"><span style="font-size:16px;font-weight:600">الدروس ديال نارسا</span><span style="font-size:13px;color:#4F5652">55 درس · 6 محاور</span></div>
    <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px">
{tiles}    </div>
  </div>
{nav('practice')}</div>
'''+tail()
# ---------- L2 Course map
lessons=[('الركوب والنزول من المركبة','done'),('التشوير العمودي','done'),('الإقلاع وولوج حركة السير','done'),('السرعة','done'),('الوضعية على الطريق','done'),('التقابل والتجاوز','done'),('الوقوف والتوقف','done'),('قواعد الأسبقية','cur'),('تغيير الاتجاه','todo'),('السياقة عند الاقتراب من الأجزاء المميزة','todo'),('السياقة في المنعرجات','todo')]
rows=''
for i,(t,s) in enumerate(lessons):
    if s=='done':
        dot='<span style="width:36px;height:36px;border-radius:50%;background:#03473F;display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>'
        rows+=f'      <a href="BiteCard.dc.html" style="display:flex;align-items:center;gap:12px;text-decoration:none;color:#4F5652;font-size:14px;padding:3px 0">{dot}<span style="flex:1">{t}</span></a>\n'
    elif s=='cur':
        rows+=f'''      <a href="BiteCard.dc.html" style="display:flex;align-items:center;gap:12px;text-decoration:none;color:#171716;background:#fff;border:2px solid #03473F;border-radius:18px;padding:12px;margin:4px 0">
        <span style="width:44px;height:44px;border-radius:50%;background:#CAED4F;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 0 0 5px rgba(202,237,79,.35)"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="#03473F"><path d="M8 5v14l11-7z"/></svg></span>
        <span style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:16px;font-weight:600">{t}</span><span style="display:flex;gap:4px;align-items:center"><span style="width:26px;height:6px;border-radius:3px;background:#03473F"></span><span style="width:26px;height:6px;border-radius:3px;background:#E1DFD6"></span><span style="width:26px;height:6px;border-radius:3px;background:#E1DFD6"></span><span style="width:26px;height:6px;border-radius:3px;background:#E1DFD6"></span><span style="font-size:12px;color:#4F5652;margin-right:6px">4 طراف · 8 دقايق</span></span></span>
      </a>
'''
    else:
        dot='<span style="width:36px;height:36px;border-radius:50%;background:#fff;border:2px solid #C9CDC6;box-sizing:border-box;flex:none"></span>'
        rows+=f'      <a href="BiteCard.dc.html" style="display:flex;align-items:center;gap:12px;text-decoration:none;color:#171716;font-size:14px;padding:3px 0">{dot}<span style="flex:1">{t}</span></a>\n'
F['CourseMap.dc.html']=HEAD.format(title='Course map')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 10px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='LearnHome.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">قواعد السير</div><div style="font-size:13px;color:#4F5652">7 من 16 دروس · 79 طرف</div></div>
  </div>
  <div style="padding:0 20px 8px"><div style="height:8px;border-radius:4px;background:#E1DFD6"><div style="width:44%;height:8px;border-radius:4px;background:#03473F"></div></div></div>
  <div style="flex:1;padding:8px 20px 16px;display:flex;flex-direction:column;gap:6px;overflow:hidden;position:relative">
{rows}    <div style="font-size:13px;color:#4F5652;text-align:center;padding-top:4px">+ 5 دروس أخرى</div>
  </div>
{nav('practice')}</div>
'''+tail()
# ---------- L3 Bite card
seg=lambda n,cur: ''.join(f'<span style="flex:1;height:4px;border-radius:2px;background:{"#fff" if i<cur else "rgba(255,255,255,.3)"}"></span>' for i in range(n))
F['BiteCard.dc.html']=HEAD.format(title='Bite card')+'<div dir="rtl" style="position:relative;width:390px;height:844px;overflow:hidden;font-family:\'Readex Pro\',sans-serif;color:#fff;background:#03473F;display:flex;flex-direction:column">'+f'''
  <div style="padding:16px 16px 0;display:flex;gap:4px">{seg(5,2)}</div>
  <div style="padding:12px 16px 0;display:flex;align-items:center;gap:10px">
    <a href="CourseMap.dc.html" aria-label="سد" style="width:40px;height:40px;border-radius:12px;background:rgba(255,255,255,.12);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></a>
    <div style="flex:1;font-size:13px;color:#BFD8CE">قواعد الأسبقية · طرف 2</div>
    <span style="font-size:12px;font-weight:600;background:rgba(255,255,255,.12);border-radius:9px;padding:6px 10px">بطاقة 2 من 5</span>
  </div>
  <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 28px;gap:22px;text-align:center">
    <div style="width:230px;height:230px;border-radius:40px;background:#0A5A4F;display:flex;align-items:center;justify-content:center"><img src="{QAF}" alt="علامة قف" style="width:180px;height:180px;object-fit:contain"></div>
    <div style="font-size:30px;font-weight:700;line-height:1.35">قف = وقوف كامل</div>
    <div style="font-size:17px;line-height:1.7;color:#D3E4DB">حتى إلى كانت الطريق خاوية، كتوقف عند حدود الطريق، ومن بعد كتعطي الأسبقية.</div>
    <div style="font-size:12px;color:#8FB5A8">من درس «قواعد الأسبقية» · نارسا</div>
  </div>
  <div style="position:absolute;left:14px;bottom:170px;display:flex;flex-direction:column;gap:14px">
    <button aria-label="سمع بالدارجة" style="width:50px;height:50px;border-radius:50%;border:0;background:rgba(255,255,255,.14);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.2" stroke-linecap="round"><path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16 9a4 4 0 0 1 0 6M19 6a8 8 0 0 1 0 12"/></svg></button>
    <button aria-label="حفظ البطاقة" style="width:50px;height:50px;border-radius:50%;border:0;background:rgba(255,255,255,.14);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"/></svg></button>
  </div>
  <div style="padding:0 20px 28px;display:flex;flex-direction:column;align-items:center;gap:12px">
    <div style="display:flex;flex-direction:column;align-items:center;gap:2px;color:#BFD8CE;font-size:13px"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 15l6-6 6 6"/></svg>طلع للبطاقة الجاية</div>
    <a href="QuickCheck.dc.html" style="width:100%;height:56px;border-radius:18px;background:#CAED4F;color:#171716;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">التالي</a>
  </div>
</div>
'''+tail()
# ---------- L4 Quick check (true/false)
F['QuickCheck.dc.html']=HEAD.format(title='Quick check')+'<div dir="rtl" style="position:relative;width:390px;height:844px;overflow:hidden;font-family:\'Readex Pro\',sans-serif;color:#171716;background:#F5F4EE;display:flex;flex-direction:column">'+f'''
  <div style="padding:16px 16px 0;display:flex;gap:4px">{''.join(f'<span style="flex:1;height:4px;border-radius:2px;background:{"#03473F" if i<3 else "#DCDCD3"}"></span>' for i in range(5))}</div>
  <div style="padding:14px 20px 0;display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:13px;font-weight:600;color:#03473F;background:#EAF3EE;border-radius:9px;padding:6px 10px">سؤال سريع · بلا بنزين</span>
    <span style="font-size:13px;color:#4F5652">بطاقة 3 من 5</span>
  </div>
  <div style="flex:1;padding:18px 24px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">
    <div style="{{{{cardStyle}}}}">
      <img src="{YLD}" alt="علامة أعط الأسبقية" style="width:150px;height:150px;object-fit:contain">
      <div style="font-size:22px;font-weight:600;line-height:1.5;text-align:center">هاد العلامة كتعني خاصك توقف ديما</div>
      <sc-if value="{{{{answered}}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="{{{{fbStyle}}}}">{{{{fb}}}}</div>
      </sc-if>
    </div>
    <div style="font-size:14px;color:#4F5652">صح ولا غلط؟</div>
  </div>
  <div style="padding:0 20px 32px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">
    <button onClick="{{{{pickFalse}}}}" style="height:68px;border-radius:20px;border:0;background:#FBE4DF;color:#B8321F;font-size:20px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:8px"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#B8321F" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>غلط</button>
    <button onClick="{{{{pickTrue}}}}" style="height:68px;border-radius:20px;border:0;background:#EAF3EE;color:#03473F;font-size:20px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:8px"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>صح</button>
  </div>
  <sc-if value="{{{{answered}}}}" hint-placeholder-val="{{{{ false }}}}">
    <a href="BiteDone.dc.html" style="position:absolute;left:20px;right:20px;bottom:32px;height:68px;border-radius:20px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">كمّل</a>
  </sc-if>
</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { a: null }; }
  renderVals() {
    const a = this.state.a, right = a === 'f';
    return {
      answered: a !== null,
      pickTrue: () => this.setState({ a: 't' }), pickFalse: () => this.setState({ a: 'f' }),
      fb: right ? 'برافو! كتعطي الأسبقية، والوقوف غير إلى كان شي حد جاي.' : 'لا، هادي ماشي «قف»: كتعطي الأسبقية، والوقوف غير إلى كان شي حد جاي.',
      fbStyle: 'font-size:14px;line-height:1.6;text-align:center;border-radius:12px;padding:10px 12px;' + (right ? 'background:#EAF3EE;color:#03473F' : 'background:#FBE4DF;color:#7A1E10'),
      cardStyle: 'width:100%;box-sizing:border-box;background:#fff;border-radius:28px;padding:28px 22px;display:flex;flex-direction:column;align-items:center;gap:16px;box-shadow:0 10px 30px rgba(3,71,63,.12);' + (a ? (right ? 'border:3px solid #2FB36B' : 'border:3px solid #B8321F') : 'border:3px solid transparent')
    };
  }
}''')
# ---------- L5 Bite done
F['BiteDone.dc.html']=HEAD.format(title='Bite done')+ROOT.format(bg='#03473F')+f'''
  <div style="flex:1;padding:70px 24px 28px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center;color:#fff">
    <svg role="img" aria-label="طرف كمل" width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="75" r="62" fill="#0A5A4F"/><circle cx="75" cy="75" r="62" fill="none" stroke="#CAED4F" stroke-width="10" stroke-dasharray="195 390" stroke-linecap="round" transform="rotate(-90 75 75)"/><path d="M50 76l17 17 34-36" fill="none" stroke="#CAED4F" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M14 30l8 5M136 26l-8 7M20 124l8-4M132 126l-8-5" stroke="#CAED4F" stroke-width="5" stroke-linecap="round"/></svg>
    <h1 style="margin:0;font-size:28px;font-weight:600">طرف كمل!</h1>
    <div style="font-size:15px;color:#BFD8CE">قواعد الأسبقية · 2 من 4</div>
    <div style="width:100%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:8px">
      <div style="background:#0A5A4F;border-radius:16px;padding:12px 4px"><div style="font-size:20px;font-weight:700;color:#CAED4F">1:52</div><div style="font-size:12px;color:#BFD8CE">دقيقة</div></div>
      <div style="background:#0A5A4F;border-radius:16px;padding:12px 4px"><div style="font-size:20px;font-weight:700;color:#CAED4F">2/2</div><div style="font-size:12px;color:#BFD8CE">أسئلة صحاح</div></div>
      <div style="background:#0A5A4F;border-radius:16px;padding:12px 4px;display:flex;flex-direction:column;align-items:center"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24"><path d="M12 2c1 4 7 6 7 13a7 7 0 0 1-14 0c0-3 2-5.5 3.5-7.5C9 10 10 11 11 11c0-3.5 0-6 1-9z" fill="#F08A24"/></svg><div style="font-size:12px;color:#BFD8CE">8 أيام</div></div>
    </div>
    <div style="width:100%;background:#0A5A4F;border-radius:16px;padding:12px 14px;display:flex;align-items:center;gap:10px;text-align:right;font-size:14px"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>السلسلة محفوظة اليوم. أي طرف زايد = بونوس</div>
    <a href="BiteCard.dc.html" style="margin-top:auto;width:100%;height:58px;border-radius:18px;background:#CAED4F;color:#171716;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:8px;text-decoration:none">طرف آخر<span style="font-size:13px;font-weight:500">· 2 دقايق</span></a>
    <a href="LearnHome.dc.html" style="font-size:15px;color:#BFD8CE;text-decoration:none;padding:4px">صافي لليوم</a>
  </div>
</div>
'''+tail()
# ---------- L6 Daily review (flip)
F['DailyReview.dc.html']=HEAD.format(title='Daily review')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 0;display:flex;align-items:center;gap:12px">
    <a href="LearnHome.dc.html" aria-label="سد" style="width:40px;height:40px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></a>
    <div style="flex:1;display:flex;flex-direction:column;gap:6px"><div style="font-size:13px;color:#4F5652">مراجعة سريعة · 2 من 5</div><div style="height:6px;border-radius:3px;background:#E1DFD6"><div style="width:40%;height:6px;border-radius:3px;background:#03473F"></div></div></div>
  </div>
  <div style="flex:1;padding:24px;display:flex;flex-direction:column;justify-content:center;gap:16px">
    <button onClick="{{{{flip}}}}" style="{{{{cardStyle}}}}">
      <sc-if value="{{{{front}}}}" hint-placeholder-val="{{{{ true }}}}">
        <img src="{AMB}" alt="سيارة الإسعاف" style="width:220px;height:150px;object-fit:contain">
        <span style="font-size:22px;font-weight:600;line-height:1.5">شكون عندو الأسبقية ملي كيشعل الضو والصفارة؟</span>
        <span style="font-size:13px;color:#4F5652;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#4F5652" stroke-width="2.2" stroke-linecap="round"><path d="M4 12a8 8 0 0 1 14-5M20 12a8 8 0 0 1-14 5"/><path d="M18 3v4h-4M6 21v-4h4"/></svg>ضغط باش تقلب البطاقة</span>
      </sc-if>
      <sc-if value="{{{{back}}}}" hint-placeholder-val="{{{{ false }}}}">
        <span style="font-size:13px;font-weight:600;color:#CAED4F">الجواب</span>
        <span style="font-size:24px;font-weight:700;line-height:1.5;color:#fff">مركبات الأولوية: الإسعاف، الوقاية المدنية، الأمن…</span>
        <span style="font-size:15px;color:#D3E4DB;line-height:1.6">كتخلي ليهم الطريق ديما.</span>
      </sc-if>
    </button>
  </div>
  <div style="padding:0 20px 32px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">
    <a href="DailyReview.dc.html" style="height:62px;border-radius:18px;background:#FBE4DF;color:#B8321F;font-size:17px;font-weight:700;display:flex;align-items:center;justify-content:center;text-decoration:none">نسيتها</a>
    <a href="DailyReview.dc.html" style="height:62px;border-radius:18px;background:#03473F;color:#fff;font-size:17px;font-weight:700;display:flex;align-items:center;justify-content:center;text-decoration:none">عرفتها</a>
  </div>
</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { back: false }; }
  renderVals() {
    const b = this.state.back;
    return { front: !b, back: b, flip: () => this.setState({ back: !b }),
      cardStyle: 'width:100%;min-height:420px;box-sizing:border-box;border:0;border-radius:28px;padding:28px 22px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;text-align:center;font-family:inherit;cursor:pointer;box-shadow:0 10px 30px rgba(3,71,63,.12);' + (b ? 'background:#03473F' : 'background:#fff;color:#171716') };
  }
}''')
for k,v in F.items(): open(k,'w').write(v)
print('ok')
