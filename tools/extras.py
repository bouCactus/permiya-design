import sys,json; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
F={}
# 1 Quit exam
F['QuitExam.dc.html']=HEAD.format(title='Quit exam')+'''<div dir="rtl" style="position:relative;width:390px;height:844px;overflow:hidden;font-family:'Readex Pro',sans-serif;color:#171716;background:#F5F4EE">
  <img src="/_blob/e6bae0b6592a6882d27a88c6f8e5ff10" alt="" style="position:absolute;top:84px;left:0;width:390px;height:250px;object-fit:cover">
  <div style="position:absolute;inset:0;background:rgba(10,20,17,.62)"></div>
  <div style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:28px 28px 0 0;padding:28px 24px 32px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center">
    <svg aria-hidden="true" width="84" height="84" viewBox="0 0 84 84"><circle cx="42" cy="42" r="40" fill="#FBE4DF"/><path d="M32 22h20v40H32z" fill="#fff" stroke="#B8321F" stroke-width="3"/><path d="M52 42h14M60 36l6 6-6 6" fill="none" stroke="#B8321F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="46" cy="44" r="2.5" fill="#B8321F"/></svg>
    <h1 style="margin:0;font-size:24px;font-weight:600">واش بغيتي تخرج؟</h1>
    <p style="margin:0;font-size:15px;color:#4F5652;line-height:1.6">جاوبتي على 37 من 40. إلى خرجتي، هاد الامتحان ما غاديش يتحسب.</p>
    <a href="QuestionV2-uihm.dc.html" style="width:100%;height:56px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none;margin-top:6px">كمّل الامتحان</a>
    <a href="HomeV3.dc.html" style="width:100%;height:52px;border-radius:18px;border:1.5px solid #E8B4AA;color:#B8321F;font-size:16px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none;box-sizing:border-box">خرج</a>
  </div>
</div>
'''+tail()
# 2 Time's up
F['TimeUp.dc.html']=HEAD.format(title='Time is up')+ROOT.format(bg='#171716')+'''
  <div style="flex:1;padding:80px 28px 32px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center;color:#fff">
    <svg role="img" aria-label="سالا الوقت" width="170" height="170" viewBox="0 0 170 170"><circle cx="85" cy="92" r="66" fill="#2A2F2C"/><circle cx="85" cy="92" r="66" fill="none" stroke="#E04B3A" stroke-width="10"/><rect x="72" y="10" width="26" height="16" rx="5" fill="#E04B3A"/><path d="M85 92 V52" stroke="#fff" stroke-width="8" stroke-linecap="round"/><circle cx="85" cy="92" r="9" fill="#fff"/></svg>
    <h1 style="margin:0;font-size:28px;font-weight:600">سالا الوقت!</h1>
    <p style="margin:0;font-size:16px;color:#B5B8B2;line-height:1.6">السؤال 38 تسجّل بلا جواب.<br>غادي ندوزو للسؤال التالي.</p>
    <div style="display:flex;align-items:center;gap:8px;background:#2A2F2C;border-radius:14px;padding:10px 16px;font-size:14px;color:#CAED4F"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg>جاوب حتى إلى ما متأكدش</div>
    <a href="QuestionV2-uihm.dc.html" style="margin-top:auto;width:100%;height:58px;border-radius:18px;background:#CAED4F;color:#171716;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">السؤال التالي</a>
  </div>
</div>
'''+tail()
# 3 Sign detail
F['SignDetail.dc.html']=HEAD.format(title='Sign detail')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 0;display:flex;align-items:center;justify-content:space-between">{BACK.format(href='Signs.dc.html')}<span style="font-size:13px;font-weight:600;background:#FBE4DF;color:#7A1E10;border-radius:10px;padding:6px 12px">إشارات الخطر</span></div>
  <div style="flex:1;padding:18px 20px 24px;display:flex;flex-direction:column;gap:14px">
    <div style="background:#fff;border-radius:24px;padding:28px;display:flex;flex-direction:column;align-items:center;gap:14px">
      <svg role="img" aria-label="إشارة منعرج خطير لليسار" width="150" height="150" viewBox="0 0 64 64"><path d="M32 6 L59 54 H5 Z" fill="#fff" stroke="#C8261C" stroke-width="5" stroke-linejoin="round"/><path d="M36 46 V34 Q36 28 29 28 H25" fill="none" stroke="#171716" stroke-width="4"/><path d="M27 23 L22 28 L27 33" fill="none" stroke="#171716" stroke-width="4"/></svg>
      <h1 style="margin:0;font-size:24px;font-weight:600">منعرج خطير لليسار</h1>
      <button aria-label="سمع الشرح" style="height:40px;padding:0 14px;border:0;border-radius:12px;background:#EAF3EE;color:#03473F;font-size:14px;font-weight:600;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2.2" stroke-linecap="round"><path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16 9a4 4 0 0 1 0 6"/></svg>سمع بالدارجة</button>
    </div>
    <div style="background:#fff;border-radius:18px;padding:14px 16px;display:flex;flex-direction:column;gap:8px">
      <div style="font-size:14px;font-weight:600;color:#03473F">شنو كتعني</div>
      <p style="margin:0;font-size:15px;line-height:1.7;color:#33403A">[شرح الإشارة من بنك الأسئلة]</p>
    </div>
    <div style="background:#fff;border-radius:18px;padding:14px 16px;display:flex;align-items:center;gap:12px">
      <svg aria-hidden="true" width="36" height="36" viewBox="0 0 36 36"><rect width="36" height="36" rx="10" fill="#CAED4F"/><path d="M11 13h14M11 18h14M11 23h9" stroke="#03473F" stroke-width="2.5" stroke-linecap="round"/></svg>
      <span style="flex:1;font-size:15px;font-weight:500">كاينة فـ 6 أسئلة</span>
      <span style="font-size:13px;color:#4F5652">غلطتي فـ 2</span>
    </div>
    <a href="PracticeQuestion.dc.html" style="margin-top:auto;height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">تمرّن على هاد الإشارة</a>
  </div>
