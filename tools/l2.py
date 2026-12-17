import sys,os,json; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
QAF='/_blob/a2e2765a6839e993cfcba573a759509d'; YLD='/_blob/3fa5d19270b4472c8e3c24a4e18425ca'; AMB='/_blob/5f0905176fae101990a5e8db60333a86'; FIRE='/_blob/8d7a8031a7a57a8bcf42d22f5aee35a3'
Q01='/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5'; Q02='/_blob/e6bae0b6592a6882d27a88c6f8e5ff10'
G='#03473F'; G2='#0A5A4F'; LIME='#CAED4F'; INK='#171716'; BG='#F5F4EE'; MINT='#EAF3EE'; RED='#B8321F'; RED2='#FBE4DF'; MUTE='#4F5652'
F={}
CHECK='<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>'
STAGES=[('شوف','<circle cx="12" cy="12" r="3"/><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/>'),('فهم','<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>'),('طبّق','<path d="M8 13V5a2 2 0 0 1 4 0v6M12 11V4a2 2 0 0 1 4 0v8M16 9a2 2 0 0 1 4 0v5a7 7 0 0 1-7 7h-1a7 7 0 0 1-6-3l-3-5a2 2 0 0 1 3-2l2 2"/>'),('علاش؟','<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17v.5"/>')]
STAGE_FILES=['L2Predict.dc.html','L2Rule.dc.html','L2Order.dc.html','L2Why.dc.html']
def stepper(cur):
    out='<div style="display:flex;gap:6px;flex:1">'
    for i,(n,ic) in enumerate(STAGES):
        if i<cur: st=f'background:{G};color:#fff;text-decoration:none'; ico=CHECK.format(s=14,c=LIME)
        elif i==cur: st=f'background:{LIME};color:{INK};font-weight:600'; ico=f'<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ic}</svg>'
        else: st=f'background:#fff;color:#8A8F8B'; ico=f'<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#8A8F8B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ic}</svg>'
        inner=f'{ico}{n}'
        base='flex:1;height:32px;border-radius:10px;display:flex;align-items:center;justify-content:center;gap:4px;font-size:12px;'
        if i<cur: out+=f'<a href="{STAGE_FILES[i]}" aria-label="رجع لمرحلة {n}" style="{base}{st}">{inner}</a>'
        else: out+=f'<span aria-current="{"step" if i==cur else "false"}" style="{base}{st}">{inner}</span>'
    return out+'</div>'
X='<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
def shell_top(cur,lesson='قواعد الأسبقية'):
    return f'''  <div style="padding:18px 20px 0;display:flex;align-items:center;gap:10px">
    <a href="L2Route.dc.html" aria-label="سد الدرس" style="width:40px;height:40px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center;flex:none">{X}</a>
    {stepper(cur)}
  </div>
  <div style="padding:10px 20px 0;font-size:13px;color:{MUTE}">{lesson} · المرحلة {cur+1} من 4</div>
'''
def cta(href,label,style_hole=None):
    if style_hole: return f'<a href="{href}" style="{{{{{style_hole}}}}}">{label}</a>'
    return f'<a href="{href}" style="height:58px;border-radius:18px;background:{G};color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">{label}</a>'
AUDIO='''<button onClick="{{toggleAudio}}" aria-label="{{audioLabel}}" style="{{audioBtn}}"><sc-if value="{{notPlaying}}" hint-placeholder-val="{{ true }}"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2" stroke-linecap="round"><path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16 9a4 4 0 0 1 0 6M19 6a8 8 0 0 1 0 12"/></svg></sc-if><sc-if value="{{playing}}" hint-placeholder-val="{{ false }}"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="#CAED4F"><rect x="4" y="9" width="3" height="6" rx="1.5"/><rect x="10.5" y="5" width="3" height="14" rx="1.5"/><rect x="17" y="8" width="3" height="8" rx="1.5"/></svg></sc-if></button>'''
# shared option logic (exam look)
OPT_JS='''const OPT = (n, label, on, state) => {
  const base = 'width:100%;min-height:54px;box-sizing:border-box;border-radius:16px;padding:10px 12px;display:flex;align-items:center;gap:12px;font-size:16px;font-family:inherit;text-align:right;';
  const look = state === 'right' ? 'background:#EAF3EE;border:2px solid #2FB36B;color:#03473F'
    : state === 'wrong' ? 'background:#FBE4DF;border:2px solid #B8321F;color:#7A1E10'
    : on ? 'background:#fff;border:2px solid #03473F;color:#171716' : 'background:#fff;border:2px solid transparent;color:#171716';
  const badge = 'width:30px;height:30px;border-radius:9px;flex:none;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:15px;' + (state === 'right' ? 'background:#2FB36B;color:#fff' : state === 'wrong' ? 'background:#B8321F;color:#fff' : on ? 'background:#03473F;color:#CAED4F' : 'background:#EAF3EE;color:#03473F');
  return { n, label, style: base + look, badge };
};
const AUD = (self) => { const p = !!self.state.playing; return { playing: p, notPlaying: !p, toggleAudio: () => self.setState({ playing: !p }), audioLabel: p ? 'وقّف الصوت' : 'سمع بالدارجة', audioBtn: 'width:44px;height:44px;flex:none;border-radius:14px;border:0;display:flex;align-items:center;justify-content:center;' + (p ? 'background:#03473F' : 'background:#EAF3EE') }; };
const BTN = (enabled) => 'width:100%;height:58px;border-radius:18px;border:0;font-size:18px;font-weight:600;font-family:inherit;display:flex;align-items:center;justify-content:center;text-decoration:none;' + (enabled ? 'background:#03473F;color:#fff' : 'background:#E1DFD6;color:#8A8F8B;pointer-events:none');
'''
OPTS_HTML='''    <sc-for list="{{opts}}" as="o" hint-placeholder-count="3">
      <button onClick="{{o.pick}}" style="{{o.style}}"><span style="{{o.badge}}">{{o.n}}</span><span style="flex:1">{{o.label}}</span></button>
    </sc-for>
'''
# ---------------- S50 Route map (interactive)
PTS=[(110,28),(240,104),(110,180),(240,262),(110,344),(240,418)]
def dotsvg(kind):
    if kind=='done': return f'<span style="width:48px;height:48px;border-radius:50%;background:{G};display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px {BG}">{CHECK.format(s=22,c=LIME)}</span>'
    if kind=='cur': return f'<span style="width:64px;height:64px;border-radius:50%;background:{LIME};display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px {BG},0 0 0 8px {G},0 0 0 16px rgba(202,237,79,.35)"><img src="{QAF}" alt="" style="width:38px;height:38px;object-fit:contain"></span>'
    if kind=='fuel': return f'<span style="width:48px;height:48px;border-radius:50%;background:{INK};display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px {BG}"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24"><rect x="3" y="3" width="12" height="18" rx="2.5" fill="{LIME}"/><rect x="5.5" y="6" width="7" height="5" rx="1" fill="{INK}"/><path d="M15 8h2.5a2 2 0 0 1 2 2v7a1.5 1.5 0 0 0 3 0V9l-3-3" fill="none" stroke="{LIME}" stroke-width="2" stroke-linecap="round"/></svg></span>'
    if kind=='flag': return f'<span style="width:48px;height:48px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px {BG},0 0 0 6px #C9CDC6"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24"><path d="M5 21V4" stroke="#9AA09C" stroke-width="2.4" stroke-linecap="round"/><g fill="#9AA09C"><rect x="5" y="4" width="4" height="4"/><rect x="13" y="4" width="4" height="4"/><rect x="9" y="8" width="4" height="4"/><rect x="17" y="8" width="2" height="4"/></g><path d="M5 4h14v8H5" fill="none" stroke="#9AA09C" stroke-width="1.6"/></svg></span>'
    return f'<span style="width:48px;height:48px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px {BG},0 0 0 6px #C9CDC6"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#9AA09C" stroke-width="2.2"><rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg></span>'
