import sys, os; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
QAF='/_blob/a2e2765a6839e993cfcba573a759509d'; YLD='/_blob/3fa5d19270b4472c8e3c24a4e18425ca'; AMB='/_blob/5f0905176fae101990a5e8db60333a86'
F={}
H=lambda s: '{{'+s+'}}'
# ---------- S40 Reminder time
F['ReminderTime.dc.html']=HEAD.format(title='Reminder time')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 8px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='Account.dc.html')}
    <div style="flex:1;font-size:20px;font-weight:600">وقت التذكير</div>
  </div>
  <div style="flex:1;padding:8px 20px 12px;display:flex;flex-direction:column;gap:12px;overflow:hidden">
    <div style="background:#03473F;color:#fff;border-radius:24px;padding:18px 16px;display:flex;align-items:center;justify-content:space-between">
      <button onClick="{H('plus')}" aria-label="زيد نص ساعة" style="width:52px;height:52px;border-radius:50%;border:0;background:#0A5A4F;display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="3" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg></button>
      <div style="display:flex;flex-direction:column;align-items:center;gap:4px">
        <span dir="ltr" style="unicode-bidi:isolate;font-size:56px;font-weight:700;letter-spacing:1px;line-height:1">{H('time')}</span>
        <span style="font-size:13px;color:#BFD8CE">كل نهار</span>
      </div>
      <button onClick="{H('minus')}" aria-label="نقص نص ساعة" style="width:52px;height:52px;border-radius:50%;border:0;background:#0A5A4F;display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="3" stroke-linecap="round"><path d="M5 12h14"/></svg></button>
    </div>
    <div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px">
      <sc-for list="{H('chips')}" as="c" hint-placeholder-count="4">
        <button onClick="{H('c.pick')}" style="{H('c.style')}"><span style="font-size:13px;font-weight:600">{H('c.label')}</span><span dir="ltr" style="unicode-bidi:isolate;font-size:12px">{H('c.t')}</span></button>
      </sc-for>
    </div>
    <div style="background:#fff;border-radius:18px;display:flex;flex-direction:column">
      <sc-for list="{H('toggles')}" as="t" hint-placeholder-count="3">
        <button onClick="{H('t.flip')}" role="switch" aria-checked="{H('t.on')}" style="border:0;background:transparent;display:flex;align-items:center;gap:12px;padding:13px 14px;text-align:right;font-family:inherit;color:#171716">
          <span style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:15px;font-weight:500">{H('t.label')}</span><span style="font-size:12px;color:#4F5652">{H('t.sub')}</span></span>
          <span style="{H('t.track')}"><span style="{H('t.knob')}"></span></span>
        </button>
      </sc-for>
    </div>
    <div style="font-size:13px;color:#4F5652;margin-top:2px">هكا غادي يبان ليك التنبيه</div>
    <div style="background:#fff;border-radius:18px;padding:12px 14px;display:flex;gap:12px;align-items:center;box-shadow:0 6px 18px rgba(3,71,63,.08)">
      <img src="/_blob/50dfa2e3fcc09df6e99f64dd25fd7a6e" alt="" style="width:40px;height:40px;border-radius:10px;flex:none">
      <div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font-size:13px;color:#4F5652"><span style="font-weight:600;color:#171716">Permiya</span><span dir="ltr" style="unicode-bidi:isolate">{H('time')}</span></div><div style="font-size:14px;line-height:1.5">باقي ليك طرف واحد اليوم، دقيقتين وصافي</div></div>
    </div>
  </div>
  <div style="padding:0 20px 28px"><a href="Account.dc.html" style="height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">حفظ</a></div>
