import sys, os
sys.path.insert(0, '/home/claude/work/gen')
from gen import HEAD, ROOT, tail
G='#03473F'; G2='#0A5A4F'; LIME='#CAED4F'; INK='#171716'; BG='#F5F4EE'; MINT='#EAF3EE'; RED='#B8321F'; RED2='#FBE4DF'; MUTE='#4F5652'
Q01='/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5'   # 800 x 370  ->  844 x 390 in landscape
X='<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
AUDIO_ICON='<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16 9a4 4 0 0 1 0 6M19 6a8 8 0 0 1 0 12"/></svg>'
KF='''<style>
@keyframes pm-rise{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@keyframes pm-slide{from{opacity:0;transform:translateX(-30px)}to{opacity:1;transform:none}}
@keyframes pm-ping{0%{box-shadow:0 0 0 0 rgba(202,237,79,.9)}80%{box-shadow:0 0 0 22px rgba(202,237,79,0)}100%{box-shadow:0 0 0 0 rgba(202,237,79,0)}}
@keyframes pm-turn{0%,15%{transform:rotate(0)}45%,70%{transform:rotate(-90deg)}100%{transform:rotate(0)}}
@keyframes pm-dash{to{stroke-dashoffset:-30}}
@media (prefers-reduced-motion: reduce){*{animation:none!important;transition:none!important}}
</style>
'''
def head(title): return HEAD.format(title=title).replace('</helmet>', KF + '</helmet>', 1)
QUESTION='شكون عندو الأسبقية عليك؟'
LS_ROOT='<div dir="rtl" style="position:relative;width:844px;height:390px;overflow:hidden;background:#000;font-family:\'Readex Pro\',sans-serif;color:#fff">'
F = {}

# ---------- A1 · portrait: invite to turn the phone
phone_icon = '''<svg aria-hidden="true" width="74" height="74" viewBox="0 0 74 74" style="animation:pm-turn 3s ease-in-out infinite;transform-origin:37px 37px"><rect x="24" y="8" width="26" height="58" rx="6" fill="none" stroke="#CAED4F" stroke-width="4"/><rect x="33" y="58" width="8" height="3" rx="1.5" fill="#CAED4F"/></svg>'''
F['IdeaLsEnter.dc.html'] = head('Idea A v2 · A1 enter') + ROOT.format(bg=BG) + f'''
  <div style="padding:18px 20px 0;display:flex;align-items:center;gap:10px">
    <a href="L2Route.dc.html" aria-label="سد" style="width:40px;height:40px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center;flex:none">{X.format(c=INK)}</a>
    <span style="flex:1;font-size:13px;color:{MUTE}">قواعد الأسبقية · المرحلة 1 من 4</span>
    <span style="font-size:12px;font-weight:600;background:{LIME};color:{INK};border-radius:8px;padding:4px 8px">فكرة A v2</span>
  </div>
  <div style="padding:12px 20px 0;font-size:21px;font-weight:600;line-height:1.45">{QUESTION}</div>
  <div style="padding:4px 20px 0;font-size:13px;color:{MUTE}">الجواب كاين فالصورة: ضغط على اللي عندو الأسبقية.</div>
  <a href="IdeaLsView.dc.html" aria-label="فتح الصورة فالشاشة كاملة" style="margin:14px 20px 0;position:relative;display:block;height:170px;border-radius:20px;overflow:hidden;text-decoration:none">
    <img src="{Q01}" alt="ملتقى" style="width:100%;height:100%;object-fit:cover;display:block">
    <span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 40%,rgba(0,0,0,.55))"></span>
    <span style="position:absolute;left:12px;bottom:12px;display:flex;align-items:center;gap:6px;background:{LIME};color:{INK};font-size:14px;font-weight:600;border-radius:12px;padding:8px 12px"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"><path d="M4 9V4h5M20 15v5h-5M15 4h5v5M9 20H4v-5"/></svg>شاشة كاملة</span>
  </a>
  <div style="margin:14px 20px 0;background:{G};color:#fff;border-radius:22px;padding:18px;display:flex;align-items:center;gap:16px">
    {phone_icon}
    <div style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="font-size:18px;font-weight:600">دوّر التيليفون</span><span style="font-size:14px;line-height:1.6;color:#D3E4DB">الصورة كتكبر وكتعمّر الشاشة. ملي تدوّرو كيتحل وحدو.</span></div>
  </div>
  <div style="flex:1"></div>
  <div style="padding:0 20px 24px;display:flex;flex-direction:column;gap:10px">
    <a href="IdeaLsView.dc.html" style="height:58px;border-radius:18px;background:{G};color:#fff;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">حل الصورة كبيرة</a>
    <a href="L2Predict.dc.html" style="text-align:center;font-size:14px;color:{MUTE};text-decoration:none;padding:4px">ماقدرتش ندوّر؟ جاوب بالأزرار</a>
  </div>
</div>
''' + tail()

