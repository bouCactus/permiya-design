import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
html=HEAD.format(title='Practice question')+ROOT.format(bg='#F5F4EE')+f'''
  <div style="padding:20px 20px 12px;display:flex;align-items:center;gap:12px">
    {BACK.format(href='Lesson.dc.html')}
    <div style="flex:1;display:flex;flex-direction:column;gap:6px">
      <div style="font-size:13px;color:#4F5652">تمرين · 4 من 10</div>
      <div style="height:6px;border-radius:3px;background:#E1DFD6"><div style="width:40%;height:6px;border-radius:3px;background:#03473F"></div></div>
    </div>
    <a href="OutOfFuel.dc.html" aria-label="البنزين" style="height:38px;padding:0 10px;border-radius:12px;background:#171716;display:flex;align-items:center;gap:6px;text-decoration:none"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><rect x="3" y="3" width="12" height="18" rx="2.5" fill="#CAED4F"/><rect x="5.5" y="6" width="7" height="5" rx="1" fill="#171716"/><path d="M15 8h2.5a2 2 0 0 1 2 2v7a1.5 1.5 0 0 0 3 0V9l-3-3" fill="none" stroke="#CAED4F" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span style="display:flex;gap:2px"><sc-for list="{{{{bars}}}}" as="b" hint-placeholder-count="5"><span style="{{{{b.style}}}}"></span></sc-for></span></a>
  </div>
  <div style="position:relative;width:390px;height:250px;overflow:hidden;background:#222">
    <img src="/_blob/9369b3612676efcf2b995e81f64ea6a4" alt="Junction from the driver's seat, a white car on the right" style="width:390px;height:250px;object-fit:cover;object-position:80% 50%;display:block">
  </div>
  <div style="flex:1;padding:16px 20px 22px;display:flex;flex-direction:column;gap:10px">
    <p style="margin:0;font-size:19px;font-weight:500;line-height:1.5">شنو غادي ندير فهاد الملتقى؟</p>
    <sc-for list="{{{{opts}}}}" as="o" hint-placeholder-count="2">
      <button onClick="{{{{o.pick}}}}" style="{{{{o.style}}}}"><span style="{{{{o.badge}}}}">{{{{o.n}}}}</span><span style="flex:1;text-align:right">{{{{o.label}}}}</span><span style="font-size:12px;font-weight:600">{{{{o.tag}}}}</span></button>
    </sc-for>
    <sc-if value="{{{{answered}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="background:#fff;border-radius:16px;padding:12px 14px;display:flex;flex-direction:column;gap:6px">
        <div style="font-size:14px;font-weight:600;color:#03473F">علاش؟</div>
        <p style="margin:0;font-size:14px;line-height:1.7;color:#33403A">ما كاين حتى إشارة، إذن الأولوية لليمين: الطوموبيل البيضاء جاية من اليمين.</p>
      </div>
    </sc-if>
    <sc-if value="{{{{lost}}}}" hint-placeholder-val="{{{{ false }}}}">
      <div style="font-size:13px;font-weight:600;color:#7A1E10;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24"><rect x="3" y="3" width="12" height="18" rx="2.5" fill="#B8321F"/></svg>−1 بنزين</div>
    </sc-if>
    <a href="PracticeQuestion.dc.html" style="{{{{nextStyle}}}}">{{{{nextLabel}}}}</a>
  </div>
</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { pick: null }; }
  renderVals() {
    const p = this.state.pick, correct = '1';
    const opts = [{ n: '1', label: 'نعطي حق الأسبقية' }, { n: '2', label: 'ندوز' }];
    const fuel = p && p !== correct ? 3 : 4;
    return {
      answered: !!p, lost: !!p && p !== correct,
      bars: [0,1,2,3,4].map(i => ({ style: 'width:5px;height:16px;border-radius:2px;background:' + (i < fuel ? '#CAED4F' : '#3A3F3C') })),
      opts: opts.map(o => {
        const isC = o.n === correct, mine = p === o.n;
        let st = 'background:#fff;border:1.5px solid #E1DFD6;color:#171716', bd = 'background:#F0EFE8;color:#171716', tag = '';
        if (p && isC) { st = 'background:#CAED4F;border:1.5px solid #CAED4F;color:#171716'; bd = 'background:#171716;color:#CAED4F'; tag = 'صحيح'; }
        else if (mine) { st = 'background:#FBE4DF;border:1.5px solid #B8321F;color:#7A1E10'; bd = 'background:#B8321F;color:#fff'; tag = 'الجواب ديالك'; }
        return { ...o, tag,
          pick: () => { if (!p) this.setState({ pick: o.n }); },
          style: 'min-height:54px;border-radius:14px;display:flex;align-items:center;gap:12px;padding:8px 14px;font-size:16px;' + st,
          badge: 'width:30px;height:30px;flex:none;border-radius:9px;display:flex;align-items:center;justify-content:center;font-weight:600;' + bd };
      }),
      nextLabel: p ? 'السؤال التالي' : 'اختار جواب',
      nextStyle: 'margin-top:auto;height:56px;border-radius:18px;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none;' + (p ? 'background:#03473F;color:#fff' : 'background:#DCDCD3;color:#4F5652;pointer-events:none')
    };
  }
}''')
open('PracticeQuestion.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
c['boards']['PracticeQuestion.dc.html']={"h":844,"is_interactive":True,"title":"S11 – Practice question (instant answer)","w":390,"x":940,"y":3568}
c['order'].append('PracticeQuestion.dc.html'); json.dump(c,open('canvas.json','w'),ensure_ascii=False)
