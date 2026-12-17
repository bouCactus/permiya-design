V = '/home/claude/work/video'

TITLE = f'''<div style="position:absolute;inset:0;background:#03473F;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;direction:rtl;animation:cap .7s ease both">
  <img src="file://{V}/blob/50dfa2e3fcc09df6e99f64dd25fd7a6e" style="width:150px;height:150px;border-radius:38px">
  <div style="font-size:96px;font-weight:700;color:#fff">طريق التعلم</div>
  <div style="font-size:40px;color:#CAED4F;font-weight:600">درس فـ 2 دقايق · 4 مراحل</div>
  <div style="font-size:30px;color:#BFD8CE;direction:ltr">Permiya · Learning v2 walkthrough</div>
</div>'''
OUTRO = f'''<div style="position:absolute;inset:0;background:#03473F;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;direction:rtl;animation:cap .6s ease both">
  <div style="display:flex;gap:22px">
    <span style="background:#CAED4F;color:#171716;font-size:40px;font-weight:700;border-radius:20px;padding:14px 30px">شوف</span>
    <span style="background:#CAED4F;color:#171716;font-size:40px;font-weight:700;border-radius:20px;padding:14px 30px">فهم</span>
    <span style="background:#CAED4F;color:#171716;font-size:40px;font-weight:700;border-radius:20px;padding:14px 30px">طبّق</span>
    <span style="background:#CAED4F;color:#171716;font-size:40px;font-weight:700;border-radius:20px;padding:14px 30px">علاش؟</span>
  </div>
  <div style="font-size:80px;font-weight:700;color:#fff">2 دقايق · بلا بنزين · الغلط مسموح</div>
  <div style="font-size:32px;color:#BFD8CE;direction:ltr">Every rule you understand comes back before you forget it.</div>
  <div style="display:flex;align-items:center;gap:16px;margin-top:20px;font-size:34px;color:#CAED4F;font-weight:600"><img src="file://{V}/blob/50dfa2e3fcc09df6e99f64dd25fd7a6e" style="width:64px;height:64px;border-radius:16px">Permiya</div>
</div>'''

C_ROUTE = dict(chip='طريق التعلم', ar='كل درس محطة فالطريق', en='Each lesson is a stop on the road. One tap starts it.', stage=None)
C_SEE = dict(chip='1 · شوف', ar='خمّن قبل ما تتعلم', en='Guess first. Wrong guesses are free and help you remember.', stage=0)
C_GET = dict(chip='2 · فهم', ar='قاعدة وحدة، بالرسم', en='One rule, one picture, one Darija line. Watch who goes first.', stage=1)
C_DO = dict(chip='3 · طبّق', ar='رتّب الطوموبيلات بيدك', en='Apply it: tap the cars in the order they may go.', stage=2)
C_WHY = dict(chip='4 · علاش؟', ar='فسّر علاش', en='Pick the reason. Explaining makes it stick.', stage=3)
C_MIX = dict(chip='مراجعة', ar='سؤال من درس قديم', en='One question from an older lesson keeps it fresh.', stage=4)
C_DONE = dict(chip='سالا الدرس', ar='القاعدة دخلات للدفتر', en='Stamped into the rule book. It comes back in 3 days, then 1 week.', stage=5)

WHITE = "[...document.querySelectorAll('div')].find(d => d.getAttribute('style') && d.getAttribute('style').includes('background:#fff;top:99px'))"
ME = "[...document.querySelectorAll('div')].find(d => d.getAttribute('style') && d.getAttribute('style').includes('background:#CAED4F;left:184px'))"
MOVE_WHITE = f"() => {{ const el = {WHITE}; el.style.transition='none'; el.animate([{{left:'250px'}},{{left:'8px'}}],{{duration:900,delay:200,easing:'ease-in-out',fill:'both'}}); }}"
MOVE_ME = f"() => {{ const el = {ME}; el.style.transition='none'; el.animate([{{top:'196px'}},{{top:'20px'}}],{{duration:900,delay:200,easing:'ease-in-out',fill:'both'}}); }}"
DRIVE = """() => { ['الحمرا','البيضا','نتا'].forEach((n, i) => { const el = document.querySelector(`[aria-label="${n}"]`);
  const target = el.style.transform; el.style.transition = 'none'; el.style.transform = 'none';
  el.animate([{transform:'none'},{transform:target}], {duration:900, delay:350 + i*800, easing:'ease-in', fill:'both'}); }); }"""

SCENES = [
  dict(page=TITLE, dur=3.0),
  dict(file='L2Route', state={}, dur=3.2, cap=C_ROUTE, fade=True, taps=[(('text','بدا الدرس'), 2200)]),
  dict(file='L2Predict', state={}, dur=2.4, cap=C_SEE, fade=True, taps=[(('text','فهمت'), 1600)]),
  dict(file='L2Predict', state={'tip': False}, dur=1.5, cap=C_SEE, taps=[(('text','الطوموبيل اللي جاية من ليمني'), 700)]),
  dict(file='L2Predict', state={'tip': False, 'sel': 1}, dur=1.6, cap=C_SEE, taps=[(('text','شوف القاعدة'), 900)]),
  dict(file='L2Rule', state={'step': 0}, dur=1.8, cap=C_GET, fade=True, taps=[(('text','شوف شكون يدوز'), 1000)]),
  dict(file='L2Rule', state={'step': 0}, dur=1.4, cap=C_GET, js=MOVE_WHITE),
  dict(file='L2Rule', state={'step': 1}, dur=1.3, cap=C_GET, taps=[(('text','دابا نتا'), 500)]),
  dict(file='L2Rule', state={'step': 1}, dur=1.4, cap=C_GET, js=MOVE_ME),
  dict(file='L2Rule', state={'step': 2}, dur=1.3, cap=C_GET, taps=[(('text','جرّبها بيدك'), 600)]),
  dict(file='L2Order', state={}, dur=1.6, cap=C_DO, fade=True, taps=[(('aria','الحمرا'), 900)]),
  dict(file='L2Order', state={'order': ['red']}, dur=1.0, cap=C_DO, taps=[(('aria','البيضا'), 400)]),
  dict(file='L2Order', state={'order': ['red','white']}, dur=1.0, cap=C_DO, taps=[(('aria','نتا'), 400)]),
  dict(file='L2Order', state={'order': ['red','white','me']}, dur=3.6, cap=C_DO, js=DRIVE, taps=[(('text','كمّل'), 2900)]),
  dict(file='L2Why', state={}, dur=1.7, cap=C_WHY, fade=True, taps=[(('text','حيت ماكاين حتى واحد على ليمنها'), 1000)]),
  dict(file='L2Why', state={'sel': 1}, dur=2.4, cap=C_WHY, taps=[(('text','كمّل'), 1800)]),
  dict(file='L2Mixed', state={}, dur=1.6, cap=C_MIX, fade=True, taps=[(('text','60 كلم فالساعة'), 900)]),
  dict(file='L2Mixed', state={'sel': 1}, dur=2.2, cap=C_MIX, taps=[(('text','سالي الدرس'), 1600)]),
  dict(file='L2Done', state={'on': True}, dur=4.4, cap=C_DONE, fade=True),
  dict(page=OUTRO, dur=3.4),
]
