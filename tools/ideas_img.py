import sys, os
sys.path.insert(0, '/home/claude/work/gen')
from gen import HEAD, ROOT, tail
G='#03473F'; G2='#0A5A4F'; LIME='#CAED4F'; INK='#171716'; BG='#F5F4EE'; MINT='#EAF3EE'; RED='#B8321F'; RED2='#FBE4DF'; MUTE='#4F5652'
Q01='/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5'   # 800 x 370
X='<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
KF='''<style>
@keyframes pm-rise{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@keyframes pm-ping{0%{box-shadow:0 0 0 0 rgba(202,237,79,.8)}80%{box-shadow:0 0 0 16px rgba(202,237,79,0)}100%{box-shadow:0 0 0 0 rgba(202,237,79,0)}}
@media (prefers-reduced-motion: reduce){*{animation:none!important;transition:none!important}}
</style>
'''
def head(title):
    return HEAD.format(title=title).replace('</helmet>', KF + '</helmet>', 1)
QUESTION = 'شكون عندو الأسبقية عليك؟'
FB_JS = '''const FB = (pick) => pick === null ? null : pick === 'car'
  ? { text: 'صحيح: الطوموبيل البيضاء جاية من ليمنك، عندها الأسبقية.', style: 'background:#EAF3EE;color:#03473F' }
  : { text: pick === 'none' ? 'لا، كاين شي واحد: شوف ليمنك.' : 'لا، هادي ماشي على ليمنك. شوف الجهة اليمنى.', style: 'background:#FBE4DF;color:#7A1E10' };
const FBSTYLE = (f, extra) => f ? 'border-radius:14px;padding:10px 12px;font-size:14px;line-height:1.5;animation:pm-rise .3s ease both;' + f.style + ';' + (extra || '') : 'display:none';
const HOT = (sel, id, x, y, w, h) => {
  const on = sel === id, right = id === 'car';
  const ring = on ? (right ? 'border:3px solid #2FB36B;background:rgba(47,179,107,.18)' : 'border:3px solid #B8321F;background:rgba(184,50,31,.16)') : 'border:2px dashed rgba(255,255,255,.0)';
  return `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:14px;padding:0;cursor:pointer;background:none;${ring}`;
};
'''
def tagbar(label, back='L2Route.dc.html', dark=False):
    c = '#fff' if dark else INK; bg = 'rgba(255,255,255,.14)' if dark else '#fff'
    return f'''  <div style="padding:18px 20px 0;display:flex;align-items:center;gap:10px">
    <a href="{back}" aria-label="سد" style="width:40px;height:40px;border-radius:12px;background:{bg};display:flex;align-items:center;justify-content:center;flex:none">{X.format(c=c)}</a>
    <span style="flex:1;font-size:13px;color:{'#BFD8CE' if dark else MUTE}">قواعد الأسبقية · المرحلة 1 من 4</span>
    <span style="font-size:12px;font-weight:600;background:{LIME};color:{INK};border-radius:8px;padding:4px 8px">{label}</span>
  </div>
'''
F = {}

