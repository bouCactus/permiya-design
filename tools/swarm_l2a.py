import os,sys
src=open('/home/claude/work/gen/l2.py').read()
pre=src[:src.index('# ---------------- S50 Route map')]
jc=src[src.index('def junction('):src.index('# ---------------- S53 Rule')]
exec(pre); exec(jc)
F={}
JICON='<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 44 44"><rect x="0" y="16" width="44" height="12" fill="#3A3F3C"/><rect x="16" y="0" width="12" height="44" fill="#3A3F3C"/><rect x="31" y="18" width="10" height="7" rx="2" fill="#fff"/><rect x="18" y="31" width="7" height="10" rx="2" fill="#CAED4F"/></svg>'
TAG=f'<span style="position:absolute;top:{{t}}px;right:{{r}}px;background:{LIME};color:{INK};font-size:12px;font-weight:700;border-radius:8px;padding:4px 8px">يدوز اللول</span>'
ARROW=lambda y,x1,x2: f'<path d="M{x1} {y} H{x2}" stroke="#CAED4F" stroke-width="4" stroke-linecap="round" marker-end="url(#ahr)"/><defs><marker id="ahr" orient="auto" markerWidth="6" markerHeight="6" refX="3" refY="3"><path d="M0 0L6 3L0 6z" fill="#CAED4F"/></marker></defs>'
# ---------------- S60 Review
segs=''.join(f'<span style="flex:1;height:6px;border-radius:3px;background:{G if i<2 else ("#CAED4F" if i==2 else "#DCDCD3")}"></span>' for i in range(5))
# small diagram 310x150
dg=f'''<div style="position:relative;height:150px;border-radius:16px;overflow:hidden">
        {junction(ARROW(48,280,205),310,150)}
        {car(158,108,True,LIME)}
        {car(228,35,False,'#fff')}
        {TAG.format(t=8,r=10)}
      </div>'''
F['L2Review.dc.html']=HEAD.format(title='Learning v2 · Review')+ROOT.format(bg=BG)+f'''
  <div style="padding:18px 20px 0;display:flex;align-items:center;gap:10px">
    <a href="L2Route.dc.html" aria-label="سد المراجعة" style="width:40px;height:40px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center;flex:none">{X}</a>
    <div style="flex:1;display:flex;gap:4px" aria-label="بطاقة 3 من 5">{segs}</div>
    <span style="background:{INK};color:{LIME};font-size:12px;font-weight:600;border-radius:9px;padding:6px 10px;flex:none">مراجعة</span>
  </div>
  <div style="padding:10px 20px 0;font-size:13px;color:{MUTE}">بطاقة 3 من 5 · قواعد قريب تنساهم</div>
  <div style="margin:12px 20px 0;background:#fff;border-radius:22px;padding:16px;display:flex;flex-direction:column;gap:12px;box-shadow:0 8px 24px rgba(3,71,63,.08)">
    <div style="display:flex;align-items:center;gap:10px">
      <span style="width:44px;height:44px;border-radius:12px;background:{MINT};display:flex;align-items:center;justify-content:center;flex:none">{JICON.format(s=30)}</span>
      <span style="flex:1"><span style="display:block;font-size:12px;color:{MUTE}">قواعد السير · القاعدة 25</span><span style="display:block;font-size:16px;font-weight:600">الأسبقية لليمن</span></span>
      {AUDIO}
    </div>
    <p style="margin:0;font-size:20px;font-weight:600;line-height:1.5">ملتقى بلا إشارات: شكون يدوز اللول؟</p>
    <sc-if value="{{{{front}}}}" hint-placeholder-val="{{{{ true }}}}">
      <div style="font-size:13px;color:{MUTE}">جاوب فراسك قبل ما تقلب البطاقة.</div>
    </sc-if>
    <sc-if value="{{{{flipped}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="background:{MINT};color:{G};border-radius:14px;padding:10px 12px;font-size:17px;font-weight:700">اللي جاي من ليمنك</div>
      {dg}
    </sc-if>
    <div style="display:flex;align-items:center;gap:8px;font-size:12px;color:{MUTE}">
      <span>قوة الذاكرة</span>
      <span style="flex:1;display:flex;gap:3px"><span style="{{{{seg0}}}}"></span><span style="{{{{seg1}}}}"></span><span style="{{{{seg2}}}}"></span></span>
      <span>{{{{strengthText}}}}</span>
    </div>
  </div>
  <div style="flex:1;padding:12px 20px 18px;display:flex;flex-direction:column;gap:10px">
    <sc-if value="{{{{fb}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="{{{{fbStyle}}}}">{{{{fbText}}}}</div>
    </sc-if>
    <div style="margin-top:auto;display:flex;flex-direction:column;gap:10px">
      <sc-if value="{{{{front}}}}" hint-placeholder-val="{{{{ true }}}}">
        <button onClick="{{{{flip}}}}" style="width:100%;height:58px;border-radius:18px;border:0;background:{G};color:#fff;font-size:18px;font-weight:600;font-family:inherit">وريني الجواب</button>
      </sc-if>
      <sc-if value="{{{{rating}}}}" hint-placeholder-val="{{{{ false }}}}">
        <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px">
          <button onClick="{{{{forgot}}}}" style="height:58px;border-radius:18px;border:0;background:{RED2};color:{RED};font-size:17px;font-weight:700;font-family:inherit">نسيتها</button>
          <button onClick="{{{{knew}}}}" style="height:58px;border-radius:18px;border:0;background:{MINT};color:{G};font-size:17px;font-weight:700;font-family:inherit;box-shadow:inset 0 0 0 2px #2FB36B">عرفتها</button>
        </div>
      </sc-if>
      <sc-if value="{{{{rated}}}}" hint-placeholder-val="{{{{ false }}}}">
        <a href="L2Review.dc.html" style="height:58px;border-radius:18px;background:{G};color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">البطاقة الجاية</a>
      </sc-if>
      <a href="L2Route.dc.html" style="align-self:center;font-size:14px;color:{MUTE};text-decoration:none;padding:4px">سالي المراجعة</a>
    </div>
  </div>
</div>
'''+tail(OPT_JS+'''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { flipped: false, rate: null }; }
  renderVals() {
    const f = this.state.flipped, r = this.state.rate;
    const str = r === 'knew' ? 2 : r === 'forgot' ? 0 : 1;
    const col = str >= 2 ? '#03473F' : '#B8321F';
    const seg = i => 'flex:1;height:6px;border-radius:3px;background:' + (i < str ? col : '#E1DFD6');
    return { ...AUD(this), flipped: f, front: !f, rating: f && r === null, rated: r !== null, fb: r !== null,
      flip: () => this.setState({ flipped: true }),
      knew: () => this.setState({ rate: 'knew' }), forgot: () => this.setState({ rate: 'forgot' }),
      seg0: seg(0), seg1: seg(1), seg2: seg(2), strengthText: str + ' من 3',
      fbText: r === 'knew' ? 'مزيان! ولات أقوى. غادي ترجع من بعد سيمانة.' : 'ماشي مشكل. غادي ترجع غدا باش تثبت.',
      fbStyle: 'border-radius:16px;padding:12px 14px;font-size:14px;line-height:1.6;' + (r === 'knew' ? 'background:#EAF3EE;color:#03473F' : 'background:#FBE4DF;color:#7A1E10') };
  }
}''')
# ---------------- S61 Rule sheet
dg2=f'''<div style="position:relative;height:200px;border-radius:18px;overflow:hidden">
      {junction(ARROW(76,320,225),350,200)}
      {car(181,132,True,LIME,'<span style="position:absolute;bottom:-20px;left:-6px;font-size:11px;font-weight:700;color:#171716;background:#fff;border-radius:6px;padding:1px 5px">نتا</span>')}
      {car(250,63,False,'#fff')}
      {TAG.format(t=30,r=16)}
    </div>'''