nodes=[('done','السرعة','مفهوم · 7 مراحل'),('done','التقابل والتجاوز','مفهوم · 4 مراحل'),('fuel','محطة المراجعة','5 بطاقات'),('cur','قواعد الأسبقية','الدرس ديالك دابا'),('lock','تغيير الاتجاه','مسدود'),('flag','نقطة التفتيش','مسدودة')]
def node(i,kind,title,sub):
    x,y=PTS[i]; d=64 if kind=='cur' else 48
    left=x>175
    pos=f'right:{350-(x-d//2-14)}px' if left else f'left:{x+d//2+14}px'
    col='#6E746F' if kind in('lock','flag') else INK
    return (f'      <button onClick="{{{{pick{i}}}}}" aria-label="{title}" style="position:absolute;left:{x-d//2}px;top:{y-d//2}px;z-index:2;border:0;padding:0;background:none;border-radius:50%">{dotsvg(kind)}<span style="{{{{ring{i}}}}}"></span></button>'
            f'<button onClick="{{{{pick{i}}}}}" style="position:absolute;{pos};top:{y-20}px;z-index:2;border:0;background:none;padding:0;font-family:inherit;text-align:right;width:max-content;max-width:150px"><span style="display:block;font-size:14px;font-weight:600;color:{col}">{title}</span><span style="display:block;font-size:12px;color:{MUTE}">{sub}</span></button>\n')