# ---------- A: Landscape focus (the whole screen turns sideways, photo fills it)
# landscape canvas 844 x 390 = exactly the photo's 800x370 ratio
F['IdeaImgLandscape.dc.html'] = head('Idea · landscape focus') + f'''<div dir="rtl" style="position:relative;width:390px;height:844px;overflow:hidden;background:#000;font-family:'Readex Pro',sans-serif">
  <div style="position:absolute;left:-227px;top:227px;width:844px;height:390px;transform:rotate(90deg);transform-origin:center">
    <img src="{Q01}" alt="ملتقى، طوموبيل بيضاء جاية من اليمين" style="position:absolute;inset:0;width:844px;height:390px;object-fit:cover">
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0) 30%,rgba(0,0,0,0) 70%,rgba(0,0,0,.45))"></div>
    <div style="position:absolute;top:14px;right:16px;left:16px;display:flex;align-items:center;gap:10px">
      <a href="L2Predict.dc.html" aria-label="رجع للعرض العادي" style="width:44px;height:44px;border-radius:14px;background:rgba(0,0,0,.45);display:flex;align-items:center;justify-content:center">{X.format(c='#fff')}</a>
      <span style="flex:1;color:#fff;font-size:20px;font-weight:600">{QUESTION}</span>
      <span style="color:{INK};background:{LIME};font-size:13px;font-weight:600;border-radius:9px;padding:6px 10px">ضغط على الصورة</span>
    </div>
    <button onClick="{{{{pickCar}}}}" aria-label="الطوموبيل البيضاء" style="{{{{hotCar}}}}"></button>
    <button onClick="{{{{pickBus}}}}" aria-label="الكار" style="{{{{hotBus}}}}"></button>
    <button onClick="{{{{pickFar}}}}" aria-label="طوموبيل بعيدة" style="{{{{hotFar}}}}"></button>
    <div style="position:absolute;bottom:14px;right:16px;left:16px;display:flex;align-items:flex-end;gap:10px">
      <div style="{{{{fbStyle}}}}">{{{{fbText}}}}</div>
      <span style="flex:1"></span>
      <button onClick="{{{{pickNone}}}}" style="height:44px;padding:0 16px;border:0;border-radius:14px;background:rgba(255,255,255,.92);font-family:inherit;font-size:15px;font-weight:600;color:{INK}">حتى واحد</button>
      <a href="L2Rule.dc.html" style="{{{{nextStyle}}}}">كمّل</a>
    </div>
  </div>
</div>
''' + tail(FB_JS + '''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { sel: null }; }
  renderVals() {
    const s = this.state.sel, f = FB(s);
    return { pickCar: () => this.setState({ sel: 'car' }), pickBus: () => this.setState({ sel: 'bus' }), pickFar: () => this.setState({ sel: 'far' }), pickNone: () => this.setState({ sel: 'none' }),
      hotCar: HOT(s, 'car', 515, 175, 325, 140), hotBus: HOT(s, 'bus', 170, 160, 80, 90), hotFar: HOT(s, 'far', 90, 190, 70, 70),
      fbText: f ? f.text : '', fbStyle: FBSTYLE(f, 'max-width:380px'),
      nextStyle: 'height:44px;padding:0 22px;border-radius:14px;background:#CAED4F;color:#171716;font-size:15px;font-weight:600;display:flex;align-items:center;text-decoration:none;' + (s === 'car' ? '' : 'opacity:.35;pointer-events:none') };
  }
}''')

