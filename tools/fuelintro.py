import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
def row(svg,title,sub):
    return f'''    <div style="background:#fff;border-radius:18px;padding:14px;display:flex;align-items:center;gap:14px">
      <svg aria-hidden="true" width="52" height="52" viewBox="0 0 52 52" style="flex:none">{svg}</svg>
      <div style="flex:1"><div style="font-size:16px;font-weight:600">{title}</div><div style="font-size:14px;color:#4F5652;line-height:1.5">{sub}</div></div>
    </div>
'''
bars=''.join(f'<rect x="{12+i*6}" y="18" width="4" height="16" rx="1.5" fill="{"#CAED4F" if i<5 else "#3A3F3C"}"/>' for i in range(5))
fuel='<rect width="52" height="52" rx="14" fill="#171716"/>'+bars+'<path d="M42 20h2a3 3 0 0 1 3 3v10" fill="none" stroke="#CAED4F" stroke-width="2.5" stroke-linecap="round"/>'
minus='<rect width="52" height="52" rx="14" fill="#FBE4DF"/><rect x="12" y="18" width="4" height="16" rx="1.5" fill="#B8321F"/><path d="M22 26h18" stroke="#B8321F" stroke-width="4" stroke-linecap="round"/>'
refill='<rect width="52" height="52" rx="14" fill="#03473F"/><path d="M14 22a15 15 0 0 1 24 0M18 27a9 9 0 0 1 16 0" fill="none" stroke="#CAED4F" stroke-width="3" stroke-linecap="round"/><circle cx="26" cy="33" r="2.5" fill="#CAED4F"/>'
flame='<rect width="52" height="52" rx="14" fill="#FFF1E2"/><path d="M26 10c1.5 6 10 9 10 19a10 10 0 0 1-20 0c0-4.5 3-8 5-11 0 3 1.5 4.5 3 4.5 0-5 0-9 2-12.5z" fill="#F08A24"/><path d="M26 28c3 2.2 4.5 4.5 4.5 6.7a4.5 4.5 0 0 1-9 0c0-2.2 2.2-4.5 4.5-6.7z" fill="#FFD25E"/>'
html=HEAD.format(title='How fuel works')+'<div dir="rtl" style="width:390px;height:844px;box-sizing:border-box;padding:40px 24px 32px;background:#F5F4EE;font-family:\'Readex Pro\',sans-serif;color:#171716;display:flex;flex-direction:column;gap:16px">'+f'''
  <div style="display:flex;align-items:center;gap:6px">
    <div style="flex:1;height:6px;border-radius:3px;background:#03473F"></div>
    <div style="flex:1;height:6px;border-radius:3px;background:#03473F"></div>
    <div style="flex:1;height:6px;border-radius:3px;background:#DCDCD3"></div>
  </div>
  <h1 style="margin:0;font-size:28px;font-weight:600;line-height:1.3">كيفاش كيخدم البنزين</h1>
{row(fuel,'عندك 5 ديال البنزين','كتستعملهم فالتمارين')}{row(minus,'كل غلطة = −1','الجواب الغالط فالتمرين كينقص وحدة')}{row(refill,'كيتعمّر بوحدو','ملي تكون متصل، كترجع وحدة بعد وحدة')}{row(flame,'حافظ على السلسلة','تمرّن كل نهار باش ما تطيحش')}  <div style="font-size:14px;color:#03473F;font-weight:600;display:flex;align-items:center;gap:8px"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg>الدروس والامتحان ما كيصرفوش البنزين</div>
  <a href="SignIn.dc.html" style="margin-top:auto;height:56px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:10px;text-decoration:none">فهمت<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg></a>
</div>
'''+tail()
open('FuelIntro.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
for k,v in c['boards'].items():
    if v['y']==1244 and v['x']>=940: v['x']+=470
if 'sys' in c['notes']: c['notes']['sys']['x']+=470
c['notes']['t2']['maxW']=c['notes']['t2'].get('maxW',4150)+470
c['boards']['FuelIntro.dc.html']={"h":844,"is_interactive":True,"title":"S02b – How fuel works","w":390,"x":940,"y":1244}
o=c['order']; o.insert(o.index('Onboarding.dc.html')+1,'FuelIntro.dc.html')
titles={'QuestionV2-uihm.dc.html':'S04 – Exam question','Question.dc.html':'S04b – Practice variant: spot it first (not in exam)','QuestionNight.dc.html':'S05 – Exam question · night variant'}
for k,t in titles.items():
    if k in c['boards']: c['boards'][k]['title']=t
idx=c['notes']['idx']['text']
idx=idx.replace('S02 Onboarding','S02 Onboarding\nS02b How fuel works').replace('S04 Question (spot it first)','S04 Exam question\nS04b Practice variant: spot it first').replace('S05 Two-part question (night)','S05 Exam question · night variant')
c['notes']['idx']['text']=idx
json.dump(c,open('canvas.json','w'),ensure_ascii=False)
print([ (k,v['x']) for k,v in c['boards'].items() if v['y']==1244])
print(idx)