</div>
'''+tail()
# 4 Streak
days=[('ن',1),('ث',1),('ر',1),('خ',1),('ج',1),('س',1),('ح',1)]
dots=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px"><span style="width:34px;height:34px;border-radius:50%;background:{"#F08A24" if on else "#2A2F2C"};display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span><span style="font-size:13px;color:#B5B8B2">{d}</span></div>' for d,on in days)
F['Streak.dc.html']=HEAD.format(title='Daily streak')+ROOT.format(bg='#171716')+f'''
  <div style="flex:1;padding:90px 24px 32px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center;color:#fff">
    <svg role="img" aria-label="سلسلة 7 أيام" width="150" height="170" viewBox="0 0 150 170"><path d="M75 8c6 26 52 44 52 96a52 52 0 0 1-104 0c0-24 14-42 25-56 0 16 8 24 16 24 0-28 0-46 11-64z" fill="#F08A24"/><path d="M75 92c16 12 24 24 24 36a24 24 0 0 1-48 0c0-12 12-24 24-36z" fill="#FFD25E"/></svg>
    <div style="font-size:64px;font-weight:700;line-height:1;margin-top:-6px">7</div>
    <h1 style="margin:0;font-size:24px;font-weight:600">أيام متتابعة!</h1>
    <p style="margin:0;font-size:15px;color:#B5B8B2">رجع غدّا باش ما تطيحش السلسلة</p>
    <div style="display:flex;gap:10px;margin-top:8px">{dots}</div>
    <a href="HomeV3.dc.html" style="margin-top:auto;width:100%;height:58px;border-radius:18px;background:#CAED4F;color:#171716;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">كمّل</a>
  </div>
</div>
'''+tail()
# 5 Notifications
def b(svg,t):
    return f'<div style="display:flex;align-items:center;gap:12px;font-size:15px;text-align:right"><svg aria-hidden="true" width="36" height="36" viewBox="0 0 36 36" style="flex:none">{svg}</svg><span>{t}</span></div>'
fl='<rect width="36" height="36" rx="10" fill="#FFF1E2"/><path d="M18 7c1 4 7 6 7 13a7 7 0 0 1-14 0c0-3 2-5.5 3.5-7.5 0 2.5 1 3.5 2 3.5 0-3.5 0-6 1.5-9z" fill="#F08A24"/>'
fu='<rect width="36" height="36" rx="10" fill="#171716"/>'+''.join(f'<rect x="{9+i*4}" y="12" width="2.6" height="12" rx="1" fill="#CAED4F"/>' for i in range(5))
ex='<rect width="36" height="36" rx="10" fill="#EAF3EE"/><circle cx="18" cy="19" r="8" fill="none" stroke="#03473F" stroke-width="2.5"/><path d="M18 15v4l3 2M15 8h6" fill="none" stroke="#03473F" stroke-width="2.5" stroke-linecap="round"/>'
F['Notifications.dc.html']=HEAD.format(title='Notifications')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="flex:1;padding:72px 24px 32px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center">
    <svg role="img" aria-label="تنبيهات" width="160" height="160" viewBox="0 0 160 160"><circle cx="80" cy="80" r="76" fill="#EAF3EE"/><path d="M50 108V78a30 30 0 0 1 60 0v30l10 10H40z" fill="#03473F"/><circle cx="80" cy="128" r="10" fill="#03473F"/><circle cx="112" cy="50" r="16" fill="#CAED4F"/><text x="112" y="56" font-size="18" font-weight="700" text-anchor="middle" fill="#171716" font-family="Readex Pro, sans-serif">1</text></svg>
    <h1 style="margin:0;font-size:26px;font-weight:600;line-height:1.35">نفكروك تتمرّن<br>كل نهار؟</h1>
    <div style="width:100%;background:#fff;border-radius:18px;padding:16px;display:flex;flex-direction:column;gap:14px;margin-top:6px">
      {b(fl,'ملي السلسلة ديالك قربات تطيح')}{b(fu,'ملي البنزين يتعمّر')}{b(ex,'قبل نهار الامتحان')}
    </div>
    <a href="HomeV3.dc.html" style="margin-top:auto;width:100%;height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">فعّل التنبيهات</a>
    <a href="HomeV3.dc.html" style="font-size:15px;color:#4F5652;text-decoration:none;padding:4px">من بعد</a>
  </div>
</div>
'''+tail()
for k,v in F.items(): open(k,'w').write(v)