# ---------- B: Pan a taller crop (swipe / arrows), mini-map shows where you are
F['IdeaImgPan.dc.html'] = head('Idea · pan the photo') + ROOT.format(bg=BG) + tagbar('فكرة B') + f'''
  <div style="padding:10px 20px 0;font-size:19px;font-weight:600">{QUESTION}</div>
  <div style="margin:10px 0 0;position:relative;height:430px;overflow:hidden;background:#222">
    <div style="{{{{imgStyle}}}}"></div>
    <sc-for list="{{{{hots}}}}" as="h" hint-placeholder-count="2"><button onClick="{{{{h.pick}}}}" aria-label="{{{{h.name}}}}" style="{{{{h.style}}}}"></button></sc-for>
    <button onClick="{{{{panL}}}}" aria-label="شوف ليسر" style="{{{{btnL}}}}"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="2.6" stroke-linecap="round"><path d="M15 6l-6 6 6 6"/></svg></button>
    <button onClick="{{{{panR}}}}" aria-label="شوف ليمن" style="{{{{btnR}}}}"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="2.6" stroke-linecap="round"><path d="M9 6l6 6-6 6"/></svg></button>
    <div style="position:absolute;left:12px;bottom:12px;width:130px;height:60px;border-radius:9px;overflow:hidden;border:2px solid #fff;background:url({Q01}) center/cover">
      <div style="{{{{miniStyle}}}}"></div>
    </div>
    <span style="position:absolute;right:12px;bottom:12px;background:rgba(0,0,0,.55);color:#fff;font-size:12px;border-radius:8px;padding:5px 8px">{{{{where}}}}</span>
  </div>
  <div style="flex:1;padding:12px 20px 24px;display:flex;flex-direction:column;gap:10px">
    <div style="{{{{fbStyle}}}}">{{{{fbText}}}}</div>
    <div style="font-size:13px;color:{MUTE};line-height:1.5">سحب الصورة ولا ضغط على الأسهم. ضغط على اللي عندو الأسبقية.</div>
    <div style="margin-top:auto;display:flex;gap:10px">
      <button onClick="{{{{pickNone}}}}" style="height:56px;padding:0 18px;border:0;border-radius:18px;background:#fff;font-family:inherit;font-size:15px;font-weight:600">حتى واحد</button>
      <a href="L2Rule.dc.html" style="{{{{nextStyle}}}}">كمّل</a>
    </div>
  </div>
</div>
''' + tail(FB_JS + '''const H = 430, S = H / 370, W = 800 * S;           // displayed image size
const OFF = [0, (W - 390) / 2, W - 390];            // 0 = left part, 2 = right part
const OBJ = [ { id: 'car', name: 'الطوموبيل البيضاء', x: 496, y: 170, w: 300, h: 125 },
              { id: 'bus', name: 'الكار', x: 160, y: 155, w: 80, h: 80 },
              { id: 'far', name: 'طوموبيل بعيدة', x: 95, y: 190, w: 64, h: 60 } ];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { pos: 2, sel: null }; }
  renderVals() {
    const p = this.state.pos, s = this.state.sel, off = OFF[p], f = FB(s);
    const hots = OBJ.map(o => ({ o, x: o.x * S - off, y: o.y * S, w: Math.max(o.w * S, 56), h: Math.max(o.h * S, 56) }))
      .filter(h => h.x + h.w > 0 && h.x < 390)
      .map(h => ({ name: h.o.name, pick: () => this.setState({ sel: h.o.id }), style: HOT(s, h.o.id, Math.round(h.x), Math.round(h.y), Math.round(h.w), Math.round(h.h)) }));
    const arrow = (side, show) => 'position:absolute;top:185px;' + side + ':10px;width:52px;height:52px;border-radius:50%;border:0;background:rgba(255,255,255,.92);display:' + (show ? 'flex' : 'none') + ';align-items:center;justify-content:center';
    return { hots, imgStyle: `position:absolute;top:0;left:${-off}px;width:${W}px;height:${H}px;background:url(/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5) 0 0/100% 100%;transition:left .35s ease`,
      panL: () => this.setState({ pos: Math.max(0, p - 1) }), panR: () => this.setState({ pos: Math.min(2, p + 1) }),
      btnL: arrow('left', p > 0), btnR: arrow('right', p < 2),
      miniStyle: `position:absolute;top:0;bottom:0;width:${Math.round(130 * 390 / W)}px;left:${Math.round(130 * off / W)}px;border:2px solid #CAED4F;background:rgba(202,237,79,.2);transition:left .35s`,
      where: ['الجهة اليسرى', 'الوسط', 'الجهة اليمنى'][p],
      pickNone: () => this.setState({ sel: 'none' }), fbText: f ? f.text : '', fbStyle: FBSTYLE(f),
      nextStyle: 'flex:1;height:56px;border-radius:18px;background:#03473F;color:#fff;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none;' + (s === 'car' ? '' : 'opacity:.35;pointer-events:none') };
  }
}''')