dpath='M110 -20 L110 28 C110 72, 240 60, 240 104 S110 136, 110 180 S240 218, 240 262 S110 300, 110 344 S240 380, 240 418 L240 470'
road=f'<svg aria-hidden="true" width="350" height="440" viewBox="0 0 350 440" style="position:absolute;left:0;top:0"><path d="{dpath}" fill="none" stroke="#D9D7CE" stroke-width="30" stroke-linecap="round"/><path d="M110 -20 L110 28 C110 72, 240 60, 240 104 S110 136, 110 180 S240 218, 240 262" fill="none" stroke="#03473F" stroke-width="30" stroke-linecap="round"/><path d="{dpath}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="8 10"/></svg>'
ROUTE_JS = """const N = [
  { t: 'السرعة', s: 'فهمتيه قبل 5 أيام. قاعدة وحدة بدات كتضعاف.', a: 'راجع فـ 1 دقيقة', href: 'DailyReview.dc.html', bar: 66 },
  { t: 'التقابل والتجاوز', s: 'فهمتيه قبل 3 أيام. كلشي ثابت.', a: 'عاود الدرس', href: 'L2Intro.dc.html', bar: 100 },
  { t: 'محطة المراجعة', s: '5 بطاقات قريب تنساهم. دقيقة وحدة وكيثبتو.', a: 'عمّر الذاكرة', href: 'DailyReview.dc.html', bar: null },
  { t: 'قواعد الأسبقية', s: '4 مراحل · 2 دقايق · ماكيتنقصش البنزين', a: 'بدا الدرس', href: 'L2Intro.dc.html', bar: null },
  { t: 'تغيير الاتجاه', s: 'كيتحل ملي تكمّل قواعد الأسبقية.', a: null, href: null, bar: null },
  { t: 'نقطة التفتيش', s: '10 أسئلة بحال الامتحان. كتحل من بعد جوج دروس.', a: 'شوف شنو فيها', href: 'L2Checkpoint.dc.html', bar: null }
];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { sel: 3 }; }
  renderVals() {
    const k = this.state.sel, n = N[k], v = {};
    N.forEach((_, i) => { v['pick' + i] = () => this.setState({ sel: i }); v['ring' + i] = i === k ? 'position:absolute;inset:-7px;border-radius:50%;border:3px solid #CAED4F;pointer-events:none' : 'display:none'; });
    return { ...v, title: n.t, sub: n.s, hasAction: !!n.a, locked: !n.a, action: n.a || '', href: n.href || '#', hasBar: n.bar !== null, barStyle: 'height:6px;border-radius:3px;background:#03473F;width:' + (n.bar || 0) + '%' };
  }
}"""
F['L2Route.dc.html']=HEAD.format(title='Learning v2 · Route')+ROOT.format(bg=BG)+f"""
  <div style="padding:22px 20px 8px;display:flex;align-items:center;gap:10px">
    <h1 style="margin:0;font-size:26px;font-weight:600;flex:1">طريق التعلم</h1>
    <a href="L2RuleBook.dc.html" aria-label="دفتر القواعد: 24 قاعدة" style="height:38px;padding:0 10px;border-radius:12px;background:#fff;display:flex;align-items:center;gap:6px;text-decoration:none;font-size:13px;font-weight:600;color:{G}"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{G}" stroke-width="2.2" stroke-linejoin="round"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M9 8h6"/></svg>24 قاعدة</a>
    {fuel(4)}
  </div>
  <a href="LearnHome.dc.html" aria-label="بدّل المحور" style="margin:4px 20px 0;background:{G};color:#fff;border-radius:18px;padding:12px 14px;display:flex;align-items:center;gap:12px;text-decoration:none">
    <svg aria-hidden="true" width="36" height="36" viewBox="0 0 48 48"><rect x="16" y="6" width="16" height="34" rx="6" fill="{INK}"/><circle cx="24" cy="14" r="4" fill="#E04B3A"/><circle cx="24" cy="23" r="4" fill="#FFC531"/><circle cx="24" cy="32" r="4" fill="#2FB36B"/></svg>
    <div style="flex:1;display:flex;flex-direction:column;gap:6px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:16px;font-weight:600">قواعد السير</span><span style="font-size:12px;color:#BFD8CE">7 من 16 دروس</span></div><div style="height:6px;border-radius:3px;background:{G2}"><div style="width:44%;height:6px;border-radius:3px;background:{LIME}"></div></div></div>
    <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#BFD8CE" stroke-width="2.4" stroke-linecap="round"><path d="M6 9l6 6 6-6"/></svg>
  </a>
  <div style="flex:1;position:relative;margin:12px 20px 0;overflow:hidden">
    {road}
{''.join(node(i,*n) for i,n in enumerate(nodes))}  </div>
  <div style="margin:0 12px 10px;background:#fff;border-radius:22px;padding:14px 16px;box-shadow:0 -4px 20px rgba(23,23,22,.08);display:flex;flex-direction:column;gap:10px">
    <div><div style="font-size:17px;font-weight:600">{{{{title}}}}</div><div style="font-size:13px;color:{MUTE};line-height:1.5;margin-top:2px">{{{{sub}}}}</div></div>
    <sc-if value="{{{{hasBar}}}}" hint-placeholder-val="{{{{ false }}}}"><div style="display:flex;align-items:center;gap:8px;font-size:12px;color:{MUTE}"><span>قوة الذاكرة</span><div style="flex:1;height:6px;border-radius:3px;background:#E1DFD6"><div style="{{{{barStyle}}}}"></div></div></div></sc-if>
    <sc-if value="{{{{hasAction}}}}" hint-placeholder-val="{{{{ true }}}}"><a href="{{{{href}}}}" style="height:50px;border-radius:16px;background:{G};color:#fff;font-size:16px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">{{{{action}}}}</a></sc-if>
    <sc-if value="{{{{locked}}}}" hint-placeholder-val="{{{{ false }}}}"><div style="height:50px;border-radius:16px;background:#E1DFD6;color:#6E746F;font-size:15px;display:flex;align-items:center;justify-content:center;gap:6px"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#6E746F" stroke-width="2.2"><rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>مسدود دابا</div></sc-if>
  </div>
{nav('practice')}</div>
"""+tail(ROUTE_JS)
# ---------------- S51 Intro
srows=''
desc=[('توقّع قبل ما تتعلم','30 ثانية'),('قاعدة وحدة بالرسم والصوت','30 ثانية'),('رتّب الطوموبيلات فالملتقى','45 ثانية'),('فسّر علاش الجواب صحيح','30 ثانية')]
for i,((n,ic),(d,t)) in enumerate(zip(STAGES,desc)):
    srows+=f'''      <div style="display:flex;align-items:center;gap:12px;padding:12px 0;{"border-top:1px solid #EEF0EA;" if i else ""}">
        <span style="width:40px;height:40px;border-radius:12px;background:{MINT};display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{G}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ic}</svg></span>
        <span style="flex:1;display:flex;flex-direction:column"><span style="font-size:15px;font-weight:600">{i+1}. {n}</span><span style="font-size:13px;color:{MUTE}">{d}</span></span>
        <span style="font-size:12px;color:{MUTE}">{t}</span>
      </div>
'''
F['L2Intro.dc.html']=HEAD.format(title='Learning v2 · Lesson intro')+ROOT.format(bg=BG)+f'''
  <div style="background:{G};color:#fff;padding:18px 20px 22px;border-radius:0 0 28px 28px;display:flex;flex-direction:column;gap:12px">
    <div style="display:flex;align-items:center;gap:10px"><a href="L2Route.dc.html" aria-label="رجوع" style="width:40px;height:40px;border-radius:12px;background:rgba(255,255,255,.12);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg></a><span style="font-size:13px;color:#BFD8CE">قواعد السير · الدرس 8 من 16</span></div>
    <div style="display:flex;align-items:center;gap:14px">
      <div style="width:84px;height:84px;border-radius:22px;background:{G2};display:flex;align-items:center;justify-content:center;flex:none"><img src="{QAF}" alt="" style="width:62px;height:62px;object-fit:contain"></div>
      <div style="display:flex;flex-direction:column;gap:6px"><span style="font-size:24px;font-weight:600">قواعد الأسبقية</span><span style="font-size:14px;color:#D3E4DB;line-height:1.5">من بعد هاد الدرس غادي تعرف شكون يدوز اللول فأي ملتقى.</span></div>
    </div>
  </div>
  <div style="flex:1;padding:16px 20px 24px;display:flex;flex-direction:column;gap:12px">
    <div style="font-size:15px;font-weight:600">الرحلة ديال اليوم · 4 مراحل</div>
    <div style="background:#fff;border-radius:20px;padding:2px 14px">
{srows}    </div>
    <div style="display:flex;gap:8px">
      <span style="flex:1;background:{MINT};color:{G};border-radius:12px;padding:10px;font-size:13px;line-height:1.5;display:flex;gap:6px;align-items:flex-start">{CHECK.format(s=16,c=G)}الغلط مسموح هنا، ماكيتحسبش</span>
      <span style="flex:1;background:{MINT};color:{G};border-radius:12px;padding:10px;font-size:13px;line-height:1.5;display:flex;gap:6px;align-items:flex-start">{CHECK.format(s=16,c=G)}ماكيتنقصش البنزين</span>
    </div>
    <div style="margin-top:auto">{cta('L2Predict.dc.html','يلاه نبداو')}</div>
  </div>
</div>
'''+tail()
# ---------------- S52 Predict
F['L2Predict.dc.html']=HEAD.format(title='Learning v2 · 1 Predict')+ROOT.format(bg=BG)+shell_top(0)+f'''
  <div style="margin:12px 20px 0;position:relative;height:210px;border-radius:22px;overflow:hidden;background:#222">
    <img src="{Q01}" alt="ملتقى طرق بلا إشارات" style="width:100%;height:100%;object-fit:cover;display:block">
    <span style="position:absolute;top:10px;right:10px;background:{INK};color:{LIME};font-size:12px;font-weight:600;border-radius:9px;padding:5px 9px">ملتقى بلا إشارات</span>
  </div>
  <div style="flex:1;padding:14px 20px 24px;display:flex;flex-direction:column;gap:10px">
    <div style="display:flex;align-items:flex-start;gap:10px"><p style="margin:0;flex:1;font-size:19px;font-weight:600;line-height:1.5">قبل ما نشرحو: شكون غادي يدوز اللول؟</p>{AUDIO}</div>
    <div style="font-size:13px;color:{MUTE}">خمّن، حتى إلى ماعرفتيش. التخمين كيعاونك تفكر.</div>
{OPTS_HTML}    <sc-if value="{{{{picked}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="background:#fff;border-radius:16px;padding:12px 14px;display:flex;gap:10px;align-items:center;font-size:14px;line-height:1.5"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{G}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v3M5.6 5.6l2.1 2.1M3 12h3M18.4 5.6l-2.1 2.1M21 12h-3"/><circle cx="12" cy="14" r="4"/></svg><span>سجّلنا التوقع ديالك. الجواب غادي يبان فالمرحلة الجاية.</span></div>
    </sc-if>
    <div style="margin-top:auto"><a href="L2Rule.dc.html" style="{{{{btn}}}}">شوف القاعدة</a></div>
  </div>
</div>
'''+tail(OPT_JS+'''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { sel: null }; }
  renderVals() {
    const L = ['أنا، حيت كنمشي نيشان', 'الطوموبيل اللي جاية من ليمني', 'اللي وصل اللول للملتقى'];
    const s = this.state.sel;
    return { ...AUD(this), picked: s !== null, btn: BTN(s !== null),
      opts: L.map((l, i) => ({ ...OPT(i + 1, l, s === i, null), pick: () => this.setState({ sel: i }) })) };
  }
}''')
# ---------------- junction SVG helper
def junction(extra='',w=350,h=260):
    cx,cy=w/2,h/2
    return f'''<svg aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;inset:0">
      <rect width="{w}" height="{h}" fill="#DDE8D4"/>
      <rect x="0" y="{cy-36}" width="{w}" height="72" fill="#3A3F3C"/><rect x="{cx-36}" y="0" width="72" height="{h}" fill="#3A3F3C"/>
      <path d="M0 {cy} H{cx-44} M{cx+44} {cy} H{w} M{cx} 0 V{cy-44} M{cx} {cy+44} V{h}" stroke="#fff" stroke-width="2" stroke-dasharray="10 10"/>
      {extra}
    </svg>'''