# ---------- A2 · landscape: tap anywhere, snaps to nearest object, confirm, result
OBJ_JS = '''const OBJ = [
  { id: 'car',  name: 'الطوموبيل البيضاء', cx: 679, cy: 244, box: [515, 176, 325, 136], right: true },
  { id: 'bus',  name: 'الكار', cx: 211, cy: 205, box: [170, 160, 82, 90] },
  { id: 'far',  name: 'طوموبيل بعيدة', cx: 126, cy: 224, box: [100, 200, 56, 50] },
  { id: 'sign', name: 'علامة قف', cx: 785, cy: 154, box: [762, 120, 48, 70] } ];
const COLS = 12, ROWS = 5, CW = 844 / COLS, CH = 390 / ROWS;
const near = (x, y) => { let best = null, d = 1e9; OBJ.forEach(o => { const dd = Math.hypot(o.cx - x, o.cy - y); if (dd < d) { d = dd; best = o; } }); return d < 130 ? best : null; };
const outline = (o, col, dash) => `position:absolute;left:${o.box[0]}px;top:${o.box[1]}px;width:${o.box[2]}px;height:${o.box[3]}px;border-radius:16px;border:3px ${dash ? 'dashed' : 'solid'} ${col};pointer-events:none;animation:pm-rise .25s ease both`;
'''
F['IdeaLsView.dc.html'] = head('Idea A v2 · A2 landscape tap') + LS_ROOT + f'''
  <img src="{Q01}" alt="ملتقى، طوموبيل بيضاء جاية من اليمين، كار قدام" style="position:absolute;inset:0;width:844px;height:390px;object-fit:cover">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,0) 26%,rgba(0,0,0,0) 74%,rgba(0,0,0,.55))"></div>
  <sc-for list="{{{{cells}}}}" as="c" hint-placeholder-count="60"><button onClick="{{{{c.tap}}}}" aria-label="ضغط هنا" style="{{{{c.style}}}}"></button></sc-for>
  <sc-if value="{{{{hasMark}}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{{{{markStyle}}}}"></span></sc-if>
  <sc-if value="{{{{hasOutline}}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{{{{outlineStyle}}}}"></span></sc-if>
  <sc-if value="{{{{showRight}}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{{{{rightStyle}}}}"></span></sc-if>
  <div style="position:absolute;top:12px;right:44px;left:44px;display:flex;align-items:center;gap:10px;z-index:5">
    <a href="IdeaLsEnter.dc.html" aria-label="رجع للعرض العادي" style="width:44px;height:44px;border-radius:14px;background:rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center;flex:none">{X.format(c='#fff')}</a>
    <span style="flex:1;font-size:19px;font-weight:600;text-shadow:0 1px 4px rgba(0,0,0,.6)">{QUESTION}</span>
    <button onClick="{{{{toggleAudio}}}}" aria-label="سمع السؤال" style="{{{{audioBtn}}}}">{AUDIO_ICON.format(c='#fff')}</button>
    <span style="font-size:12px;font-weight:600;color:{INK};background:{LIME};border-radius:9px;padding:6px 10px">{{{{chip}}}}</span>
  </div>
  <sc-if value="{{{{confirming}}}}" hint-placeholder-val="{{{{ false }}}}">
    <div style="{{{{confirmStyle}}}}">
      <span style="font-size:15px;font-weight:600;color:{INK}">{{{{confirmText}}}}</span>
      <button onClick="{{{{confirm}}}}" style="height:44px;padding:0 16px;border:0;border-radius:12px;background:{G};color:#fff;font-family:inherit;font-size:15px;font-weight:600">تأكيد</button>
      <button onClick="{{{{cancel}}}}" style="height:44px;padding:0 12px;border:0;border-radius:12px;background:#E1DFD6;color:{INK};font-family:inherit;font-size:14px">بدّل</button>
    </div>
  </sc-if>
  <sc-if value="{{{{nothing}}}}" hint-placeholder-val="{{{{ false }}}}">
    <div style="position:absolute;left:50%;bottom:20px;transform:translateX(-50%);background:rgba(0,0,0,.72);color:#fff;font-size:14px;border-radius:12px;padding:10px 14px;z-index:6;animation:pm-rise .25s ease both">ماكاين والو هنا. ضغط على شي طوموبيل ولا علامة.</div>
  </sc-if>
  <sc-if value="{{{{done}}}}" hint-placeholder-val="{{{{ false }}}}">
    <div style="position:absolute;top:70px;bottom:16px;left:44px;width:300px;background:#fff;color:{INK};border-radius:20px;padding:16px;display:flex;flex-direction:column;gap:10px;z-index:6;animation:pm-slide .35s ease both">
      <span style="{{{{verdictStyle}}}}">{{{{verdict}}}}</span>
      <span style="font-size:15px;line-height:1.6">{{{{explain}}}}</span>
      <div style="margin-top:auto;display:flex;gap:8px">
        <a href="IdeaLsReview.dc.html" style="flex:1;height:46px;border-radius:14px;background:{G};color:#fff;font-size:15px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">علاش؟</a>
        <button onClick="{{{{retry}}}}" style="height:46px;padding:0 14px;border:0;border-radius:14px;background:#E1DFD6;font-family:inherit;font-size:14px">عاود</button>
      </div>
    </div>
  </sc-if>
  <sc-if value="{{{{idle}}}}" hint-placeholder-val="{{{{ true }}}}">
    <div style="position:absolute;bottom:14px;right:44px;left:44px;display:flex;align-items:center;gap:10px;z-index:5">
      <span style="font-size:13px;color:#fff;text-shadow:0 1px 4px rgba(0,0,0,.6);display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{LIME}" stroke-width="2.2" stroke-linecap="round"><path d="M8 13V5a2 2 0 0 1 4 0v6M12 11V4a2 2 0 0 1 4 0v8M16 9a2 2 0 0 1 4 0v5a7 7 0 0 1-7 7h-1a7 7 0 0 1-6-3l-3-5a2 2 0 0 1 3-2l2 2"/></svg>ضغط فين ما بغيتي، كنقربو للحاجة القريبة</span>
      <span style="flex:1"></span>
      <button onClick="{{{{pickNone}}}}" style="height:44px;padding:0 16px;border:0;border-radius:14px;background:rgba(255,255,255,.92);font-family:inherit;font-size:15px;font-weight:600;color:{INK}">حتى واحد</button>
    </div>
  </sc-if>
</div>
''' + tail(OBJ_JS + '''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { tap: null, obj: null, step: 'idle', playing: false }; }
  renderVals() {
    const st = this.state, o = st.obj ? OBJ.find(x => x.id === st.obj) : null, car = OBJ[0];
    const cells = [];
    for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
      const x = c * CW + CW / 2, y = r * CH + CH / 2;
      cells.push({ tap: () => { if (st.step === 'done') return; const n = near(x, y); this.setState({ tap: [x, y], obj: n ? n.id : null, step: n ? 'confirm' : 'nothing' }); },
        style: `position:absolute;left:${c * CW}px;top:${r * CH}px;width:${CW}px;height:${CH}px;border:0;padding:0;background:transparent;z-index:2;cursor:crosshair` });
    }
    const right = st.obj === 'car', none = st.obj === 'none', done = st.step === 'done';
    const col = done ? (right ? '#2FB36B' : '#B8321F') : '#CAED4F';
    const px = o ? o.cx : st.tap ? st.tap[0] : 0, py = o ? o.cy : st.tap ? st.tap[1] : 0;
    const cbLeft = Math.min(Math.max(px - 170, 44), 844 - 44 - 340), cbTop = py > 230 ? py - 130 : py + 60;
    return { cells, chip: done ? (right ? 'صحيح' : 'غلط') : st.step === 'confirm' ? 'تأكد' : 'ضغط على الصورة',
      hasMark: !!st.tap && !none, markStyle: `position:absolute;left:${px - 22}px;top:${py - 22}px;width:44px;height:44px;border-radius:50%;border:4px solid ${col};background:rgba(255,255,255,.15);z-index:3;pointer-events:none;${done ? '' : 'animation:pm-ping 1.4s ease-out infinite'}`,
      hasOutline: !!o, outlineStyle: o ? outline(o, col, !done) + ';z-index:3' : '',
      showRight: done && !right, rightStyle: outline(car, '#2FB36B', false) + ';z-index:3',
      confirming: st.step === 'confirm', confirmText: o ? 'هادي؟ ' + o.name : '',
      confirmStyle: `position:absolute;left:${cbLeft}px;top:${cbTop}px;width:340px;box-sizing:border-box;background:#fff;border-radius:16px;padding:10px 10px 10px 14px;display:flex;align-items:center;gap:8px;z-index:6;box-shadow:0 8px 24px rgba(0,0,0,.35);animation:pm-rise .2s ease both`,
      confirm: () => this.setState({ step: 'done' }), cancel: () => this.setState({ tap: null, obj: null, step: 'idle' }),
      nothing: st.step === 'nothing', idle: st.step === 'idle' || st.step === 'nothing',
      pickNone: () => this.setState({ tap: null, obj: 'none', step: 'done' }),
      done, verdict: right ? 'صحيح!' : 'ماشي هادي',
      verdictStyle: 'align-self:flex-start;font-size:15px;font-weight:700;border-radius:10px;padding:5px 12px;' + (right ? 'background:#EAF3EE;color:#03473F' : 'background:#FBE4DF;color:#B8321F'),
      explain: right ? 'الطوموبيل البيضاء جاية من ليمنك فملتقى بلا إشارات، إذن عندها الأسبقية. كتوقف وكتخليها تدوز.' : 'اللي عندو الأسبقية هي الطوموبيل البيضاء (بالأخضر): جاية من ليمنك. الكار قدامك ماكيقطعش طريقك.',
      retry: () => this.setState({ tap: null, obj: null, step: 'idle' }),
      toggleAudio: () => this.setState({ playing: !st.playing }),
      audioBtn: 'width:44px;height:44px;border-radius:14px;border:0;display:flex;align-items:center;justify-content:center;flex:none;' + (st.playing ? 'background:#03473F' : 'background:rgba(0,0,0,.5)') };
  }
}''')

