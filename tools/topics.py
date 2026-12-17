import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
ic={
'road':'<rect x="2" y="2" width="44" height="44" rx="12" fill="#EAF3EE"/><path d="M18 40 L22 8 H26 L30 40 Z" fill="#3A3F3C"/><path d="M24 12 V16 M24 21 V26 M24 31 V37" stroke="#CAED4F" stroke-width="2" stroke-linecap="round"/>',
'rules':'<rect x="2" y="2" width="44" height="44" rx="12" fill="#EAF3EE"/><rect x="16" y="6" width="16" height="34" rx="6" fill="#171716"/><circle cx="24" cy="14" r="4" fill="#E04B3A"/><circle cx="24" cy="23" r="4" fill="#FFC531"/><circle cx="24" cy="32" r="4" fill="#2FB36B"/>',
'driver':'<rect x="2" y="2" width="44" height="44" rx="12" fill="#EAF3EE"/><circle cx="24" cy="24" r="14" fill="none" stroke="#03473F" stroke-width="5"/><circle cx="24" cy="24" r="4" fill="#03473F"/><path d="M11 22 H20 M28 22 H37 M24 28 V37" stroke="#03473F" stroke-width="4" stroke-linecap="round"/>',
'car':'<rect x="2" y="2" width="44" height="44" rx="12" fill="#EAF3EE"/><path d="M14 22 L18 14 H30 L35 22 Z" fill="#CAED4F"/><rect x="7" y="21" width="34" height="11" rx="5" fill="#CAED4F"/><path d="M19 21 L21 16 H25 V21 Z M27 16 H29 L32 21 H27 Z" fill="#03473F"/><circle cx="15" cy="33" r="4.5" fill="#171716"/><circle cx="33" cy="33" r="4.5" fill="#171716"/>',
'fines':'<rect x="2" y="2" width="44" height="44" rx="12" fill="#FBE4DF"/><rect x="12" y="8" width="24" height="32" rx="4" fill="#fff" stroke="#B8321F" stroke-width="2"/><path d="M17 16 H31 M17 21 H31 M17 26 H25" stroke="#B8321F" stroke-width="2.5" stroke-linecap="round"/><circle cx="30" cy="32" r="5" fill="#B8321F"/>'}
T=[('road','الطريق',9,4,78),('rules','قواعد السير',14,6,52),('driver','السائق',8,3,40),('car','المركبة',7,1,15),('fines','المخالفات والعقوبات',9,0,0)]
rows=''
for k,name,subs,done,pct in T:
    rows+=f'''    <a href="Lesson.dc.html" style="background:#fff;border-radius:18px;padding:12px 14px;display:flex;align-items:center;gap:12px;text-decoration:none">
      <svg aria-hidden="true" width="48" height="48" viewBox="0 0 48 48">{ic[k]}</svg>
      <div style="flex:1;display:flex;flex-direction:column;gap:6px">
        <div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:16px;font-weight:600">{name}</span><span style="font-size:13px;color:#4F5652">{done}/{subs}</span></div>
        <div style="height:6px;border-radius:3px;background:#EEF0EA"><div style="width:{pct}%;height:6px;border-radius:3px;background:#03473F"></div></div>
      </div>
    </a>
'''
html=HEAD.format(title='Practice topics')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="flex:1;padding:28px 20px 16px;display:flex;flex-direction:column;gap:12px;overflow:hidden">
    <div style="display:flex;align-items:center;justify-content:space-between">
      <h1 style="margin:0;font-size:26px;font-weight:600">التمارين</h1>
      {fuel(4)}
    </div>
    <div style="font-size:14px;color:#4F5652;margin-bottom:2px">5 محاور · نفس محاور الامتحان</div>
{rows}  </div>
{nav('practice')}</div>
'''+tail()
open('Topics.dc.html','w').write(html)
