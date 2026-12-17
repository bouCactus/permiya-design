import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
def row(icon,label,value,href='Account.dc.html',color='#171716'):
    return f'''      <a href="{href}" style="display:flex;align-items:center;gap:12px;padding:12px 14px;text-decoration:none;color:{color}">
        <svg aria-hidden="true" width="34" height="34" viewBox="0 0 34 34" style="flex:none">{icon}</svg>
        <span style="flex:1;font-size:15px;font-weight:500">{label}</span>
        <span style="font-size:14px;color:#4F5652">{value}</span>
        <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#9AA09C" stroke-width="2.4" stroke-linecap="round"><path d="M15 6l-6 6 6 6"/></svg>
      </a>
'''
T='<rect width="34" height="34" rx="10" fill="#EAF3EE"/>'
car=T+'<path d="M10 16 L13 11 H21 L24 16 Z" fill="#03473F"/><rect x="6" y="15" width="22" height="8" rx="3.5" fill="#03473F"/><circle cx="11" cy="24" r="3" fill="#171716"/><circle cx="23" cy="24" r="3" fill="#171716"/>'
lang=T+'<circle cx="17" cy="17" r="9" fill="none" stroke="#03473F" stroke-width="2.2"/><path d="M8 17h18M17 8c3 3 3 15 0 18M17 8c-3 3-3 15 0 18" fill="none" stroke="#03473F" stroke-width="2.2"/>'
bell=T+'<path d="M11 22V16a6 6 0 0 1 12 0v6l2 2H9z" fill="#03473F"/><circle cx="17" cy="26" r="2.2" fill="#03473F"/>'
help_=T+'<circle cx="17" cy="17" r="9" fill="#03473F"/><path d="M14.5 14.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .8-1 1.5v.7" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/><circle cx="17" cy="22" r="1.3" fill="#fff"/>'
out='<rect width="34" height="34" rx="10" fill="#FBE4DF"/><path d="M15 10H10v14h5M19 13l4 4-4 4M23 17H14" fill="none" stroke="#B8321F" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
html=HEAD.format(title='Account')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="flex:1;padding:28px 20px 16px;display:flex;flex-direction:column;gap:14px;overflow:hidden">
    <h1 style="margin:0;font-size:26px;font-weight:600">الحساب</h1>
    <div style="background:#03473F;color:#fff;border-radius:22px;padding:18px;display:flex;align-items:center;gap:14px">
      <div style="width:60px;height:60px;border-radius:50%;background:#CAED4F;color:#03473F;font-size:24px;font-weight:700;display:flex;align-items:center;justify-content:center">م</div>
      <div style="flex:1"><div style="font-size:19px;font-weight:600">[الاسم]</div><div style="font-size:13px;color:#BFD8CE;direction:ltr;text-align:right">+212 6•• •• •• ••</div></div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px">
      <div style="background:#fff;border-radius:16px;padding:12px;text-align:center"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24"><path d="M12 2c1 4 7 6 7 13a7 7 0 0 1-14 0c0-3 2-5.5 3.5-7.5C9 10 10 11 11 11c0-3.5 0-6 1-9z" fill="#F08A24"/></svg><div style="font-size:18px;font-weight:700">7</div><div style="font-size:12px;color:#4F5652">أيام</div></div>
      <div style="background:#fff;border-radius:16px;padding:12px;text-align:center"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="#EEF0EA" stroke-width="4"/><circle cx="12" cy="12" r="9" fill="none" stroke="#03473F" stroke-width="4" stroke-dasharray="38 57" transform="rotate(-90 12 12)"/></svg><div style="font-size:18px;font-weight:700">68%</div><div style="font-size:12px;color:#4F5652">الجاهزية</div></div>
      <div style="background:#fff;border-radius:16px;padding:12px;text-align:center"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24"><path d="M7 3h10v5a5 5 0 0 1-10 0z" fill="#FFC531"/><rect x="8" y="16" width="8" height="5" rx="1" fill="#03473F"/><rect x="11" y="12" width="2" height="4" fill="#03473F"/></svg><div style="font-size:18px;font-weight:700">35/40</div><div style="font-size:12px;color:#4F5652">آخر امتحان</div></div>
    </div>
    <div style="background:#fff;border-radius:18px;display:flex;flex-direction:column">
{row(car,'نوع البيرمي','B · طوموبيل','Onboarding.dc.html')}{row(lang,'اللغة','الدارجة','Onboarding.dc.html')}{row(bell,'التنبيهات','مفعّلة')}{row(help_,'المساعدة','')}    </div>
    <div style="background:#fff;border-radius:18px">
{row(out,'خروج','','SignIn.dc.html','#B8321F')}    </div>
  </div>
{nav('account')}</div>
'''+tail()
open('Account.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
c['boards']['Account.dc.html']={"h":844,"is_interactive":True,"title":"S13 – Account (الحساب tab)","w":390,"x":1880,"y":3568}
c['order'].append('Account.dc.html'); json.dump(c,open('canvas.json','w'),ensure_ascii=False)
