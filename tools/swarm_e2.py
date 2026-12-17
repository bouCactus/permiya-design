import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
P='/home/claude/work/canvas/project/'
src=open(P+'Results.dc.html').read()
R=[('<title>Exam results</title>','<title>Exam results · failed</title>'),
('aria-label="35 من 40"','aria-label="27 من 40"'),
('stroke="#CAED4F" stroke-width="14" stroke-linecap="round" stroke-dasharray="352 402"','stroke="#F08A6E" stroke-width="14" stroke-linecap="round" stroke-dasharray="271 402"'),
('line-height:1">35</div>','line-height:1">27</div>'),
('<div style="background:#CAED4F;color:#171716;font-size:16px;font-weight:600;padding:8px 16px;border-radius:12px">ناجح، برافو!</div>','<div style="background:#FBE4DF;color:#B8321F;font-size:16px;font-weight:600;padding:8px 16px;border-radius:12px">ماوصلتيش · خاصك 32</div>'),
('''      <a href="HomeV3.dc.html" style="height:56px;padding:0 18px;border-radius:18px;border:1.5px solid #E1DFD6;background:#fff;font-size:16px;font-weight:600;display:flex;align-items:center;text-decoration:none">الرئيسية</a>
      <a href="ExamStart.dc.html" style="flex:1;height:56px;border-radius:18px;background:#03473F;color:#fff;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">امتحان جديد</a>''',
'''      <a href="ExamStart.dc.html" style="height:56px;padding:0 18px;border-radius:18px;border:1.5px solid #E1DFD6;background:#fff;font-size:16px;font-weight:600;display:flex;align-items:center;text-decoration:none">امتحان جديد</a>
      <a href="ExamMistakes.dc.html" style="flex:1;height:56px;border-radius:18px;background:#03473F;color:#fff;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">صلّح الغلطات ديالك</a>'''),
('const wrong = [3, 12, 19, 27, 33];','const wrong = [3, 5, 8, 12, 14, 19, 22, 25, 27, 30, 33, 36, 38];')]
for a,b in R:
    assert src.count(a)==1,a; src=src.replace(a,b)
open(P+'ResultsFail.dc.html','w').write(src)
topics=[('قواعد السير',[3,12,19,27,33,38],'<rect x="16" y="6" width="16" height="34" rx="6" fill="#171716"/><circle cx="24" cy="14" r="4" fill="#E04B3A"/><circle cx="24" cy="23" r="4" fill="#FFC531"/><circle cx="24" cy="32" r="4" fill="#2FB36B"/>'),
('الطريق',[5,8,22,30],'<path d="M18 40 L22 8 H26 L30 40 Z" fill="#3A3F3C"/><path d="M24 12 V16 M24 21 V26 M24 31 V37" stroke="#CAED4F" stroke-width="2" stroke-linecap="round"/>'),
('المخالفات',[14,36],'<rect x="12" y="8" width="24" height="32" rx="4" fill="#fff" stroke="#B8321F" stroke-width="2"/><path d="M17 16 H31 M17 21 H31 M17 26 H25" stroke="#B8321F" stroke-width="2.5" stroke-linecap="round"/>'),
('المركبة',[25],'<path d="M14 22 L18 14 H30 L35 22 Z" fill="#CAED4F"/><rect x="7" y="21" width="34" height="11" rx="5" fill="#CAED4F"/><circle cx="15" cy="33" r="4.5" fill="#171716"/><circle cx="33" cy="33" r="4.5" fill="#171716"/>')]
cards=''
for name,qs,ic in topics:
    chips=''.join(f'<a href="Feedback.dc.html" aria-label="السؤال {q}" style="min-width:34px;height:30px;padding:0 6px;box-sizing:border-box;border-radius:9px;background:#FBE4DF;color:#B8321F;font-size:14px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">{q}</a>' for q in qs)
    cnt=f'{len(qs)} غلطات' if len(qs)>2 else ('غلطتين' if len(qs)==2 else 'غلطة وحدة')
    cards+=f'''    <div style="background:#fff;border-radius:18px;padding:12px 14px;display:flex;flex-direction:column;gap:10px">
      <div style="display:flex;align-items:center;gap:10px">
        <svg aria-hidden="true" width="36" height="36" viewBox="0 0 48 48" style="flex:none"><rect x="2" y="2" width="44" height="44" rx="12" fill="#EAF3EE"/>{ic}</svg>
        <span style="flex:1;font-size:16px;font-weight:600">{name}</span>
        <span style="font-size:13px;font-weight:600;color:#B8321F;background:#FBE4DF;border-radius:8px;padding:4px 9px">{cnt}</span>
      </div>
      <div style="display:flex;align-items:center;gap:8px">
        <div style="flex:1;display:flex;flex-wrap:wrap;gap:6px">{chips}</div>
        <a href="BiteCard.dc.html" style="flex:none;height:34px;padding:0 12px;border-radius:11px;background:#03473F;color:#fff;font-size:13px;font-weight:600;display:flex;align-items:center;gap:6px;text-decoration:none"><svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="#CAED4F"><path d="M7 4v16l13-8z"/></svg>طرف ديال 2 دقايق</a>
      </div>
    </div>
'''
html=HEAD.format(title='Exam mistakes')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 8px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='ResultsFail.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">الغلطات ديال هاد الامتحان</div><div style="font-size:13px;color:#4F5652">13 غلطة · 4 محاور</div></div>
  </div>
  <div style="flex:1;padding:8px 20px 12px;display:flex;flex-direction:column;gap:10px;overflow:hidden">
    <div style="background:#03473F;color:#fff;border-radius:18px;padding:14px;display:flex;flex-direction:column;gap:10px">
      <div style="display:flex;align-items:center;gap:10px"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17l6-6 4 4 6-7"/><path d="M15 8h5v5"/></svg><span style="font-size:16px;font-weight:600">باقي ليك 5 أجوبة باش تنجح</span></div>
      <div style="position:relative;height:10px;border-radius:5px;background:#0A5A4F"><div style="width:67.5%;height:10px;border-radius:5px;background:#F08A6E"></div><div style="position:absolute;top:-4px;right:80%;width:3px;height:18px;border-radius:2px;background:#CAED4F"></div></div>
      <div style="display:flex;justify-content:space-between;font-size:12px;color:#BFD8CE"><span>دابا 27</span><span style="color:#CAED4F">النجاح 32</span><span>40</span></div>
    </div>
{cards}  </div>
  <div style="padding:0 20px 28px"><a href="MyMistakes.dc.html" style="height:56px;border-radius:18px;background:#CAED4F;color:#171716;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">زيدهم للأخطاء ديالي</a></div>
</div>
'''+tail()
open(P+'ExamMistakes.dc.html','w').write(html)
print('ok')
