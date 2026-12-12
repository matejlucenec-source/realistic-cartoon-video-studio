#!/usr/bin/env python3
"""Free daily builder (owner, 2026-12-12): item JSON (from daily/write.py or written by Claude in daily/queue/) -> finished Short.

    python3 daily/build.py <item.json> <outdir>
Steps: script.json -> voice (Google Chirp, word timings) -> scenes.json in the look of the owner's best Shorts (round-headed cartoon
'you' in a drawn set, drawn props from props.py/props2.py, a FLUX sticker when no prop fits, punch words, counters, shakes, loop tail)
-> render.py -> qa_check.py (writes KONTROLA_OK only on a pass) -> vertical cover -> popisy.md (one block per platform) -> result.json.
StoryBox uses the drawn animal cast instead of the 'you' character. Engine: daily/engine (a copy of kreslene-videa).
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ENG = os.path.join(HERE, 'engine')
sys.path.insert(0, os.path.join(HERE, '..', 'stickman'))

def run(cmd, **kw):
    print('  $', ' '.join(str(c) for c in cmd)[:200], flush=True)
    return subprocess.run([str(c) for c in cmd], cwd=ENG, check=True, **kw)

SET_ITEMS = {
    'ring': ('#10002b', [{'type': 'ring', 'y': 0.72}]),
    'city': ('#a2d2ff', [{'type': 'city', 'y': 0.72}]),
    'sea': ('#8ecae6', [{'type': 'sea', 'y': 0.62}]),
    'space': ('#03045e', [{'type': 'space'}]),
    'hills': ('#bde0fe', [{'type': 'hills', 'y': 0.66}]),
    'road': ('#bde0fe', [{'type': 'hills', 'y': 0.6}, {'type': 'road', 'y': 0.76}]),
    'cabin': ('#e9ecef', [{'type': 'cabin'}]),
}
ROOMS = {'lab': 'lab', 'office': 'office', 'classroom': 'classroom', 'room': 'room', 'bedroom': 'bedroom', 'library': 'library',
         'studio': 'studio', 'kitchen': 'room'}
PLAIN = ['#3a0ca3', '#0b2545', '#7209b7', '#240046', '#9d0208', '#2a9d8f', '#f77f00', '#023e8a']
# a keyframe to animate each prop over its sentence (0 -> 1)
ANIM = {'rocket': 'thrust', 'glove': 'punch', 'timer': 'run', 'scroll': 'open', 'chest': 'open', 'fridge': 'open', 'humpback': 'gulp',
        'diver': 'swim', 'rover': 'drive', 'elephant': 'walk', 'rhino': 'walk', 'skeleton': 'walk', 'piano': 'play', 'violin': 'play',
        'broom': 'sweep', 'sandwich': 'unwrap', 'balloon': 'fill', 'speaker': 'loud', 'mic': 'live', 'barrel': 'shake', 'detector': 'alarm',
        'topskull': 'turn', 'wetphone': 'wet', 'splash': 'splash', 'scale': 'tip', 'mosquito': 'bend', 'duck': 'talk', 'kitten': 'talk',
        'bunny': 'talk', 'puppy': 'talk', 'probe': 'burn', 'scope': 'amp'}
FULL = {'sea', 'ring', 'cabin', 'space', 'hills', 'road', 'city', 'splash', 'rain'}   # band/full-frame props: positioned by y only
TRANS = ['push_left', 'cut', 'whip', 'zoom', 'cut', 'flash', 'push_up', 'cut']

# every channel has its own voice (owner, 2026-12-12: "Každý kanál nech má iný hlas"; Príbehobox = Charon, his pick).
# GNI = en Charon, Naučíme sa = sk Puck, Quietly Legendary = en Orus (ql/build.py).
CHANNEL_VOICE = {'pribehobox': 'sk-SK-Chirp3-HD-Charon', 'nowmation': 'en-US-Chirp3-HD-Algenib',
                 'storybox': 'en-US-Chirp3-HD-Aoede'}


def scenes_for(item, words, proj):
    span = {}
    for w in words: a, b = span.get(w['sent'], (w['s'], w['e'])); span[w['sent']] = (min(a, w['s']), max(b, w['e']))
    F = lambda n, f=0.0, plus=0.0: {'sent': n, 'plus': round((span[n][1] - span[n][0]) * f + plus, 3)}
    kids = item['channel'] == 'storybox'
    sc, texts = [], 0
    try:
        import props as SP   # stickman/props.py: FLUX stickers (free Cloudflare allowance)
    except Exception:
        SP = None
    for n, beat in enumerate(item['beats']):
        if n not in span: continue
        sh = beat.get('show') or {}
        st = sh.get('set', 'plain')
        items = []
        if st in SET_ITEMS: bg, base = SET_ITEMS[st]; items += [dict(i, instant=True) for i in base]
        elif st in ROOMS: bg = '#e9ecef'; items.append({'type': 'room', 'kind': ROOMS[st], 'instant': True})
        else: bg = PLAIN[n % len(PLAIN)]
        prop, stick = (sh.get('prop') or '').strip(), (sh.get('sticker') or '').strip()
        has_obj = False
        if prop and prop not in FULL:
            it = {'type': prop, 'x': 0.5, 'y': 0.32, 's': 0.42}
            if prop in ANIM: it['kf'] = {ANIM[prop]: [(F(n, 0.1), 0), (F(n, 0.8), 1)]}
            items.append(it); has_obj = True
        elif prop in FULL:
            items.append({'type': prop, 'y': 0.62, 'instant': True, **({'kf': {ANIM[prop]: [(F(n, 0.2), 0), (F(n, 0.9), 1)]}} if prop in ANIM else {})})
        if not has_obj and stick and SP is not None:
            p = SP.sticker_path(stick)
            if p:
                dst = os.path.join(proj, 'stickers', os.path.basename(p)); os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy(p, dst)
                items.append({'type': 'img', 'path': os.path.abspath(dst), 'x': 0.5, 'y': 0.32, 's': 0.5, 'wobble': 1}); has_obj = True
        you = sh.get('you') or {}
        if has_obj and (kids or you):   # object on the left, the character on the right (no overlap)
            items[-1]['x'] = 0.3; items[-1]['s'] = min(items[-1].get('s', 0.42), 0.38)
        elif has_obj:
            items[-1]['s'] = 0.55; items[-1]['y'] = 0.36
        if kids:
            animal = sh.get('animal') or (you.get('animal') if isinstance(you, dict) else None) or ['duck', 'kitten', 'bunny', 'puppy'][n % 4]
            items.append({'type': animal if animal in ('duck', 'kitten', 'bunny', 'puppy') else 'duck', 'x': 0.68 if has_obj else 0.5,
                          'y': 0.6, 's': 0.3, 'kf': {'talk': [(F(n), 1)]}})
        elif you or not has_obj:
            pose = you.get('pose', 'down') if isinstance(you, dict) else 'down'; expr = you.get('expr', 'wow') if isinstance(you, dict) else 'wow'
            items.append({'type': 'mascot', 'who': 'you', 'talk': False, 'x': 0.72 if has_obj else 0.5, 'y': 0.68, 's': 0.3 if has_obj else 0.36,
                          'pose': pose, 'expr': expr, 'flip': bool(has_obj)})
        num = sh.get('number')
        if isinstance(num, dict) and num.get('to') is not None and texts < 3:
            try:
                items.append({'type': 'counter', 'x': 0.5, 'y': 0.17, 'to': float(num['to']), 'prefix': num.get('prefix', ''), 'suffix': num.get('suffix', ''),
                              'size': 0.09, 'dur': 1.0, 'at': F(n, 0.15), 'box': '#ffbe0b', 'color': '#1b1712', 'sound': 'ding'}); texts += 1
            except (TypeError, ValueError): pass
        elif sh.get('text') and n > 0 and texts < 3:
            items.append({'type': 'punch', 'text': sh['text'][:40].upper(), 'x': 0.5, 'y': 0.18, 'size': 0.06, 'box': '#ffffff', 'rot': -3, 'at': F(n, 0.3)}); texts += 1
        s = dict(bg=bg, pattern='rays' if st == 'plain' else 'none', sparkles=False, items=items, transition=TRANS[n % len(TRANS)],
                 cam={'z': [({'sent': n}, 1.0), (F(n, 1.0, 0.3), 1.1)]})
        if sh.get('fx') == 'shake': s['shake_at'] = [F(n, 0.3)]; s['punch_at'] = [(F(n, 0.3), 0.08)]
        if n == 0:   # frame 0: everything already there, hook text, a sound hit
            for it in items: it['instant'] = True; it.pop('at', None)
            items.append({'type': 'punch', 'text': item.get('hook_text', '')[:40].upper(), 'x': 0.5, 'y': 0.2, 'size': 0.058, 'box': '#ffbe0b',
                          'rot': -3, 'instant': True, 'sound': 'whoosh'})
            s.pop('transition')
        else:
            s['at'] = {'sent': n}
        sc.append(s)
    last = len(item['beats']) - 1
    if last in span:   # loop tail: the last 0.3 s already show frame 0
        f0 = json.loads(json.dumps(sc[0])); f0['at'] = F(last, 1.0, 0.02); f0['transition'] = 'cut'
        for it in f0['items']: it.pop('sound', None)
        sc.append(f0)
    masc = {'you': {'shirt': '#06d6a0', 'hair': '#5a3825'}}
    return dict(format='short', mascots=masc, music={'level': 0.09}, sting=False, tail=0.3, caption_y=0.66, scenes=sc)

def popisy(item, slug):
    ch = {'nowmation': 'Nowmation (EN)', 'pribehobox': 'Príbehobox (SK Instagram)', 'storybox': 'StoryBox (EN, Made for Kids)'}[item['channel']]
    src = '\n'.join(item.get('sources', []))
    srcl = ('Sources: ' if item['lang'] == 'en' else 'Zdroje: ') + src if src else ''
    kids = '\nZaškrtni „Made for kids“ (Pre deti).' if item['channel'] == 'storybox' else ''
    trend = item.get('trend', {})
    return f"""# {item['title']} ({ch})

