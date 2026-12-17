import sys; sys.path.insert(0,'/home/claude/work/gen'); from gen import *
html=HEAD.format(title='Sign in')+ROOT.format(bg='#F5F4EE')+'''
  <div style="flex:1;padding:56px 24px 32px;display:flex;flex-direction:column;gap:18px">
    <img src="/_blob/50dfa2e3fcc09df6e99f64dd25fd7a6e" alt="Permiya" style="width:64px;height:64px">
    <sc-if value="{{phoneStep}}" hint-placeholder-val="{{ true }}">
      <h1 style="margin:0;font-size:26px;font-weight:600;line-height:1.35">دخل برقم<br>التيليفون ديالك</h1>
      <label for="phone" style="font-size:14px;color:#4F5652">رقم التيليفون</label>
      <div dir="ltr" style="display:flex;align-items:center;gap:10px;background:#fff;border:2px solid #03473F;border-radius:16px;height:60px;padding:0 14px">
        <svg aria-hidden="true" width="30" height="20" viewBox="0 0 36 24"><rect width="36" height="24" rx="4" fill="#C1272D"/><path d="M18 5.5 L21.8 17.2 L11.8 10 H24.2 L14.2 17.2 Z" fill="none" stroke="#006233" stroke-width="1.6" stroke-linejoin="round"/></svg>
        <span style="font-size:17px;font-weight:600">+212</span>
        <input id="phone" type="tel" placeholder="6 12 34 56 78" style="flex:1;border:0;outline:0;font-size:17px;background:transparent;min-width:0">
      </div>
      <button onClick="{{sendCode}}" style="height:58px;border:0;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600">صيفط ليا الكود</button>
      <div style="display:flex;align-items:center;gap:10px;color:#4F5652;font-size:13px"><span style="flex:1;height:1px;background:#DCDCD3"></span>ولا<span style="flex:1;height:1px;background:#DCDCD3"></span></div>
      <button style="height:56px;border:1.5px solid #E1DFD6;border-radius:18px;background:#fff;color:#171716;font-size:16px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:10px"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="#EAF3EE"/><path d="M12 7v10M7 12h10" stroke="#03473F" stroke-width="2.4" stroke-linecap="round"/></svg>دخل بالإيميل</button>
    </sc-if>
    <sc-if value="{{codeStep}}" hint-placeholder-val="{{ false }}">
      <h1 style="margin:0;font-size:26px;font-weight:600;line-height:1.35">دخل الكود<br>اللي وصلك</h1>
      <div style="font-size:14px;color:#4F5652">صيفطناه فـ <span dir="ltr" style="unicode-bidi:isolate;font-weight:600;color:#171716">+212 6•• •• •• 78</span></div>
      <label for="code" style="position:absolute;width:1px;height:1px;overflow:hidden">الكود</label>
      <input id="code" inputmode="numeric" maxlength="6" placeholder="• • • • • •" dir="ltr" style="height:64px;border:2px solid #03473F;border-radius:16px;background:#fff;text-align:center;font-size:28px;font-weight:700;letter-spacing:14px;outline:0">
      <div style="font-size:14px;color:#4F5652;display:flex;align-items:center;gap:6px"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#4F5652" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2"/></svg>عاود صيفط الكود فـ <span dir="ltr" style="unicode-bidi:isolate">0:45</span></div>
      <a href="HomeV3.dc.html" style="height:58px;border-radius:18px;background:#03473F;color:#fff;font-size:18px;font-weight:600;display:flex;align-items:center;justify-content:center;text-decoration:none">تأكيد</a>
      <button onClick="{{back}}" style="border:0;background:transparent;color:#03473F;font-size:15px;font-weight:600;padding:6px">بدّل الرقم</button>
    </sc-if>
    <div style="margin-top:auto;font-size:12px;color:#4F5652;text-align:center;line-height:1.6">ملي كتدخل، كتوافق على الشروط وسياسة الخصوصية</div>
  </div>
</div>
'''+tail('''class Component extends DCLogic {
  constructor(p){ super(p); this.state = { step: 'phone' }; }
  renderVals() {
    return {
      phoneStep: this.state.step === 'phone', codeStep: this.state.step === 'code',
      sendCode: () => this.setState({ step: 'code' }),
      back: () => this.setState({ step: 'phone' })
    };
  }
}''')
open('SignIn.dc.html','w').write(html)
import json
c=json.load(open('canvas.json'))
c['boards']['SignIn.dc.html']={"h":844,"is_interactive":True,"title":"S14 – Sign in (phone + code)","w":390,"x":2350,"y":3568}
c['order'].append('SignIn.dc.html')
c['notes']['idx']['text']=c['notes']['idx']['text'].replace('S08 User flow','S08 User flow\nS09 Practice topics\nS10 Lesson\nS11 Practice question\nS12 Out of fuel\nS13 Account\nS14 Sign in')
json.dump(c,open('canvas.json','w'),ensure_ascii=False)
