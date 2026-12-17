import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
html=HEAD.format(title='Practice finished')+ROOT.format(bg='#03473F')+f'''
  <div style="flex:1;padding:56px 24px 28px;display:flex;flex-direction:column;align-items:center;gap:16px;color:#fff;text-align:center">
    <svg role="img" aria-label="8 من 10" width="190" height="190" viewBox="0 0 190 190"><circle cx="95" cy="95" r="80" fill="none" stroke="#0A5A4F" stroke-width="18"/><circle cx="95" cy="95" r="80" fill="none" stroke="#CAED4F" stroke-width="18" stroke-linecap="round" stroke-dasharray="402 503" transform="rotate(-90 95 95)"/><path d="M30 40 l6 6 M160 36 l-6 8 M28 150 l8 -4 M164 152 l-8 -5" stroke="#CAED4F" stroke-width="5" stroke-linecap="round"/></svg>
    <div style="margin-top:-128px;height:110px;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="font-size:52px;font-weight:700;line-height:1">8</div><div style="font-size:15px;color:#BFD8CE">من 10</div></div>
    <h1 style="margin:6px 0 0;font-size:26px;font-weight:600">مزيان! كمّلتي الدرس</h1>
    <div style="font-size:15px;color:#BFD8CE">الأسبقية فالمدارات</div>
    <div style="width:100%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:6px">
      <div style="background:#0A5A4F;border-radius:16px;padding:12px 6px"><div style="font-size:20px;font-weight:700;color:#CAED4F">8</div><div style="font-size:12px;color:#BFD8CE">صحاح</div></div>
      <div style="background:#0A5A4F;border-radius:16px;padding:12px 6px"><div style="font-size:20px;font-weight:700;color:#FBE4DF">2</div><div style="font-size:12px;color:#BFD8CE">غالطين</div></div>
      <div style="background:#0A5A4F;border-radius:16px;padding:12px 6px;display:flex;flex-direction:column;align-items:center;gap:4px"><span style="display:flex;gap:2px;height:24px;align-items:center"><span style="width:5px;height:16px;border-radius:2px;background:#CAED4F"></span><span style="width:5px;height:16px;border-radius:2px;background:#CAED4F"></span><span style="width:5px;height:16px;border-radius:2px;background:#CAED4F"></span><span style="width:5px;height:16px;border-radius:2px;background:#3A6B5E"></span><span style="width:5px;height:16px;border-radius:2px;background:#3A6B5E"></span></span><div style="font-size:12px;color:#BFD8CE">بنزين باقي</div></div>
    </div>
    <div style="width:100%;background:#0A5A4F;border-radius:16px;padding:12px 14px;display:flex;flex-direction:column;gap:8px;text-align:right">
      <div style="display:flex;justify-content:space-between;font-size:14px"><span>قواعد السير</span><span style="color:#CAED4F;font-weight:600">7 من 14</span></div>
      <div style="height:6px;border-radius:3px;background:#03473F"><div style="width:50%;height:6px;border-radius:3px;background:#CAED4F"></div></div>
    </div>
    <a href="Lesson.dc.html" style="margin-top:auto;width:100%;height:58px;border-radius:18px;background:#CAED4F;color:#171716;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">الدرس التالي</a>
    <a href="SubTopics.dc.html" style="font-size:15px;color:#BFD8CE;text-decoration:none;padding:4px">رجع للدروس</a>
  </div>
</div>
'''+tail()
open('PracticeDone.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
c['boards']['PracticeDone.dc.html']={"h":844,"is_interactive":True,"title":"S16 – Practice finished","w":390,"x":3290,"y":3568}
c['order'].append('PracticeDone.dc.html'); json.dump(c,open('canvas.json','w'),ensure_ascii=False)
s=open('PracticeQuestion.dc.html').read(); n=s.count('<a href="PracticeQuestion.dc.html"'); open('PracticeQuestion.dc.html','w').write(s.replace('<a href="PracticeQuestion.dc.html"','<a href="PracticeDone.dc.html"')); print(n)
