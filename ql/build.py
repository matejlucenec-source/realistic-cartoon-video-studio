#!/usr/bin/env python3
"""Quietly Legendary worker: one reviewed queue item -> finished video package (owner, 2026-12-11).

    python3 ql/build.py ql/queue/<item>.json out/<slug>

The item (written and fact-checked by Claude, never by an AI writer on the runner):
  {"slug": "apollo13_short", "kind": "short" | "long", "grade": "sepia" | "bw" | "none", "grate": 0.95,
   "script": ["sentence", ...],                                    English narration, one entry per sentence
   "images": {"key": {"nasa": "AS13-62-8929"} | {"commons": "File name.jpg"}},   public domain / CC only
   "shots": [[first_sentence, "key", "in|out|left|right|up|down", [fx, fy], zoom, "label or null"], ...],
            (first_sentence may be [sentence, word_index] to cut inside a long sentence: a new shot every 2-3 s)
   "thumb": {"img": "key", "focus": [fx, fy], "l1": "BIG WORDS", "l2": "SECOND LINE"},
   "chapters": [[sentence, "Chapter title"], ...]   optional (long): fills {CHAPTERS} in popisy with real timestamps
   "popisy": "markdown with ## Platform / ### Info|Názov|Popis|Tagy blocks (telegram_send.py blocks format)"}
Look = Quietly Legendary like Robert Smalls: archive photos, grade, grain, vignette, slow camera, place/date labels, calm
narrator (Google Chirp, Orus: every channel its own voice, owner 2026-12-12; GNI keeps Charon), soft original drone music. No Nori, no Nori captions, no Nori thumbnails.
"""
import json, math, os, subprocess, sys, urllib.request, urllib.parse, time, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
UA = {'User-Agent': 'QuietlyLegendaryBot/1.0 (private video project; github.com/matejlucenec-source)'}


def get(url, tries=6):
    # Wikimedia answers 429 when it is asked too fast or for non-standard thumbnail widths (2026-12-17): standard widths only,
    # a short pause before every download, and a long wait (Retry-After) on 429.
    for k in range(tries):
        try:
            time.sleep(3.0)
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
        except Exception as e:
            if k == tries - 1: raise
            ra = getattr(e, 'headers', None) and e.headers.get('Retry-After')
            wait = int(ra) if ra and str(ra).isdigit() else (20 * (k + 1) if getattr(e, 'code', 0) == 429 else 5 * (k + 1))
            print(f'download retry {k + 1} in {wait}s: {str(e)[:80]}', flush=True); time.sleep(min(max(wait, 30 * (k + 1)), 300))


def as_jpeg(dest):
    """Commons thumbnails of GIF/PNG/TIFF files keep their format: always store a real JPEG (2026-12-17, Doss .gif broke ffmpeg)"""
    from PIL import Image
    im = Image.open(dest)
    if im.format != 'JPEG':
        im.convert('RGB').save(dest, 'JPEG', quality=95)


CACHE = os.path.join(HERE, 'imgcache')      # 2026-12-23: Wikimedia answered 429 to a long video's burst of ~30 thumbnails and the
                                            # video failed. Every picture is downloaded once (ql-prefetch.yml, slowly, days ahead) and
                                            # kept here (public domain / CC files, max 1920 px), so a render never depends on Wikimedia.


def cache_key(src):
    import hashlib
    return hashlib.sha1(json.dumps(src, sort_keys=True).encode()).hexdigest()[:16]


def fetch_image(src, dest):
    """download one picture (or take it from ql/imgcache); returns its credit line"""
    import shutil
    k = cache_key(src); cj, ci = os.path.join(CACHE, k + '.json'), os.path.join(CACHE, k + '.jpg')
    if os.path.exists(cj) and os.path.exists(ci):
        shutil.copy(ci, dest); return json.load(open(cj))['credit']
    cr = _fetch_image(src, dest); as_jpeg(dest)
    try:
        from PIL import Image
        os.makedirs(CACHE, exist_ok=True); im = Image.open(dest).convert('RGB'); im.thumbnail((1920, 1920)); im.save(ci, 'JPEG', quality=92)
        json.dump({'src': src, 'credit': cr}, open(cj, 'w'))
    except Exception as e: print('cache write failed', e)
    return cr


