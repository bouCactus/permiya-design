import sys,os,json; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
G='#03473F'; G2='#0A5A4F'; LIME='#CAED4F'; INK='#171716'; BG='#F5F4EE'; MINT='#EAF3EE'; MUTE='#4F5652'
CHECK='<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>'
QAF='/_blob/a2e2765a6839e993cfcba573a759509d'
F={}
# ---------------- S65 Course map
ICONS=['<circle cx="24" cy="24" r="12" fill="#03473F"/><path d="M24 15v10l6 4" stroke="#CAED4F" stroke-width="3" fill="none" stroke-linecap="round"/>',
'<circle cx="24" cy="24" r="13" fill="none" stroke="#03473F" stroke-width="5"/><circle cx="24" cy="24" r="4" fill="#03473F"/><path d="M11 22h9M28 22h9M24 28v9" stroke="#03473F" stroke-width="4" stroke-linecap="round"/>',
'<path d="M14 22 L18 14 H30 L35 22 Z" fill="#CAED4F"/><rect x="7" y="21" width="34" height="11" rx="5" fill="#CAED4F"/><path d="M19 21 L21 16 H25 V21 Z M27 16 H29 L32 21 H27 Z" fill="#03473F"/><circle cx="15" cy="33" r="4.5" fill="#171716"/><circle cx="33" cy="33" r="4.5" fill="#171716"/>',
'<path d="M18 40 L22 8 H26 L30 40 Z" fill="#3A3F3C"/><path d="M24 12 V16 M24 21 V26 M24 31 V37" stroke="#CAED4F" stroke-width="2" stroke-linecap="round"/>',
'<rect x="16" y="6" width="16" height="34" rx="6" fill="#171716"/><circle cx="24" cy="14" r="4" fill="#E04B3A"/><circle cx="24" cy="23" r="4" fill="#FFC531"/><circle cx="24" cy="32" r="4" fill="#2FB36B"/>',
'<rect x="12" y="8" width="24" height="32" rx="4" fill="#fff" stroke="#B8321F" stroke-width="2"/><path d="M17 16 H31 M17 21 H31 M17 26 H25" stroke="#B8321F" stroke-width="2.5" stroke-linecap="round"/><circle cx="30" cy="32" r="5" fill="#B8321F"/>']
AX=[dict(n='المبادئ الأولية في السلامة الطرقية',d=6,t=6,r=6,ready=100,f=2,ft=2),
    dict(n='السائق',d=2,t=4,r=3,ready=50,f=0,ft=1),
    dict(n='المركبة',d=1,t=6,r=2,ready=15,f=0,ft=2),
    dict(n='الطريق',d=5,t=16,r=6,ready=30,f=1,ft=4),
    dict(n='قواعد السير',d=7,t=16,r=7,ready=44,f=1,ft=4),
    dict(n='المخالفات والعقوبات',d=0,t=7,r=0,ready=0,f=0,ft=2)]