## YouTube Shorts
### Info
Súbor: {slug}.mp4 · Kanál: {ch} · Obálka: záber 0:01 · Téma: {trend.get('title', '')} ({trend.get('views', 0)} čítaní na Wikipédii za deň) · Napísal: {item.get('author', 'Claude')}{kids}
### Názov
{item['title']}
### Popis
{item.get('yt_desc', '')}

{srcl}

{item.get('hashtags_yt', '#Shorts')}

## YouTube Shorts: pripnutý komentár
### Text
{item.get('pinned_yt', '')}

## Instagram
### Info
Súbor: {slug}.mp4 · Obálka: nahraj cover_vertical.png
### Popis
{item.get('ig_caption', '')}
{item.get('hashtags_ig', '')}

## Instagram: pripnutý komentár
### Text
{item.get('pinned_ig', '')}

## TikTok
### Info
Súbor: {slug}.mp4 · Obálka: cover_vertical.png alebo záber 0:01
### Popis
{item.get('tt_caption', '')}
{item.get('hashtags_tt', '')}

## TikTok: pripnutý komentár
### Text
{item.get('pinned_tt', '')}
"""

SK_PROMPT = """Si prísny slovenský jazykový korektor. Toto je text, ktorý nahlas prečíta rozprávač v krátkom videu na Instagram.
Skontroluj KAŽDÚ vetu. Chyba je: slovo, ktoré by bežný Slovák v krčme alebo doma nepovedal; doslovný preklad z angličtiny
(napr. "stlačiť šok", "dať šok", "pokus o pamäti" namiesto "výskum pamäti"); zlý pád, rod, vid alebo slovosled; skákanie
medzi minulým a prítomným časom; nejasné kto komu čo robí; odkaz na niečo, čo ešte nebolo predstavené; veta bez zmyslu.
Drobné štylistické preferencie a iné možné formulácie NIE sú chyba: hlás len to, čo by rodený Slovák okamžite počul ako chybu. Ak váhaš, nie je to chyba. Vráť iba JSON: {"ok": true/false, "problems": [{"line": číslo, "bad": "...",
"why": "krátko", "fix": "celá opravená veta"}]}. Vety:
"""


def sk_gate(item, deliver):
    """Slovak language gate (owner, 2026-12-12: "stlačili najsilnejší šok" must never reach a video). Gemini reads every SK line
    before anything is voiced; real problems stop the video and go to the owner/Claude with fixes. API trouble does not block."""
    key = (os.environ.get('GEMINI_API_KEY') or '').strip().split()[0] if (os.environ.get('GEMINI_API_KEY') or '').strip() else ''
    if item.get('lang') != 'sk' or not key: return True
    import urllib.request
    lines = '\n'.join(f'{i + 1}. {b["say"]}' for i, b in enumerate(item['beats']))
    body = {'contents': [{'parts': [{'text': SK_PROMPT + lines}]}], 'generationConfig': {'temperature': 0, 'responseMimeType': 'application/json'}}
    models = []
    try:
        lst = json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models?pageSize=200',
                                                                      headers={'x-goog-api-key': key}), timeout=30))
        names = [m['name'].split('/')[-1] for m in lst.get('models', []) if 'generateContent' in m.get('supportedGenerationMethods', [])]
        print('SK gate models:', ','.join(names)[:600], flush=True)
        txt = [n for n in names if not any(x in n for x in ('tts', 'image', 'audio', 'embedding', 'live', 'robotics', 'computer'))]
        pref = ['gemini-2.5-pro', 'gemini-pro-latest', 'gemini-3.5-flash', 'gemini-2.5-flash', 'gemini-flash-latest']
        models = [m for m in pref if m in txt] + [m for m in txt if 'flash' in m and m not in pref][:3]
    except Exception as e:
        print('SK gate model list failed:', str(e)[:160], flush=True)
    def ask():
        for model in models or ['gemini-2.5-flash']:
            try:
                rq = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',
                                            data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'x-goog-api-key': key})
                r = json.load(urllib.request.urlopen(rq, timeout=120))
                return json.loads(r['candidates'][0]['content']['parts'][0]['text'])
            except Exception as e:
                print('SK gate', model, 'unavailable:', str(e)[:160].replace(key, '***'), flush=True)
        return None
    # two independent reads; only lines BOTH flag count (one model run alone flip-flops on taste)
    runs = [x for x in (ask(), ask()) if x is not None]
    if not runs: print('SK gate skipped (API)', flush=True); return True
    res = runs[0]
    flagged = [{int(p.get('line', 0)) for p in r.get('problems', []) if p.get('fix') and p.get('fix') != p.get('bad')} for r in runs]
    both = set.intersection(*flagged) if len(flagged) > 1 else flagged[0]
    probs = [p for p in res.get('problems', []) if int(p.get('line', 0)) in both and p.get('fix') != p.get('bad')]
    json.dump(res, open(os.path.join(deliver, 'sk_kontrola.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    if not probs: print('SK gate OK', flush=True); return True
    txt = '\n'.join(f'{p.get("line")}: „{p.get("bad")}“ – {p.get("why")}\n→ {p.get("fix")}' for p in probs)
    open(os.path.join(deliver, 'sk_kontrola.txt'), 'w', encoding='utf8').write(txt)
    print('SK gate FAILED\n' + txt, flush=True); return False


def main_minimal(item, outdir, slug):
    """Nowmation + Príbehobox (owner, 2026-12-12): the minimal-documentary look, engine/minimal/story.py (voice, music, render, QA)."""
    deliver = os.path.abspath(outdir); os.makedirs(deliver, exist_ok=True)
    ip = os.path.join(deliver, 'item.json'); json.dump(item, open(ip, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    if not sk_gate(item, deliver):
        print('RESULT SK LANGUAGE FAILED', slug, flush=True); return 4
    r = subprocess.run(['python3', os.path.join(ENG, 'minimal', 'story.py'), ip, deliver], cwd=os.path.join(ENG, 'minimal'), capture_output=True, text=True)
    print(r.stdout[-2500:], r.stderr[-2500:], flush=True)
    for f in ('kontrola.jpg', 'qa.json'):   # review files stay out of the Telegram package
        if os.path.exists(os.path.join(deliver, f)): shutil.move(os.path.join(deliver, f), os.path.join(deliver, 'proj', f))
    if os.path.exists(os.path.join(deliver, 'short.mp4')): shutil.move(os.path.join(deliver, 'short.mp4'), os.path.join(deliver, slug + '.mp4'))
    open(os.path.join(deliver, 'popisy.md'), 'w', encoding='utf8').write(popisy(item, slug))
    ok = os.path.exists(os.path.join(deliver, 'KONTROLA_OK'))
    json.dump({'ok': ok, 'slug': slug, 'title': item['title'], 'channel': item['channel'], 'qa': r.stdout[-1200:]},
              open(os.path.join(deliver, 'result.json'), 'w'), ensure_ascii=False)
    print('RESULT', 'OK' if ok else 'QA FAILED', slug, flush=True)
    return 0 if ok else 3


def main(item_path, outdir):
    item = json.load(open(item_path, encoding='utf8'))
    import unicodedata
    slug = re.sub(r'[^a-z0-9]+', '_', unicodedata.normalize('NFKD', item['channel'] + '_' + item.get('title', 'short')).encode('ascii', 'ignore').decode().lower())[:48].strip('_')
    if item.get('look') == 'minimal' or (item['channel'] in ('nowmation', 'pribehobox') and item['beats'] and 'bg' in item['beats'][0]):
        return main_minimal(item, outdir, slug)
    proj = os.path.abspath(os.path.join(outdir, 'proj')); os.makedirs(proj, exist_ok=True)
    json.dump([{'text': b['say'], 'say': b['tts']} if (b.get('tts') or '').strip() else b['say'] for b in item['beats']],
              open(os.path.join(proj, 'script.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    lang = item['lang']
    for grate in ('1.0', '1.05') if lang == 'en' else ('1.0',):
        run(['python3', 'voice.py', proj, '--lang', lang, '--grate', grate] + ['--voice', item.get('voice') or CHANNEL_VOICE[item['channel']]])
        words = json.load(open(os.path.join(proj, 'audio', 'vo.words.json'), encoding='utf8'))
        if words[-1]['e'] <= 44: break
    json.dump(scenes_for(item, words, proj), open(os.path.join(proj, 'scenes.json'), 'w'), ensure_ascii=False)
    run(['python3', 'render.py', proj, '--out', 'short.mp4'])
    deliver = os.path.abspath(outdir)
    series = 'storybox' if item['channel'] == 'storybox' else 'pribehobox'
    qa = subprocess.run(['python3', 'qa_check.py', proj, '--video', os.path.join(proj, 'short.mp4'), '--lang', lang, '--series', series,
                         '--deliver', deliver], cwd=ENG, capture_output=True, text=True)
    print(qa.stdout[-2500:], qa.stderr[-800:], flush=True)
    shutil.copy(os.path.join(proj, 'short.mp4'), os.path.join(deliver, slug + '.mp4'))
    # cover: the hook prop big + the cartoon viewer, two-line text like the owner's best covers
    cov = []
    cp = (item.get('cover_prop') or '').strip()
    if cp in ('glove', 'wetphone', 'rocket', 'planet', 'globe', 'skeleton', 'airliner', 'humpback', 'timer', 'crate', 'fire', 'phone', 'head') or (cp and cp.split()[0] in ('',)):
        cov.append({'type': cp, 'x': 0.5, 'y': 0.56, 's': 0.6})
    elif cp:
        try:
            import props as SP; p = SP.sticker_path(cp)
            if p: cov.append({'type': 'img', 'path': os.path.abspath(p), 'x': 0.5, 'y': 0.56, 's': 0.62})
        except Exception: pass
    if item['channel'] == 'storybox': cov.append({'type': 'duck', 'x': 0.66, 'y': 0.86, 's': 0.42})
    else: cov.append({'type': 'mascot', 'who': 'you', 'spec': {'shirt': '#06d6a0', 'hair': '#5a3825'}, 'x': 0.7, 'y': 1.16, 's': 0.5, 'pose': 'up', 'expr': 'wow', 'talk': False, 'flip': True})
    json.dump(cov, open(os.path.join(proj, 'cover_items.json'), 'w'))
    run(['python3', 'cover.py', '--l1', item.get('cover_l1', 'WAIT'), '--l2', item.get('cover_l2', 'WHAT?!'), '--items', os.path.join(proj, 'cover_items.json'),
         '--nohost', '--bg', '#10002b', '--glow', '#ff4d6d', '--accent', '#ffbe0b', '--out', os.path.join(deliver, 'cover_vertical.png')])
    open(os.path.join(deliver, 'popisy.md'), 'w', encoding='utf8').write(popisy(item, slug))
    ok = os.path.exists(os.path.join(deliver, 'KONTROLA_OK'))
    json.dump({'ok': ok, 'slug': slug, 'title': item['title'], 'channel': item['channel'], 'qa': qa.stdout[-1200:]},
              open(os.path.join(deliver, 'result.json'), 'w'), ensure_ascii=False)
    print('RESULT', 'OK' if ok else 'QA FAILED', slug, flush=True)
    return 0 if ok else 3

if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