def _fetch_image(src, dest):
    if 'nasa' in src:
        nid = src['nasa']
        items = []
        for cand in (nid, nid.lower(), nid.upper()):
            items = json.loads(get('https://images-api.nasa.gov/search?media_type=image&nasa_id=' + urllib.parse.quote(cand)))['collection']['items']
            if items: break
        if not items: raise SystemExit(f'NASA image {nid} not found')
        files = json.loads(get(items[0]['href']))
        pick = next((u for suf in ('~orig.jpg', '~large.jpg', '~medium.jpg') for u in files if u.lower().endswith(suf)), None)
        if not pick: raise SystemExit(f'NASA image {nid}: no jpg')
        open(dest, 'wb').write(get(pick.replace('http://', 'https://')))
        return f'NASA ({nid}), public domain'
    if 'commons' in src:
        t = 'File:' + src['commons']
        js = json.loads(get('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|extmetadata|size'
                            '&titles=' + urllib.parse.quote(t)))
        page = next(iter(js['query']['pages'].values()))
        if 'imageinfo' not in page: raise SystemExit(f'Commons file missing: {t}')
        ii = page['imageinfo'][0]; md = ii.get('extmetadata', {})
        lic = md.get('LicenseShortName', {}).get('value', '')
        if not any(w in lic.lower() for w in ('public domain', 'pd', 'cc0', 'cc by')) or 'nc' in lic.lower() or 'nd' in lic.lower().split('-'):
            raise SystemExit(f'Commons file {t}: licence "{lic}" not allowed')
        url = ii['url']                       # the original file: no thumbnail rendering on Wikimedia's side (non-standard widths get 429)
        if ii.get('size', 0) > 25e6:          # huge scans: one standard-width thumbnail instead
            js2 = json.loads(get('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url&iiurlwidth=1280&titles=' + urllib.parse.quote(t)))
            url = next(iter(js2['query']['pages'].values()))['imageinfo'][0].get('thumburl') or url
        open(dest, 'wb').write(get(url))
        import re
        artist = re.sub('<[^>]+>', '', md.get('Artist', {}).get('value', '')).strip()[:80]
        return f'{src["commons"]} ({artist + ", " if artist else ""}{lic}, Wikimedia Commons)'
    raise SystemExit(f'unknown image source {src}')