FLAG='<svg aria-hidden="true" width="13" height="13" viewBox="0 0 24 24"><path d="M5 21V4" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><path d="M5 4h13l-3 4 3 4H5" fill="{c}"/></svg>'
segs=''
for i,a in enumerate(AX):
    done=a['d']==a['t']; started=a['d']>0
    road_col=G if done else ('#3A3F3C' if started else '#D9D7CE')
    fill=G if done else ('#C9CDC6' if not started else G)
    node=(f'<span style="width:22px;height:22px;border-radius:50%;background:{G};display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 3px {BG}">{CHECK.format(s=12,c=LIME)}</span>' if done else
          f'<span style="display:block;width:22px;height:22px;border-radius:50%;background:{LIME};box-shadow:0 0 0 3px {BG},0 0 0 5px {G}"></span>' if i==4 else
          f'<span style="display:block;width:22px;height:22px;border-radius:50%;background:#fff;box-shadow:0 0 0 3px {BG},0 0 0 5px {"#9AA09C" if started else "#C9CDC6"}"></span>')
    pct=round(100*a['d']/a['t'])
    flags=''.join(FLAG.format(c=(G if k<a['f'] else '#C9CDC6')) for k in range(a['ft']))
    segs+=f'''      <button onClick="{{{{pick{i}}}}}" style="flex:1;min-height:0;display:flex;align-items:stretch;gap:10px;border:0;background:none;padding:0;font-family:inherit;text-align:right">
        <span style="width:40px;flex:none;position:relative;display:flex;align-items:center;justify-content:center;background:{road_col}">
          <span style="position:absolute;top:0;bottom:0;left:19px;border-left:2px dashed {"#CAED4F" if road_col!="#D9D7CE" else "#fff"}"></span>
          <span style="position:relative;display:block">{node}</span>
        </span>
        <span style="{{{{card{i}}}}}">
          <svg aria-hidden="true" width="36" height="36" viewBox="0 0 48 48" style="flex:none"><rect x="2" y="2" width="44" height="44" rx="12" fill="{MINT}"/>{ICONS[i]}</svg>
          <span style="flex:1;min-width:0;display:flex;flex-direction:column;gap:4px">
            <span style="display:flex;justify-content:space-between;gap:6px;align-items:baseline"><span style="font-size:14px;font-weight:600;color:{INK};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{a["n"]}</span><span style="font-size:12px;color:{MUTE};flex:none">{a["d"]} من {a["t"]}</span></span>
            <span style="height:5px;border-radius:3px;background:#E1DFD6;display:block"><span style="display:block;height:5px;border-radius:3px;width:{pct}%;background:{fill}"></span></span>
            <span style="display:flex;gap:3px;align-items:center" aria-label="نقط التفتيش: {a["f"]} من {a["ft"]}">{flags}</span>
          </span>
        </span>
      </button>
'''
COURSE_JS="""const AX = """+json.dumps(AX,ensure_ascii=False)+""";
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { sel: 4 }; }
  renderVals() {
    const k = this.state.sel, a = AX[k], v = {};
    AX.forEach((x, i) => {
      v['pick' + i] = () => this.setState({ sel: i });
      const cur = i === 4, on = i === k;
      v['card' + i] = 'flex:1;min-width:0;display:flex;align-items:center;gap:10px;border-radius:16px;padding:8px 10px;margin:3px 0;box-sizing:border-box;' + (on ? 'background:#fff;box-shadow:0 0 0 2px #03473F' : cur ? 'background:#fff;box-shadow:0 0 0 2px #CAED4F' : 'background:#fff');
    });
    const fresh = a.d === 0, done = a.d === a.t;
    return { ...v, title: a.n, sub: a.d + ' من ' + a.t + ' دروس · ' + a.r + ' قواعد · نقط التفتيش ' + a.f + ' من ' + a.ft,
      ready: a.ready + '%', readyBar: 'display:block;height:6px;border-radius:3px;background:' + (a.ready >= 70 ? '#2FB36B' : '#03473F') + ';width:' + a.ready + '%',
      action: fresh ? 'بدا من الدرس 1' : done ? 'راجع هاد المحور' : 'دخل لهاد المحور', isCur: k === 4, notCur: k !== 4 };
  }
}"""
F['L2Course.dc.html']=HEAD.format(title='Learning v2 · Course map')+ROOT.format(bg=BG)+f'''
  <div style="padding:20px 20px 8px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='L2Route.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">الرحلة كاملة</div><div style="font-size:13px;color:{MUTE}">55 درس · 6 محاور · 24 قاعدة فهمتيهم</div></div>
  </div>
  <div style="flex:1;min-height:0;padding:4px 20px 10px;display:flex;flex-direction:column">
{segs}  </div>
  <div style="margin:0 12px 10px;background:#fff;border-radius:22px;padding:14px 16px;box-shadow:0 -4px 20px rgba(23,23,22,.08);display:flex;flex-direction:column;gap:10px">
    <div style="display:flex;align-items:flex-start;gap:8px"><div style="flex:1"><div style="font-size:16px;font-weight:600">{{{{title}}}}</div><div style="font-size:12px;color:{MUTE};margin-top:2px">{{{{sub}}}}</div></div><sc-if value="{{{{isCur}}}}" hint-placeholder-val="{{{{ true }}}}"><span style="background:{LIME};color:{INK};font-size:11px;font-weight:700;border-radius:7px;padding:3px 7px;flex:none">دابا هنا</span></sc-if></div>
    <div style="display:flex;align-items:center;gap:8px;font-size:12px;color:{MUTE}"><span>الجاهزية</span><span style="flex:1;height:6px;border-radius:3px;background:#E1DFD6;display:block"><span style="{{{{readyBar}}}}"></span></span><span style="font-weight:600;color:{INK}" dir="ltr">{{{{ready}}}}</span></div>
    <a href="L2Route.dc.html" style="height:50px;border-radius:16px;background:{G};color:#fff;font-size:16px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">{{{{action}}}}</a>
  </div>
{nav('practice')}</div>
'''+tail(COURSE_JS)
# ---------------- S66 First day (empty state) – same layout as S50
PTS=[(110,28),(240,104),(110,180),(240,262),(110,344),(240,418)]
def dot(kind):
    if kind=='cur': return f'<span style="width:64px;height:64px;border-radius:50%;background:{LIME};display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px {BG},0 0 0 8px {G},0 0 0 16px rgba(202,237,79,.35)"><svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="{G}"><path d="M8 5v14l11-7z"/></svg></span>'
    if kind=='flag': return f'<span style="width:48px;height:48px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px {BG},0 0 0 6px #C9CDC6"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24"><path d="M5 21V4" stroke="#9AA09C" stroke-width="2.4" stroke-linecap="round"/><g fill="#9AA09C"><rect x="5" y="4" width="4" height="4"/><rect x="13" y="4" width="4" height="4"/><rect x="9" y="8" width="4" height="4"/><rect x="17" y="8" width="2" height="4"/></g><path d="M5 4h14v8H5" fill="none" stroke="#9AA09C" stroke-width="1.6"/></svg></span>'
    return f'<span style="width:48px;height:48px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px {BG},0 0 0 6px #C9CDC6"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#9AA09C" stroke-width="2.2"><rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg></span>'
