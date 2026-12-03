#!/usr/bin/env python3
"""Illustrated story videos: AI pictures (Cloudflare Workers AI, FLUX) + narration + slow camera moves + one-word captions.

    python3 story.py <work_dir> <out.mp4> [--preview sheet.jpg]

<work_dir>/project.json  {"mode": "story", "lang": "en", "format": "short"|"long", "voice": optional,
                          "style": "art style words added to every picture",
                          "characters": {"Leo": "young man, messy dark brown hair, brown wool coat, dark vest, white shirt"}}
<work_dir>/script.json   [{"text": "narration sentence", "image": "what the picture shows"}, {"text": "next sentence (same picture)"}, ...]
A sentence with "image" starts a new picture; sentences without one keep the current picture.
Character names in an image prompt are replaced by their full description so they look the same in every picture.
Needs env CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN (pictures are cached in <work_dir>/images/).
"""
import base64, json, math, os, random, re, subprocess, sys, time, urllib.request, urllib.error
import numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'audio'))
FPS = 30
MODEL = '@cf/black-forest-labs/flux-1-schnell'
DEFAULT_STYLE = ('semi-realistic 2D graphic novel illustration, clean ink outlines, soft cel shading, muted natural colors, '
                 'cinematic lighting, detailed background, expressive faces, no text, no letters, no watermark')

def arg(n, d=None):
    a = sys.argv; return a[a.index(n) + 1] if n in a else d

def derive_hook(lines):
    """Choose the strongest short narration sentence and turn it into a <=6-word hook."""
    candidates = []
    for index, item in enumerate(lines):
        raw = item.get('text', '') if isinstance(item, dict) else str(item)
        raw = re.sub(r'\\s+', ' ', raw).strip()
        if not raw or raw.lower().startswith('follow for '):
            continue
        words = re.findall(r"[A-Za-z0-9]+(?:['’][A-Za-z]+)?", raw)
        if len(words) < 3:
            continue
        lower = raw.lower()
        score = 0.0
        # Concrete stakes, surprise, danger, numbers and decisive actions make strong hooks.
        for term, points in {
            'survived': 3, 'alone': 2, 'refused': 3, 'nuclear': 4, 'saved': 3,
            'risked': 3, 'arrest': 2, 'gestapo': 3, 'secret': 2, 'cracked': 3,
            'broken': 2, 'never': 2, 'only': 2, 'first': 2, 'last': 2,
            'days': 2, 'ship': 1, 'spy': 2, 'escape': 2, 'escaped': 2,
            'kill': 2, 'death': 2, 'war': 2, 'camp': 2, 'torpedo': 3,
            'limp': 1, 'wooden': 1, 'enigma': 3, 'thousands': 2
        }.items():
            if term in lower:
                score += points
        if re.search(r'\\d+', raw): score += 2
        if len(words) <= 9: score += 2
        elif len(words) <= 12: score += 1
        else: score -= min(4, (len(words) - 12) * 0.5)
        if index == 0: score += 1.5
        if raw.endswith('?'): score += 1
        if len(words) > 6:
            hook = ' '.join(words[:6])
        else:
            hook = ' '.join(words)
        candidates.append((score, -index, hook))
    return max(candidates)[2] if candidates else ''

# ------------------------------------------------------------------ pictures
def full_prompt(p, P, vertical):
    for name, desc in (P.get('characters') or {}).items():
        p = re.sub(r'\b%s\b' % re.escape(name), f'{name} ({desc})', p, count=1)
    frame = 'vertical composition, subject in the centre of the frame' if vertical else 'wide cinematic composition'
    return f"{p}. {frame}. {P.get('style', DEFAULT_STYLE)}"[:2000]

IMAGEN_MODEL = os.environ.get('IMAGEN_MODEL', 'imagen-4.0-generate-001')
_IMAGEN = {'off': False}

