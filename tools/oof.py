import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
html=HEAD.format(title='Out of fuel')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 0;display:flex">{BACK.format(href='HomeV3.dc.html')}</div>
  <div style="flex:1;padding:12px 24px 28px;display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center">
    <svg role="img" aria-label="خزان البنزين خاوي" width="170" height="170" viewBox="0 0 170 170" style="margin-top:10px"><circle cx="85" cy="85" r="80" fill="#EAF3EE"/><rect x="45" y="35" width="58" height="96" rx="12" fill="#03473F"/><rect x="55" y="47" width="38" height="24" rx="5" fill="#0A5A4F"/><path d="M60 63 L74 53" stroke="#E04B3A" stroke-width="4" stroke-linecap="round"/><circle cx="74" cy="65" r="4" fill="#CAED4F"/><path d="M103 58h10a8 8 0 0 1 8 8v34a6 6 0 0 0 12 0V62l-12-12" fill="none" stroke="#03473F" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><g><rect x="55" y="82" width="7" height="34" rx="3" fill="#0A5A4F"/><rect x="66" y="82" width="7" height="34" rx="3" fill="#0A5A4F"/><rect x="77" y="82" width="7" height="34" rx="3" fill="#0A5A4F"/><rect x="88" y="82" width="7" height="34" rx="3" fill="#0A5A4F"/></g></svg>
    <h1 style="margin:0;font-size:26px;font-weight:600">تسالا ليك البنزين</h1>
    <div style="display:flex;align-items:center;gap:8px;background:#fff;border-radius:14px;padding:10px 16px;font-size:16px;font-weight:600">
      <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2.4" stroke-linecap="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/></svg>+1 فـ <span style="direction:ltr;unicode-bidi:isolate">24:10</span>
    </div>
    <div style="width:100%;background:#03473F;color:#fff;border-radius:18px;padding:14px 16px;display:flex;align-items:center;gap:12px;text-align:right">
      <svg aria-hidden="true" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.4" stroke-linecap="round" style="flex:none"><path d="M2 9a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16a5 5 0 0 1 6 0"/><circle cx="12" cy="19.5" r="1.4" fill="#CAED4F"/></svg>
      <div style="flex:1"><div style="font-size:16px;font-weight:600">كون متصل</div><div style="font-size:13px;color:#BFD8CE">البنزين كيتعمّر غير ملي تكون متصل</div></div>
    </div>
    <div style="width:100%;background:#fff;border-radius:18px;padding:14px 16px;display:flex;align-items:center;gap:12px;text-align:right">
      <svg aria-hidden="true" width="36" height="36" viewBox="0 0 36 36" style="flex:none"><rect x="2" y="2" width="32" height="32" rx="9" fill="#CAED4F"/><path d="M14 11v14l11-7z" fill="#03473F"/></svg>
      <div style="flex:1"><div style="font-size:16px;font-weight:600">الدروس بلا بنزين</div><div style="font-size:13px;color:#4F5652">قرا وتفرّج حتى يتعمّر</div></div>
    </div>
    <a href="Topics.dc.html" style="margin-top:auto;width:100%;height:56px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">راجع الدروس</a>
    <a href="HomeV3.dc.html" style="font-size:15px;color:#4F5652;text-decoration:none;padding:4px">رجع للرئيسية</a>
  </div>
</div>
'''+tail()
open('OutOfFuel.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
c['boards']['OutOfFuel.dc.html']={"h":844,"is_interactive":True,"title":"S12 – Out of fuel","w":390,"x":1410,"y":3568}
c['order'].append('OutOfFuel.dc.html'); json.dump(c,open('canvas.json','w'),ensure_ascii=False)
