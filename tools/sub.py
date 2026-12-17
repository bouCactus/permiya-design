import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
done='<circle cx="16" cy="16" r="14" fill="#03473F"/><path d="M10 16l4 4 8-8" fill="none" stroke="#CAED4F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
cur='<circle cx="16" cy="16" r="14" fill="#CAED4F"/><path d="M13 10v12l9-6z" fill="#03473F"/>'
todo='<circle cx="16" cy="16" r="13" fill="#fff" stroke="#C9CDC6" stroke-width="2.5"/>'
S=[('علامات الضوء',done,'10/10'),('الأسبقية لليمين',done,'9/10'),('الأسبقية فالملتقيات',done,'8/10'),('الأسبقية فالمدارات',cur,'4/10'),('التجاوز',todo,''),('السرعة',todo,''),('الوقوف والتوقف',todo,''),('السياقة بالليل',todo,'')]
rows=''
for i,(n,ic,sc) in enumerate(S):
    on=ic==cur
    bg='background:#fff;border:2px solid #03473F' if on else 'background:#fff;border:2px solid transparent'
    rows+=f'''    <a href="Lesson.dc.html" style="{bg};border-radius:16px;padding:10px 12px;display:flex;align-items:center;gap:12px;text-decoration:none">
      <svg aria-hidden="true" width="32" height="32" viewBox="0 0 32 32">{ic}</svg>
      <span style="flex:1;font-size:15px;font-weight:{600 if on else 500}">{n}</span>
      <span style="font-size:13px;color:#4F5652">{sc}</span>
    </a>
'''
html=HEAD.format(title='Sub-topics')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 10px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='Topics.dc.html')}
    <svg aria-hidden="true" width="40" height="40" viewBox="0 0 48 48"><rect x="2" y="2" width="44" height="44" rx="12" fill="#EAF3EE"/><rect x="16" y="6" width="16" height="34" rx="6" fill="#171716"/><circle cx="24" cy="14" r="4" fill="#E04B3A"/><circle cx="24" cy="23" r="4" fill="#FFC531"/><circle cx="24" cy="32" r="4" fill="#2FB36B"/></svg>
    <div style="flex:1"><div style="font-size:20px;font-weight:600">قواعد السير</div><div style="font-size:13px;color:#4F5652">6 من 14 دروس</div></div>
  </div>
  <div style="padding:0 20px 8px"><div style="height:8px;border-radius:4px;background:#E1DFD6"><div style="width:43%;height:8px;border-radius:4px;background:#03473F"></div></div></div>
  <div style="flex:1;padding:8px 20px 20px;display:flex;flex-direction:column;gap:8px;overflow:hidden">
{rows}    <div style="font-size:13px;color:#4F5652;text-align:center;padding-top:4px">+ 6 دروس أخرى</div>
  </div>
{nav('practice')}</div>
'''+tail()
open('SubTopics.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
c['boards']['SubTopics.dc.html']={"h":844,"is_interactive":True,"title":"S15 – Sub-topics","w":390,"x":2820,"y":3568}
c['order'].append('SubTopics.dc.html'); c['notes']['t4']['maxW']=4620
json.dump(c,open('canvas.json','w'),ensure_ascii=False)
s=open('Topics.dc.html').read(); n=s.count('href="Lesson.dc.html"'); open('Topics.dc.html','w').write(s.replace('href="Lesson.dc.html"','href="SubTopics.dc.html"')); print(n)