def car(x,y,vertical,color,label='',glass='#9CC3D5'):
    w,h=(26,42) if vertical else (42,26)
    gl=f'<div style="position:absolute;{"left:4px;right:4px;top:8px;height:9px" if vertical else "top:4px;bottom:4px;left:8px;width:9px"};border-radius:3px;background:{glass}"></div>'
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:8px;background:{color};box-shadow:0 2px 0 rgba(0,0,0,.25)">{gl}{label}</div>'
# ---------------- S53 Rule
arrow_from_right='<path d="M300 112 H215" stroke="#CAED4F" stroke-width="4" stroke-linecap="round" marker-end="url(#ah1)"/><defs><marker id="ah1" orient="auto" markerWidth="6" markerHeight="6" refX="3" refY="3"><path d="M0 0L6 3L0 6z" fill="#CAED4F"/></marker></defs>'
F['L2Rule.dc.html']=HEAD.format(title='Learning v2 · 2 Rule')+ROOT.format(bg=BG)+shell_top(1)+f'''
  <div style="margin:12px 20px 0;position:relative;height:260px;border-radius:22px;overflow:hidden">
    {junction(arrow_from_right)}
    <div style="{{{{meCar}}}}"><div style="position:absolute;left:4px;right:4px;top:8px;height:9px;border-radius:3px;background:#9CC3D5"></div><span style="position:absolute;bottom:-22px;left:-6px;font-size:11px;font-weight:700;color:#171716;background:#fff;border-radius:6px;padding:1px 5px">نتا</span></div>
    <div style="{{{{whiteCar}}}}"><div style="position:absolute;top:4px;bottom:4px;left:8px;width:9px;border-radius:3px;background:#9CC3D5"></div></div>
    <span style="position:absolute;top:66px;right:20px;background:{LIME};color:{INK};font-size:12px;font-weight:700;border-radius:8px;padding:4px 8px">يدوز اللول</span>
    <button onClick="{{{{play}}}}" style="position:absolute;left:12px;bottom:12px;height:36px;padding:0 12px;border:0;border-radius:11px;background:{INK};color:{LIME};font-size:13px;font-weight:600;font-family:inherit;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="{LIME}"><path d="M8 5v14l11-7z"/></svg>{{{{playLabel}}}}</button>
  </div>
  <div style="flex:1;padding:14px 20px 24px;display:flex;flex-direction:column;gap:12px">
    <div style="display:flex;align-items:flex-start;gap:10px">
      <div style="flex:1"><div style="font-size:13px;color:{G};font-weight:600">القاعدة</div><div style="font-size:22px;font-weight:700;line-height:1.45">ملتقى بلا إشارات: اللي جاي من ليمنك هو اللي يدوز اللول</div><div style="font-size:13px;color:#4F5652;margin-top:4px">{{{{stepText}}}}</div></div>
      {AUDIO}
    </div>
    <div style="background:{MINT};color:{G};border-radius:16px;padding:12px 14px;display:flex;gap:10px;align-items:center;font-size:14px;line-height:1.5">{CHECK.format(s=20,c=G)}<span><b>التوقع ديالك كان صحيح:</b> الطوموبيل اللي جاية من ليمنك.</span></div>
    <button onClick="{{{{toggle}}}}" style="border:0;background:#fff;border-radius:16px;padding:12px 14px;display:flex;align-items:center;gap:10px;font-family:inherit;font-size:14px;color:{INK};text-align:right">
      <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{G}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h4l3 8 4-16 3 8h4"/></svg>
      <span style="flex:1;font-weight:600">مثال من الحياة</span><span style="color:{MUTE};font-size:13px">{{{{exLabel}}}}</span>
    </button>
    <sc-if value="{{{{ex}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="background:#fff;border-radius:16px;padding:12px 14px;font-size:14px;line-height:1.7;color:#33403A">فالحومة، ملي كتوصل لزنقة بلا إشارة، شوف ليمن قبل كلشي. إلى كانت شي طوموبيل جاية من تما، كتسناها تدوز.</div>
    </sc-if>
    <div style="margin-top:auto">{cta('L2Order.dc.html','جرّبها بيدك')}</div>
  </div>
</div>
'''+tail(OPT_JS+'''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { ex: false, step: 0 }; }
  renderVals() {
    const e = this.state.ex, st = this.state.step;
    const car = 'position:absolute;border-radius:8px;box-shadow:0 2px 0 rgba(0,0,0,.25);transition:left .6s ease, top .6s ease;';
    return { ...AUD(this), ex: e, toggle: () => this.setState({ ex: !e }), exLabel: e ? 'خبّي' : 'وريني',
      play: () => this.setState({ step: (st + 1) % 3 }),
      playLabel: st === 0 ? 'شوف شكون يدوز' : st === 1 ? 'دابا نتا' : 'عاود',
      stepText: st === 0 ? 'ضغط على "شوف شكون يدوز" باش تشوف الحركة.' : st === 1 ? '1. البيضا دازت حيت جات من ليمنك، ونتا وقفتي.' : '2. ملي دازت البيضا، دابا نتا كتدوز.',
      whiteCar: car + 'width:42px;height:26px;background:#fff;top:99px;left:' + (st >= 1 ? '8' : '250') + 'px',
      meCar: car + 'width:26px;height:42px;background:#CAED4F;left:184px;top:' + (st >= 2 ? '20' : '196') + 'px' };
  }
}''')
# ---------------- S54 Order (apply, bird's-eye)
F['L2Order.dc.html']=HEAD.format(title='Learning v2 · 3 Apply')+ROOT.format(bg=BG)+shell_top(2)+f'''
  <div style="padding:12px 20px 0;display:flex;align-items:flex-start;gap:10px"><p style="margin:0;flex:1;font-size:18px;font-weight:600;line-height:1.5">رتّب شكون يدوز: ضغط على الطوموبيلات بالترتيب</p>{AUDIO}</div>
  <div style="margin:10px 20px 0;position:relative;height:300px;border-radius:22px;overflow:hidden">
    {junction('',350,300)}
    <sc-for list="{{{{cars}}}}" as="c" hint-placeholder-count="3">
      <button onClick="{{{{c.tap}}}}" aria-label="{{{{c.name}}}}" style="{{{{c.box}}}}"><span style="{{{{c.glass}}}}"></span><span style="{{{{c.badge}}}}">{{{{c.num}}}}</span></button><span style="{{{{c.hintStyle}}}}">{{{{c.hint}}}}</span>
    </sc-for>
    <span style="position:absolute;left:186px;top:276px;font-size:11px;font-weight:700;background:#fff;border-radius:6px;padding:1px 6px">نتا</span>
  </div>
  <div style="flex:1;padding:12px 20px 24px;display:flex;flex-direction:column;gap:10px">
    <div style="{{{{fbStyle}}}}">{{{{fb}}}}</div>
    <div style="margin-top:auto;display:flex;gap:10px">
      <button onClick="{{{{toggleHint}}}}" style="height:58px;padding:0 14px;flex:none;border-radius:18px;border:0;background:#fff;font-family:inherit;font-size:14px;font-weight:600;color:{G};display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{G}" stroke-width="2.2" stroke-linecap="round"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/></svg>{{{{hintLabel}}}}</button>
      <button onClick="{{{{reset}}}}" aria-label="عاود" style="width:58px;height:58px;flex:none;border-radius:18px;border:0;background:#fff;display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v5h5"/></svg></button>
      <a href="L2Why.dc.html" style="{{{{btn}}}}">كمّل</a>
    </div>
  </div>
</div>
'''+tail(OPT_JS+'''const CARS = [
  { id: 'me', name: 'نتا', x: 182, y: 218, v: true, color: '#CAED4F', hint: 'ليمنك: البيضا', hx: 214, hy: 230 },
  { id: 'red', name: 'الحمرا', x: 147, y: 50, v: true, color: '#E04B3A', hint: 'ليمنها: حتى واحد', hx: 40, hy: 20 },
  { id: 'white', name: 'البيضا', x: 262, y: 120, v: false, color: '#ffffff', hint: 'ليمنها: الحمرا', hx: 236, hy: 154 }
];
const RIGHT = ['red', 'white', 'me'];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { order: [], hint: false }; }
  renderVals() {
    const o = this.state.order, full = o.length === 3, ok = full && o.every((id, i) => id === RIGHT[i]);
    const cars = CARS.map(c => {
      const k = o.indexOf(c.id), w = c.v ? 26 : 42, h = c.v ? 42 : 26;
      const ring = full ? (RIGHT.indexOf(c.id) === k ? '0 0 0 3px #2FB36B' : '0 0 0 3px #B8321F') : k >= 0 ? '0 0 0 3px #03473F' : '0 2px 0 rgba(0,0,0,.25)';
      return { name: c.name, num: k >= 0 ? String(k + 1) : '', hint: c.hint,
        hintStyle: this.state.hint ? `position:absolute;left:${c.hx}px;top:${c.hy}px;background:#171716;color:#CAED4F;font-size:11px;font-weight:600;border-radius:7px;padding:3px 7px;white-space:nowrap` : 'display:none',
        tap: () => { if (!full && k < 0) this.setState({ order: [...o, c.id] }); },
        box: `position:absolute;left:${c.x}px;top:${c.y}px;width:${w}px;height:${h}px;border:0;padding:0;border-radius:8px;background:${c.color};box-shadow:${ring}`,
        glass: 'position:absolute;border-radius:3px;background:#9CC3D5;' + (c.v ? 'left:4px;right:4px;top:8px;height:9px' : 'top:4px;bottom:4px;left:8px;width:9px'),
        badge: k >= 0 ? 'position:absolute;top:-12px;right:-12px;width:24px;height:24px;border-radius:50%;background:#03473F;color:#CAED4F;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center' : 'display:none' };
    });
    const fb = !full ? (o.length ? 'كمّل: ' + (3 - o.length) + ' باقيين' : 'نصيحة: كل واحد كيشوف شكون على ليمنو')
      : ok ? 'برافو! الحمرا ماعندها حتى واحد على ليمنها، من بعد البيضا، ومن بعد نتا.' : 'ماشي هاكا. عاود: ابدا باللي ماعندو حتى واحد على ليمنو.';
    const fbStyle = 'border-radius:16px;padding:12px 14px;font-size:14px;line-height:1.6;' + (!full ? 'background:#fff;color:#33403A' : ok ? 'background:#EAF3EE;color:#03473F' : 'background:#FBE4DF;color:#7A1E10');
    return { ...AUD(this), cars, fb, fbStyle, toggleHint: () => this.setState({ hint: !this.state.hint }), hintLabel: this.state.hint ? 'خبّي التلميح' : 'تلميح', btn: BTN(ok).replace('width:100%', 'flex:1'), reset: () => this.setState({ order: [] }) };
  }
}''')
# ---------------- S55 Why
F['L2Why.dc.html']=HEAD.format(title='Learning v2 · 4 Why')+ROOT.format(bg=BG)+shell_top(3)+f'''
  <div style="margin:12px 20px 0;position:relative;height:170px;border-radius:22px;overflow:hidden">
    {junction('',350,170)}
    {car(147,10,True,'#E04B3A','<span style="position:absolute;top:-10px;right:-14px;width:22px;height:22px;border-radius:50%;background:'+G+';color:'+LIME+';font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center">1</span>')}
    {car(262,57,False,'#fff')}
    {car(182,124,True,LIME)}
  </div>
  <div style="flex:1;padding:14px 20px 24px;display:flex;flex-direction:column;gap:10px">
    <div style="display:flex;align-items:flex-start;gap:10px"><p style="margin:0;flex:1;font-size:19px;font-weight:600;line-height:1.5">علاش الحمرا هي اللي دازت اللول؟</p>{AUDIO}</div>
    <div style="font-size:13px;color:{MUTE}">ملي كتشرح السبب، كتفكرها مدة أطول.</div>
{OPTS_HTML}    <sc-if value="{{{{answered}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="{{{{fbStyle}}}}">{{{{fb}}}}</div>
    </sc-if>
    <div style="margin-top:auto"><a href="L2Mixed.dc.html" style="{{{{btn}}}}">كمّل</a></div>
  </div>
</div>
'''+tail(OPT_JS+'''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { sel: null }; }
  renderVals() {
    const L = ['حيت جات بالزربة', 'حيت ماكاين حتى واحد على ليمنها', 'حيت هي الطوموبيل الكبيرة'];
    const s = this.state.sel, ok = s === 1;
    return { ...AUD(this), answered: s !== null, btn: BTN(s !== null),
      fb: ok ? 'بالضبط. الأسبقية كتمشي من ليمن: اللي ماعندو حتى واحد على ليمنو كيدوز اللول.' : 'لا. السرعة والحجم ماكيعطيوش الأسبقية. شوف شكون على ليمن الحمرا: حتى واحد.',
      fbStyle: 'border-radius:16px;padding:12px 14px;font-size:14px;line-height:1.6;' + (ok ? 'background:#EAF3EE;color:#03473F' : 'background:#FBE4DF;color:#7A1E10'),
      opts: L.map((l, i) => ({ ...OPT(i + 1, l, s === i, s === null ? null : i === 1 ? 'right' : s === i ? 'wrong' : null), pick: () => s === null && this.setState({ sel: i }) })) };
  }
}''')
# ---------------- S56 Mixed (interleaving)
F['L2Mixed.dc.html']=HEAD.format(title='Learning v2 · Mixed review')+ROOT.format(bg=BG)+f'''
  <div style="padding:18px 20px 0;display:flex;align-items:center;gap:10px">
    <a href="L2Route.dc.html" aria-label="سد الدرس" style="width:40px;height:40px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center;flex:none">{X}</a>
    {stepper(4)}
  </div>
  <div style="padding:12px 20px 0;display:flex;align-items:center;gap:8px">
    <span style="background:{INK};color:{LIME};font-size:12px;font-weight:600;border-radius:9px;padding:5px 10px;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="{LIME}" stroke-width="2.4" stroke-linecap="round"><path d="M4 12a8 8 0 0 1 14-5M20 12a8 8 0 0 1-14 5"/><path d="M18 3v4h-4M6 21v-4h4"/></svg>سؤال من درس قديم</span>
    <span style="font-size:13px;color:{MUTE}">السرعة · قبل 5 أيام</span>
  </div>
  <div style="margin:12px 20px 0;height:190px;border-radius:22px;overflow:hidden;background:#222"><img src="{Q02}" alt="طريق داخل المدينة" style="width:100%;height:100%;object-fit:cover;display:block"></div>
  <div style="flex:1;padding:14px 20px 24px;display:flex;flex-direction:column;gap:10px">
    <div style="display:flex;align-items:flex-start;gap:10px"><p style="margin:0;flex:1;font-size:19px;font-weight:600;line-height:1.5">شحال السرعة القصوى داخل المدينة؟</p>{AUDIO}</div>
{OPTS_HTML}    <sc-if value="{{{{answered}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="{{{{fbStyle}}}}">{{{{fb}}}}</div>
    </sc-if>
    <div style="margin-top:auto"><a href="L2Done.dc.html" style="{{{{btn}}}}">سالي الدرس</a></div>
  </div>
</div>
'''+tail(OPT_JS+'''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { sel: null }; }
  renderVals() {
    const L = ['40 كلم فالساعة', '60 كلم فالساعة', '80 كلم فالساعة'];
    const s = this.state.sel, ok = s === 1;
    return { ...AUD(this), answered: s !== null, btn: BTN(s !== null),
      fb: ok ? 'مزيان، باقي عاقل عليها. غادي ترجع ليك من بعد 2 أسابيع.' : 'الجواب هو 60. غادي ترجع ليك هاد البطاقة غدا باش تثبت.',
      fbStyle: 'border-radius:16px;padding:12px 14px;font-size:14px;line-height:1.6;' + (ok ? 'background:#EAF3EE;color:#03473F' : 'background:#FBE4DF;color:#7A1E10'),
      opts: L.map((l, i) => ({ ...OPT(i + 1, l, s === i, s === null ? null : i === 1 ? 'right' : s === i ? 'wrong' : null), pick: () => s === null && this.setState({ sel: i }) })) };
  }
}''')
# ---------------- S57 Done
F['L2Done.dc.html']=HEAD.format(title='Learning v2 · Lesson done')+ROOT.format(bg=G)+f'''
  <div style="flex:1;padding:40px 22px 26px;display:flex;flex-direction:column;gap:14px;color:#fff">
    <div style="font-size:14px;color:#BFD8CE;text-align:center">قواعد الأسبقية · كمّلتي 4 مراحل</div>
    <h1 style="margin:0;font-size:26px;font-weight:600;text-align:center">زدتي قاعدة جديدة للدفتر</h1>
    <a href="L2Rule.dc.html" aria-label="شوف القاعدة مرة أخرى" style="position:relative;background:#fff;color:{INK};border-radius:22px;padding:16px 16px 30px;display:flex;flex-direction:column;gap:10px;margin-top:6px;transform:rotate(-1.5deg);text-decoration:none">
      <div style="display:flex;align-items:center;gap:10px"><span style="width:44px;height:44px;border-radius:12px;background:{MINT};display:flex;align-items:center;justify-content:center"><img src="{QAF}" alt="" style="width:32px;height:32px;object-fit:contain"></span><span style="flex:1"><span style="display:block;font-size:12px;color:{MUTE}">القاعدة 25 · قواعد السير</span><span style="display:block;font-size:16px;font-weight:600">الأسبقية لليمن</span></span></div>
      <div style="font-size:15px;line-height:1.6;color:#33403A">ملتقى بلا إشارات: اللي جاي من ليمنك يدوز اللول.</div>
      <span style="position:absolute;left:14px;bottom:-14px;transform:rotate(-12deg);border:3px solid {RED};color:{RED};border-radius:10px;padding:2px 10px;font-size:16px;font-weight:700;background:#fff">مفهومة</span>
    </a>
    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:14px">
      <div style="background:{G2};border-radius:16px;padding:12px 4px;text-align:center"><div style="font-size:19px;font-weight:700;color:{LIME}" dir="ltr">2:10</div><div style="font-size:12px;color:#BFD8CE">دقيقة</div></div>
      <div style="background:{G2};border-radius:16px;padding:12px 4px;text-align:center"><div style="font-size:19px;font-weight:700;color:{LIME}">3 من 3</div><div style="font-size:12px;color:#BFD8CE">صحاح</div></div>
      <a href="Readiness.dc.html" style="background:{G2};border-radius:16px;padding:12px 4px;text-align:center;text-decoration:none"><div style="font-size:19px;font-weight:700;color:{LIME}" dir="ltr">+3%</div><div style="font-size:12px;color:#BFD8CE">الجاهزية</div></a>
    </div>
    <button onClick="{{{{toggle}}}}" style="border:0;background:{G2};border-radius:16px;padding:12px 14px;display:flex;gap:10px;align-items:center;font-size:14px;line-height:1.5;color:#fff;font-family:inherit;text-align:right"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{LIME}" stroke-width="2.2" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg><span style="flex:1">{{{{remText}}}}</span><span style="{{{{track}}}}"><span style="{{{{knob}}}}"></span></span></button>
    <a href="L2Route.dc.html" style="margin-top:auto;height:58px;border-radius:18px;background:{LIME};color:{INK};font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">الدرس الجاي: تغيير الاتجاه</a>
    <a href="L2RuleBook.dc.html" style="font-size:15px;color:#BFD8CE;text-decoration:none;text-align:center;padding:4px">حل دفتر القواعد</a>
  </div>
</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { on: true }; }
  renderVals() {
    const on = this.state.on;
    return { toggle: () => this.setState({ on: !on }),
      remText: on ? 'غادي نفكّروك فيها من بعد 3 أيام، ومن بعد سيمانة.' : 'التذكير مطفي. القاعدة تقدر تضعاف بلا مراجعة.',
      track: 'width:44px;height:26px;border-radius:13px;flex:none;position:relative;background:' + (on ? '#CAED4F' : '#3A6B61'),
      knob: 'position:absolute;top:3px;width:20px;height:20px;border-radius:50%;background:' + (on ? '#03473F' : '#fff') + ';' + (on ? 'left:3px' : 'right:3px') };
  }
}''')

