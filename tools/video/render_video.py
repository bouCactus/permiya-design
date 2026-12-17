import sys, os, json, subprocess, shutil
sys.path.insert(0, '/home/claude/work/gen')
from preview import render
from playwright.sync_api import sync_playwright

V = '/home/claude/work/video'
SRC = '/home/claude/work/fix'
FONT = V + '/node_modules/@fontsource/readex-pro/files/'
FPS = 30
FACE = ''.join(
    f"@font-face{{font-family:'Readex Pro';font-weight:{w};src:url('file://{FONT}readex-pro-{sub}-{w}-normal.woff2') format('woff2')}}"
    for w in (400, 500, 600, 700) for sub in ('arabic', 'latin') if os.path.exists(f'{FONT}readex-pro-{sub}-{w}-normal.woff2'))

def phone_html(name, state, key):
    out = f'{V}/pages/{key}.html'
    render(f'{SRC}/{name}.dc.html', state, out)
    s = open(out).read().replace('/_blob/', f'file://{V}/blob/')
    s = s.replace('<head>', f'<head><style>{FACE}html,body{{margin:0;overflow:hidden}}</style>', 1)
    open(out, 'w').write(s)
    return out

FRAME = '''<!doctype html><html><head><meta charset="utf-8"><style>{face}
body{{margin:0;width:1920px;height:1080px;background:#F5F4EE;font-family:'Readex Pro',sans-serif;overflow:hidden;position:relative}}
@keyframes cap{{from{{opacity:0;transform:translateY(24px)}}to{{opacity:1;transform:none}}}}
@keyframes tap{{0%{{opacity:0;transform:scale(.4)}}25%{{opacity:1;transform:scale(1)}}70%{{opacity:1;transform:scale(.85)}}100%{{opacity:0;transform:scale(1.25)}}}}
.phone{{position:absolute;left:250px;top:50px;width:420px;height:874px;border-radius:58px;background:#171716;padding:15px;box-sizing:border-box;transform:scale(1.12);transform-origin:top left;box-shadow:0 30px 80px rgba(3,71,63,.25)}}
.screen{{position:relative;width:390px;height:844px;border-radius:44px;overflow:hidden;background:#fff}}
iframe{{border:0;width:390px;height:844px;display:block}}
.tap{{position:absolute;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;background:rgba(202,237,79,.55);border:4px solid #03473F;box-sizing:border-box;opacity:0;pointer-events:none}}
.cap{{position:absolute;right:170px;top:0;bottom:0;width:820px;display:flex;flex-direction:column;justify-content:center;gap:26px;direction:rtl;text-align:right}}
.chip{{align-self:flex-start;background:#03473F;color:#CAED4F;font-size:30px;font-weight:600;border-radius:18px;padding:10px 24px}}
.ar{{font-size:72px;font-weight:700;line-height:1.3;color:#171716}}
.en{{font-size:32px;line-height:1.45;color:#4F5652;direction:ltr;text-align:right}}
.steps{{display:flex;gap:12px;margin-top:10px}}
.steps span{{height:12px;flex:1;border-radius:6px;background:#E1DFD6}}
.steps span.on{{background:#03473F}} .steps span.cur{{background:#CAED4F}}
.brand{{position:absolute;right:170px;bottom:70px;display:flex;align-items:center;gap:14px;font-size:28px;font-weight:600;color:#03473F;direction:rtl}}
.brand img{{width:52px;height:52px;border-radius:14px}}
</style></head><body>{body}</body></html>'''

def caption_block(c, fade):
    anim = 'animation:cap .5s ease both' if fade else ''
    steps = ''
    if c.get('stage') is not None:
        steps = '<div class="steps">' + ''.join(
            f'<span class="{"on" if i < c["stage"] else "cur" if i == c["stage"] else ""}"></span>' for i in range(5)) + '</div>'
    chip = f'<div class="chip">{c["chip"]}</div>' if c.get('chip') else ''
    return f'<div class="cap" style="{anim}">{chip}<div class="ar">{c["ar"]}</div><div class="en">{c["en"]}</div>{steps}</div>'

BRAND = f'<div class="brand"><img src="file://{V}/blob/50dfa2e3fcc09df6e99f64dd25fd7a6e">Permiya · طريق التعلم</div>'

def scene_frames(page, sc, idx, outdir):
    os.makedirs(outdir, exist_ok=True)
    n = int(round(sc['dur'] * FPS))
    if sc.get('page'):  # full-frame title card
        body = sc['page']
    else:
        ph = phone_html(sc['file'], sc.get('state', {}), f's{idx}')
        body = (f'<div class="phone"><div class="screen"><iframe src="file://{ph}"></iframe><div id="taps"></div></div></div>'
                + caption_block(sc['cap'], sc.get('fade', False)) + BRAND)
    path = f'{V}/pages/frame{idx}.html'
    open(path, 'w').write(FRAME.format(face=FACE, body=body))
    page.goto('file://' + path)
    page.wait_for_load_state('load')
    page.wait_for_timeout(250)
    fr = page.frames[1] if len(page.frames) > 1 else None
    if fr is not None:
        fr.evaluate("document.fonts.ready")
        if sc.get('js'):
            fr.evaluate(sc['js'])
        for spec, t in sc.get('taps', []):
            kind, val = spec
            box = fr.evaluate('''([kind,val]) => {
              let el = null;
              if (kind === 'aria') el = document.querySelector(`[aria-label="${val}"]`);
              else { const all = [...document.querySelectorAll('button,a,span,div,p')].filter(e => e.textContent.trim().includes(val));
                     all.sort((a,b) => a.textContent.length - b.textContent.length); el = all[0]; }
              if (!el) return null; const r = el.getBoundingClientRect(); return [r.left + r.width/2, r.top + r.height/2];
            }''', [kind, val])
            if box is None:
                print('  tap target not found:', val); continue
            page.evaluate('''([x,y,t]) => { const d = document.createElement('div'); d.className='tap';
              d.style.left = x+'px'; d.style.top = y+'px'; d.style.animation = `tap .7s ease ${t}ms both`;
              document.getElementById('taps').appendChild(d); }''', [box[0], box[1], t])
    for i in range(n):
        t = i * 1000 / FPS
        page.evaluate('t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; })', t)
        if fr is not None:
            fr.evaluate('t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; })', t)
        page.screenshot(path=f'{outdir}/{i:04d}.jpg', type='jpeg', quality=92)
    return n

def encode(outdir, mp4):
    tmp = mp4.replace('.mp4', '.tmp.mp4')
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{outdir}/%04d.jpg',
                        '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp])
    if r.returncode == 0: os.replace(tmp, mp4)
    else: raise SystemExit('encode failed ' + mp4)

if __name__ == '__main__':
    from scenes import SCENES
    only = set(int(a) for a in sys.argv[1:]) if len(sys.argv) > 1 else None
    os.makedirs(f'{V}/pages', exist_ok=True); os.makedirs(f'{V}/clips', exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=shutil.which('google-chrome'), args=['--no-sandbox', '--allow-file-access-from-files'])
        page = b.new_page(viewport={'width': 1920, 'height': 1080})
        for i, sc in enumerate(SCENES):
            if only is not None and i not in only: continue
            d = f'{V}/frames/{i:02d}'
            shutil.rmtree(d, ignore_errors=True)
            n = scene_frames(page, sc, i, d)
            encode(d, f'{V}/clips/{i:02d}.mp4')
            print('scene', i, n, 'frames', flush=True)
        b.close()
