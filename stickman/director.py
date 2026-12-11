#!/usr/bin/env python3
"""Stickman Shorts in the quality of the educational videos: the request (beats) becomes a kreslene project per language
(script.json + scenes.json with the stickman, AI-drawn objects, counters, punches, sound gags, transitions), voiced with Google
Chirp 3 HD, timed with Whisper, rendered by kreslene/render.py.

    python3 stickman/director.py script.json out/            -> out/<slug>_en.mp4, <slug>_sk.mp4, thumbnails, result.json
    python3 stickman/director.py script.json out/ --still    -> only still sheets (out/<slug>_<lang>_sheet.jpg), no video
Exit code 3 = the AI pictures could not be drawn (free quota used up): the workflow postpones the Short.
"""
import json, math, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); KR = os.path.join(ROOT, 'kreslene')
sys.path.insert(0, HERE)
import props

VOICE = {'en': 'en-US-Chirp3-HD-Puck', 'sk': 'sk-SK-Chirp3-HD-Charon'}
BGS = ['#3a86ff', '#ffbe0b', '#ff4d6d', '#8ecae6', '#06d6a0', '#9b5de5', '#fb8500', '#4cc9f0', '#f15bb5', '#90be6d']
PATS = ['rays', 'dots', 'grid', 'stripes']
MOODS = {'happy': ('happy', 'happy'), 'shock': ('shock', 'scared'), 'wow': ('shock', 'wide'), 'sad': ('sick', 'sick'), 'angry': ('idle', 'angry'),
         'think': ('think', 'normal'), 'sick': ('sick', 'sick'), 'point': ('point', 'happy'), 'talk': ('talk', 'normal')}
FOOD = {'intro', 'think', 'eat', 'gulp', 'xray', 'stat', 'outro', 'shock', 'warning'}

def run(*a, cwd=None): print('+', ' '.join(a), flush=True); subprocess.run(a, check=True, cwd=cwd)

def obj(o, x, y, s, **kw):
    """an object: AI-drawn sticker (path) or an emoji"""
    it = {'type': 'img', 'path': o} if o.endswith('.png') else {'type': 'emoji', 'e': o}
    it.update(x=x, y=y, s=s, **kw); return it

def stick(i, pose='talk', expr='normal', x=0.5, h=0.34, y=0.965, **kw):
    it = {'type': 'stick', 'x': x, 'y': y, 'h': h, 'pose': pose, 'expr': expr, 'talk_sents': [i], 'anim': 'fade'}
    it.update(kw); return it