bars=''.join(f'<span style="flex:1;height:6px;border-radius:3px;background:{RED if i<1 else "#E1DFD6"}"></span>' for i in range(3))
F['L2RuleSheet.dc.html']=HEAD.format(title='Learning v2 · Rule card')+ROOT.format(bg=BG)+f'''
  <div style="padding:20px 20px 8px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='L2RuleBook.dc.html')}
    <div style="flex:1;font-size:13px;color:{MUTE}">دفتر القواعد · قواعد السير</div>
    {AUDIO}
  </div>
  <div style="padding:4px 20px 0;display:flex;align-items:center;gap:14px">
    <span style="width:64px;height:64px;border-radius:18px;background:{MINT};display:flex;align-items:center;justify-content:center;flex:none">{JICON.format(s=44)}</span>
    <div><div style="font-size:24px;font-weight:700">الأسبقية لليمن</div><div style="font-size:13px;color:{MUTE}">القاعدة 25 · قواعد الأسبقية</div></div>
  </div>
  <div style="margin:14px 20px 0;font-size:18px;font-weight:600;line-height:1.6">ملتقى بلا إشارات: اللي جاي من ليمنك هو اللي يدوز اللول.</div>
  <div style="margin:12px 20px 0">{dg2}</div>
  <div style="margin:12px 20px 0;background:#fff;border-radius:18px;padding:4px 14px">
    <div style="display:flex;align-items:center;gap:10px;padding:10px 0">
      <span style="font-size:13px;color:{MUTE};width:86px">قوة الذاكرة</span>
      <span style="flex:1;display:flex;gap:3px" aria-label="قوة الذاكرة 1 من 3">{bars}</span>
      <span style="font-size:11px;font-weight:600;color:{RED};background:{RED2};border-radius:7px;padding:2px 6px">قريب تنساها</span>
    </div>
    <div style="display:flex;align-items:center;gap:10px;padding:10px 0;border-top:1px solid #EEF0EA;font-size:13px"><span style="color:{MUTE};width:86px">آخر مراجعة</span><span>قبل 6 أيام</span></div>
    <div style="display:flex;align-items:center;gap:10px;padding:10px 0;border-top:1px solid #EEF0EA;font-size:13px"><span style="color:{MUTE};width:86px">فالامتحان</span><span>كتطيح فـ 3 أسئلة من 40 تقريبا</span></div>
  </div>
  <div style="flex:1"></div>
  <div style="padding:12px 20px 24px;display:flex;flex-direction:column;gap:8px">
    <a href="L2Review.dc.html" style="height:58px;border-radius:18px;background:{G};color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">راجعها دابا · 30 ثانية</a>
    <a href="L2Predict.dc.html" style="height:48px;border-radius:16px;background:#fff;color:{G};font-size:15px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">عاود الدرس</a>
  </div>
</div>
'''+tail(OPT_JS+'''class Component extends DCLogic {
  renderVals() { return { ...AUD(this) }; }
}''')
os.chdir('/home/claude/work/canvas/project')
for k,v in F.items(): open(k,'w').write(v)
print(list(F))