def imagen(prompt, path, aspect):
    """Google Imagen on Vertex AI (paid from the Google Cloud credit). Returns True on success, False = use Cloudflare.
    Auth: GOOGLE_IMAGEN_KEY (Vertex AI API key) or GOOGLE_SA_JSON (service account key JSON)."""
    key = (os.environ.get('GOOGLE_IMAGEN_KEY') or '').strip(); sa = (os.environ.get('GOOGLE_SA_JSON') or '').strip()
    if _IMAGEN['off'] or not (key or sa): return False
    body = {'instances': [{'prompt': prompt[:1900]}],
            'parameters': {'sampleCount': 1, 'aspectRatio': aspect, 'personGeneration': 'allow_all', 'safetySetting': 'block_only_high',
                           'outputOptions': {'mimeType': 'image/jpeg', 'compressionQuality': 92}}}
    try:
        if key:
            url = f'https://aiplatform.googleapis.com/v1/publishers/google/models/{IMAGEN_MODEL}:predict?key={key}'; hdr = {}
        else:
            from google.oauth2 import service_account; import google.auth.transport.requests as gr
            info = json.loads(sa); cred = service_account.Credentials.from_service_account_info(info, scopes=['https://www.googleapis.com/auth/cloud-platform'])
            cred.refresh(gr.Request()); hdr = {'Authorization': 'Bearer ' + cred.token}
            url = f"https://us-central1-aiplatform.googleapis.com/v1/projects/{info['project_id']}/locations/us-central1/publishers/google/models/{IMAGEN_MODEL}:predict"
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', **hdr})
                preds = json.load(urllib.request.urlopen(req, timeout=120)).get('predictions') or []
                img = next((x.get('bytesBase64Encoded') for x in preds if x.get('bytesBase64Encoded')), None)
                if not img:
                    print('  imagen: picture filtered, using Cloudflare for this one', flush=True); return False
                open(path, 'wb').write(base64.b64decode(img)); print('  picture: Google Imagen', flush=True); return True
            except urllib.error.HTTPError as e:
                detail = e.read().decode('utf8', 'replace')[:300]; print(f'  imagen HTTP {e.code}: {detail}', flush=True)
                if e.code in (400, 401, 403, 404) or 'billing' in detail.lower():
                    _IMAGEN['off'] = True; print('  imagen off for this run (credit over or key problem) -> Cloudflare', flush=True); return False
                time.sleep(5 + 10 * attempt)
    except Exception as e:
        print('  imagen error:', e, flush=True)
    return False

def generate(prompt, path, seed, aspect='1:1'):
    if imagen(prompt, path, aspect): return
    acc = (os.environ.get('CLOUDFLARE_ACCOUNT_ID') or '').strip(); tok = (os.environ.get('CLOUDFLARE_API_TOKEN') or '').strip()
    if not acc or not tok: raise SystemExit('Missing CLOUDFLARE_ACCOUNT_ID / CLOUDFLARE_API_TOKEN')
    url = f'https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{MODEL}'
    bodies = [{'prompt': prompt, 'steps': 4}, {'prompt': prompt, 'steps': 4}, {'prompt': prompt[:1000], 'steps': 4}]
    for attempt in range(5):
        body = bodies[min(attempt, len(bodies) - 1)]
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Authorization': f'Bearer {tok}', 'Content-Type': 'application/json'})
            r = json.load(urllib.request.urlopen(req, timeout=120))
            img = (r.get('result') or {}).get('image')
            if not img: raise RuntimeError(str(r)[:500])
            open(path, 'wb').write(base64.b64decode(img)); return
        except urllib.error.HTTPError as e:
            detail = e.read().decode('utf8', 'replace')[:600]
            print(f'  picture failed ({attempt + 1}/5): HTTP {e.code}: {detail}', flush=True)
            if e.code == 429 or 'daily free allocation' in detail:
                raise SystemExit('CLOUDFLARE_DAILY_LIMIT: the free daily picture quota is used up; it resets at 00:00 UTC (01:00 Bratislava). Run the video again after that.')
            if e.code in (401, 403): raise SystemExit('Cloudflare refused the token: check CLOUDFLARE_API_TOKEN (Workers AI permission) and CLOUDFLARE_ACCOUNT_ID')
            time.sleep(3 + 8 * attempt)
        except Exception as e:
            print(f'  picture failed ({attempt + 1}/5): {e}', flush=True); time.sleep(5 + 10 * attempt)
    raise SystemExit(f'Could not generate {path}')