ST=[('cur','مبادئ السلامة الطرقية','الدرس الأول'),('lock','مسافة الوقوف','مسدود'),('lock','فقدان السيطرة على المركبة','مسدود'),('lock','تجهيزات السلامة','مسدود'),('flag','نقطة التفتيش','من بعد 4 دروس'),('lock','السياقة تحت التأثير','مسدود')]
nodes=''
for i,(kind,title,sub) in enumerate(ST):
    x,y=PTS[i]; d=64 if kind=='cur' else 48; left=x>175
    pos=f'right:{350-(x-d//2-14)}px' if left else f'left:{x+d//2+14}px'
    col=INK if kind=='cur' else '#6E746F'
    inner=dot(kind)
    if kind=='cur':
        nodes+=f'    <a href="L2Predict.dc.html" aria-label="{title}" style="position:absolute;left:{x-d//2}px;top:{y-d//2}px;z-index:2;text-decoration:none">{inner}</a>'
        nodes+=f'<a href="L2Predict.dc.html" style="position:absolute;{pos};top:{y-20}px;z-index:2;text-decoration:none;width:max-content;max-width:150px"><span style="display:block;font-size:14px;font-weight:600;color:{col}">{title}</span><span style="display:block;font-size:12px;color:{MUTE}">{sub}</span></a>\n'
    else:
        nodes+=f'    <button onClick="{{{{lockTap}}}}" aria-label="{title}: {sub}" style="position:absolute;left:{x-d//2}px;top:{y-d//2}px;z-index:2;border:0;padding:0;background:none;border-radius:50%">{inner}</button>'
        nodes+=f'<button onClick="{{{{lockTap}}}}" style="position:absolute;{pos};top:{y-20}px;z-index:2;border:0;background:none;padding:0;font-family:inherit;text-align:right;width:max-content;max-width:150px"><span style="display:block;font-size:14px;font-weight:600;color:{col}">{title}</span><span style="display:block;font-size:12px;color:{MUTE}">{sub}</span></button>\n'