def beat_scene(i, b, n, prop, scene_png, hook):
    act = b.get('action', 'talk'); at = lambda plus: {'sent': i, 'plus': plus}
    sc = {'at': {'sent': i, 'plus': 0}, 'bg': BGS[i % len(BGS)], 'pattern': PATS[i % len(PATS)], 'items': []}
    it = sc['items']; sound = None
    punch = (b.get('punch') or '').strip()
    if i == 0:   # the title question: the object slams in, more of it pops around, the stickman stares
        sc.update(bg='#ff4d6d', pattern='rays', zoom=0.08); sc.pop('at')
        it += [obj(prop, 0.5, 0.27, 0.5, anim='bounce', wobble=4, wobble_hz=3, sound='boing'),
               obj(prop, 0.13, 0.2, 0.16, at=at(0.5), spin=40), obj(prop, 0.87, 0.21, 0.16, at=at(0.7), spin=-40),
               stick(i, 'shock', 'wide')]
        if hook: it.append({'type': 'punch', 'text': hook.upper(), 'x': 0.5, 'y': 0.065, 'size': 0.075, 'box': '#ffbe0b', 'at': at(0.3)})
        return sc
    if scene_png:   # any topic: the AI picture of the situation, the stickman reacts below
        pose, expr = MOODS.get(b.get('mood') or 'talk', MOODS['talk'])
        it += [{'type': 'img', 'path': scene_png, 'x': 0.5, 'y': 0.25, 's': 0.84, 'sticker': True, 'anim': 'pop', 'rot': -2, 'float': False},
               stick(i, pose, expr, x=0.5 + 0.1 * math.sin(i * 1.7), h=0.3)]
        sound = {'shock': 'boing', 'wow': 'boing', 'happy': 'ding', 'sad': 'groan', 'sick': 'groan'}.get(b.get('mood'))
    elif act == 'think':
        it += [{'type': 'shape', 'shape': 'circle', 'x': 0.55, 'y': 0.25, 'w': 0.5, 'color': '#ffffff'},
               {'type': 'shape', 'shape': 'circle', 'x': 0.42, 'y': 0.47, 'w': 0.06, 'color': '#ffffff', 'at': at(0.1)},
               obj(prop, 0.55, 0.25, 0.32, at=at(0.4), anim='bounce'), stick(i, 'think', 'normal', x=0.4)]
        sound = 'tap'
    elif act == 'eat':
        it += [obj(prop, 0.5, 0.26, 0.42, anim='bounce', wobble=6),
               obj(prop, 0.62, 0.71, 0.13, at=at(0.4), wobble=14, wobble_hz=10, float=False), stick(i, 'eat', 'happy', x=0.44)]
        sound = 'chomp'
    elif act == 'gulp':
        it += [stick(i, 'idle', 'wide', h=0.4, xray={'prop': prop, 'n': 3, 'bubbles': True})]; sound = 'sip'
    elif act in ('xray',):
        sc.update(bg='#0b2545', pattern='grid', zoom=0.1)
        it += [stick(i, 'belly', 'wide', h=0.46, y=0.99, xray={'prop': prop, 'n': 9, 'bubbles': True, 'swell_to': 1.45})]; sound = 'whoosh'
    elif act == 'sick':
        sc['bg'] = '#90be6d'
        it += [obj('🤢', 0.5, 0.25, 0.3, anim='bounce'), stick(i, 'sick', 'sick', tint=[0.75, 0.95, 0.65, 1], extras=['sweat'])]; sound = 'groan'
    elif act == 'hot':
        sc['bg'] = '#fb8500'
        it += [obj('🔥', 0.25, 0.27, 0.22, wobble=8), obj('🔥', 0.5, 0.22, 0.3, wobble=8, at=at(0.2)), obj('🔥', 0.75, 0.27, 0.22, wobble=8, at=at(0.4)),
               stick(i, 'shock', 'wide', tint=[1, 0.6, 0.55, 1], extras=['steam', 'sweat'])]; sound = 'steam'
    elif act == 'shock':
        it += [obj(prop, 0.5, 0.26, 0.48, anim='bounce', wobble=10, wobble_hz=12), stick(i, 'shock', 'scared')]; sound = 'boing'
    elif act == 'run':
        it += [obj('🚽', 0.82, 0.8, 0.2), stick(i, 'run', 'scared', x=0.2, xs=[[None, 0.15], [at(1.6), 0.62]], extras=['sweat'])]; sound = 'whoosh'
    elif act == 'toilet':
        sc['bg'] = '#8ecae6'
        it += [obj('🧻', 0.78, 0.25, 0.2, spin=30), stick(i, 'sit', 'sick', set=['toilet_under'], extras=['sweat'], tint=[0.85, 0.95, 0.75, 1])]; sound = 'groan'
    elif act == 'doctor':
        sc['bg'] = '#06d6a0'
        it += [obj('🩺', 0.72, 0.24, 0.24), stick(i, 'sick', 'sick', x=0.3, h=0.32, talk_sents=[]),
               stick(i, 'talk', 'normal', x=0.72, h=0.34, flip=True, extras=['cap_doctor'])]; sound = 'ding'
    elif act == 'hospital':
        sc['bg'] = '#a8dadc'
        it += [obj('🏥', 0.28, 0.2, 0.26), stick(i, 'lie', 'sick', x=0.6, y=0.86, h=0.26, lie=True, set=['monitor'])]; sound = 'camera_beep'
    elif act == 'faint':
        it += [obj(prop, 0.5, 0.25, 0.36, wobble=10), obj('💫', 0.75, 0.16, 0.18, spin=90, at=at(0.4)),
               stick(i, 'faint', 'spiral', fall=0.9, talk=False)]; sound = 'oof'
    elif act == 'clock':
        it += [obj('⏰', 0.5, 0.25, 0.4, wobble=12, wobble_hz=14), stick(i, 'idle', 'sleep')]
        if not punch and b.get('time'): punch = b['time']
        sound = 'tick'
    elif act == 'stat':
        k = max(3, min(int(b.get('count') or 12), 24)); cols = 6 if k > 12 else 4; size = 0.13 if k > 12 else 0.17
        for j in range(k):
            it.append(obj(prop, 0.5 + (j % cols - (cols - 1) / 2) * size * 1.05, 0.08 + (j // cols) * size * 0.58, size, at=at(0.2 + j * 0.1), sfx=j % 3 == 0))
        if b.get('count') and not punch: it.append({'type': 'counter', 'to': int(b['count']), 'x': 0.5, 'y': 0.43, 'size': 0.1, 'box': '#1b1712', 'color': '#ffbe0b', 'at': at(0.2), 'dur': min(2.0, 0.1 * k)})
        it.append(stick(i, 'shock', 'wide', x=0.5))
    elif act == 'happy':
        it += [{'type': 'confetti', 'at': at(0.1)}, obj(prop, 0.5, 0.25, 0.36, anim='bounce'), stick(i, 'happy', 'happy')]; sound = 'ding'
    elif act == 'warning':
        sc['bg'] = '#e63946'
        it += [obj(prop, 0.5, 0.25, 0.34), obj('🚫', 0.5, 0.25, 0.46, at=at(0.5), sticker=False), stick(i, 'point', 'angry')]; sound = 'record_scratch'
    elif act == 'explode':
        sc.update(bg='#ffbe0b', pattern='rays')
        it += [obj('💥', 0.5, 0.26, 0.62, anim='bounce'), stick(i, 'shock', 'x', tint=[0.55, 0.5, 0.45, 1])]
        if not punch: punch = 'BOOM!'
    elif act == 'outro':
        sc.update(pattern='rays')
        it += [obj('👍', 0.3, 0.24, 0.26, anim='bounce'), obj('🔔', 0.7, 0.24, 0.26, at=at(0.5), wobble=18, wobble_hz=9), stick(i, 'wave', 'happy')]; sound = 'ding'
    else:   # talk / intro and anything unknown
        it += [obj(prop, 0.5, 0.26, 0.42, anim='bounce'), stick(i, 'point', 'happy')]
    if b.get('number'):   # {"to": 10000, "prefix": "", "suffix": " €"}
        nb = b['number']; it.append({'type': 'counter', 'to': nb.get('to', 0), 'prefix': nb.get('prefix', ''), 'suffix': nb.get('suffix', ''),
                                     'x': 0.5, 'y': 0.07, 'size': 0.1, 'box': '#1b1712', 'color': '#ffbe0b', 'at': at(0.2)})
    elif punch:
        it.append({'type': 'punch', 'text': punch.upper()[:24], 'x': 0.5, 'y': 0.07, 'size': 0.075, 'box': '#ffffff', 'at': at(0.25)})
    if sound: it[0]['sound'] = sound
    return sc

def make_thumb(obj_png, text, out_jpg, bg='#3a86ff', W=1080, H=1920):
    """thumbnail like the best educational ones: 2 short lines (white + yellow) on top, the object huge in the middle,
    the shocked stickman big in the corner with a red arrow pointing at it"""
    import cairo, stick as SK
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    r, g_, b_ = (int(bg[1:3], 16) / 255, int(bg[3:5], 16) / 255, int(bg[5:7], 16) / 255)
    g = cairo.RadialGradient(W * 0.5, H * 0.45, 40, W * 0.5, H * 0.5, H * 0.75)
    g.add_color_stop_rgb(0, min(1, r * 1.25 + 0.1), min(1, g_ * 1.25 + 0.1), min(1, b_ * 1.25 + 0.1)); g.add_color_stop_rgb(1, r * 0.25, g_ * 0.25, b_ * 0.3)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.save(); c.translate(W / 2, H * 0.47)
    for k in range(18):   # soft rays
        a = k * math.pi / 9; c.move_to(0, 0); c.arc(0, 0, H, a, a + math.pi / 18); c.close_path(); c.set_source_rgba(1, 1, 1, 0.05); c.fill()
    for k, rr in enumerate((330, 430, 530)): c.arc(0, 0, rr, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.07 - k * 0.015); c.set_line_width(14); c.stroke()
    c.restore()
    ox, oy, osz = W * 0.55, H * 0.47, W * 0.78   # the object
    if obj_png and obj_png.endswith('.png'):
        o = cairo.ImageSurface.create_from_png(obj_png); k = osz / max(o.get_width(), o.get_height())
        c.save(); c.translate(ox, oy); c.rotate(-0.06); c.scale(k, k); c.translate(-o.get_width() / 2, -o.get_height() / 2)
        c.set_source_surface(o, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    elif obj_png: SK.emoji(c, obj_png, ox, oy, osz * 0.8, -0.06)
    s_ = H * 0.62   # the stickman, big, bottom left, cut by the frame
    SK.draw_stickman(c, W * 0.2, H + s_ * 0.42, s_, SK.POSES['shock'], 'scared', 0.3, 0.6, (1, 1, 1, 1), None, False, ('sweat',))
    x0, y0, x1, y1 = W * 0.36, H * 0.83, W * 0.5, H * 0.66   # red arrow to the object
    for pas, (lw, col) in enumerate(((44, (0.05, 0.05, 0.05)), (28, (0.9, 0.12, 0.14)))):
        c.move_to(x0, y0); c.line_to(x1, y1); c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        a = math.atan2(y1 - y0, x1 - x0); hl = 80 + 14 * (1 - pas)
        c.move_to(x1 + math.cos(a) * 20 * (1 - pas), y1 + math.sin(a) * 20 * (1 - pas))
        c.line_to(x1 - hl * math.cos(a - 0.5), y1 - hl * math.sin(a - 0.5)); c.line_to(x1 - hl * math.cos(a + 0.5), y1 - hl * math.sin(a + 0.5)); c.close_path(); c.fill()
    words = re.sub(r'[^\w\s?!.,:%€$-]', '', text).strip().upper().split() or ['WHAT', 'IF?']
    half = max(1, len(words) // 2) if len(words) > 2 else 1
    lines = [' '.join(words[:half]), ' '.join(words[half:])] if len(words) > 1 else [words[0]]
    c.select_font_face('Poppins', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_line_join(cairo.LINE_JOIN_ROUND)
    y = H * 0.1
    for k, ln in enumerate(lines):
        size = 190; c.set_font_size(size); e = c.text_extents(ln)
        if e.x_advance > W * 0.92: size *= W * 0.92 / e.x_advance; c.set_font_size(size); e = c.text_extents(ln)
        y += size * 0.95; x = W / 2 - e.x_advance / 2
        c.move_to(x + 8, y + 10); c.text_path(ln); c.set_source_rgba(0, 0, 0, 0.45); c.fill()
        c.move_to(x, y); c.text_path(ln); c.set_source_rgb(0.06, 0.06, 0.06); c.set_line_width(size * 0.2); c.stroke_preserve()
        c.set_source_rgb(*((1, 0.84, 0.0) if k == len(lines) - 1 else (1, 1, 1))); c.fill(); y += size * 0.12
    png = out_jpg[:-4] + '.png'; surf.write_to_png(png)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-q:v', '2', out_jpg], check=True); os.remove(png)

def main():
    script = json.load(open(sys.argv[1], encoding='utf8')); od = os.path.abspath(sys.argv[2]); os.makedirs(od, exist_ok=True)
    still_only = '--still' in sys.argv; slug = script.get('slug', 'what_if'); beats = script['beats']
    # --- AI pictures: main object + per-beat objects + situation pictures (max 8 per video)
    budget = [8]
    def pic(fn, desc):
        if not desc or budget[0] <= 0: return None
        budget[0] -= 1; return fn(desc)
    main = pic(props.sticker_path, script.get('main_draw'))
    objs, scenes, asked = {}, {}, 0
    for i, b in enumerate(beats):
        if i > 0 and b.get('scene'):
            asked += 1; p = pic(props.scene_path, b['scene'])
            if p: scenes[i] = p
    for i, b in enumerate(beats):
        if b.get('draw'): objs[i] = pic(props.sticker_path, b['draw'])
    if (script.get('main_draw') and not main) or (asked and len(scenes) < (asked + 1) // 2):
        print(f'PICTURES MISSING: main={bool(main)} scenes {len(scenes)}/{asked} -> postpone', flush=True); sys.exit(3)
    fallback = script.get('prop') or beats[0].get('prop') or '🤔'
    def prop_of(i, b):
        return objs.get(i) or (main if (i == 0 or b.get('action') in FOOD) else None) or b.get('prop') or main or fallback
    res = {'videos': {}}
    for lang in (script.get('langs') or ('en', 'sk')):   # "langs": ["sk"] = Slovak-only Short (owner, 2026-12-11)
        name = f'stick_{slug}_{lang}'; work = os.path.join(KR, 'videos', name)
        shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
        lines = [{'text': b[lang], **({'rate': 1.25} if i == 0 else {})} for i, b in enumerate(beats)]
        json.dump(lines, open(os.path.join(work, 'script.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        S = {'format': 'short', 'music': {'track': 'score', 'mood': 'day', 'bpm': 120, 'seed': len(slug), 'level': 0.3}, 'sting': False,
             'caption_y': 0.53, 'scenes': [beat_scene(i, b, len(beats), prop_of(i, b), scenes.get(i), script.get(f'hook_{lang}', '')) for i, b in enumerate(beats)]}
        json.dump(S, open(os.path.join(work, 'scenes.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        run(sys.executable, os.path.join(KR, 'voice.py'), work, '--lang', lang, '--voice', VOICE[lang], '--align', 'whisper', '--grate', '1.1')
        words = json.load(open(os.path.join(work, 'audio', 'vo.words.json'), encoding='utf8'))
        starts = {}
        for w in words: starts.setdefault(w['sent'], w['s'])
        make_thumb(main or prop_of(0, beats[0]), script.get(f'thumb_{lang}') or script.get(f'hook_{lang}') or script.get(f'title_{lang}', ''),
                   os.path.join(od, f'{slug}_{lang}_thumb.jpg'), BGS[len(slug) % len(BGS)])
        if still_only:
            ts = sorted({round(starts[k] + 0.9, 2) for k in starts})
            run(sys.executable, os.path.join(KR, 'render.py'), work, '--still', ','.join(map(str, ts)), '--sheet', os.path.join(od, f'{slug}_{lang}_sheet.jpg'), '--cols', '5')
            continue
        run(sys.executable, os.path.join(KR, 'render.py'), work, '--out', 'raw.mp4')
        out = os.path.join(od, f'{slug}_{lang}.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(work, 'raw.mp4'), '-c', 'copy', '-movflags', '+faststart', out], check=True)
        res['videos'][lang] = out; res['duration'] = round(words[-1]['e'] + 0.9, 1)
    json.dump(res, open(os.path.join(od, 'result.json'), 'w'))

if __name__ == '__main__':
    main()
