HEAD='''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#171716}}a:hover{{color:#03473F}}
button{{font-family:inherit;cursor:pointer}}
input{{font-family:inherit}}
</style>
</helmet>
'''
def tail(script="class Component extends DCLogic {\n  renderVals() { return {}; }\n}"):
    return f'''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":844}}}}'>
{script}
</script>
</body>
</html>
'''
ROOT='<div dir="rtl" style="width:390px;height:844px;box-sizing:border-box;background:{bg};font-family:\'Readex Pro\',sans-serif;color:#171716;display:flex;flex-direction:column">'
ICONS={
'home':'<path d="M3 11l9-8 9 8v10h-6v-6H9v6H3z"/>',
'practice':'<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M8 8h8M8 12h8M8 16h5"/>',
'exam':'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>',
'account':'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'}
TABS=[('home','HomeV3.dc.html','الرئيسية'),('practice','LearnHome.dc.html','التمارين'),('exam','ExamStart.dc.html','الامتحان'),('account','Account.dc.html','الحساب')]
def nav(active):
    out='  <nav style="height:76px;flex:none;background:#fff;border-top:1px solid #E1DFD6;display:flex;justify-content:space-around;align-items:center;font-size:12px">\n'
    for k,href,lab in TABS:
        on=k==active; col='#03473F' if on else '#4F5652'
        out+=f'    <a href="{href}" style="display:flex;flex-direction:column;align-items:center;gap:4px;color:{col};text-decoration:none;{"font-weight:600" if on else ""}"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="{2.4 if on else 2}" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>{lab}</a>\n'
    return out+'  </nav>\n'
FUEL='<a href="OutOfFuel.dc.html" aria-label="البنزين: {n} من 5" style="height:38px;padding:0 10px;border-radius:12px;background:#171716;display:flex;align-items:center;gap:6px;text-decoration:none"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><rect x="3" y="3" width="12" height="18" rx="2.5" fill="#CAED4F"/><rect x="5.5" y="6" width="7" height="5" rx="1" fill="#171716"/><path d="M15 8h2.5a2 2 0 0 1 2 2v7a1.5 1.5 0 0 0 3 0V9l-3-3" fill="none" stroke="#CAED4F" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span style="display:flex;gap:2px">{bars}</span></a>'
def fuel(n): return FUEL.format(n=n,bars=''.join(f'<span style="width:5px;height:16px;border-radius:2px;background:{"#CAED4F" if i<n else "#3A3F3C"}"></span>' for i in range(5)))
BACK='<a href="{href}" aria-label="رجوع" style="width:40px;height:40px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg></a>'
