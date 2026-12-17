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

# ===== builder D: S67 fact apply, S68 exit sheet =====
# ---------------- S67 Fact apply (sort offences into buckets)
F['L2FactApply.dc.html']=HEAD.format(title='Learning v2 · 3 Apply (facts)')+ROOT.format(bg=BG)+shell_top(2,'المخالفات والعقوبات')+f'''
  <div style="padding:12px 20px 0;display:flex;align-items:flex-start;gap:10px"><p style="margin:0;flex:1;font-size:18px;font-weight:600;line-height:1.5">حط كل مخالفة فالبلاصة ديالها</p>{AUDIO}</div>
  <div style="padding:4px 20px 0;font-size:13px;color:{MUTE}">{{{{instr}}}}</div>
  <div style="padding:10px 20px 0;display:flex;flex-wrap:wrap;gap:8px;min-height:44px">
    <sc-for list="{{{{pool}}}}" as="c" hint-placeholder-count="4">
      <button onClick="{{{{c.pick}}}}" style="{{{{c.style}}}}">{{{{c.label}}}}</button>
    </sc-for>
  </div>
  <div style="padding:10px 20px 0;display:flex;flex-direction:column;gap:8px">
    <button onClick="{{{{drop0}}}}" aria-label="{{{{bname0}}}}" style="{{{{bstyle0}}}}">
      <span style="display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600"><span style="{{{{bdot0}}}}"></span>{{{{bname0}}}}<span style="margin-right:auto;font-size:12px;font-weight:400;color:{MUTE}">{{{{bcount0}}}}</span></span>
      <span style="display:flex;flex-wrap:wrap;gap:6px">
        <sc-for list="{{{{items0}}}}" as="it" hint-placeholder-count="1"><span style="{{{{it.style}}}}">{{{{it.label}}}}</span></sc-for>
      </span>
    </button>
    <button onClick="{{{{drop1}}}}" aria-label="{{{{bname1}}}}" style="{{{{bstyle1}}}}">
      <span style="display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600"><span style="{{{{bdot1}}}}"></span>{{{{bname1}}}}<span style="margin-right:auto;font-size:12px;font-weight:400;color:{MUTE}">{{{{bcount1}}}}</span></span>
      <span style="display:flex;flex-wrap:wrap;gap:6px">
        <sc-for list="{{{{items1}}}}" as="it" hint-placeholder-count="1"><span style="{{{{it.style}}}}">{{{{it.label}}}}</span></sc-for>
      </span>
    </button>
    <button onClick="{{{{drop2}}}}" aria-label="{{{{bname2}}}}" style="{{{{bstyle2}}}}">
      <span style="display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600"><span style="{{{{bdot2}}}}"></span>{{{{bname2}}}}<span style="margin-right:auto;font-size:12px;font-weight:400;color:{MUTE}">{{{{bcount2}}}}</span></span>
      <span style="display:flex;flex-wrap:wrap;gap:6px">
        <sc-for list="{{{{items2}}}}" as="it" hint-placeholder-count="1"><span style="{{{{it.style}}}}">{{{{it.label}}}}</span></sc-for>
      </span>
    </button>
  </div>
  <div style="flex:1;padding:10px 20px 24px;display:flex;flex-direction:column;gap:10px">
    <div style="{{{{fbStyle}}}}">{{{{fb}}}}</div>
    <div style="font-size:11px;color:#8A8F8B">المحتوى من دروس نارسا</div>
    <div style="margin-top:auto;display:flex;gap:8px">
      <sc-if value="{{{{canReveal}}}}" hint-placeholder-val="{{{{ false }}}}"><button onClick="{{{{reveal}}}}" style="height:58px;padding:0 12px;flex:none;border-radius:18px;border:0;background:#fff;font-family:inherit;font-size:13px;font-weight:600;color:{G}">وريني الجواب</button></sc-if>
      <button onClick="{{{{reset}}}}" aria-label="عاود" style="width:58px;height:58px;flex:none;border-radius:18px;border:0;background:#fff;display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v5h5"/></svg></button>
      <sc-if value="{{{{showCheck}}}}" hint-placeholder-val="{{{{ true }}}}"><button onClick="{{{{check}}}}" style="{{{{checkBtn}}}}">تحقق</button></sc-if>
      <sc-if value="{{{{showNext}}}}" hint-placeholder-val="{{{{ false }}}}"><a href="L2Why.dc.html" style="{{{{nextBtn}}}}">كمّل</a></sc-if>
    </div>
  </div>
</div>
'''+tail(OPT_JS+'''const ITEMS = [
  { id: 'belt', label: 'عدم وضع حزام السلامة' },
  { id: 'phone', label: 'استعمال الهاتف أثناء السياقة' },
  { id: 'red', label: 'عدم احترام الضوء الأحمر' },
  { id: 'speed', label: 'تجاوز السرعة بأكثر من 50' }
];
const BUCKETS = [
  { id: 'light', name: 'خفيفة', color: '#2FB36B' },
  { id: 'mid', name: 'متوسطة', color: '#FFC531' },
  { id: 'heavy', name: 'خطيرة', color: '#E04B3A' }
];
// TODO: verify against NARSA lesson (المخالفات والعقوبات) – placeholder mapping, not checked
const ANSWER = { belt: 'light', phone: 'mid', red: 'heavy', speed: 'heavy' };
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { sel: null, place: {}, checked: false, wrongs: 0, shown: false }; }
  renderVals() {
    const st = this.state, place = st.place, all = ITEMS.every(i => place[i.id]);
    const ok = st.checked && ITEMS.every(i => place[i.id] === ANSWER[i.id]);
    const chip = (on) => 'border:0;border-radius:12px;padding:9px 12px;font-family:inherit;font-size:13px;text-align:right;' + (on ? 'background:#03473F;color:#fff;box-shadow:0 0 0 3px #CAED4F' : 'background:#fff;color:#171716;box-shadow:0 1px 0 rgba(0,0,0,.08)');
    const pool = ITEMS.filter(i => !place[i.id]).map(i => ({ label: i.label, style: chip(st.sel === i.id),
      pick: () => { if (!st.checked && !st.shown) this.setState({ sel: st.sel === i.id ? null : i.id }); } }));
    const buckets = BUCKETS.map(b => {
      const items = ITEMS.filter(i => place[i.id] === b.id).map(i => {
        const verdict = st.checked || st.shown ? (place[i.id] === ANSWER[i.id] ? 'ok' : 'bad') : null;
        return { label: i.label, style: 'border-radius:9px;padding:5px 9px;font-size:12px;' + (verdict === 'ok' ? 'background:#EAF3EE;color:#03473F;box-shadow:inset 0 0 0 2px #2FB36B' : verdict === 'bad' ? 'background:#FBE4DF;color:#7A1E10;box-shadow:inset 0 0 0 2px #B8321F' : 'background:#F5F4EE;color:#171716') };
      });
      return { name: b.name, items, count: items.length ? items.length + ' من 4' : 'فارغة',
        dot: 'width:10px;height:10px;border-radius:50%;background:' + b.color,
        style: 'width:100%;min-height:64px;box-sizing:border-box;border-radius:16px;padding:10px 12px;font-family:inherit;text-align:right;display:flex;flex-direction:column;gap:8px;background:#fff;' + (st.sel ? 'border:2px dashed #03473F' : 'border:2px solid transparent'),
        drop: () => { if (st.sel && !st.checked && !st.shown) this.setState({ place: { ...place, [st.sel]: b.id }, sel: null }); } };
    });
    const instr = st.shown ? 'هادا هو الترتيب الصحيح.' : st.sel ? 'دابا ضغط على الخانة المناسبة.' : all ? 'ضغط "تحقق".' : 'ختار مخالفة، من بعد ضغط على الخانة ديالها.';
    let fb = 'كاين ' + Object.keys(place).length + ' من 4 فبلاصتهم.', fbOk = null;
    if (st.shown) { fb = 'شوف الجواب. هاد القاعدة غادي ترجع ليك فالمراجعة.'; fbOk = false; }
    else if (st.checked) { fb = ok ? 'برافو! كلشي فبلاصتو.' : 'شي حاجة ماشي فبلاصتها. عاود ' + (st.wrongs >= 2 ? 'ولا شوف الجواب.' : '.'); fbOk = ok; }
    const done = ok || st.shown;
    const flat = {};
    buckets.forEach((b, i) => { flat['drop' + i] = b.drop; flat['bname' + i] = b.name; flat['bstyle' + i] = b.style; flat['bdot' + i] = b.dot; flat['bcount' + i] = b.count; flat['items' + i] = b.items; });
    return { ...AUD(this), ...flat, pool, instr, fb,
      fbStyle: 'border-radius:16px;padding:12px 14px;font-size:14px;line-height:1.6;' + (fbOk === true ? 'background:#EAF3EE;color:#03473F' : fbOk === false ? 'background:#FBE4DF;color:#7A1E10' : 'background:#fff;color:#33403A'),
      showCheck: !done, showNext: done, canReveal: !done && st.wrongs >= 2,
      check: () => { if (!all) return; const good = ITEMS.every(i => place[i.id] === ANSWER[i.id]); this.setState({ checked: true, wrongs: good ? st.wrongs : st.wrongs + 1 }); },
      reveal: () => this.setState({ place: { ...ANSWER }, shown: true, checked: false, sel: null }),
      reset: () => this.setState({ sel: null, place: {}, checked: false, shown: false }),
      checkBtn: BTN(all && !st.checked).replace('width:100%', 'flex:1'),
      nextBtn: BTN(true).replace('width:100%', 'flex:1') };
  }
}''')
# ---------------- S68 Exit sheet
bg_card=lambda h: f'<div style="margin:0 20px;height:{h}px;border-radius:22px;background:#E7E5DC"></div>'
F['L2Exit.dc.html']=HEAD.format(title='Learning v2 · Leave lesson')+'<div dir="rtl" style="position:relative;width:390px;height:844px;box-sizing:border-box;background:'+BG+';font-family:\'Readex Pro\',sans-serif;color:#171716;display:flex;flex-direction:column;overflow:hidden">'+shell_top(2)+f'''
  <div style="padding:12px 20px 8px;font-size:18px;font-weight:600">رتّب شكون يدوز</div>
  {bg_card(300)}
  <div style="margin:10px 20px 0;height:48px;border-radius:16px;background:#fff"></div>
  <a href="L2Order.dc.html" aria-label="رجع للدرس" style="position:absolute;inset:0;background:rgba(23,23,22,.55)"></a>
  <div role="dialog" aria-label="واش بغيتي تخرج؟" style="position:absolute;left:0;right:0;bottom:0;background:#fff;border-radius:28px 28px 0 0;padding:12px 20px 28px;display:flex;flex-direction:column;gap:14px">
    <span style="align-self:center;width:44px;height:5px;border-radius:3px;background:#D9D7CE"></span>
    <div style="font-size:22px;font-weight:600">واش بغيتي تخرج؟</div>
    <div style="display:flex;flex-direction:column;gap:8px">
      <div style="font-size:15px">التقدم ديالك تحفظ: كمّلتي 2 من 4 مراحل</div>
      <div style="display:flex;gap:4px" aria-hidden="true"><span style="flex:1;height:8px;border-radius:4px;background:{G}"></span><span style="flex:1;height:8px;border-radius:4px;background:{G}"></span><span style="flex:1;height:8px;border-radius:4px;background:#E1DFD6"></span><span style="flex:1;height:8px;border-radius:4px;background:#E1DFD6"></span></div>
    </div>
    <div style="background:{MINT};color:{G};border-radius:14px;padding:10px 12px;font-size:14px;display:flex;gap:8px;align-items:center">{CHECK.format(s=18,c=G)}غادي تلقاه فطريق التعلم: كمّل من المرحلة 3</div>
    <a href="L2Order.dc.html" style="height:58px;border-radius:18px;background:{G};color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">كمّل الدرس</a>
    <a href="L2Route.dc.html" style="height:50px;border-radius:16px;background:#fff;border:2px solid #E1DFD6;color:{INK};font-size:16px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">خرج</a>
  </div>
</div>
'''+tail()
os.chdir('/home/claude/work/canvas/project')
for k,v in F.items(): open(k,'w').write(v)
print(list(F))
