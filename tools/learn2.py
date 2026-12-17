import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
QAF='/_blob/a2e2765a6839e993cfcba573a759509d'; YLD='/_blob/3fa5d19270b4472c8e3c24a4e18425ca'; AMB='/_blob/5f0905176fae101990a5e8db60333a86'; FIRE='/_blob/8d7a8031a7a57a8bcf42d22f5aee35a3'; Q01='/_blob/5d8b20c37fbb19cdf811130ba1ea2ca5'
F={}
DARK='<div dir="rtl" style="position:relative;width:390px;height:844px;overflow:hidden;font-family:\'Readex Pro\',sans-serif;color:{c};background:{bg};display:flex;flex-direction:column">'
def segs(n,cur,on='#03473F',off='#DCDCD3'): return '<div style="padding:16px 16px 0;display:flex;gap:4px">'+''.join(f'<span style="flex:1;height:4px;border-radius:2px;background:{on if i<cur else off}"></span>' for i in range(n))+'</div>'
X='<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
def top(label,right,href='CourseMap.dc.html'):
    return f'''  <div style="padding:12px 16px 0;display:flex;align-items:center;gap:10px">
    <a href="{href}" aria-label="سد" style="width:40px;height:40px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center">{X.format(c='#171716')}</a>
    <div style="flex:1;font-size:13px;color:#4F5652">{label}</div>
    <span style="font-size:13px;font-weight:600;color:#03473F;background:#EAF3EE;border-radius:9px;padding:6px 10px">{right}</span>
  </div>
'''
# ---- S30 Spot it (tap on photo)
F['SpotIt.dc.html']=HEAD.format(title='Spot it')+DARK.format(c='#171716',bg='#F5F4EE')+segs(5,4)+top('قواعد الأسبقية · طرف 2','لقاها فالصورة')+f'''
  <div style="padding:18px 20px 12px;font-size:22px;font-weight:600;line-height:1.45">ضغط على اللي عندو الأسبقية عليك</div>
  <div style="position:relative;margin:0 20px;height:300px;border-radius:24px;overflow:hidden">
    <button onClick="{{{{missTap}}}}" aria-label="الصورة" style="position:absolute;inset:0;border:0;padding:0;background:url({Q01}) center/cover"></button>
    <button onClick="{{{{hitTap}}}}" aria-label="الطوموبيل البيضاء" style="{{{{spotStyle}}}}"></button>
    <sc-if value="{{{{showMiss}}}}" hint-placeholder-val="{{{{ false }}}}"><span style="position:absolute;top:12px;right:12px;background:#B8321F;color:#fff;font-size:13px;font-weight:600;border-radius:10px;padding:6px 10px">ماشي هنا، عاود</span></sc-if>
  </div>
  <div style="padding:14px 20px 0;display:flex;gap:8px;align-items:center;font-size:14px;color:#4F5652"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#03473F" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16v.5"/></svg>ملتقى بلا إشارات</div>
  <sc-if value="{{{{found}}}}" hint-placeholder-val="{{{{ false }}}}">
    <div style="margin:14px 20px 0;background:#EAF3EE;color:#03473F;border-radius:16px;padding:12px 14px;font-size:15px;line-height:1.6"><b>برافو!</b> جاية من ليمن، إذن عندها الأسبقية.</div>
  </sc-if>
  <div style="flex:1"></div>
  <div style="padding:0 20px 32px">
    <sc-if value="{{{{found}}}}" hint-placeholder-val="{{{{ false }}}}">
      <a href="QuickCheck.dc.html" style="height:60px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">كمّل</a>
    </sc-if>
    <sc-if value="{{{{notFound}}}}" hint-placeholder-val="{{{{ true }}}}">
      <div style="height:60px;border-radius:18px;background:#E6E5DD;color:#8A8F8B;font-size:16px;display:flex;align-items:center;justify-content:center">ضغط فالصورة</div>
    </sc-if>
  </div>
</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { found: false, miss: false }; }
  renderVals() {
    const f = this.state.found;
    return { found: f, notFound: !f, showMiss: this.state.miss && !f,
      hitTap: () => this.setState({ found: true }), missTap: () => this.setState({ miss: true }),
      spotStyle: 'position:absolute;left:24px;top:150px;width:150px;height:100px;border-radius:50%;background:transparent;' + (f ? 'border:4px solid #CAED4F;box-shadow:0 0 0 6px rgba(202,237,79,.35)' : 'border:0') };
  }
}''')
# ---- S31 Match pairs
F['MatchPairs.dc.html']=HEAD.format(title='Match pairs')+DARK.format(c='#171716',bg='#F5F4EE')+segs(4,4)+top('قواعد الأسبقية · طرف 4','ربط الجوج')+f'''
  <div style="padding:18px 20px 14px;font-size:22px;font-weight:600;line-height:1.45">ربط كل صورة مع المعنى ديالها</div>
  <div style="flex:1;padding:0 20px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;align-content:start">
    <sc-for list="{{{{rows}}}}" as="r" hint-placeholder-count="3">
      <button onClick="{{{{r.pickImg}}}}" aria-label="{{{{r.alt}}}}" style="{{{{r.imgStyle}}}}"><img src="{{{{r.src}}}}" alt="" style="width:76px;height:76px;object-fit:contain"></button>
      <button onClick="{{{{r.pickTxt}}}}" style="{{{{r.txtStyle}}}}">{{{{r.txt}}}}</button>
    </sc-for>
  </div>
  <div style="padding:0 20px 32px">
    <sc-if value="{{{{done}}}}" hint-placeholder-val="{{{{ false }}}}">
      <a href="LessonDone.dc.html" style="height:60px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">ساليت الدرس</a>
    </sc-if>
    <sc-if value="{{{{notDone}}}}" hint-placeholder-val="{{{{ true }}}}">
      <div style="height:60px;border-radius:18px;background:#E6E5DD;color:#4F5652;font-size:16px;display:flex;align-items:center;justify-content:center">{{{{left}}}}</div>
    </sc-if>
  </div>
</div>
'''+tail('''const IMGS = [ ['qaf','QAF','علامة قف'], ['yld','YLD','علامة أعط الأسبقية'], ['amb','AMB','سيارة الإسعاف'] ];
const TXT = [ ['amb','خلي ليها الطريق ديما'], ['qaf','وقوف كامل عند حدود الطريق'], ['yld','عطي الأسبقية، توقف غير إلى لقيتي شي حد'] ];
class Component extends DCLogic {
  constructor(p){ super(p); this.state = { img: null, done: [], bad: null }; }
  renderVals() {
    const s = this.state, base = 'box-sizing:border-box;border-radius:18px;font-family:inherit;min-height:104px;display:flex;align-items:center;justify-content:center;';
    const rows = IMGS.map((im, i) => {
      const t = TXT[i], imOk = s.done.includes(im[0]), tOk = s.done.includes(t[0]);
      return { src: im[1], alt: im[2], txt: t[1],
        pickImg: () => !imOk && this.setState({ img: im[0], bad: null }),
        pickTxt: () => { if (tOk || !s.img) return; if (s.img === t[0]) this.setState({ done: [...s.done, t[0]], img: null }); else this.setState({ bad: t[0], img: null }); },
        imgStyle: base + (imOk ? 'background:#EAF3EE;border:2px solid #2FB36B;opacity:.6' : s.img === im[0] ? 'background:#fff;border:3px solid #03473F' : 'background:#fff;border:2px solid transparent'),
        txtStyle: base + 'padding:10px;font-size:15px;line-height:1.5;text-align:center;' + (tOk ? 'background:#EAF3EE;color:#03473F;border:2px solid #2FB36B;opacity:.6' : s.bad === t[0] ? 'background:#FBE4DF;color:#7A1E10;border:2px solid #B8321F' : 'background:#fff;color:#171716;border:2px solid transparent') };
    });
    const n = s.done.length;
    return { rows, done: n === 3, notDone: n < 3, left: s.img ? 'دابا ختار المعنى' : 'ختار صورة · ' + n + ' من 3' };
  }
}'''.replace("'QAF'",f"'{QAF}'").replace("'YLD'",f"'{YLD}'").replace("'AMB'",f"'{AMB}'"))
# ---- S32 Lesson done
rules=[('بلا إشارات','الأسبقية للي جاي من ليمن'),('قف','وقوف كامل، من بعد كتعطي الأسبقية'),('خط أبيض متصل','بحال قف'),('الإسعاف والإطفاء','خلي ليهم الطريق ديما')]
rl=''.join(f'<div style="display:flex;gap:10px;align-items:flex-start;padding:10px 0;{"border-top:1px solid #1E6A5D;" if i else ""}"><span style="width:24px;height:24px;border-radius:50%;background:#CAED4F;color:#03473F;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none">{i+1}</span><span style="font-size:14px;line-height:1.5"><b style="color:#CAED4F">{a}:</b> {b}</span></div>' for i,(a,b) in enumerate(rules))
F['LessonDone.dc.html']=HEAD.format(title='Lesson done')+ROOT.format(bg='#03473F')+f'''
  <div style="flex:1;padding:44px 22px 28px;display:flex;flex-direction:column;align-items:center;gap:10px;color:#fff;text-align:center">
    <svg role="img" aria-label="شارة الدرس" width="104" height="114" viewBox="0 0 104 114"><path d="M52 4l42 18v32c0 28-19 48-42 56C29 102 10 82 10 54V22z" fill="#CAED4F"/><path d="M52 16l30 13v25c0 20-13 35-30 42-17-7-30-22-30-42V29z" fill="#03473F"/><path d="M36 58l11 11 22-24" fill="none" stroke="#CAED4F" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <h1 style="margin:6px 0 0;font-size:26px;font-weight:600">كمّلتي قواعد الأسبقية!</h1>
    <div style="font-size:14px;color:#BFD8CE">4 طراف · 8 دقايق · 7/8 صحاح</div>
    <div style="width:100%;box-sizing:border-box;background:#0A5A4F;border-radius:20px;padding:10px 14px;text-align:right;margin-top:10px">
      <div style="font-size:13px;color:#BFD8CE;padding:4px 0 2px">ملخص الدرس</div>
      {rl}
    </div>
    <div style="width:100%;display:flex;gap:8px;align-items:center;font-size:13px;color:#BFD8CE;text-align:right"><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#CAED4F" stroke-width="2.2" stroke-linecap="round"><path d="M4 12a8 8 0 0 1 14-5M20 12a8 8 0 0 1-14 5"/><path d="M18 3v4h-4M6 21v-4h4"/></svg>هاد القواعد غادي يرجعو ليك فالمراجعة من بعد 3 أيام</div>
    <a href="PracticeQuestion.dc.html" style="margin-top:auto;width:100%;height:58px;border-radius:18px;background:#CAED4F;color:#171716;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:8px;text-decoration:none">جرّب 5 أسئلة ديال الامتحان</a>
    <a href="CourseMap.dc.html" style="font-size:15px;color:#BFD8CE;text-decoration:none;padding:4px">الدرس الجاي: تغيير الاتجاه</a>
  </div>
</div>
'''+tail()
# ---- S33 Review done
F['ReviewDone.dc.html']=HEAD.format(title='Review done')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="flex:1;padding:70px 24px 28px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center">
    <svg role="img" aria-label="بطاقات" width="140" height="120" viewBox="0 0 140 120"><rect x="22" y="18" width="62" height="86" rx="12" fill="#03473F" transform="rotate(-12 53 61)"/><rect x="40" y="12" width="62" height="86" rx="12" fill="#CAED4F" transform="rotate(-2 71 55)"/><rect x="58" y="16" width="62" height="86" rx="12" fill="#fff" stroke="#03473F" stroke-width="3" transform="rotate(10 89 59)"/><path d="M78 60l10 10 18-22" fill="none" stroke="#03473F" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" transform="rotate(10 89 59)"/></svg>
    <h1 style="margin:10px 0 0;font-size:26px;font-weight:600">المراجعة سالات</h1>
    <div style="font-size:15px;color:#4F5652">دقيقة و20 ثانية</div>
    <div style="width:100%;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:10px">
      <div style="background:#EAF3EE;border-radius:18px;padding:14px"><div style="font-size:28px;font-weight:700;color:#03473F">4</div><div style="font-size:13px;color:#03473F">عرفتيهم · كيبعدو</div></div>
      <div style="background:#FBE4DF;border-radius:18px;padding:14px"><div style="font-size:28px;font-weight:700;color:#B8321F">1</div><div style="font-size:13px;color:#7A1E10">نسيتيها · كترجع غدا</div></div>
    </div>
    <div style="width:100%;box-sizing:border-box;background:#fff;border-radius:18px;padding:12px 14px;display:flex;align-items:center;gap:12px;text-align:right">
      <img src="{AMB}" alt="" style="width:56px;height:42px;object-fit:contain">
      <div style="flex:1"><div style="font-size:14px;font-weight:600">مركبات الأولوية</div><div style="font-size:12px;color:#4F5652">غادي تشوفها مرة أخرى غدا</div></div>
    </div>
    <div style="font-size:13px;color:#4F5652;margin-top:4px">المراجعة الجاية: غدا · 6 بطاقات</div>
    <a href="LearnHome.dc.html" style="margin-top:auto;width:100%;height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">رجع للتمارين</a>
  </div>