def drone(path, dur, sr=44100):
    """soft original music bed: slow minor drone with a breathing filter (our own, no licence needed)"""
    t = np.arange(int(dur * sr)) / sr
    out = np.zeros_like(t)
    for f, a in ((55.0, 0.5), (82.41, 0.3), (110.0, 0.25), (130.81, 0.12), (164.81, 0.08)):
        out += a * np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.07 * t * f / 55))
    out *= 0.55 + 0.45 * np.sin(2 * np.pi * t / 17.0) ** 2
    fade = np.minimum(1, np.minimum(t / 3.0, (dur - t) / 3.0)).clip(0)
    out = (out / np.abs(out).max() * 0.6 * fade * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(out.tobytes())


_REMBG = [None]


def depth_layers(proj, key):
    """owner 2026-12-24 (best history channels): split an archive photo into a cut-out subject (img/<key>_fg.png) and a background
    with the subject painted out (img/<key>_bg.jpg), so stills.py can move them at different speeds. None when it does not work
    (no rembg, no clear subject, subject too small or too big)."""
    fg, bg = os.path.join('img', key + '_fg.png'), os.path.join('img', key + '_bg.jpg')
    if os.path.exists(os.path.join(proj, fg)) and os.path.exists(os.path.join(proj, bg)): return fg, bg
    try:
        import numpy as np, cv2
        from PIL import Image
        if _REMBG[0] is None:
            from rembg import new_session, remove
            _REMBG[0] = (new_session('u2net'), remove)
        sess, remove = _REMBG[0]
        im = Image.open(os.path.join(proj, 'img', key + '.jpg')).convert('RGB')
        if im.width > 2400: im = im.resize((2400, int(im.height * 2400 / im.width)))
        cut = remove(im, session=sess)                                  # RGBA, alpha = subject
        m = np.asarray(cut)[..., 3]
        cover = float((m > 128).mean())
        if not 0.06 <= cover <= 0.55: print('depth: skip', key, 'subject covers', round(cover, 2)); return None
        hole = cv2.dilate((m > 40).astype('uint8') * 255, np.ones((25, 25), np.uint8))
        rgb = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
        small = cv2.resize(rgb, (rgb.shape[1] // 2, rgb.shape[0] // 2)); hs = cv2.resize(hole, (small.shape[1], small.shape[0]))
        filled = cv2.resize(cv2.inpaint(small, hs, 9, cv2.INPAINT_TELEA), (rgb.shape[1], rgb.shape[0]))
        out = np.where(hole[..., None] > 0, filled, rgb)
        cv2.imwrite(os.path.join(proj, bg), out, [cv2.IMWRITE_JPEG_QUALITY, 92])
        Image.fromarray(np.dstack([np.asarray(im), m])).save(os.path.join(proj, fg))
        print('depth: layers for', key, 'subject', round(cover, 2)); return fg, bg
    except Exception as e:
        print('depth: off for', key, str(e)[:120]); return None


def span_frac(path, c, z, Wd, Hd):
    """stills.py 'focus' is a fraction of the scroll span: turn a point of the picture (fractions) into it"""
    from PIL import Image
    iw, ih = Image.open(path).size; sc = max(Wd / iw, Hd / ih) * z
    out = []
    for f, n, D in ((c[0], iw, Wd), (c[1], ih, Hd)):
        span = n * sc - D
        out.append(0.5 if span < 1 else round(min(1, max(0, (f * n * sc - D / 2) / span)), 3))
    return out


def poster(img, focus, l1, l2, W, H, out, grade, kicker=''):
    """QL thumbnail / cover: the archive photo itself, darkened, big serif words (not the Nori look)"""
    try:                                           # owner 2026-12-24: look v3 (gold serif, torn red strip, date stamp), see thumbpro.py
        import thumbpro
        from PIL import Image as I_
        im = I_.open(img); z = 1.25; cw, ch = min(im.width, im.height * W / H) / z, min(im.height, im.width * H / W) / z
        x0 = min(max(0, focus[0] * im.width - cw / 2), im.width - cw); y0 = min(max(0, focus[1] * im.height - ch / 2), im.height - ch)
        words = l1 + ' ' + ' '.join('*' + w + '*' for w in l2.split())
        thumbpro.compose(im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))), words, 'legend', (W, H), stamp=kicker).save(out); return
    except Exception as e: print('thumbpro failed, old look:', e)
    import cairo
    from PIL import Image, ImageOps, ImageEnhance
    im = Image.open(img).convert('RGB')
    sc = max(W / im.width, H / im.height) * 1.3
    im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1))
    x0 = int(min(max(0, focus[0] * im.width - W / 2), im.width - W)); y0 = int(min(max(0, focus[1] * im.height - H / 2), im.height - H))
    im = im.crop((x0, y0, x0 + W, y0 + H))
    if grade in ('sepia', 'bw'):
        g = ImageOps.grayscale(im); im = ImageOps.colorize(g, '#1a120b', '#f3e2c0') if grade == 'sepia' else g.convert('RGB')
    im = ImageEnhance.Contrast(im).enhance(1.2); im = ImageEnhance.Brightness(im).enhance(0.72)
    tmp = out + '.base.png'; im.save(tmp)
    s = cairo.ImageSurface.create_from_png(tmp); cr = cairo.Context(s)
    g = cairo.RadialGradient(W / 2, H / 2, min(W, H) * 0.3, W / 2, H / 2, max(W, H) * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.75); cr.set_source(g); cr.paint()
    vert = H > W
    band = cairo.LinearGradient(0, 0, 0, H)   # dark band behind the words
    if vert: band.add_color_stop_rgba(0.5, 0, 0, 0, 0); band.add_color_stop_rgba(0.72, 0, 0, 0, 0.85); band.add_color_stop_rgba(1, 0, 0, 0, 0.9)
    else: band.add_color_stop_rgba(0.45, 0, 0, 0, 0); band.add_color_stop_rgba(1, 0, 0, 0, 0.85)
    cr.set_source(band); cr.paint()
    cr.select_font_face('Abril Fatface', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    fs = W * (0.115 if vert else 0.085); y = H * (0.73 if vert else 0.68)
    for txt, col in ((l1, (0.97, 0.93, 0.84)), (l2, (0.86, 0.16, 0.13))):
        if not txt: continue
        size = fs
        cr.set_font_size(size); e = cr.text_extents(txt)
        while e.width > W * 0.9: size *= 0.92; cr.set_font_size(size); e = cr.text_extents(txt)
        x = (W - e.width) / 2 - e.x_bearing if vert else W * 0.06 - e.x_bearing
        cr.move_to(x + size * 0.04, y + size * 0.04); cr.set_source_rgba(0, 0, 0, 0.8); cr.show_text(txt)
        cr.move_to(x, y); cr.set_source_rgb(*col); cr.show_text(txt); y += size * 1.12
    if kicker:   # small series line on top: what the story is about (e.g. APOLLO 13)
        cr.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ks = W * (0.05 if vert else 0.035); cr.set_font_size(ks)
        e = cr.text_extents(kicker); kx = (W - e.width) / 2 - e.x_bearing if vert else W * 0.06; ky = H * (0.2 if vert else 0.14)
        cr.rectangle(kx - ks * 0.4, ky - ks * 1.1, e.x_advance + ks * 0.8, ks * 1.5); cr.set_source_rgb(0.86, 0.16, 0.13); cr.fill()
        cr.move_to(kx, ky); cr.set_source_rgb(1, 1, 1); cr.show_text(kicker)
    s.write_to_png(out); os.remove(tmp)


def main():
    item_path, od = sys.argv[1], sys.argv[2]
    it = json.load(open(item_path, encoding='utf8')); slug, kind = it['slug'], it['kind']
    short = kind == 'short'; Wd, Hd = (1080, 1920) if short else (1920, 1080)
    proj = os.path.join('ql_work', slug); os.makedirs(os.path.join(proj, 'img'), exist_ok=True); os.makedirs(od, exist_ok=True)
    cj = os.path.join(proj, 'img', 'credits.json')
    credits = json.load(open(cj)) if os.path.exists(cj) else {}
    for k, src in it['images'].items():
        dest = os.path.join(proj, 'img', k + '.jpg')
        if not os.path.exists(dest) or k not in credits: credits[k] = fetch_image(src, dest)
        print('image', k, credits.get(k))
    json.dump(credits, open(cj, 'w'), indent=1)
    script = list(it['script'])
    # CTA (kreslene-videa CLAUDE.md VIRAL RULES D, owner 2026-12-11): Shorts get NO subscribe/follow ask; the item may set 'cta'
    # to a bridge to a matching long video or a send prompt, otherwise the loop is the CTA. Long videos keep the subscribe line.
    cta = it.get('cta', None if short else 'If you want a new true story like this every day, subscribe to the channel.')
    if cta: script.append(cta)
    json.dump(script, open(os.path.join(proj, 'script.json'), 'w'), ensure_ascii=False, indent=0)
    rate = float(it.get('grate', 0.95))
    for _ in range(3):      # too fast for the 2.9 words/s limit below? speak it again a little slower instead of throwing the video away (2026-12-25)
        subprocess.run(['python3', os.path.join(HERE, 'voice.py'), proj, '--lang', 'en', '--voice', it.get('voice', 'en-US-Chirp3-HD-Orus'), '--grate', f'{rate:.3f}'], check=True)
        W = json.load(open(os.path.join(proj, 'audio', 'vo.words.json'))); pace = len(W) / max(1, W[-1]['e'] - W[0]['s'])
        if pace <= 2.88: break
        rate *= 2.82 / pace; print(f'voice again: {pace:.2f} words/s, new rate {rate:.3f}', flush=True)
    start = {}
    for w in W: start[w['sent']] = min(start.get(w['sent'], 1e9), w['s'])
    nw = len(W); speech = W[-1]['e'] - W[0]['s']
    end = W[-1]['e'] + (0.4 if short else 2.5)
    # checks (CLAUDE.md quality gate): pace and Short length
    wps = nw / max(1, speech)
    probs = []
    if wps > 2.9: probs.append(f'hlas je rýchly: {wps:.2f} slov/s (limit 2.9)')
    if short and not (24 <= end <= 46): probs.append(f'Short má {end:.1f} s (má mať 25-45 s, cieľ 30-40 s; VIRAL RULES A)')
    if W[0]['s'] > 0.6: probs.append(f'prvé slovo až v {W[0]["s"]:.1f} s (hook musí začať hneď)')
    said = ' '.join(w['w'] for w in W).lower()
    for bad in (('subscribe', 'follow for', 'follow us') if short else ()) + ('welcome back', 'thanks for watching'):
        if bad in said: probs.append(f'zakázaná fráza "{bad}" (VIRAL RULES B/D)')
    shots = []
    sh = it['shots']
    def at(s0):   # a shot starts at a sentence (12) or at a word inside it ([12, 5] = the 6th word of sentence 12)
        if isinstance(s0, list):
            ws = [w['s'] for w in W if w['sent'] == s0[0]]
            return ws[min(s0[1], len(ws) - 1)] if ws else start[s0[0]]
        return start[s0]
    for i, (s0, key, move, focus, zoom, label) in enumerate(sh):
        t0 = 0.0 if i == 0 else at(s0)
        t1 = end if i == len(sh) - 1 else at(sh[i + 1][0])
        img = os.path.join('img', key + '.jpg')
        d = {'img': img, 'dur': round(t1 - t0, 3), 'move': move, 'zoom': zoom,
             'focus': span_frac(os.path.join(proj, img), focus, zoom, Wd, Hd)}
        if label: d['label'] = label
        # owner 2026-12-24: a push-in on a detail (zoom >= 1.35, long enough) gets the highlight circle; at most every third shot
        if move == 'in' and float(zoom) >= 1.35 and t1 - t0 >= 2.5 and not any(x.get('spot') for x in shots[-2:]): d['spot'] = list(focus)
        if move in ('in', 'out', 'left', 'right') and t1 - t0 >= 2.5 and not d.get('spot') and i % 2 == 0 \
                and sum(1 for x in shots if x.get('fg')) < (5 if short else 20):
            lay = depth_layers(proj, key)
            if lay: d['fg'], d['bg'] = lay
        shots.append(d)
    drone(os.path.join(proj, 'audio', 'music.wav'), end + 1)
    json.dump({'format': 'short' if short else 'long', 'grade': it.get('grade', 'sepia'), 'grain': 0.06, 'vignette': 0.55,
               'flicker': it.get('flicker', 0.0), 'fade': 0.6 if short else 0.8, 'audio': 'audio/vo.wav', 'music': 'audio/music.wav',
               'music_level': 0.10, 'captions': 'audio/vo.words.json', 'shots': shots,
               'hook': it.get('hook'), 'hook_until': round(min(4.0, max(2.5, start.get(1, 3.0))), 2)}, open(os.path.join(proj, 'stills.json'), 'w'), indent=1)
    video = os.path.join(od, f'{slug}.mp4')
    subprocess.run(['python3', os.path.join(HERE, 'stills.py'), proj, '--out', os.path.abspath(video)], check=True)
    th = it['thumb']; pic = os.path.join(od, ('cover_vertical' if short else 'thumbnail') + '.png'); done = False
    try:                                           # owner 2026-12-25: cut-out hero on red, giant words, YouTube's corners stay free (poster.py)
        import poster as P3
        from PIL import Image as I3
        P3.make(th, lambda k: I3.open(os.path.join(proj, 'img', k + '.jpg')).convert('RGB'), *((1080, 1920) if short else (1280, 720)), pic); done = True
    except Exception as e: print('poster.py failed, old look:', repr(e)[:200])
    if not done: poster(os.path.join(proj, 'img', th['img'] + '.jpg'), th.get('focus', [0.5, 0.5]), th.get('l1', ''), th.get('l2', ''),
           1080 if short else 1280, 1920 if short else 720, pic, it.get('grade', 'sepia'), th.get('kicker', ''))
    pop = it['popisy'].replace('{CREDITS}', '\n'.join(sorted(set(credits.values()))))
    if it.get('chapters'):   # YouTube chapters from the real voice timings: [[sentence, "title"], ...], the first one starts at 0:00
        ch = [f'{int(t // 60)}:{int(t % 60):02d} {name}' for t, name in ((0.0 if k == 0 else start[s0], name) for k, (s0, name) in enumerate(it['chapters']))]
        pop = pop.replace('{CHAPTERS}', '\n'.join(ch))
    open(os.path.join(od, 'popisy.md'), 'w', encoding='utf8').write(pop)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video],
                               capture_output=True, text=True).stdout or 0)
    json.dump({'slug': slug, 'kind': kind, 'duration': dur, 'words': nw, 'wps': round(wps, 2), 'problems': probs,
               'credits': credits}, open(os.path.join(od, 'result.json'), 'w'), indent=1, ensure_ascii=False)
    if probs:
        print('QA FAILED:', probs); sys.exit(5)
    open(os.path.join(od, 'KONTROLA_OK'), 'w').write(f'{slug}: {nw} words, {wps:.2f} w/s, {dur:.1f} s\n')
    print('OK', video, f'{dur:.1f} s')


if __name__ == '__main__':
    main()