# ---------- C: Big numbered pins on the photo + the same numbers below (photo and answers are one)
F['IdeaImgPins.dc.html'] = head('Idea · pins on the photo') + ROOT.format(bg=BG) + tagbar('فكرة C') + f'''
  <div style="padding:10px 20px 0;font-size:19px;font-weight:600">{QUESTION}</div>
  <div style="margin:10px 0 0;position:relative;height:300px;overflow:hidden;background:#222">
    <img src="{Q01}" alt="ملتقى" style="position:absolute;top:0;left:-130px;width:649px;height:300px">
    <div style="position:absolute;inset:0;background:rgba(0,0,0,.12)"></div>
    <sc-for list="{{{{pins}}}}" as="p" hint-placeholder-count="2"><button onClick="{{{{p.pick}}}}" aria-label="{{{{p.name}}}}" style="{{{{p.style}}}}">{{{{p.n}}}}</button></sc-for>
  </div>
  <div style="flex:1;padding:12px 20px 24px;display:flex;flex-direction:column;gap:8px">
    <sc-for list="{{{{rows}}}}" as="r" hint-placeholder-count="3"><button onClick="{{{{r.pick}}}}" style="{{{{r.style}}}}"><span style="{{{{r.badge}}}}">{{{{r.n}}}}</span><span style="flex:1;text-align:right">{{{{r.label}}}}</span></button></sc-for>
    <div style="{{{{fbStyle}}}}">{{{{fbText}}}}</div>
    <a href="L2Rule.dc.html" style="{{{{nextStyle}}}}">كمّل</a>
  </div>
</div>
''' + tail(FB_JS + '''const S = 300 / 370, OFF = 130;
const P = [ { id: 'car', n: '1', name: 'الطوموبيل البيضاء', label: 'الطوموبيل البيضاء اللي على ليمنك', cx: 600, cy: 232 },
            { id: 'bus', n: '2', name: 'الكار', label: 'الكار اللي قدامك', cx: 200, cy: 196 },
            { id: 'none', n: '3', name: 'حتى واحد', label: 'حتى واحد، نقدر ندوز', cx: null } ];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { sel: null }; }
  renderVals() {
    const s = this.state.sel, f = FB(s);
    const look = (id) => s === id ? (id === 'car' ? '#2FB36B' : '#B8321F') : '#03473F';
    const pins = P.filter(p => p.cx).map(p => ({ n: p.n, name: p.name, pick: () => this.setState({ sel: p.id }),
      style: `position:absolute;left:${Math.round(p.cx * S - OFF - 28)}px;top:${Math.round(p.cy * S - 28)}px;width:56px;height:56px;border-radius:50%;border:4px solid #fff;background:${look(p.id)};color:#fff;font-family:inherit;font-size:22px;font-weight:700;box-shadow:0 4px 12px rgba(0,0,0,.35);${s === null ? 'animation:pm-ping 1.6s ease-out infinite' : ''}` }));
    const rows = P.map(p => ({ n: p.n, label: p.label, pick: () => this.setState({ sel: p.id }),
      style: 'width:100%;min-height:50px;border-radius:14px;padding:8px 12px;display:flex;align-items:center;gap:12px;font-family:inherit;font-size:15px;background:#fff;border:2px solid ' + (s === p.id ? look(p.id) : 'transparent'),
      badge: `width:30px;height:30px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;font-weight:700;color:#fff;background:${look(p.id)}` }));
    return { pins, rows, fbText: f ? f.text : '', fbStyle: FBSTYLE(f),
      nextStyle: 'margin-top:auto;height:56px;border-radius:18px;background:#03473F;color:#fff;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none;' + (s === 'car' ? '' : 'opacity:.35;pointer-events:none') };
  }
}''')

