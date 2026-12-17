import sys,os; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
F={}
# ---------- S38 Badges
F['Badges.dc.html']=HEAD.format(title='Badges')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 10px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='Account.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">الشارات</div><div style="font-size:13px;color:#4F5652">5 من 12</div></div>
  </div>
  <div style="padding:0 20px 10px"><div style="height:8px;border-radius:4px;background:#E1DFD6"><div style="width:42%;height:8px;border-radius:4px;background:#03473F"></div></div></div>
  <div style="flex:1;padding:6px 20px 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;align-content:start;overflow:hidden">
    <sc-for list="{{{{badges}}}}" as="b" hint-placeholder-count="12">
      <button onClick="{{{{b.pick}}}}" aria-label="{{{{b.name}}}}" style="{{{{b.cell}}}}">
        <span style="position:relative;width:58px;height:62px;display:block">
          <svg aria-hidden="true" width="58" height="62" viewBox="0 0 58 62"><path d="M29 2l25 10v19c0 16-11 26-25 29C15 57 4 47 4 31V12z" fill="{{{{b.outer}}}}"/><path d="M29 10l18 7v14c0 11-8 19-18 21-10-2-18-10-18-21V17z" fill="{{{{b.inner}}}}"/><path d="{{{{b.glyph}}}}" fill="none" stroke="{{{{b.ink}}}}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
          <sc-if value="{{{{b.locked}}}}" hint-placeholder-val="{{{{ false }}}}">
            <span style="position:absolute;left:-4px;bottom:-2px;width:22px;height:22px;border-radius:50%;background:#fff;border:1.5px solid #C9CDC6;display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="#6E7470"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="#6E7470" stroke-width="2.6"/></svg></span>
          </sc-if>
        </span>
        <span style="font-size:12px;font-weight:600;line-height:1.3;text-align:center">{{{{b.name}}}}</span>
        <span style="font-size:11px;color:#4F5652;line-height:1.3;text-align:center">{{{{b.sub}}}}</span>
      </button>
    </sc-for>
  </div>
  <div style="padding:10px 20px 28px">
    <div style="{{{{detailStyle}}}}">
      <div style="font-size:12px;color:{{{{detailMuted}}}}">{{{{detailState}}}}</div>
      <div style="font-size:18px;font-weight:600">{{{{detailName}}}}</div>
      <div style="font-size:14px;line-height:1.6">{{{{detailHow}}}}</div>
    </div>
  </div>