def placeholder(path, k):   # for offline tests without a Cloudflare key
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (1024, 1024), (60 + 25 * k % 150, 90, 140)); d = ImageDraw.Draw(im)
    for i in range(0, 1024, 64): d.line([(i, 0), (1024 - i, 1024)], fill=(200, 200, 220), width=3)
    d.ellipse([400, 300, 624, 524], fill=(240, 200, 160)); im.save(path, quality=90)

# ------------------------------------------------------------------ drawing
_KEEP = []   # pixel buffers must outlive their cairo surfaces
def load_surface(path):
    from PIL import Image
    im = Image.open(path).convert('RGB'); a = np.array(im); h, w = a.shape[:2]
    buf = np.zeros((h, w, 4), np.uint8); buf[..., 0] = a[..., 2]; buf[..., 1] = a[..., 1]; buf[..., 2] = a[..., 0]; buf[..., 3] = 255
    _KEEP.append(buf)
    return cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, w, h)

def draw_picture(cr, surf, W, H, u, move, alpha=1.0):
    """cover the frame with the picture; u in 0..1 drives a slow zoom/pan (Ken Burns)"""
    iw, ih = surf.get_width(), surf.get_height()
    base = max(W / iw, H / ih)
    u = u * u * (3 - 2 * u) * 0.6 + u * 0.4
    z = {'in': 1.0 + 0.12 * u, 'out': 1.12 - 0.12 * u}.get(move, 1.08)
    sc = base * z; vw, vh = iw * sc, ih * sc
    dx = {'left': 1, 'right': -1}.get(move, 0) * (vw - W) * 0.5 * (u - 0.5)
    dy = {'up': 1, 'down': -1}.get(move, 0) * (vh - H) * 0.5 * (u - 0.5)
    cr.save(); cr.translate(W / 2 + dx, H / 2 + dy); cr.scale(sc, sc); cr.translate(-iw / 2, -ih / 2)
    cr.set_source_surface(surf, 0, 0); cr.get_source().set_filter(cairo.FILTER_GOOD); cr.paint_with_alpha(alpha); cr.restore()

