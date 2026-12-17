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
FUELSVG=f'<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24"><rect x="3" y="3" width="12" height="18" rx="2.5" fill="{LIME}"/><rect x="5.5" y="6" width="7" height="5" rx="1" fill="{INK}"/><path d="M15 8h2.5a2 2 0 0 1 2 2v7a1.5 1.5 0 0 0 3 0V9l-3-3" fill="none" stroke="{LIME}" stroke-width="2" stroke-linecap="round"/></svg>'
# ---------------- S62 Checkpoint question
F['L2CheckQ.dc.html']=HEAD.format(title='Learning v2 · Checkpoint question')+ROOT.format(bg=BG)+f'''
  <div style="padding:18px 20px 0;display:flex;align-items:center;gap:10px">
    <a href="L2Route.dc.html" aria-label="خرج من نقطة التفتيش" style="width:40px;height:40px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center;flex:none">{X}</a>
    <span style="background:{INK};color:{LIME};font-size:12px;font-weight:600;border-radius:9px;padding:6px 10px;flex:none">نقطة التفتيش</span>
    <div style="flex:1;display:flex;flex-direction:column;gap:6px">
      <div style="font-size:13px;color:{MUTE}">{{{{qLabel}}}}</div>
      <div style="display:flex;gap:3px"><sc-for list="{{{{segs}}}}" as="g" hint-placeholder-count="10"><span style="{{{{g.style}}}}"></span></sc-for></div>
    </div>
  </div>
  <div style="padding:8px 20px 0;font-size:12px;color:{MUTE}">ماكاينش الوقت · الغلط ماكينقصش البنزين</div>
  <div style="margin:10px 20px 0;height:200px;border-radius:22px;overflow:hidden;background:#222"><img src="{{{{photo}}}}" alt="{{{{photoAlt}}}}" style="{{{{photoStyle}}}}"></div>
  <div style="flex:1;padding:14px 20px 24px;display:flex;flex-direction:column;gap:10px">
    <div style="display:flex;align-items:flex-start;gap:10px"><p style="margin:0;flex:1;font-size:19px;font-weight:600;line-height:1.5">{{{{question}}}}</p>{AUDIO}</div>
    <div style="font-size:13px;color:{MUTE}">الجواب كيبان فالنتيجة، بحال الامتحان.</div>
{OPTS_HTML}    <div style="margin-top:auto">
      <sc-if value="{{{{notLast}}}}" hint-placeholder-val="{{{{ true }}}}"><button onClick="{{{{next}}}}" style="{{{{btn}}}}">تأكيد</button></sc-if>
      <sc-if value="{{{{isLast}}}}" hint-placeholder-val="{{{{ false }}}}"><a href="L2CheckPass.dc.html" style="{{{{btn}}}}">شوف النتيجة</a></sc-if>
    </div>
  </div>
</div>
'''+tail(OPT_JS+'''const QS = [
  ['شكون غادي يدوز اللول فهاد الملتقى؟', ['أنا، حيت كنمشي نيشان', 'الطوموبيل اللي جاية من ليمني', 'اللي وصل اللول'], '/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5', 'ملتقى طرق بلا إشارات', 1],
  ['شحال السرعة القصوى داخل المدينة؟', ['40 كلم فالساعة', '60 كلم فالساعة', '80 كلم فالساعة'], '/_blob/e6bae0b6592a6882d27a88c6f8e5ff10', 'طريق داخل المدينة', 1],
  ['قدام هاد العلامة، شنو خاصك دير؟', ['نقص السرعة وندوز', 'نوقف وقفة كاملة', 'نزمّر وندوز'], '/_blob/a2e2765a6839e993cfcba573a759509d', 'علامة قف', 0]
];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { q: 4, sel: null }; }
  renderVals() {
    const q = this.state.q, s = this.state.sel, item = QS[q % QS.length], last = q >= 10;
    return { ...AUD(this), qLabel: 'سؤال ' + q + ' من 10', question: item[0], photo: item[2], photoAlt: item[3], photoStyle: 'width:100%;height:100%;display:block;' + (item[4] ? 'object-fit:cover' : 'object-fit:contain;background:#EAF3EE;padding:24px;box-sizing:border-box'), notLast: !last, isLast: last,
      segs: Array.from({ length: 10 }, (_, i) => ({ style: 'flex:1;height:5px;border-radius:3px;background:' + (i < q - 1 ? '#03473F' : i === q - 1 ? '#CAED4F' : '#DCDCD3') })),
      btn: BTN(s !== null),
      next: () => { if (s !== null && q < 10) this.setState({ q: q + 1, sel: null, playing: false }); },
      opts: item[1].map((l, i) => ({ ...OPT(i + 1, l, s === i, null), pick: () => this.setState({ sel: i }) })) };
  }
}''')
# ---------------- S63 Checkpoint passed
road=f'''<svg aria-hidden="true" width="310" height="120" viewBox="0 0 310 120">
      <path d="M10 100 C 80 100, 90 40, 160 40 S 250 20, 300 20" fill="none" stroke="{G2}" stroke-width="26" stroke-linecap="round"/>
      <path d="M10 100 C 80 100, 90 40, 160 40" fill="none" stroke="{LIME}" stroke-width="26" stroke-linecap="round"/>
      <path d="M10 100 C 80 100, 90 40, 160 40 S 250 20, 300 20" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="7 9"/>
      <circle cx="160" cy="40" r="17" fill="#fff"/><path d="M152 40l6 6 11-12" fill="none" stroke="{G}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
      <rect x="276" y="4" width="22" height="18" rx="4" fill="#fff"/><path d="M281 13l4 4 8-9" fill="none" stroke="{G}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>'''