</div>
'''+tail('''const G = {
  bite: 'M22 36l5 5 10-12',
  fire: 'M29 20c2 5 7 7 7 13a7 7 0 0 1-14 0c0-3 2-5 3-6 1 2 2 3 3 3 0-4 0-7 1-10z',
  book: 'M19 24h9v16h-9zM30 24h9v16h-9z',
  cards: 'M21 26h16v14H21zM24 22h16',
  trophy: 'M22 22h14v6a7 7 0 0 1-14 0zM29 35v5M24 41h10',
  star: 'M29 21l3 6 6 1-4 4 1 6-6-3-6 3 1-6-4-4 6-1z',
  road: 'M25 42l3-20M33 42l-3-20',
  light: 'M25 21h8v20h-8zM29 26v.5M29 31v.5M29 36v.5',
  car: 'M20 34h18v-4l-3-6H23l-3 6zM23 37v1M35 37v1',
  moon: 'M34 23a9 9 0 1 0 2 12 7 7 0 0 1-2-12z',
  bolt: 'M31 20l-8 12h6l-2 10 8-13h-6z',
  shield: 'M29 22l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9v-6z'
};
const B = [
  ['أول طرف', 'bite', true, 'ربحتيها', 'كمّل أول طرف ديال دقيقتين.'],
  ['7 أيام متتابعة', 'fire', true, 'ربحتيها', 'دير طرف واحد كل نهار لمدة 7 أيام.'],
  ['كمّلتي المبادئ', 'book', true, 'ربحتيها', 'كمّل الدروس الستة ديال المبادئ الأولية.'],
  ['10 مراجعات', 'cards', true, 'ربحتيها', 'دير المراجعة السريعة 10 ديال المرات.'],
  ['امتحان ناجح', 'trophy', true, 'ربحتيها', 'جيب 32 من 40 ولا كثر فامتحان تجريبي.'],
  ['30 يوم', 'fire', false, '7 من 30', 'حافظ على السلسلة 30 يوم بلا ما تطيح.'],
  ['ملك الطريق', 'light', false, 'كمّل قواعد السير', 'كمّل الدروس 16 ديال قواعد السير.'],
  ['امتحان كامل', 'star', false, '40 من 40', 'جاوب صحيح على 40 سؤال فامتحان وحد.'],
  ['خبير الطريق', 'road', false, '5 من 16', 'كمّل جميع الدروس ديال الطريق.'],
  ['ميكانيسيان', 'car', false, '1 من 6', 'كمّل الدروس ديال المركبة.'],
  ['السياقة بالليل', 'moon', false, '0 من 10', 'جاوب صحيح على 10 أسئلة ديال الليل.'],
  ['سريع', 'bolt', false, '3 من 10', 'كمّل 10 طراف فأقل من دقيقتين.']
];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { sel: 1 }; }
  renderVals() {
    const sel = this.state.sel, cur = B[sel];
    const badges = B.map((b, i) => {
      const on = b[2], picked = i === sel;
      return { name: b[0], sub: b[3], locked: !on, glyph: G[b[1]],
        outer: on ? '#03473F' : '#D9D8D0', inner: on ? '#CAED4F' : '#ECEBE4', ink: on ? '#03473F' : '#A3A79F',
        pick: () => this.setState({ sel: i }),
        cell: 'box-sizing:border-box;border-radius:18px;padding:10px 4px;display:flex;flex-direction:column;align-items:center;gap:4px;font-family:inherit;color:#171716;cursor:pointer;min-height:118px;' + (picked ? 'background:#fff;border:2px solid #03473F' : 'background:#fff;border:2px solid transparent') + (on ? '' : ';opacity:.85') };
    });
    const on = cur[2];
    return { badges, detailName: cur[0], detailHow: cur[4], detailState: on ? 'ربحتيها' : 'مازال · ' + cur[3],
      detailMuted: on ? '#CAED4F' : '#4F5652',
      detailStyle: 'border-radius:20px;padding:14px 16px;display:flex;flex-direction:column;gap:4px;' + (on ? 'background:#03473F;color:#fff' : 'background:#fff;color:#171716;border:1.5px dashed #C9CDC6') };
  }
}''')
# ---------- S39 Downloads
F['Downloads.dc.html']=HEAD.format(title='Offline lessons')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 10px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='Account.dc.html')}
    <div style="flex:1;font-size:20px;font-weight:600">الدروس بلا أنترنيت</div>
  </div>
  <div style="flex:1;padding:4px 20px 24px;display:flex;flex-direction:column;gap:12px;overflow:hidden">
    <div style="background:#03473F;color:#fff;border-radius:20px;padding:14px;display:flex;gap:12px;align-items:flex-start">
      <span style="width:40px;height:40px;border-radius:12px;background:#0A5A4F;display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.2" stroke-linecap="round"><path d="M2 8.5a15 15 0 0 1 6-3.3M22 8.5a15 15 0 0 0-9-3.4M5 12a10 10 0 0 1 4-2.3M19 12a10 10 0 0 0-3-2M8.5 15.5a5 5 0 0 1 7 0"/><circle cx="12" cy="19" r="1.2" fill="#CAED4F"/><path d="M3 3l18 18"/></svg></span>
      <div style="flex:1;display:flex;flex-direction:column;gap:4px"><span style="font-size:15px;font-weight:600">اختياري</span><span style="font-size:13px;line-height:1.6;color:#D3E4DB">الطراف خدامين بلا أنترنيت، ولكن البنزين ما كيتعمّر غير ملي تكون متصل.</span></div>
    </div>
    <div style="background:#fff;border-radius:18px;padding:12px 14px;display:flex;flex-direction:column;gap:8px">
      <div style="display:flex;justify-content:space-between;font-size:13px"><span style="font-weight:600">التخزين</span><span style="color:#4F5652">{{{{storage}}}}</span></div>
      <div style="height:8px;border-radius:4px;background:#EEF0EA"><div style="{{{{storageBar}}}}"></div></div>
    </div>
    <div style="background:#fff;border-radius:18px;display:flex;flex-direction:column">
      <sc-for list="{{{{courses}}}}" as="c" hint-placeholder-count="6">
        <div style="{{{{c.row}}}}">
          <div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:14px;font-weight:600;line-height:1.35">{{{{c.name}}}}</span><span style="font-size:12px;color:#4F5652">{{{{c.meta}}}}</span></div>
          <sc-if value="{{{{c.isDone}}}}" hint-placeholder-val="{{{{ false }}}}">
            <span aria-label="محمّل" style="width:38px;height:38px;border-radius:50%;background:#03473F;display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></span>
          </sc-if>
          <sc-if value="{{{{c.isLoading}}}}" hint-placeholder-val="{{{{ false }}}}">
            <span aria-label="كيتحمّل 60%" style="width:38px;height:38px;flex:none;display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="38" height="38" viewBox="0 0 38 38"><circle cx="19" cy="19" r="15" fill="none" stroke="#EEF0EA" stroke-width="4"/><circle cx="19" cy="19" r="15" fill="none" stroke="#03473F" stroke-width="4" stroke-dasharray="56.5 94.2" stroke-linecap="round" transform="rotate(-90 19 19)"/><rect x="15" y="15" width="8" height="8" rx="1.5" fill="#03473F"/></svg></span>
          </sc-if>
          <sc-if value="{{{{c.isIdle}}}}" hint-placeholder-val="{{{{ true }}}}">
            <button onClick="{{{{c.get}}}}" aria-label="حمّل" style="width:38px;height:38px;border-radius:50%;border:0;background:#EAF3EE;display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg></button>
          </sc-if>
        </div>
      </sc-for>
    </div>
    <button onClick="{{{{toggleWifi}}}}" style="background:#fff;border:0;border-radius:18px;padding:14px;display:flex;align-items:center;gap:12px;font-family:inherit;color:#171716;text-align:right">
      <span style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:15px;font-weight:600">حمّل غير فالويفي</span><span style="font-size:12px;color:#4F5652">باش ما تخسرش الريزو ديالك</span></span>
      <span style="{{{{track}}}}"><span style="{{{{knob}}}}"></span></span>
    </button>
  </div>
</div>
'''+tail('''const C = [
  ['المبادئ الأولية في السلامة الطرقية', 6, 18, 'done'],
  ['السائق', 4, 22, 'done'],
  ['المركبة', 6, 34, 'loading'],
  ['الطريق', 16, 64, 'idle'],
  ['قواعد السير', 16, 80, 'done'],
  ['المخالفات والعقوبات', 7, 26, 'idle']
];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { st: C.map(c => c[3]), wifi: true }; }
  renderVals() {
    const st = this.state.st;
    const used = C.reduce((s, c, i) => s + (st[i] === 'done' ? c[2] : 0), 0);
    const courses = C.map((c, i) => ({ name: c[0],
      meta: c[1] + ' دروس · ' + c[2] + ' ميغا' + (st[i] === 'loading' ? ' · كيتحمّل 60%' : ''),
      isDone: st[i] === 'done', isLoading: st[i] === 'loading', isIdle: st[i] === 'idle',
      get: () => { const n = st.slice(); n[i] = 'done'; this.setState({ st: n }); },
      row: 'display:flex;align-items:center;gap:12px;padding:11px 14px;' + (i ? 'border-top:1px solid #EEF0EA' : '') }));
    const w = this.state.wifi;
    return { courses, storage: used + ' ميغا من 2 جيگا',
      storageBar: 'width:' + Math.max(3, Math.round(used / 20)) + '%;height:8px;border-radius:4px;background:#03473F',
      toggleWifi: () => this.setState({ wifi: !w }),
      track: 'width:50px;height:30px;border-radius:15px;flex:none;display:flex;align-items:center;padding:3px;box-sizing:border-box;' + (w ? 'background:#03473F;justify-content:flex-start' : 'background:#D9D8D0;justify-content:flex-end'),
      knob: 'width:24px;height:24px;border-radius:50%;background:' + (w ? '#CAED4F' : '#fff') };
  }
}''')
for k,v in F.items(): open('/home/claude/work/canvas/project/'+k,'w').write(v)
print('ok')