# ---------------- S58 Rule book
rules=[(QAF,'قف = وقوف كامل','قواعد السير',3,False),(YLD,'أعط الأسبقية','قواعد السير',3,False),(None,'الأسبقية لليمن','قواعد السير',1,True),(AMB,'مركبات الأولوية','قواعد السير',2,False),('SPEED','60 فالمدينة','السرعة',1,True),(FIRE,'خلي الطريق للإطفاء','قواعد السير',2,False)]
def ruleicon(src):
    if src=='SPEED': return '<svg aria-hidden="true" width="46" height="46" viewBox="0 0 46 46"><circle cx="23" cy="23" r="21" fill="#fff" stroke="#E04B3A" stroke-width="6"/><text x="23" y="29" text-anchor="middle" font-family="Readex Pro, sans-serif" font-size="17" font-weight="700" fill="#171716">60</text></svg>'
    if src: return f'<img src="{src}" alt="" style="width:44px;height:44px;object-fit:contain">'
    return f'<svg aria-hidden="true" width="44" height="44" viewBox="0 0 44 44"><rect x="0" y="16" width="44" height="12" fill="#3A3F3C"/><rect x="16" y="0" width="12" height="44" fill="#3A3F3C"/><rect x="31" y="18" width="10" height="7" rx="2" fill="#fff"/><rect x="18" y="31" width="7" height="10" rx="2" fill="{LIME}"/></svg>'