</div>
'''+tail('''const CH = [ ['الصباح', 480], ['الغدا', 780], ['العشية', 1080], ['الليل', 1230] ];
const TG = [ ['s','تذكير السلسلة فالليل','ملي باقي ما درتي حتى طرف'], ['f','ملي البنزين يتعمّر','باش ترجع تتمرّن'], ['r','المراجعة اليومية','5 بطاقات قبل ما تنساهم'] ];
const fmt = m => String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0');
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { m: 1230, s: true, f: true, r: false }; }
  renderVals() {
    const s = this.state;
    return {
      time: fmt(s.m),
      plus: () => this.setState({ m: (s.m + 30) % 1440 }),
      minus: () => this.setState({ m: (s.m + 1410) % 1440 }),
      chips: CH.map(([label, m]) => ({ label, t: fmt(m), pick: () => this.setState({ m }),
        style: 'height:58px;border-radius:14px;font-family:inherit;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;' + (s.m === m ? 'border:2px solid #03473F;background:#EAF3EE;color:#03473F' : 'border:2px solid transparent;background:#fff;color:#171716') })),
      toggles: TG.map(([k, label, sub]) => ({ label, sub, on: String(!!s[k]), flip: () => this.setState({ [k]: !s[k] }),
        track: 'flex:none;width:48px;height:28px;border-radius:14px;position:relative;background:' + (s[k] ? '#03473F' : '#D6D5CD'),
        knob: 'position:absolute;top:3px;width:22px;height:22px;border-radius:50%;background:' + (s[k] ? '#CAED4F' : '#fff') + ';' + (s[k] ? 'left:3px' : 'right:3px') }))
    };
  }
}''')
# ---------- S41 Search
F['Search.dc.html']=HEAD.format(title='Search')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 10px;display:flex;align-items:center;gap:10px">
    {BACK.format(href='LearnHome.dc.html')}
    <label style="flex:1;height:48px;border-radius:14px;background:#fff;border:2px solid #03473F;display:flex;align-items:center;gap:8px;padding:0 12px;box-sizing:border-box">
      <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
      <input aria-label="قلّب" value="{H('q')}" onInput="{H('onQ')}" placeholder="قلّب على درس، إشارة…" style="flex:1;min-width:0;border:0;outline:0;background:transparent;font-size:16px;font-family:inherit;color:#171716">
      <sc-if value="{H('hasQ')}" hint-placeholder-val="{{{{ true }}}}"><button onClick="{H('clear')}" aria-label="مسح" style="width:26px;height:26px;border-radius:50%;border:0;background:#E6E5DD;display:flex;align-items:center;justify-content:center;flex:none"><svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></sc-if>
    </label>
  </div>
  <div style="padding:2px 20px 12px;display:flex;gap:8px">
    <sc-for list="{H('filters')}" as="f" hint-placeholder-count="4"><button onClick="{H('f.pick')}" style="{H('f.style')}">{H('f.label')}</button></sc-for>
  </div>
  <div style="flex:1;padding:0 20px 16px;display:flex;flex-direction:column;gap:10px;overflow:hidden">
    <sc-if value="{H('empty')}" hint-placeholder-val="{{{{ false }}}}">
      <div style="font-size:14px;font-weight:600;color:#4F5652">بحث شائع</div>
      <div style="display:flex;flex-wrap:wrap;gap:8px">
        <sc-for list="{H('popular')}" as="p" hint-placeholder-count="4"><button onClick="{H('p.pick')}" style="height:38px;padding:0 14px;border-radius:19px;border:0;background:#fff;font-family:inherit;font-size:14px;color:#171716;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#9AA09C" stroke-width="2.4" stroke-linecap="round"><path d="M4 12a8 8 0 1 0 3-6.2M4 4v4h4"/></svg>{H('p.label')}</button></sc-for>
      </div>
    </sc-if>
    <sc-for list="{H('groups')}" as="g" hint-placeholder-count="3">
      <div style="font-size:14px;font-weight:600;color:#4F5652;margin-top:4px">{H('g.title')} · {H('g.count')}</div>
      <div style="background:#fff;border-radius:18px;display:flex;flex-direction:column">
        <sc-for list="{H('g.items')}" as="r" hint-placeholder-count="2">
          <a href="{H('r.href')}" style="display:flex;align-items:center;gap:12px;padding:11px 14px;text-decoration:none;color:#171716">
            <span style="width:48px;height:48px;border-radius:12px;background:#EAF3EE;display:flex;align-items:center;justify-content:center;flex:none">
              <sc-if value="{H('r.hasImg')}" hint-placeholder-val="{{{{ false }}}}"><img src="{H('r.img')}" alt="" style="width:38px;height:38px;object-fit:contain"></sc-if>
              <sc-if value="{H('r.noImg')}" hint-placeholder-val="{{{{ true }}}}"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="#03473F"><path d="M8 5v14l11-7z"/></svg></sc-if>
            </span>
            <span style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:15px;font-weight:600">{H('r.title')}</span><span style="font-size:12px;color:#4F5652">{H('r.sub')}</span></span>
            <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#9AA09C" stroke-width="2.4" stroke-linecap="round"><path d="M15 6l-6 6 6 6"/></svg>
          </a>
        </sc-for>
      </div>
    </sc-for>
    <sc-if value="{H('none')}" hint-placeholder-val="{{{{ false }}}}">
      <div style="margin-top:30px;text-align:center;font-size:15px;color:#4F5652">ما لقينا والو، جرّب كلمة أخرى</div>
    </sc-if>
  </div>
</div>
'''+tail('''const DATA = [
  ['l','الدروس','قواعد الأسبقية','قواعد السير · 4 طراف','BiteCard.dc.html',''],
  ['l','الدروس','الأسبقية فالمدارات','قواعد السير · 3 طراف','BiteCard.dc.html',''],
  ['s','الإشارات','قف','إشارة الأسبقية','SignDetail.dc.html','QAF'],
  ['s','الإشارات','أعط الأسبقية','إشارة الأسبقية','SignDetail.dc.html','YLD'],
  ['c','البطاقات','مركبات الأولوية','بطاقة · قواعد الأسبقية','BiteCard.dc.html','AMB'] ];
const KW = { 'قواعد الأسبقية': 'أسبقية', 'الأسبقية فالمدارات': 'أسبقية المدار مدارات', 'قف': 'أسبقية وقوف', 'أعط الأسبقية': 'أسبقية', 'مركبات الأولوية': 'أسبقية إسعاف إطفاء' };
const FL = [ ['all','الكل'], ['l','الدروس'], ['s','الإشارات'], ['c','البطاقات'] ];
const POP = ['السرعة','قف','المدار','الطريق السيار'];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { q: 'أسبقية', f: 'all' }; }
  renderVals() {
    const s = this.state, q = s.q.trim();
    const hits = q ? DATA.filter(d => (s.f === 'all' || s.f === d[0]) && (d[2].includes(q) || (KW[d[2]] || '').includes(q) || d[3].includes(q))) : [];
    const groups = ['l','s','c'].map(k => { const it = hits.filter(d => d[0] === k); return it.length ? { title: it[0][1], count: it.length,
      items: it.map(d => ({ title: d[2], sub: d[3], href: d[4], img: d[5], hasImg: !!d[5], noImg: !d[5] })) } : null; }).filter(Boolean);
    return { q: s.q, hasQ: !!s.q, onQ: e => this.setState({ q: e.target.value }), clear: () => this.setState({ q: '' }),
      filters: FL.map(([k, label]) => ({ label, pick: () => this.setState({ f: k }),
        style: 'height:34px;padding:0 14px;border-radius:17px;border:0;font-family:inherit;font-size:13px;' + (s.f === k ? 'background:#03473F;color:#fff' : 'background:#fff;color:#171716') })),
      empty: !q, popular: POP.map(label => ({ label, pick: () => this.setState({ q: label }) })),
      groups, none: !!q && hits.length === 0 };
  }
}'''.replace("'QAF'",f"'{QAF}'").replace("'YLD'",f"'{YLD}'").replace("'AMB'",f"'{AMB}'"))
os.chdir('/home/claude/work/canvas/project')
for k,v in F.items(): open(k,'w').write(v)
print('ok')