def draw_hook(cr, text, t, W, H, vertical):
    """the hook title at the top for the first seconds: slams in, holds, slides away"""
    if not text or t > 3.4: return
    size = W * (0.085 if vertical else 0.05)
    cr.select_font_face('Anton', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(size)
    words = text.upper().split(); lines, cur = [], ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if cr.text_extents(trial).x_advance > W * 0.84 and cur: lines.append(cur); cur = w
        else: cur = trial
    lines.append(cur)
    u = min(1.0, t / 0.18); pop = 1.35 - 0.35 * (1 - (1 - u) ** 3); out = max(0.0, (t - 3.0) / 0.4)
    y0 = H * (0.12 if vertical else 0.1) - out * H * 0.25
    cr.save(); cr.translate(W / 2, y0); cr.scale(pop, pop); cr.rotate(math.radians(-2))
    for i, ln in enumerate(lines):
        ext = cr.text_extents(ln); y = i * size * 1.12
        pad = size * 0.22
        cr.rectangle(-ext.x_advance / 2 - pad, y - size * 0.95, ext.x_advance + 2 * pad, size * 1.12)
        cr.set_source_rgba(0.89, 0.1, 0.16, 0.96); cr.fill()
        cr.move_to(-ext.x_advance / 2, y); cr.set_source_rgba(1, 1, 1, 1); cr.show_text(ln)
    cr.restore()

def is_key(word, first):
    w = re.sub(r'[^\w]', '', word)
    return bool(w) and (any(ch.isdigit() for ch in w) or (not first and w[0].isupper() and w.lower() not in ('i',)))

def draw_word(cr, word, t_in, t, W, H, vertical, key=False):
    size = W * (0.13 if vertical else 0.075)
    cr.select_font_face('Anton', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(size)
    txt = re.sub(r'[^\w\'’\-]', '', word).upper() or word.upper()
    ext = cr.text_extents(txt); u = min(1.0, (t - t_in) / 0.12); pop = (0.8 if key else 0.85) + (0.32 if key else 0.15) * (1 - (1 - u) ** 3)
    x, y = W / 2, H * (0.70 if vertical else 0.84)
    cr.save(); cr.translate(x, y); cr.scale(pop, pop)
    cr.move_to(-ext.x_advance / 2, ext.height / 2); cr.text_path(txt)
    cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_source_rgba(0, 0, 0, 0.95); cr.set_line_width(size * 0.16); cr.stroke_preserve()
    cr.set_source_rgba(*((1, 0.84, 0.1, 1) if key else (1, 1, 1, 1))); cr.fill(); cr.restore()

# ------------------------------------------------------------------ main
def main():
    work, out = sys.argv[1], sys.argv[2]
    P = json.load(open(os.path.join(work, 'project.json'))); lines = json.load(open(os.path.join(work, 'script.json')))
    vertical = P.get('format', 'short') == 'short'; W, H = (1080, 1920) if vertical else (1920, 1080)
    os.makedirs(os.path.join(work, 'images'), exist_ok=True)
    # 1. pictures
    pics, cur = [], None   # per sentence: index of picture
    prompts = []
    for i, s in enumerate(lines):
        if isinstance(s, dict) and s.get('image'): prompts.append(s['image']); cur = len(prompts) - 1
        if cur is None: prompts.append(lines[0]['text'] if isinstance(lines[0], dict) else lines[0]); cur = 0
        pics.append(cur)
    seed0 = int(P.get('seed', 1234))
    for k, p in enumerate(prompts):
        path = os.path.join(work, 'images', f'{k:03d}.jpg')
        if os.path.exists(path): continue
        print(f'picture {k + 1}/{len(prompts)}', flush=True)
        if os.environ.get('STORY_OFFLINE'): placeholder(path, k)
        else: generate(full_prompt(p, P, vertical), path, seed0 + k, '9:16' if vertical else '16:9')
    # 2. voice (voice.py reads script.json as a list of strings or {text, voice, pitch})
    json.dump([({'text': s['text'], **({'voice': s['voice']} if s.get('voice') else {}), **({'pitch': s['pitch']} if s.get('pitch') else {})} if isinstance(s, dict) else s) for s in lines],
              open(os.path.join(work, 'script.json'), 'w'), ensure_ascii=False)
    if not os.path.exists(os.path.join(work, 'audio', 'vo.words.json')):
        cmd = [sys.executable, os.path.join(HERE, 'voice.py'), work, '--lang', P.get('lang', 'en')]
        if P.get('voice'): cmd += ['--voice', P['voice']]
        subprocess.run(cmd, check=True)
    json.dump(lines, open(os.path.join(work, 'script.json'), 'w'), ensure_ascii=False)
    words = json.load(open(os.path.join(work, 'audio', 'vo.words.json'), encoding='utf8'))
    sent_t = {}
    for w in words: sent_t.setdefault(w['sent'], w['s'])
    END = words[-1]['e'] + 1.2
    # picture timeline: picture k from the start of its first sentence
    starts = {}
    for i, k in enumerate(pics):
        if k not in starts: starts[k] = max(0.0, sent_t.get(i, 0.0) - 0.15) if i else 0.0
    order = sorted(starts.items(), key=lambda kv: kv[1])
    spans = [(k, t0, order[j + 1][1] if j + 1 < len(order) else END) for j, (k, t0) in enumerate(order)]
    moves = ['in', 'left', 'out', 'right', 'in', 'up', 'out', 'down']
    random.Random(seed0).shuffle(moves)
    surfs = {k: load_surface(os.path.join(work, 'images', f'{k:03d}.jpg')) for k, _, _ in spans}
    XF = 0.35
    fx = [(0.0, 'flash')]   # every video opens with a flash and a hit
    for i, s_ in enumerate(lines):
        for f in ((s_.get('fx') or '').split(',') if isinstance(s_, dict) else []):
            if f.strip(): fx.append((sent_t.get(i, 0.0), f.strip()))
    first_word = set()
    for w in words:
        if w['sent'] not in first_word: first_word.add(w['sent']); w['_first'] = True
    hook = derive_hook(lines) if P.get('hook_auto', False) else P.get('hook_title', '')
    hook = hook or P.get('hook_title', '')
    def frame(t):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s); cr.set_source_rgb(0, 0, 0); cr.paint()
        sh = sum(math.exp(-(t - ft) * 6) for ft, f in fx if f == 'shake' and 0 <= t - ft < 0.7)
        if sh: cr.translate(math.sin(t * 73) * W * 0.012 * sh, math.cos(t * 61) * W * 0.012 * sh)
        if t < 1.2: cr.translate(W / 2, H / 2); z = 1 + 0.18 * (1 - t / 1.2) ** 2; cr.scale(z, z); cr.translate(-W / 2, -H / 2)   # punch-in
        j = max([i for i, (_, t0, _) in enumerate(spans) if t0 <= t] or [0]); k, t0, t1 = spans[j]
        u = min(1.0, (t - t0) / max(0.5, t1 - t0))
        if j > 0 and t < t0 + XF:   # cross-fade from the previous picture
            pk, p0, p1 = spans[j - 1]; draw_picture(cr, surfs[pk], W, H, min(1.0, (t - p0) / max(0.5, p1 - p0)), moves[(j - 1) % len(moves)])
            draw_picture(cr, surfs[k], W, H, u, moves[j % len(moves)], (t - t0) / XF)
        else: draw_picture(cr, surfs[k], W, H, u, moves[j % len(moves)])
        g = cairo.LinearGradient(0, H * 0.55, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.35)
        cr.rectangle(0, 0, W, H); cr.set_source(g); cr.fill()   # gentle bottom shade so words read on bright pictures
        cur = None
        for w in words:
            if w['s'] - 0.03 <= t < max(w['e'], w['s'] + 0.18) + 0.08: cur = w
        if cur and P.get('captions', True): draw_word(cr, cur['w'], cur['s'], t, W, H, vertical, is_key(cur['w'], cur.get('_first')))
        cr.identity_matrix()
        draw_hook(cr, hook, t, W, H, vertical)
        for ft, f in fx:   # white flash
            if f == 'flash' and 0 <= t - ft < 0.18: cr.set_source_rgba(1, 1, 1, 0.85 * (1 - (t - ft) / 0.18)); cr.paint()
        return s
    # thumbnail: the strongest picture + 2-4 big words (thumb_text, else the hook title)
    def thumbnail(path):
        tw_, th_ = (1080, 1920) if vertical else (1280, 720)
        ts = cairo.ImageSurface(cairo.FORMAT_RGB24, tw_, th_); c = cairo.Context(ts)
        thumb_prompt = (P.get('thumb_prompt') or '').strip()
        if thumb_prompt:
            # A dedicated cover image keeps the thumbnail visually distinct from the story frames.
            thumb_path = os.path.join(work, 'images', 'thumbnail.jpg')
            if not os.path.exists(thumb_path):
                print('generating dedicated thumbnail', flush=True)
                generate(full_prompt(thumb_prompt, P, True), thumb_path, seed0 + 99999, '9:16' if vertical else '16:9')
            thumb_surface = load_surface(thumb_path)
            draw_picture(c, thumb_surface, tw_, th_, 0.5, 'in')
        else:
            # Backwards-compatible fallback for older projects.
            k = int(P.get('thumb_image', 0)); k = k if k in surfs else spans[0][0]
            draw_picture(c, surfs[k], tw_, th_, 0.85, 'in')
        g = cairo.LinearGradient(0, 0, 0, th_); g.add_color_stop_rgba(0, 0, 0, 0, 0.55); g.add_color_stop_rgba(0.45, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45)
        c.rectangle(0, 0, tw_, th_); c.set_source(g); c.fill()
        text = (P.get('thumb_text') or hook or '').upper()
        if text:
            size = tw_ * (0.14 if vertical else 0.11); c.select_font_face('Anton', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            words_ = text.split(); lines_, cur_ = [], ''
            c.set_font_size(size)
            for w in words_:
                trial = (cur_ + ' ' + w).strip()
                if c.text_extents(trial).x_advance > tw_ * 0.9 and cur_: lines_.append(cur_); cur_ = w
                else: cur_ = trial
            lines_.append(cur_)
            y = th_ * (0.2 if vertical else 0.3)
            for i, ln in enumerate(lines_):
                ext = c.text_extents(ln); c.move_to(tw_ / 2 - ext.x_advance / 2, y + i * size * 1.05); c.text_path(ln)
                c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(0, 0, 0, 1); c.set_line_width(size * 0.18); c.stroke_preserve()
                c.set_source_rgba(*((1, 0.84, 0.1, 1) if i == len(lines_) - 1 else (1, 1, 1, 1))); c.fill()
        ts.write_to_png(path + '.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path + '.png', '-q:v', '2', path], check=True); os.remove(path + '.png')
        print('thumbnail ->', path)
    if not arg('--preview'): thumbnail(out[:-4] + '_thumb.jpg')
    if arg('--preview'):
        ts = [sp[1] + 0.8 for sp in spans[:8]]
        tiles = [frame(t) for t in ts]; tw = W // 4; th = H // 4; cols = min(4, len(tiles)); rows = math.ceil(len(tiles) / cols)
        sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, tw * cols, th * rows); c2 = cairo.Context(sheet)
        for i, s in enumerate(tiles):
            c2.save(); c2.translate((i % cols) * tw, (i // cols) * th); c2.scale(0.25, 0.25); c2.set_source_surface(s); c2.paint(); c2.restore()
        sheet.write_to_png(arg('--preview')); print('preview ->', arg('--preview')); return
    # 3. picture track
    pic = out + '.picture.mp4'
    crf = os.environ.get('KRESLENE_CRF', '20')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', crf, '-pix_fmt', 'yuv420p', pic], stdin=subprocess.PIPE)
    st = time.time()
    for n in range(int(END * FPS)):
        ff.stdin.write(bytes(frame(n / FPS).get_data()))
        if n % 600 == 0: print(f'  frame {n}/{int(END * FPS)} {time.time() - st:.0f}s', flush=True)
    ff.stdin.close(); ff.wait()
    # 4. sound: narration + quiet calm music + a soft whoosh on picture changes
    from dsp import SR
    import score as SC, sfx_lib
    import render as R
    voice = R.read_mono(os.path.join(work, 'audio', 'vo.wav'), SR)
    n = int(END * SR) + SR; mix = np.zeros((2, n), np.float32); mix[:, :len(voice)] += voice
    if P.get('music', True):
        mus = SC.score(END, [(0, END, P.get('mood', 'night'))], bpm=P.get('bpm', 84), seed=seed0 % 97).astype(np.float32)[:, :n]
        mus /= np.abs(mus).max() + 1e-6
        fade = np.ones(mus.shape[1], np.float32); fo = int(2 * SR); fade[-fo:] = np.linspace(1, 0, fo)
        mix[:, :mus.shape[1]] += mus * fade * float(P.get('music_level', 0.12))
    for j, (k, t0, t1) in enumerate(spans[1:], 1):
        x = sfx_lib.render('whoosh_soft', None, seed=j).astype(np.float32); i0 = int(max(0, t0 - 0.2) * SR); m = min(x.shape[1], n - i0)
        if m > 0: mix[:, i0:i0 + m] += x[:, :m] * 0.12
    def put(name, t0, g):
        x = sfx_lib.render(name, None, seed=int(t0 * 10)).astype(np.float32); i0 = int(max(0, t0) * SR); m = min(x.shape[1], n - i0)
        if m > 0: mix[:, i0:i0 + m] += x[:, :m] * g
    for ft, f in fx:
        if f in ('flash', 'shake', 'boom'): put('thud', ft, 0.55); put('whoosh', max(0, ft - 0.25), 0.18)
    aud = out + '.audio.wav'
    R.write_wav_st(aud, mix) if hasattr(R, 'write_wav_st') else _write(aud, mix, SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pic, '-i', aud, '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(pic); os.remove(aud); print(f'{out}  {END:.1f} s  {W}x{H}  {len(spans)} pictures  rendered in {time.time() - st:.0f}s')

def _write(path, mix, sr):
    import wave
    x = np.clip(mix.T, -1, 1); x = (x * 32767).astype(np.int16)
    with wave.open(path, 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr); f.writeframes(x.tobytes())

if __name__ == '__main__':
    main()