dpath='M110 -20 L110 28 C110 72, 240 60, 240 104 S110 136, 110 180 S240 218, 240 262 S110 300, 110 344 S240 380, 240 418 L240 470'
road=f'<svg aria-hidden="true" width="350" height="440" viewBox="0 0 350 440" style="position:absolute;left:0;top:0"><path d="{dpath}" fill="none" stroke="#D9D7CE" stroke-width="30" stroke-linecap="round"/><path d="{dpath}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="8 10"/></svg>'
START_JS="""class Component extends DCLogic {
  constructor(p){ super(p); this.state = { info: false, lock: false }; }
  renderVals() {
    const i = this.state.info, l = this.state.lock;
    return { toggleInfo: () => this.setState({ info: !i }), info: i, infoLabel: i ? 'خبّي' : 'شنو هو دفتر القواعد؟',
      lockTap: () => this.setState({ lock: true }), lockMsg: l,
      noLockMsg: !l };
  }
}"""
F['L2Start.dc.html']=HEAD.format(title='Learning v2 · First day')+ROOT.format(bg=BG)+f'''
  <div style="padding:22px 20px 8px;display:flex;align-items:center;gap:10px">
    <h1 style="margin:0;font-size:26px;font-weight:600;flex:1">طريق التعلم</h1>
    <a href="L2RuleBook.dc.html" aria-label="دفتر القواعد: 0 قاعدة" style="height:38px;padding:0 10px;border-radius:12px;background:#fff;display:flex;align-items:center;gap:6px;text-decoration:none;font-size:13px;font-weight:600;color:{G}"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{G}" stroke-width="2.2" stroke-linejoin="round"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M9 8h6"/></svg>0 قاعدة</a>
    <a href="Streak.dc.html" aria-label="السلسلة: 0 أيام" style="height:38px;padding:0 10px;border-radius:12px;background:#fff;display:flex;align-items:center;gap:6px;text-decoration:none;font-size:13px;font-weight:600;color:{INK}"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="#C9CDC6"><path d="M12 2c1 4 6 6 6 12a6 6 0 0 1-12 0c0-3 2-5 3-7 0 2 1 3 2 3 0-3 0-5 1-8z"/></svg>0 أيام</a>
  </div>
  <a href="L2Course.dc.html" aria-label="شوف المحاور كاملين" style="margin:4px 20px 0;background:{G};color:#fff;border-radius:18px;padding:12px 14px;display:flex;align-items:center;gap:12px;text-decoration:none">
    <svg aria-hidden="true" width="36" height="36" viewBox="0 0 48 48"><circle cx="24" cy="24" r="14" fill="{G2}"/><path d="M24 14v10l6 4" stroke="{LIME}" stroke-width="3" fill="none" stroke-linecap="round"/></svg>
    <div style="flex:1;display:flex;flex-direction:column;gap:6px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:16px;font-weight:600">المبادئ الأولية</span><span style="font-size:12px;color:#BFD8CE">0 من 6 دروس</span></div><div style="height:6px;border-radius:3px;background:{G2}"><div style="width:0%;height:6px;border-radius:3px;background:{LIME}"></div></div></div>
    <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#BFD8CE" stroke-width="2.4" stroke-linecap="round"><path d="M6 9l6 6 6-6"/></svg>
  </a>
  <div style="flex:1;position:relative;margin:12px 20px 0;overflow:hidden">
    {road}
{nodes}  </div>
  <div style="margin:0 12px 10px;background:#fff;border-radius:22px;padding:14px 16px;box-shadow:0 -4px 20px rgba(23,23,22,.08);display:flex;flex-direction:column;gap:8px">
    <div><div style="font-size:17px;font-weight:600">أول درس ديالك · 2 دقايق</div><div style="font-size:13px;color:{MUTE};line-height:1.5;margin-top:2px">خمّن، فهم، جرّب، علاش. الغلط مسموح.</div></div>
    <sc-if value="{{{{lockMsg}}}}" hint-placeholder-val="{{{{ false }}}}"><div style="font-size:12px;color:#7A1E10;background:#FBE4DF;border-radius:10px;padding:6px 10px">الدروس كيتحلو وحدة بوحدة. بدا بالأول.</div></sc-if>
    <button onClick="{{{{toggleInfo}}}}" style="align-self:flex-start;border:0;background:none;padding:0;font-family:inherit;font-size:13px;font-weight:600;color:{G};text-decoration:underline">{{{{infoLabel}}}}</button>
    <sc-if value="{{{{info}}}}" hint-placeholder-val="{{{{ false }}}}"><div style="font-size:13px;color:#33403A;line-height:1.6;background:{MINT};border-radius:12px;padding:8px 10px">كل قاعدة كتفهمها كتزاد للدفتر، والتطبيق كيرجعها ليك قبل ما تنساها.</div></sc-if>
    <a href="L2Predict.dc.html" style="height:50px;border-radius:16px;background:{G};color:#fff;font-size:16px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">بدا أول درس</a>
  </div>
{nav('practice')}</div>
'''+tail(START_JS)
os.chdir('/home/claude/work/canvas/project')
for k,v in F.items(): open(k,'w').write(v)
print(list(F))
