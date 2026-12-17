import sys,os; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
P='/home/claude/work/canvas/project/'
CHK='<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>'
F={}
F['ExamCountdown.dc.html']=HEAD.format(title='Exam countdown')+ROOT.format(bg='#03473F')+'''
  <div style="flex:1;padding:28px 24px 28px;display:flex;flex-direction:column;align-items:center;gap:14px;color:#fff;text-align:center">
    <div style="font-size:15px;color:#BFD8CE">امتحان تجريبي · طوموبيل B</div>
    <h1 style="margin:0;font-size:26px;font-weight:600">وجّد راسك</h1>
    <button onClick="{{tick}}" aria-label="العدّ" style="margin-top:18px;width:200px;height:200px;border-radius:50%;border:0;background:#0A5A4F;box-shadow:0 0 0 14px rgba(202,237,79,.12),0 0 0 30px rgba(202,237,79,.06);display:flex;align-items:center;justify-content:center;font-family:inherit;position:relative">
      <svg aria-hidden="true" width="200" height="200" viewBox="0 0 200 200" style="position:absolute;inset:0"><circle cx="100" cy="100" r="92" fill="none" stroke="#CAED4F" stroke-width="8" stroke-linecap="round" stroke-dasharray="{{dash}}" transform="rotate(-90 100 100)"/></svg>
      <span style="font-size:96px;font-weight:700;color:#CAED4F;line-height:1">{{n}}</span>
    </button>
    <div style="font-size:13px;color:#BFD8CE;margin-top:18px">{{hint}}</div>
    <div style="width:100%;display:flex;flex-direction:column;gap:10px;margin-top:8px;text-align:right">
      <button onClick="{{toggleSound}}" style="{{soundStyle}}">
        <svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16 9a4 4 0 0 1 0 6M19 6a8 8 0 0 1 0 12"/></svg>
        <span style="flex:1">{{soundLabel}}</span>
        <sc-if value="{{soundOk}}" hint-placeholder-val="{{ false }}">'''+CHK+'''</sc-if>
      </button>
      <div style="height:52px;border-radius:16px;background:#0A5A4F;display:flex;align-items:center;gap:12px;padding:0 14px;font-size:15px">
        <svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/></svg>40 سؤال · 30 ثانية لكل سؤال</div>
      <div style="height:52px;border-radius:16px;background:#0A5A4F;display:flex;align-items:center;gap:12px;padding:0 14px;font-size:15px">
        <svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/><path d="M4 4l16 16"/></svg>ماكاينش الرجوع للسؤال اللي فات</div>
    </div>
    <div style="flex:1"></div>
    <sc-if value="{{ready}}" hint-placeholder-val="{{ false }}">
      <a href="QuestionV2-uihm.dc.html" style="width:100%;height:58px;border-radius:18px;background:#CAED4F;color:#171716;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">بدا</a>
    </sc-if>
    <sc-if value="{{notReady}}" hint-placeholder-val="{{ true }}">
      <button onClick="{{tick}}" style="width:100%;height:58px;border-radius:18px;border:0;background:#CAED4F;color:#171716;font-size:18px;font-weight:600;font-family:inherit">أنا واجد</button>
    </sc-if>
    <a href="ExamStart.dc.html" style="font-size:15px;color:#BFD8CE;text-decoration:none;padding:4px">رجع</a>
  </div>
</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { n: 3, sound: false }; }
  renderVals() {
    const n = this.state.n, s = this.state.sound, C = 578;
    return { n: n > 0 ? n : 'يلا', ready: n === 0, notReady: n > 0,
      tick: () => this.setState({ n: Math.max(0, n - 1) }),
      hint: n > 0 ? 'ضغط باش تنقص العدّ' : 'كلشي واجد',
      dash: (C * (n > 0 ? n / 3 : 1)) + ' ' + C,
      toggleSound: () => this.setState({ sound: !s }), soundOk: s, soundLabel: s ? 'الصوت خدام' : 'شغّل الصوت',
      soundStyle: 'height:52px;border-radius:16px;border:' + (s ? '2px solid #CAED4F' : '2px solid transparent') + ';background:#0A5A4F;color:#fff;display:flex;align-items:center;gap:12px;padding:0 14px;font-size:15px;font-family:inherit;text-align:right' };
  }
}''')
F['VideoQuestion.dc.html']=HEAD.format(title='Video question')+ROOT.format(bg='#F5F4EE')+'''
  <div style="padding:20px 20px 10px;display:flex;align-items:center;gap:12px">
    <a href="QuitExam.dc.html" aria-label="خروج" style="width:40px;height:40px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#171716" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></a>
    <div style="flex:1;display:flex;flex-direction:column;gap:6px">
      <div style="font-size:13px;color:#4F5652">سؤال 21 من 40</div>
      <div style="height:6px;border-radius:3px;background:#E1DFD6"><div style="width:52%;height:6px;border-radius:3px;background:#03473F"></div></div>
    </div>
    <div style="height:40px;padding:0 10px;border-radius:12px;background:#171716;color:#CAED4F;display:flex;align-items:center;font-size:14px;font-weight:600"><span dir="ltr" style="unicode-bidi:isolate">0:24</span></div>
  </div>
  <div style="position:relative;width:390px;height:220px;overflow:hidden;background:#222">
    <img src="/_blob/9369b3612676efcf2b995e81f64ea6a4" alt="مقطع فيديو ديال الطريق" style="width:390px;height:220px;object-fit:cover;display:block">
    <span style="position:absolute;top:12px;right:12px;background:#171716;color:#CAED4F;font-size:12px;font-weight:600;border-radius:8px;padding:5px 9px;display:flex;align-items:center;gap:5px"><svg aria-hidden="true" width="12" height="12" viewBox="0 0 24 24" fill="#CAED4F"><rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3z"/></svg>كيتشاف غير مرة وحدة</span>
    <sc-if value="{{notPlayed}}" hint-placeholder-val="{{ true }}">
      <button onClick="{{play}}" aria-label="شغّل الفيديو" style="position:absolute;inset:0;border:0;background:rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center">
        <span style="width:68px;height:68px;border-radius:50%;background:rgba(255,255,255,.95);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="#03473F"><path d="M8 5v14l11-7z"/></svg></span>
      </button>
    </sc-if>
    <sc-if value="{{played}}" hint-placeholder-val="{{ false }}">
      <div style="position:absolute;inset:0;background:rgba(0,0,0,.45);display:flex;align-items:center;justify-content:center;color:#fff;font-size:15px;font-weight:600;gap:8px"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>تشاف الفيديو</div>
    </sc-if>
    <div style="position:absolute;left:12px;right:12px;bottom:12px;display:flex;align-items:center;gap:8px;color:#fff;font-size:12px">
      <div style="flex:1;height:4px;border-radius:2px;background:rgba(255,255,255,.35)"><div style="{{bar}}"></div></div>
      <span dir="ltr" style="unicode-bidi:isolate">{{vt}}</span>
    </div>
  </div>
  <div style="padding:16px 20px 0;font-size:19px;font-weight:600;line-height:1.5">شنو خاصك دير فهاد الحالة؟</div>
  <div style="padding:6px 20px 10px;font-size:13px;color:#03473F;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16v.5"/></svg>{{note}}</div>
  <div style="padding:0 20px;display:flex;flex-direction:column;gap:10px">
    <sc-for list="{{opts}}" as="o" hint-placeholder-count="3">
      <button onClick="{{o.pick}}" style="{{o.style}}"><span style="width:28px;height:28px;border-radius:8px;background:#EEF0EA;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:700;flex:none">{{o.n}}</span><span style="flex:1">{{o.t}}</span></button>
    </sc-for>
  </div>
  <div style="flex:1"></div>
  <div style="padding:0 20px 28px">
    <sc-if value="{{canConfirm}}" hint-placeholder-val="{{ false }}">
      <a href="QuestionV2-uihm.dc.html" style="height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">تأكيد الجواب</a>
    </sc-if>
    <sc-if value="{{cantConfirm}}" hint-placeholder-val="{{ true }}">
      <div style="height:58px;border-radius:18px;background:#E6E5DD;color:#8A8F8B;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center">تأكيد الجواب</div>
    </sc-if>
  </div>
</div>
'''+tail('''const OPTS = ['نقص من السرعة', 'نزيد باش نجاوز', 'نبقى على ليمن ونوجد للوقوف'];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { played: false, sel: [] }; }
  renderVals() {
    const s = this.state, on = s.played;
    const opts = OPTS.map((t, i) => {
      const picked = s.sel.includes(i);
      return { n: i + 1, t,
        pick: () => { if (!on) return; this.setState({ sel: picked ? s.sel.filter(x => x !== i) : [...s.sel, i] }); },
        style: 'min-height:56px;box-sizing:border-box;border-radius:16px;background:#fff;padding:10px 14px;display:flex;align-items:center;gap:12px;font-size:15px;font-family:inherit;text-align:right;color:#171716;' + (picked ? 'border:2px solid #03473F;background:#EAF3EE' : 'border:2px solid transparent') + (on ? '' : ';opacity:.45') };
    });
    return { played: on, notPlayed: !on, play: () => this.setState({ played: true }),
      bar: 'height:4px;border-radius:2px;background:#CAED4F;width:' + (on ? '100%' : '0%'),
      vt: on ? '0:10 / 0:10' : '0:00 / 0:10',
      note: on ? 'كاين جواب واحد صحيح أو جوج' : 'شوف الفيديو باش تجاوب',
      opts, canConfirm: s.sel.length > 0, cantConfirm: s.sel.length === 0 };
  }
}''')
for k,v in F.items(): open(P+k,'w').write(v)
print('ok')
