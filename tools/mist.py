import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
P={'q08':'/_blob/9369b3612676efcf2b995e81f64ea6a4','q02':'/_blob/e6bae0b6592a6882d27a88c6f8e5ff10','q03':'/_blob/cebe3a9383195095d56838ad7977e6f5','q01':'/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5','q04':'/_blob/a581eaf00abe24e975972a943a17c840'}
M=[('q08','قواعد السير','شنو غادي ندير فهاد الملتقى؟',2),('q02','الطريق','فهاد المدار…',1),('q03','المخالفات','المركبة بلا محضر المراقبة التقنية…',3),('q01','قواعد السير','واجب على السيارة الرمادية تعطيني…',1),('q04','السائق','وقع لي عطب فالطريق السيّار…',2)]
rows=''
for k,ax,q,n in M:
    rows+=f'''    <a href="Feedback.dc.html" style="background:#fff;border-radius:16px;padding:8px;display:flex;align-items:center;gap:12px;text-decoration:none">
      <img src="{P[k]}" alt="" style="width:76px;height:56px;border-radius:10px;object-fit:cover;flex:none">
      <div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:3px">
        <span style="font-size:12px;font-weight:600;color:#03473F">{ax}</span>
        <span style="font-size:14px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{q}</span>
      </div>
      <span style="font-size:12px;font-weight:700;color:#7A1E10;background:#FBE4DF;border-radius:8px;padding:4px 8px;flex:none">×{n}</span>
    </a>
'''
chip='font-size:13px;font-weight:600;border-radius:10px;padding:7px 12px;white-space:nowrap;'
chips=''.join(f'<span style="{chip}{"background:#03473F;color:#fff" if i==0 else "background:#fff;color:#171716"}">{t}</span>' for i,t in enumerate(['الكل · 14','قواعد السير · 6','الطريق · 3','المخالفات · 3','السائق · 2']))
html=HEAD.format(title='My mistakes')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 12px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='HomeV3.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">الأخطاء ديالي</div><div style="font-size:13px;color:#4F5652">14 سؤال للمراجعة</div></div>
  </div>
  <div style="padding:0 20px 12px;display:flex;gap:8px;overflow:hidden">{chips}</div>
  <div style="flex:1;padding:0 20px 20px;display:flex;flex-direction:column;gap:10px;overflow:hidden">
{rows}    <a href="PracticeQuestion.dc.html" style="margin-top:auto;height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:10px;text-decoration:none"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v5h5"/></svg>عاود جاوب عليهم</a>
  </div>
</div>
'''+tail()
open('MyMistakes.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
c['boards']['MyMistakes.dc.html']={"h":844,"is_interactive":True,"title":"S17 – My mistakes","w":390,"x":3760,"y":3568}
c['order'].append('MyMistakes.dc.html'); json.dump(c,open('canvas.json','w'),ensure_ascii=False)