</div>
'''+tail()
# ---- S34 Saved cards
cards=[(QAF,'قف = وقوف كامل','قواعد الأسبقية'),(YLD,'أعط الأسبقية','قواعد الأسبقية'),(AMB,'مركبات الأولوية','قواعد الأسبقية'),(FIRE,'شاحنة الإطفاء','قواعد الأسبقية')]
cg=''.join(f'''      <a href="BiteCard.dc.html" style="background:#fff;border-radius:18px;padding:12px;display:flex;flex-direction:column;gap:8px;text-decoration:none;color:#171716">
        <div style="height:100px;border-radius:12px;background:#EAF3EE;display:flex;align-items:center;justify-content:center"><img src="{s}" alt="" style="max-width:86%;max-height:84px;object-fit:contain"></div>
        <span style="font-size:14px;font-weight:600">{t}</span><span style="font-size:12px;color:#4F5652">{c}</span>
      </a>
''' for s,t,c in cards)
chips=''.join(f'<span style="flex:none;height:34px;padding:0 14px;border-radius:17px;display:flex;align-items:center;font-size:13px;{"background:#03473F;color:#fff" if i==0 else "background:#fff;color:#171716"}">{t}</span>' for i,t in enumerate(['الكل · 12','قواعد السير · 7','الطريق · 3','المركبة · 2']))
F['SavedCards.dc.html']=HEAD.format(title='Saved cards')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 10px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='LearnHome.dc.html')}
    <div style="flex:1"><div style="font-size:20px;font-weight:600">البطاقات المحفوظة</div><div style="font-size:13px;color:#4F5652">12 بطاقة</div></div>
  </div>
  <div style="padding:4px 20px 12px;display:flex;gap:8px;overflow:hidden">{chips}</div>
  <div style="flex:1;padding:0 20px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;align-content:start;overflow:hidden">
{cg}  </div>
  <div style="padding:12px 20px 28px"><a href="DailyReview.dc.html" style="height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:17px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">راجع المحفوظين</a></div>
</div>
'''+tail()
# ---- S35 Streak rescue
F['StreakRescue.dc.html']=HEAD.format(title='Streak rescue')+ROOT.format(bg='#171716')+f'''
  <div style="flex:1;padding:72px 24px 28px;display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center;color:#fff">
    <div style="position:relative;width:150px;height:150px;display:flex;align-items:center;justify-content:center">
      <svg aria-hidden="true" width="150" height="150" viewBox="0 0 150 150" style="position:absolute;inset:0"><circle cx="75" cy="75" r="68" fill="none" stroke="#2C2C2A" stroke-width="8"/><circle cx="75" cy="75" r="68" fill="none" stroke="#F08A24" stroke-width="8" stroke-dasharray="54 428" stroke-linecap="round" transform="rotate(-90 75 75)"/></svg>
      <svg role="img" aria-label="سلسلة 7 أيام" width="74" height="92" viewBox="0 0 24 30"><path d="M12 1c1.3 5 8 7.5 8 16a8 8 0 0 1-16 0c0-4 2.5-6.7 4.2-9 .2 2.4 1.4 3.6 2.6 3.6 0-4.3 0-7.3 1.2-10.6z" fill="#F08A24"/><path d="M12 15c.6 2.5 4 3.6 4 7.4a4 4 0 0 1-8 0c0-2.2 1.4-3.4 2.2-4.4.3 1 .9 1.6 1.4 1.6 0-1.8 0-3 .4-4.6z" fill="#FFC531"/></svg>
    </div>
    <div style="font-size:15px;font-weight:600;background:#3A2410;color:#F5A55B;border-radius:10px;padding:6px 12px">باقي 3 ساعات</div>
    <h1 style="margin:4px 0 0;font-size:26px;font-weight:600;line-height:1.4">السلسلة ديال 7 أيام<br>غادي تطيح الليلة</h1>
    <div style="font-size:15px;color:#B9BAB5;line-height:1.6">طرف صغير ديال دقيقة وحدة كيكفي باش تحافظ عليها.</div>
    <div style="width:100%;box-sizing:border-box;background:#242422;border-radius:18px;padding:14px;display:flex;align-items:center;gap:12px;margin-top:10px;text-align:right">
      <div style="width:54px;height:54px;border-radius:14px;background:#03473F;display:flex;align-items:center;justify-content:center;flex:none"><img src="{YLD}" alt="" style="width:38px;height:38px;object-fit:contain"></div>
      <div style="flex:1"><div style="font-size:15px;font-weight:600">طرف الإنقاذ · 3 بطاقات</div><div style="font-size:12px;color:#B9BAB5">من دروس عرفتيهم قبل · سهل</div></div>
    </div>
    <a href="BiteCard.dc.html" style="margin-top:auto;width:100%;height:58px;border-radius:18px;background:#F08A24;color:#171716;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">نحافظ على السلسلة · دقيقة</a>
    <a href="LearnHome.dc.html" style="font-size:15px;color:#8A8B86;text-decoration:none;padding:4px">من بعد</a>
  </div>
</div>
'''+tail()
import os; os.chdir('/home/claude/work/canvas/project')
for k,v in F.items(): open(k,'w').write(v)
print('ok')
