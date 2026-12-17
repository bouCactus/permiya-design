import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
html=HEAD.format(title='Lesson')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 12px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='Topics.dc.html')}
    <div style="flex:1"><div style="font-size:13px;color:#4F5652">قواعد السير · 4 من 14</div><div style="font-size:18px;font-weight:600">الأسبقية فالمدارات</div></div>
  </div>
  <div style="position:relative;width:390px;height:230px;overflow:hidden;background:#222">
    <img src="/_blob/e6bae0b6592a6882d27a88c6f8e5ff10" alt="Road with a roundabout sign ahead" style="width:390px;height:230px;object-fit:cover;display:block">
    <div style="position:absolute;inset:0;background:rgba(0,0,0,.3);display:flex;align-items:center;justify-content:center">
      <button aria-label="شغّل الدرس" style="width:68px;height:68px;border-radius:50%;border:0;background:rgba(255,255,255,.95);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="#03473F"><path d="M8 5v14l11-7z"/></svg></button>
    </div>
    <div style="position:absolute;left:12px;bottom:12px;background:#171716;color:#CAED4F;font-size:12px;font-weight:600;border-radius:8px;padding:4px 8px;display:flex;align-items:center;gap:5px"><svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.2" stroke-linecap="round"><path d="M4 9v6h4l5 4V5L8 9z"/></svg>بالدارجة · 2:10</div>
  </div>
  <div style="flex:1;padding:16px 20px 24px;display:flex;flex-direction:column;gap:12px">
    <div style="background:#03473F;color:#fff;border-radius:18px;padding:16px;display:flex;gap:12px;align-items:flex-start">
      <svg aria-hidden="true" width="40" height="40" viewBox="0 0 40 40" style="flex:none"><circle cx="20" cy="20" r="18" fill="#CAED4F"/><path d="M20 10 A10 10 0 1 1 10 20" fill="none" stroke="#03473F" stroke-width="3.5" stroke-linecap="round"/><path d="M8 15 L10 21 L15 18" fill="none" stroke="#03473F" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <div><div style="font-size:13px;color:#BFD8CE">القاعدة</div><div style="font-size:16px;font-weight:500;line-height:1.6">الأسبقية للي داخل المدار، إلا إلى كانت شي إشارة كتقول العكس.</div></div>
    </div>
    <div style="background:#fff;border-radius:18px;padding:14px;display:flex;flex-direction:column;gap:12px">
      <div style="display:flex;align-items:center;gap:10px;font-size:15px"><span style="width:26px;height:26px;border-radius:8px;background:#CAED4F;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:13px">1</span>نقص السرعة قبل المدار</div>
      <div style="display:flex;align-items:center;gap:10px;font-size:15px"><span style="width:26px;height:26px;border-radius:8px;background:#CAED4F;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:13px">2</span>شوف الإشارة قبل ما تدخل</div>
      <div style="display:flex;align-items:center;gap:10px;font-size:15px"><span style="width:26px;height:26px;border-radius:8px;background:#CAED4F;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:13px">3</span>شعل الكلينيوطان ملي تخرج</div>
    </div>
    <a href="PracticeQuestion.dc.html" style="margin-top:auto;height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:10px;text-decoration:none">بدا التمرين<span style="font-size:13px;font-weight:500;color:#CAED4F">· 10 أسئلة</span></a>
  </div>
</div>
'''+tail()
open('Lesson.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
c['boards']['Lesson.dc.html']={"h":844,"is_interactive":True,"title":"S10 – Lesson","w":390,"x":470,"y":3568}
c['order'].append('Lesson.dc.html'); json.dump(c,open('canvas.json','w'),ensure_ascii=False)