# ---------- A3 · landscape review: the answer explained on the photo itself
F['IdeaLsReview.dc.html'] = head('Idea A v2 · A3 landscape review') + LS_ROOT + f'''
  <img src="{Q01}" alt="ملتقى" style="position:absolute;inset:0;width:844px;height:390px;object-fit:cover">
  <div style="position:absolute;inset:0;background:rgba(0,0,0,.35)"></div>
  <svg aria-hidden="true" width="844" height="390" viewBox="0 0 844 390" style="position:absolute;inset:0">
    <defs><marker id="ah" orient="auto" markerWidth="8" markerHeight="8" refX="4" refY="4"><path d="M0 0L8 4L0 8z" fill="#CAED4F"/></marker>
          <marker id="ahw" orient="auto" markerWidth="8" markerHeight="8" refX="4" refY="4"><path d="M0 0L8 4L0 8z" fill="#fff"/></marker></defs>
    <sc-if value="{{{{showPaths}}}}" hint-placeholder-val="{{{{ true }}}}">
      <path d="M680 250 C 600 250, 520 250, 440 246" fill="none" stroke="#CAED4F" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 10" marker-end="url(#ah)" style="animation:pm-dash 1s linear infinite"/>
      <path d="M422 385 L 422 270" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-dasharray="14 10" marker-end="url(#ahw)" style="animation:pm-dash 1s linear infinite"/>
    </sc-if>
  </svg>
  <span style="position:absolute;left:515px;top:176px;width:325px;height:136px;border-radius:16px;border:3px solid #2FB36B;box-shadow:0 0 0 999px rgba(0,0,0,.25)"></span>
  <span style="position:absolute;left:560px;top:140px;background:#2FB36B;color:#fff;font-size:13px;font-weight:700;border-radius:9px;padding:5px 10px">1 · عندها الأسبقية</span>
  <span style="position:absolute;left:380px;top:330px;background:#fff;color:{INK};font-size:13px;font-weight:700;border-radius:9px;padding:5px 10px">2 · نتا كتسنى</span>
  <div style="position:absolute;top:12px;right:44px;left:44px;display:flex;align-items:center;gap:10px">
    <a href="IdeaLsView.dc.html" aria-label="رجع" style="width:44px;height:44px;border-radius:14px;background:rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center;flex:none">{X.format(c='#fff')}</a>
    <span style="flex:1;font-size:18px;font-weight:600">علاش هادي؟</span>
    <button onClick="{{{{togglePaths}}}}" style="height:40px;padding:0 12px;border:0;border-radius:12px;background:rgba(0,0,0,.5);color:#fff;font-family:inherit;font-size:13px;font-weight:600">{{{{pathsLabel}}}}</button>
  </div>
  <div style="position:absolute;top:70px;bottom:16px;left:44px;width:290px;background:#fff;color:{INK};border-radius:20px;padding:16px;display:flex;flex-direction:column;gap:10px;animation:pm-slide .35s ease both">
    <span style="font-size:13px;font-weight:600;color:{G}">القاعدة</span>
    <span style="font-size:17px;font-weight:700;line-height:1.5">ملتقى بلا إشارات: اللي جاي من ليمنك يدوز اللول.</span>
    <span style="font-size:14px;line-height:1.6;color:#33403A">الأخضر: الطوموبيل جاية من ليمنك. الأبيض: الطريق ديالك. كتوقف حتى تدوز.</span>
    <div style="margin-top:auto;display:flex;gap:8px">
      <a href="L2Rule.dc.html" style="flex:1;height:46px;border-radius:14px;background:{G};color:#fff;font-size:15px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">كمّل</a>
      <button onClick="{{{{toggleAudio}}}}" aria-label="سمع الشرح" style="{{{{audioBtn}}}}">{AUDIO_ICON.format(c=G)}</button>
    </div>
  </div>
</div>
''' + tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { paths: true, playing: false }; }
  renderVals() {
    const s = this.state;
    return { showPaths: s.paths, togglePaths: () => this.setState({ paths: !s.paths }), pathsLabel: s.paths ? 'خبّي الأسهم' : 'وريني الحركة',
      toggleAudio: () => this.setState({ playing: !s.playing }),
      audioBtn: 'width:46px;height:46px;border-radius:14px;border:0;display:flex;align-items:center;justify-content:center;' + (s.playing ? 'background:#CAED4F' : 'background:#EAF3EE') };
  }
}''')

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/work/ideas'
    for k, v in F.items():
        if 'IdeaLsView' in k or 'IdeaLsReview' in k:
            v = v.replace('"$preview":{"width":390,"height":844}', '"$preview":{"width":844,"height":390}')
        open(os.path.join(out, k), 'w').write(v)
    print(list(F))