# ---------- D: Two taps: pick a zone, it zooms to fill the screen, then tap the object
F['IdeaImgZone.dc.html'] = head('Idea · zone zoom') + ROOT.format(bg=BG) + tagbar('فكرة D') + f'''
  <div style="padding:10px 20px 0;font-size:19px;font-weight:600">{QUESTION}</div>
  <div style="padding:4px 20px 0;font-size:13px;color:{MUTE}">{{{{hint}}}}</div>
  <div style="margin:10px 0 0;position:relative;height:420px;overflow:hidden;background:#222">
    <div style="{{{{imgStyle}}}}"></div>
    <sc-if value="{{{{overview}}}}" hint-placeholder-val="{{{{ true }}}}">
      <div style="position:absolute;inset:0;display:flex">
        <sc-for list="{{{{zones}}}}" as="z" hint-placeholder-count="3"><button onClick="{{{{z.pick}}}}" aria-label="{{{{z.name}}}}" style="flex:1;border:0;border-left:2px dashed rgba(255,255,255,.7);background:rgba(0,0,0,.18);color:#fff;font-family:inherit;font-size:15px;font-weight:600;display:flex;align-items:flex-end;justify-content:center;padding-bottom:16px">{{{{z.name}}}}</button></sc-for>
      </div>
    </sc-if>
    <sc-if value="{{{{zoomed}}}}" hint-placeholder-val="{{{{ false }}}}">
      <sc-for list="{{{{hots}}}}" as="h" hint-placeholder-count="1"><button onClick="{{{{h.pick}}}}" aria-label="{{{{h.name}}}}" style="{{{{h.style}}}}"></button></sc-for>
      <button onClick="{{{{back}}}}" style="position:absolute;left:12px;top:12px;height:40px;padding:0 12px;border:0;border-radius:12px;background:rgba(255,255,255,.92);font-family:inherit;font-size:13px;font-weight:600;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="6"/><path d="M8 11h6M16 16l4 4"/></svg>الصورة كاملة</button>
    </sc-if>
  </div>
  <div style="flex:1;padding:12px 20px 24px;display:flex;flex-direction:column;gap:10px">
    <div style="{{{{fbStyle}}}}">{{{{fbText}}}}</div>
    <div style="margin-top:auto;display:flex;gap:10px">
      <button onClick="{{{{pickNone}}}}" style="height:56px;padding:0 18px;border:0;border-radius:18px;background:#fff;font-family:inherit;font-size:15px;font-weight:600">حتى واحد</button>
      <a href="L2Rule.dc.html" style="{{{{nextStyle}}}}">كمّل</a>
    </div>
  </div>
</div>
''' + tail(FB_JS + '''const BOX_H = 420;
const OBJ = [ { id: 'car', name: 'الطوموبيل البيضاء', x: 496, y: 170, w: 300, h: 125 },
              { id: 'bus', name: 'الكار', x: 160, y: 155, w: 80, h: 80 },
              { id: 'far', name: 'طوموبيل بعيدة', x: 95, y: 190, w: 64, h: 60 } ];
const ZONES = ['اليمين', 'الوسط', 'اليسار'];          // RTL: first button is on the right
const ZX = { 0: 533, 1: 267, 2: 0 };                   // left edge (image px) of each third
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { zone: null, sel: null }; }
  renderVals() {
    const z = this.state.zone, s = this.state.sel, f = FB(s);
    let imgStyle, hots = [];
    if (z === null) {
      const sc = 390 / 800;
      imgStyle = `position:absolute;left:0;top:${Math.round((BOX_H - 370 * sc) / 2)}px;width:390px;height:${Math.round(370 * sc)}px;background:url(/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5) 0 0/100% 100%`;
    } else {
      const sc = 390 / 267, x0 = ZX[z], h = 370 * sc, top = Math.round((BOX_H - h) / 2);
      imgStyle = `position:absolute;left:${Math.round(-x0 * sc)}px;top:${top}px;width:${Math.round(800 * sc)}px;height:${Math.round(h)}px;background:url(/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5) 0 0/100% 100%;animation:pm-rise .3s ease`;
      hots = OBJ.map(o => ({ o, x: (o.x - x0) * sc, y: o.y * sc + top, w: o.w * sc, h: o.h * sc }))
        .filter(h => h.x + h.w > 20 && h.x < 370)
        .map(h => { const x = Math.max(0, h.x), w = Math.min(390 - x, h.w + Math.min(0, h.x)); return { name: h.o.name, pick: () => this.setState({ sel: h.o.id }),
          style: HOT(s, h.o.id, Math.round(x), Math.round(h.y), Math.max(56, Math.round(w)), Math.max(56, Math.round(h.h))) }; });
    }
    return { imgStyle, hots, overview: z === null, zoomed: z !== null,
      hint: z === null ? 'خطوة 1: ختار الجهة اللي فيها الجواب، وغادي تكبر.' : 'خطوة 2: ضغط على اللي عندو الأسبقية.',
      zones: ZONES.map((n, i) => ({ name: n, pick: () => this.setState({ zone: i }) })),
      back: () => this.setState({ zone: null }), pickNone: () => this.setState({ sel: 'none' }),
      fbText: f ? f.text : '', fbStyle: FBSTYLE(f),
      nextStyle: 'flex:1;height:56px;border-radius:18px;background:#03473F;color:#fff;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none;' + (s === 'car' ? '' : 'opacity:.35;pointer-events:none') };
  }
}''')

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/work/fix'
    for k, v in F.items(): open(os.path.join(out, k), 'w').write(v)
    print(list(F))
