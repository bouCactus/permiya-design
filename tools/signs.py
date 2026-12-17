import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
TRI='<path d="M32 6 L59 54 H5 Z" fill="#fff" stroke="#C8261C" stroke-width="6" stroke-linejoin="round"/>'
CIR='<circle cx="32" cy="32" r="26" fill="#fff" stroke="#C8261C" stroke-width="7"/>'
BLU='<circle cx="32" cy="32" r="28" fill="#1E5AA8"/>'
S=[
('منعرج لليسار',TRI+'<path d="M36 46 V34 Q36 28 29 28 H25" fill="none" stroke="#171716" stroke-width="4"/><path d="M27 23 L22 28 L27 33" fill="none" stroke="#171716" stroke-width="4"/>',False),
('ملتقى طرق',TRI+'<path d="M32 22 V48 M22 37 H42" stroke="#171716" stroke-width="5"/>',True),
('مدار',TRI+'<circle cx="32" cy="38" r="8" fill="none" stroke="#171716" stroke-width="3.5"/><path d="M38 31 l3 -1 -1 3 M26 45 l-3 1 1 -3" stroke="#171716" stroke-width="3" fill="none"/>',False),
('قف',f'<path d="M22 4 H42 L60 22 V42 L42 60 H22 L4 42 V22 Z" fill="#C8261C"/><text x="32" y="38" font-size="15" font-weight="700" fill="#fff" text-anchor="middle" font-family="Readex Pro, sans-serif">STOP</text>',False),
('أعط الأسبقية','<path d="M5 10 H59 L32 58 Z" fill="#fff" stroke="#C8261C" stroke-width="6" stroke-linejoin="round"/>',True),
('ممنوع الدخول','<circle cx="32" cy="32" r="28" fill="#C8261C"/><rect x="14" y="27" width="36" height="10" rx="2" fill="#fff"/>',False),
('السرعة 60',CIR+'<text x="32" y="40" font-size="22" font-weight="700" fill="#171716" text-anchor="middle" font-family="Readex Pro, sans-serif">60</text>',False),
('ممنوع التجاوز',CIR+'<rect x="17" y="27" width="13" height="16" rx="3" fill="#C8261C"/><rect x="34" y="27" width="13" height="16" rx="3" fill="#171716"/>',True),
('ممنوع الوقوف','<circle cx="32" cy="32" r="27" fill="#1E5AA8" stroke="#C8261C" stroke-width="7"/><path d="M15 15 L49 49" stroke="#C8261C" stroke-width="7"/>',False),
('اتجاه إجباري',BLU+'<path d="M20 34 H40 M34 26 L42 34 L34 42" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',False),
('مدار إجباري',BLU+'<circle cx="32" cy="32" r="13" fill="none" stroke="#fff" stroke-width="5"/><path d="M42 20 l3 6 -6 1" fill="none" stroke="#fff" stroke-width="4"/>',False),
('موقف','<rect x="6" y="6" width="52" height="52" rx="8" fill="#1E5AA8"/><text x="32" y="45" font-size="34" font-weight="700" fill="#fff" text-anchor="middle" font-family="Readex Pro, sans-serif">P</text>',False)]
tiles=''
for name,svg,fade in S:
    badge='<span style="position:absolute;top:6px;left:6px;background:#CAED4F;color:#171716;font-size:11px;font-weight:700;border-radius:6px;padding:2px 6px">راجع</span>' if fade else ''
    tiles+=f'''      <div style="position:relative;background:#fff;border-radius:16px;padding:12px 6px 10px;display:flex;flex-direction:column;align-items:center;gap:6px;{"border:2px dashed #C9CDC6" if fade else "border:2px solid transparent"}">
        {badge}<svg role="img" aria-label="{name}" width="56" height="56" viewBox="0 0 64 64" style="{"opacity:.45" if fade else ""}">{svg}</svg>
        <span style="font-size:12px;font-weight:500;text-align:center">{name}</span>
      </div>
'''
chip='font-size:13px;font-weight:600;border-radius:10px;padding:7px 12px;white-space:nowrap;'
chips=''.join(f'<span style="{chip}{"background:#03473F;color:#fff" if i==0 else "background:#fff;color:#171716"}">{t}</span>' for i,t in enumerate(['الكل','الخطر','المنع','الإجبار','الإرشاد']))
html=HEAD.format(title='Road signs')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 12px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='HomeV3.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">الإشارات</div><div style="font-size:13px;color:#4F5652">3 كيتغبرو · راجعهم</div></div>
  </div>
  <div style="padding:0 20px 12px;display:flex;gap:8px;overflow:hidden">{chips}</div>
  <div style="flex:1;padding:0 20px 20px;display:flex;flex-direction:column;gap:12px;overflow:hidden">
    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px">
{tiles}    </div>
    <a href="PracticeQuestion.dc.html" style="margin-top:auto;height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">راجع 3 إشارات</a>
  </div>
</div>
'''+tail()
open('Signs.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
c['boards']['Signs.dc.html']={"h":844,"is_interactive":True,"title":"S18 – Road signs library","w":390,"x":4230,"y":3568}
c['order'].append('Signs.dc.html')
c['notes']['idx']['text']=c['notes']['idx']['text'].replace('S14 Sign in','S14 Sign in\nS15 Sub-topics\nS16 Practice finished\nS17 My mistakes\nS18 Road signs library')
c['notes']['t4']['maxW']=4620
json.dump(c,open('canvas.json','w'),ensure_ascii=False)