F['L2CheckPass.dc.html']=HEAD.format(title='Learning v2 · Checkpoint passed')+ROOT.format(bg=G)+f'''
  <div style="flex:1;padding:40px 22px 26px;display:flex;flex-direction:column;gap:14px;color:#fff">
    <div style="font-size:14px;color:#BFD8CE;text-align:center">نقطة التفتيش · قواعد السير الجزء 1</div>
    <h1 style="margin:0;font-size:28px;font-weight:700;text-align:center;line-height:1.4"><span style="color:{LIME}">9 من 10</span><br>دزتي نقطة التفتيش</h1>
    <div style="display:flex;justify-content:center;margin-top:4px">{road}</div>
    <div style="text-align:center;font-size:14px;color:#D3E4DB">تحل الجزء 2 من الطريق: 4 دروس جداد</div>
    <div style="background:{G2};border-radius:16px;padding:12px 14px;display:flex;align-items:center;gap:12px">
      <span style="height:40px;padding:0 10px;border-radius:12px;background:{INK};display:flex;align-items:center;gap:6px;font-size:15px;font-weight:700;color:{LIME};flex:none">{FUELSVG}<span dir="ltr">+1</span></span>
      <span style="flex:1;font-size:14px;line-height:1.5"><b>+1 بنزين</b><br><span style="color:#BFD8CE">حيت دزتيها من المرة الأولى</span></span>
    </div>
    <a href="L2RuleSheet.dc.html" style="background:#fff;color:{INK};border-radius:16px;padding:12px 14px;display:flex;align-items:center;gap:12px;text-decoration:none">
      <span style="width:36px;height:36px;border-radius:11px;background:{RED2};display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{RED}" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></span>
      <span style="flex:1;display:flex;flex-direction:column"><span style="font-size:15px;font-weight:600">الأسبقية لليمن · غلطتي فيها</span><span style="font-size:12px;color:{MUTE}">سؤال 4 · شوف القاعدة مرة أخرى</span></span>
      <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{MUTE}" stroke-width="2.4" stroke-linecap="round"><path d="M15 6l-6 6 6 6"/></svg>
    </a>
    <a href="L2Route.dc.html" style="margin-top:auto;height:58px;border-radius:18px;background:{LIME};color:{INK};font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">الجزء الجاي من الطريق</a>
  </div>
</div>
'''+tail()
# ---------------- S64 Checkpoint not yet
weak=[('قواعد الأسبقية','2 غلطات من 3',QAF),('الوقوف والتوقف','2 غلطات من 2',YLD)]
wc=''.join(f'''      <div style="background:#fff;border-radius:18px;padding:12px;display:flex;align-items:center;gap:12px">
        <span style="width:48px;height:48px;border-radius:14px;background:{MINT};display:flex;align-items:center;justify-content:center;flex:none"><img src="{img}" alt="" style="width:34px;height:34px;object-fit:contain"></span>
        <span style="flex:1;display:flex;flex-direction:column"><span style="font-size:15px;font-weight:600">{t}</span><span style="font-size:12px;color:{RED}">{s}</span></span>
        <a href="L2Predict.dc.html" style="height:40px;padding:0 12px;border-radius:12px;background:{G};color:#fff;font-size:13px;font-weight:600;display:flex;align-items:center;text-decoration:none;flex:none">عاود · 2 دقايق</a>
      </div>
''' for t,s,img in weak)
F['L2CheckFail.dc.html']=HEAD.format(title='Learning v2 · Checkpoint not yet')+ROOT.format(bg=BG)+f'''
  <div style="padding:20px 20px 0;display:flex;align-items:center;gap:12px">
    {BACK.format(href='L2Route.dc.html')}
    <div style="flex:1;font-size:13px;color:{MUTE}">نقطة التفتيش · قواعد السير الجزء 1</div>
  </div>
  <div style="flex:1;padding:18px 20px 24px;display:flex;flex-direction:column;gap:12px">
    <div style="background:#fff;border-radius:22px;padding:18px;display:flex;align-items:center;gap:16px">
      <svg role="img" aria-label="6 من 10" width="86" height="86" viewBox="0 0 86 86"><circle cx="43" cy="43" r="36" fill="none" stroke="#E1DFD6" stroke-width="9"/><circle cx="43" cy="43" r="36" fill="none" stroke="#E8A33D" stroke-width="9" stroke-linecap="round" stroke-dasharray="136 227" transform="rotate(-90 43 43)"/><circle cx="43" cy="43" r="36" fill="none" stroke="{G}" stroke-width="3" stroke-dasharray="2 224.6" stroke-dashoffset="-181" transform="rotate(-90 43 43)"/><text x="43" y="50" text-anchor="middle" font-family="Readex Pro, sans-serif" font-size="22" font-weight="700" fill="{INK}">6</text></svg>
      <div style="flex:1"><div style="font-size:22px;font-weight:700">6 من 10 · باقي ليك 2</div><div style="font-size:14px;color:{MUTE};line-height:1.6;margin-top:4px">الجزء الجاي كيتحل من 8. ماضاع ليك حتى بنزين.</div></div>
    </div>
    <div style="font-size:15px;font-weight:600;margin-top:4px">عاود هاد جوج دروس، وكتكون واجد</div>
{wc}    <button onClick="{{{{toggle}}}}" style="border:0;background:transparent;padding:6px 2px;display:flex;align-items:center;gap:10px;font-family:inherit;font-size:14px;color:{INK};text-align:right">
      <span style="{{{{box}}}}">{CHECK.format(s=14,c='#fff')}</span><span>عاودت الدروس</span><span style="font-size:12px;color:{MUTE}">(نموذج)</span>
    </button>
    <div style="margin-top:auto;display:flex;flex-direction:column;gap:6px">
      <a href="L2CheckQ.dc.html" style="{{{{retry}}}}">عاود نقطة التفتيش</a>
      <sc-if value="{{{{locked}}}}" hint-placeholder-val="{{{{ true }}}}"><div style="text-align:center;font-size:13px;color:{MUTE}">متاحة من بعد ما تعاود درس واحد</div></sc-if>
    </div>
  </div>
</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { done: false }; }
  renderVals() {
    const d = this.state.done;
    return { toggle: () => this.setState({ done: !d }), locked: !d,
      box: 'width:22px;height:22px;border-radius:7px;display:flex;align-items:center;justify-content:center;flex:none;' + (d ? 'background:#03473F' : 'background:#fff;box-shadow:inset 0 0 0 2px #C9CDC6'),
      retry: 'height:56px;border-radius:18px;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none;' + (d ? 'background:#fff;color:#03473F;box-shadow:inset 0 0 0 2px #03473F' : 'background:#E1DFD6;color:#8A8F8B;pointer-events:none') };
  }
}''')
os.chdir('/home/claude/work/canvas/project')
for k,v in F.items(): open(k,'w').write(v)
print(list(F))