cards=''
for ci,(src,t,ax,strength,fading) in enumerate(rules):
    bars=''.join(f'<span style="flex:1;height:5px;border-radius:3px;background:{(RED if fading else G) if i<strength else "#E1DFD6"}"></span>' for i in range(3))
    tag=f'<span style="font-size:11px;font-weight:600;color:{RED};background:{RED2};border-radius:7px;padding:2px 6px;align-self:flex-start">قريب تنساها · راجعها</span>' if fading else f'<span style="font-size:11px;color:{MUTE}">{ax} · شوف القاعدة</span>'
    cards+=f'''      <sc-if value="{{{{show{ci}}}}}" hint-placeholder-val="{{{{ true }}}}"><a href="{"DailyReview.dc.html" if fading else "L2Rule.dc.html"}" style="background:#fff;border-radius:18px;padding:12px;display:flex;flex-direction:column;gap:8px;text-decoration:none;color:{INK};{"box-shadow:inset 0 0 0 2px "+RED2 if fading else ""}">
        <div style="height:64px;border-radius:12px;background:{MINT};display:flex;align-items:center;justify-content:center">{ruleicon(src)}</div>
        <span style="font-size:14px;font-weight:600;line-height:1.35">{t}</span>
        {tag}
        <span style="display:flex;gap:3px" aria-label="قوة الذاكرة {strength} من 3">{bars}</span>
      </a></sc-if>
'''
CHIPS=['الكل','قواعد السير','السرعة','قريب تنساهم · 2']
chips=''.join(f'<button onClick="{{{{chip{i}}}}}" style="{{{{chipStyle{i}}}}}">{t}</button>' for i,t in enumerate(CHIPS))
RB_JS = """const R = """+json.dumps([{'ax':ax,'fade':fading} for _,_,ax,_,fading in rules],ensure_ascii=False)+""";
const F = [() => true, r => r.ax === 'قواعد السير', r => r.ax === 'السرعة', r => r.fade];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { f: 0 }; }
  renderVals() {
    const f = this.state.f, v = {};
    R.forEach((r, i) => { v['show' + i] = F[f](r); });
    F.forEach((_, i) => { v['chip' + i] = () => this.setState({ f: i }); v['chipStyle' + i] = 'flex:none;height:34px;padding:0 14px;border-radius:17px;border:0;font-family:inherit;font-size:13px;' + (i === f ? 'background:#03473F;color:#fff' : i === 3 ? 'background:#FBE4DF;color:#B8321F' : 'background:#fff;color:#171716'); });
    return v;
  }
}"""
F['L2RuleBook.dc.html']=HEAD.format(title='Learning v2 · Rule book')+ROOT.format(bg=BG)+f'''
  <div style="padding:20px 20px 8px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='L2Route.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">دفتر القواعد</div><div style="font-size:13px;color:{MUTE}">25 قاعدة فهمتيهم · 2 قريب تنساهم</div></div>
  </div>
  <div style="margin:4px 20px 10px;background:{RED2};border-radius:16px;padding:12px 14px;display:flex;align-items:center;gap:10px"><span style="flex:1;font-size:14px;color:#7A1E10;line-height:1.5"><b>جوج قواعد بداو كيضعافو.</b> دقيقة وحدة دابا كتثبتهم.</span><a href="DailyReview.dc.html" style="background:{RED};color:#fff;border-radius:11px;padding:8px 12px;font-size:13px;font-weight:600;text-decoration:none">راجع</a></div>
  <div style="padding:0 20px 12px;display:flex;gap:8px;overflow:hidden">{chips}</div>
  <div style="flex:1;padding:0 20px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;align-content:start;overflow:hidden">
{cards}  </div>
{nav('practice')}</div>
'''+tail(RB_JS)
# ---------------- S59 Checkpoint
mix=[('قواعد الأسبقية',3),('السرعة',3),('التقابل والتجاوز',2),('الوقوف والتوقف',2)]
mx=''.join(f'<div style="display:flex;align-items:center;gap:10px;padding:9px 0;{"border-top:1px solid #EEF0EA;" if i else ""}"><span style="flex:1;font-size:14px">{t}</span><span style="display:flex;gap:3px">{"".join(f"<span style=\"width:14px;height:14px;border-radius:4px;background:{G}\"></span>" for _ in range(n))}</span><span style="font-size:13px;color:{MUTE};width:52px;text-align:left">{n} أسئلة</span></div>' for i,(t,n) in enumerate(mix))
F['L2Checkpoint.dc.html']=HEAD.format(title='Learning v2 · Checkpoint')+ROOT.format(bg=BG)+f'''
  <div style="background:{INK};color:#fff;padding:18px 20px 24px;border-radius:0 0 28px 28px;display:flex;flex-direction:column;gap:14px">
    <div style="display:flex;align-items:center;gap:10px"><a href="L2Route.dc.html" aria-label="رجوع" style="width:40px;height:40px;border-radius:12px;background:rgba(255,255,255,.12);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg></a><span style="font-size:13px;color:#B9BAB5">قواعد السير · الجزء 1</span></div>
    <div style="display:flex;align-items:center;gap:14px">
      <svg aria-hidden="true" width="72" height="72" viewBox="0 0 72 72"><rect width="72" height="72" rx="20" fill="#2C2C2A"/><path d="M22 58V14" stroke="{LIME}" stroke-width="4" stroke-linecap="round"/><g fill="{LIME}"><rect x="22" y="14" width="8" height="8"/><rect x="38" y="14" width="8" height="8"/><rect x="30" y="22" width="8" height="8"/><rect x="46" y="22" width="6" height="8"/><rect x="22" y="30" width="8" height="8"/><rect x="38" y="30" width="8" height="8"/></g><path d="M22 14h30v24H22" fill="none" stroke="{LIME}" stroke-width="2"/></svg>
      <div><div style="font-size:24px;font-weight:600">نقطة التفتيش</div><div style="font-size:14px;color:#B9BAB5;line-height:1.5">10 أسئلة بحال الامتحان، مخلّطين من 4 دروس</div></div>
    </div>
  </div>
  <div style="flex:1;padding:16px 20px 24px;display:flex;flex-direction:column;gap:12px">
    <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px">
      <div style="background:#fff;border-radius:16px;padding:12px 4px;text-align:center"><div style="font-size:20px;font-weight:700">10</div><div style="font-size:12px;color:{MUTE}">أسئلة</div></div>
      <div style="background:#fff;border-radius:16px;padding:12px 4px;text-align:center"><div style="font-size:20px;font-weight:700">8 من 10</div><div style="font-size:12px;color:{MUTE}">باش تدوز</div></div>
      <div style="background:#fff;border-radius:16px;padding:12px 4px;text-align:center"><div style="font-size:20px;font-weight:700" dir="ltr">0:30</div><div style="font-size:12px;color:{MUTE}">لكل سؤال</div></div>
    </div>
    <div style="background:#fff;border-radius:20px;padding:6px 14px">
      <div style="font-size:13px;color:{MUTE};padding:8px 0 2px">الأسئلة مخلّطين من:</div>
{mx}    </div>
    <div style="background:{MINT};color:{G};border-radius:16px;padding:12px 14px;font-size:14px;line-height:1.6">إلى دزتيها، كيتحل الجزء الجاي من الطريق، وكتربح <b>+1 بنزين</b>.</div>
    <div style="margin-top:auto">{cta('QuestionV2-uihm.dc.html','بدا نقطة التفتيش')}</div>
  </div>
</div>
'''+tail()
os.chdir('/home/claude/work/canvas/project')
for k,v in F.items(): open(k,'w').write(v)
print(list(F))
