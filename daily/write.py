#!/usr/bin/env python3
"""Free daily script writer: current trends + evergreen experiments -> source article -> checked bilingual Short + picture plan.

    python3 daily/write.py <channel> <out_item.json> [--date YYYY-MM-DD]
channel: nowmation (EN "what happens to YOU if..." on today's trend) | pribehobox (SK, any current topic, facts only) |
         storybox (EN kids, gentle learning story; may borrow a cute trending animal)
Uses Cloudflare Workers AI (env CLOUDFLARE_ACCOUNT_ID + CLOUDFLARE_API_TOKEN). Topics are selected from Wikimedia's latest
page-view lists plus a curated evergreen experiment list. Factual claims are checked against the selected Wikipedia article in
English and Slovak; unsupported claims must be corrected or generation fails.
Items written by Claude by hand (daily/queue/) use the same format and always win over this writer.
"""
import argparse, datetime, json, os, re, sys, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
UA = {'User-Agent': 'nowmation-daily/1.0 (owner channel research)'}
MODELS = [m for m in [os.environ.get('CF_TEXT_MODEL'), '@cf/openai/gpt-oss-120b', '@cf/meta/llama-3.3-70b-instruct-fp8-fast'] if m]

def _get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))

def llm(system, user, max_tokens=3500):
    acc, tok = os.environ['CLOUDFLARE_ACCOUNT_ID'].strip(), os.environ['CLOUDFLARE_API_TOKEN'].strip()
    last = None
    for model in MODELS:
        for body in ({'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}], 'max_tokens': max_tokens, 'temperature': 0.6},
                     {'instructions': system, 'input': user, 'reasoning': {'effort': 'low'}}):
            try:
                req = urllib.request.Request(f'https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{model}', data=json.dumps(body).encode(),
                                             headers={'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json'})
                r = json.load(urllib.request.urlopen(req, timeout=240)).get('result') or {}
                txt = r.get('response')
                if txt is None and r.get('choices'): txt = r['choices'][0].get('message', {}).get('content')
                if txt is None and r.get('output'):
                    txt = ''.join(c.get('text', '') for o in r['output'] if isinstance(o, dict) for c in (o.get('content') or []) if isinstance(c, dict))
                if txt:
                    print(f'  llm {model}: {len(txt)} chars', flush=True)
                    return txt if isinstance(txt, str) else json.dumps(txt)
            except Exception as e:
                last = e; print(f'  llm {model} failed: {str(e)[:160]}', flush=True)
    raise RuntimeError(f'no model answered: {last}')

def parse_json(txt):
    m = re.search(r'\{.*\}', txt, re.S)
    if not m: raise ValueError('no JSON in answer')
    raw = m.group(0)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        fixed = re.sub(r',\s*([}\]])', r'\1', raw)                         # trailing commas
        fixed = re.sub(r'}\s*\n\s*{', '},\n{', fixed)                        # missing comma between objects
        fixed = re.sub(r'"\s*\n\s*"', '",\n"', fixed)                        # missing comma between strings
        try:
            return json.loads(fixed)
        except json.JSONDecodeError:
            from json_repair import repair_json                                  # pip json-repair: fixes what models break
            out = repair_json(raw, return_objects=True)
            if isinstance(out, dict) and out: return out
            raise


def llm_json(system, user, max_tokens=3500, tries=3):
    """ask, parse; on broken JSON ask again (models sometimes drop a comma in long answers)"""
    last = None
    for k in range(tries):
        txt = llm(system, user if k == 0 else user + '\n\nIMPORTANT: answer with ONE complete, valid JSON object only (check every comma).', max_tokens)
        try:
            return parse_json(txt)
        except Exception as e:
            last = e; print(f'  broken JSON ({e}), asking again', flush=True)
    raise RuntimeError(f'model kept returning broken JSON: {last}')

# ---------- trends + article ----------
SKIP = ('Main Page', 'Hlavná stránka', 'Special:', 'Špeciálne:', 'Wikipedia:', 'Wikipédia:', 'Portal:', 'File:', 'Deaths in', 'Úmrtia', 'List of', 'Zoznam')
def trends(lang, day, n=25):
    u = f'https://wikimedia.org/api/rest_v1/metrics/pageviews/top/{lang}.wikipedia/all-access/{day:%Y/%m/%d}'
    arts = _get(u)['items'][0]['articles']
    return [(a['article'].replace('_', ' '), a['views']) for a in arts if not a['article'].replace('_', ' ').startswith(SKIP)][:n]

def article(lang, title, maxc=7000):
    q = urllib.parse.urlencode({'action': 'query', 'prop': 'extracts', 'explaintext': 1, 'redirects': 1, 'format': 'json', 'titles': title})
    pages = _get(f'https://{lang}.wikipedia.org/w/api.php?{q}')['query']['pages']
    txt = next(iter(pages.values())).get('extract', '')
    return re.sub(r'\n{2,}', '\n', txt)[:maxc]

# ---------- picture vocabulary the builder understands ----------
SETS = ['ring', 'lab', 'office', 'classroom', 'room', 'bedroom', 'library', 'studio', 'city', 'sea', 'space', 'hills', 'road', 'cabin',
        'kitchen', 'plain']
PROPS = ('planet globe probe rocket ship sea rain flash city factory building road signpost island tree hills fire smoke boom desk chest '
         'crate jail scroll scale ruler head ear mic phone speaker barrel voyager rover scope gut balloon broom sandwich bone skeleton '
         'stairs detector arm cactus mosquito rhino duck kitten bunny puppy hand piano violin paintpot easel brush fruit airliner cabin '
         'plugdoor elephant pressbox fridge humpback diver boat hud wetphone ricebowl timer splash glove ring topskull').split()
POSES = ['down', 'up', 'point', 'hips', 'shrug', 'think', 'present', 'wave', 'nono']
EXPRS = ['happy', 'wow', 'sad', 'think', 'angry', 'smug', 'flat', 'grin', 'cool', 'mad']

CHANNELS = {
    'nowmation': dict(lang='en', trend_langs=['en'], name='Nowmation', rules="""Channel Nowmation (English, US audience): cartoon Shorts "What happens if..." about TODAY'S most-read news subject.
Angle: what the subject means for YOU, the viewer: your body, your safety, your money, your phone, your life (e.g. a heavyweight fight ->
what one punch does to your brain; a record video game -> what a game that size costs; a viral zoo animal -> why it behaves like that).
Hard limits: no political opinions or campaigning, no religion, nothing adult, no gore, no sensational true crime about real victims,
no medical advice. Real people only as neutral facts."""),
    'pribehobox': dict(lang='sk', trend_langs=['sk', 'en'], name='Príbehobox', rules="""Kanál Príbehobox (slovenský Instagram): krátke kreslené videá o NAJAKTUÁLNEJŠEJ téme dňa, akákoľvek téma vrátane politiky a zločinu.
Len fakty z dodaného článku; "podozrivý / obvinený", kým nie je rozsudok; nikdy nestranícky, žiadna agitácia, žiadne krvavé detaily,
úcta k obetiam, žiadne špekulácie ako fakt. Píš po slovensky, hovorovo, správna gramatika a pády, oslovuj "ty"."""),
    'storybox': dict(lang='en', trend_langs=['en'], name='StoryBox', rules="""Channel StoryBox (English, MADE FOR KIDS, ages 3-7): a gentle little story with the drawn animal cast (duck, kitten, bunny,
puppy) and ONE learning goal (counting, colours, shapes, opposites, animal sounds or homes, kindness, sharing). A cute animal from today's
trends may inspire the story, but never news, danger, peril, sadness or scary things. Slow, clear, friendly words; end with what we learned.
No subscribe or follow ask, no pressure, no brands."""),
}

SYSTEM = """You write one native vertical YouTube Short / Reel / TikTok (30-40 seconds) for the channel described below, and its picture plan.
{rules}

VIRAL RULES (follow all):
- Frame 0 and the FIRST sentence are the strongest claim of the video: 5-10 words, a hard claim about the viewer or the stakes, no intro,
  no "today", no "so", no "hi". The hook_text (3-7 words, on screen from frame 0) compresses it; most interesting word first; keeps the number.
- 9-13 sentences, 80-105 words in total, 3-14 words per sentence, present tense, every sentence is one picture.
- Around sentence 3-4 a TURN ("But...") that raises the stakes; one surprising fact with a real number from the article; payoff shown.
- The LAST sentence must flow straight back into the FIRST sentence so the Short loops (e.g. last "So the next time X happens, remember..." ->
  first sentence). No subscribe/follow/like ask anywhere. Never "thanks for watching".
- FACTS: use ONLY facts stated in the ARTICLE below (numbers exactly as written there). Never invent numbers, quotes, studies or names.
  General knowledge sentences are allowed only when they are common sense (e.g. "your brain floats in fluid").
- PRONUNCIATION (the voice is a Slovak/English text-to-speech engine): when a sentence contains English or foreign names, brands,
  abbreviations, roman numerals or symbols, add "tts": the same sentence written exactly as a native speaker of the channel's
  language says it aloud (Slovak examples: "GTA VI" -> "dží tí ej šesť", "iPhone" -> "ajfón", "Netflix" -> "netflix", "NASA" -> "nasa",
  "FBI" -> "ef bí áj", "3,4 %" -> "tri celé štyri percenta"). "say" stays correctly spelled (it becomes the captions).
- Each sentence gets a picture plan "show":
  set: one of {sets} (background);
  prop: one drawn prop from this list or "" : {props};
  sticker: if no prop fits, a short English description of ONE object to draw as a cartoon sticker (never a person, never a logo), else "";
  you: the cartoon viewer character, {{"pose": one of {poses}, "expr": one of {exprs}}} or null (StoryBox: use "animal": duck|kitten|bunny|puppy instead);
  text: optional on-screen words (max 5) for a key number or word, else "" (at most 3 texts in the whole video);
  number: optional {{"to": 770, "prefix": "", "suffix": " LB"}} when a number is the point of the sentence, else null;
  fx: "shake" for an impact, else "".
  Vary the sets and props: never the same set + prop more than 2 times.
Return ONLY JSON:
{{"subject": "...", "angle": "...", "title": "YouTube Shorts title <=60 chars, like a search query", "hook_text": "...",
 "cover_l1": "2-3 WORDS", "cover_l2": "1-3 WORDS (yellow line)", "cover_prop": "a prop from the list or a sticker description",
 "beats": [{{"say": "...", "tts": "", "show": {{"set": "...", "prop": "...", "sticker": "", "you": {{"pose": "...", "expr": "..."}}, "text": "", "number": null, "fx": ""}}}}],
 "yt_desc": "2 sentences, keyword early", "ig_caption": "138-150 chars + a real question", "tt_caption": "50-120 chars",
 "pinned_yt": "...", "pinned_ig": "...", "pinned_tt": "...",
 "hashtags_yt": "#Shorts + 2-4 niche tags", "hashtags_ig": "3-5 niche tags", "hashtags_tt": "3-5 niche tags"}}
All texts in the channel's language ({lang})."""

CHECK = """You are a strict fact checker. ARTICLE is the only allowed source. For every numbered SENTENCE decide:
ok (supported by the article or plain common sense), or bad (a claim, number, name, date or cause not in the article, or stated more strongly).
Return ONLY JSON: {"bad": [{"i": <number>, "why": "...", "fix": "a corrected sentence of similar length that the article supports, or an empty string to drop it"}]}"""

PICK = """From today's most-read Wikipedia subjects (title, views), pick the ONE subject with the most views that has a strong angle for the
channel below. Skip pages that break the channel's hard limits, pure list pages and subjects with no possible angle.
{rules}
Return ONLY JSON: {{"title": "<exact title from the list>", "angle": "one sentence", "hook": "a first sentence of 5-10 words"}}"""

def done_subjects():
    p = os.path.join(HERE, 'done', 'log.txt')
    return open(p, encoding='utf8').read().lower() if os.path.exists(p) else ''

GOALS = ['counting to five with apples', 'colours of the rainbow', 'big and small', 'up and down', 'sharing toys', 'saying sorry',
         'where animals live', 'animal sounds on the farm', 'shapes: circle, square, triangle', 'fast and slow', 'hot and cold',
         'washing hands', 'brushing teeth', 'helping a friend', 'counting ducklings', 'day and night', 'the four seasons',
         'taking turns', 'kind words', 'counting stars', 'full and empty', 'in and out', 'loud and quiet', 'naming fruits']

def batch_stories():
    """StoryBox scripts written offline (owner pastes Gemini batches; daily/storybox_batch*.md). Each: (title, block text)."""
    out = []
    for f in sorted(os.listdir(HERE)):
        if f.startswith('storybox_batch') and f.endswith('.md'):
            txt = open(os.path.join(HERE, f), encoding='utf8').read()
            for m in re.finditer(r'=== STORY \d+: (.+?) ===\n(.*?)(?=\n---|\n=== STORY|\Z)', txt, re.S):
                out.append((m.group(1).strip(), m.group(2)))
    return out


BATCH_PROMPT = """Turn this finished children's story into the JSON plan of the system prompt. Keep every numbered SCRIPT line as one beat
"say", word for word (drop nothing, add nothing). Use the [brackets] to choose each beat's "show" (set, animal, prop, text). title = the
YOUTUBE TITLE line; hook_text = 3-5 words from line 1; cover_l1/cover_l2 = 2-3 friendly words each."""


def write_story(cfg, day):
    done = done_subjects()
    for title, block in batch_stories():
        if title.lower() in done: continue
        sysmsg = SYSTEM.format(rules=cfg['rules'], sets=', '.join(SETS), props=', '.join(PROPS), poses=', '.join(POSES), exprs=', '.join(EXPRS), lang='en')
        item = llm_json(sysmsg, BATCH_PROMPT + '\n\nSTORY: ' + title + '\n' + block)
        lines = re.findall(r'^\d+\. (.+?) \[', block, re.M)
        if lines and len(item.get('beats', [])) == len(lines):
            for b, l in zip(item['beats'], lines): b['say'] = l.strip()   # the reviewed text wins over any model rewording
        item.update(channel='storybox', lang='en', date=f'{day:%Y-%m-%d}', author='Gemini batch (owner) + Cloudflare AI picture plan',
                    trend={'title': title, 'views': 0, 'wiki': ''}, sources=[])
        return item
    goal = next((g for g in GOALS[day.toordinal() % len(GOALS):] + GOALS if g not in done), GOALS[0])
    sysmsg = SYSTEM.format(rules=cfg['rules'], sets=', '.join(SETS), props=', '.join(PROPS), poses=', '.join(POSES), exprs=', '.join(EXPRS), lang='en')
    sysmsg = sysmsg.replace('FACTS: use ONLY facts stated in the ARTICLE below', 'FACTS: only true, simple things a small child can learn')
    item = llm_json(sysmsg, f'LEARNING GOAL: {goal}\nWrite a gentle story Short for small children (no hook drama, a friendly question as the first line).')
    words = sum(len(b['say'].split()) for b in item['beats'])
    if not 65 <= words <= 125: raise RuntimeError(f'{words} words (needs 65-125)')
    item.update(channel='storybox', lang='en', date=f'{day:%Y-%m-%d}', author='auto (Cloudflare AI)', trend={'title': goal, 'views': 0, 'wiki': ''}, sources=[])
    return item

def write(channel, day):
    cfg = CHANNELS[channel]; lang = cfg['lang']
    if channel == 'storybox':
        return write_story(cfg, day)
    cands = []
    for tl in cfg['trend_langs']:
        try: cands += [(tl, t, v) for t, v in trends(tl, day)]
        except Exception as e: print('  trends', tl, e, flush=True)
    done = done_subjects()
    cands = [c for c in cands if c[1].lower() not in done]
    if not cands: raise RuntimeError('no trends')
    listing = '\n'.join(f'{tl}: {t} ({v})' for tl, t, v in cands[:30])
    pick = llm_json(PICK.format(rules=cfg['rules']), listing, 600)
    hit = next((c for c in cands if c[1].lower() == pick.get('title', '').lower()), cands[0])
    src_lang, title, views = hit
    text = article(src_lang, title)
    if len(text) < 800: raise RuntimeError(f'article too short: {title}')
    print(f'  subject: {title} ({views} views, {src_lang}) angle: {pick.get("angle")}', flush=True)
    sysmsg = SYSTEM.format(rules=cfg['rules'], sets=', '.join(SETS), props=', '.join(PROPS), poses=', '.join(POSES), exprs=', '.join(EXPRS), lang=lang)
    user = f'SUBJECT: {title}\nSUGGESTED ANGLE: {pick.get("angle", "")}\nSUGGESTED HOOK: {pick.get("hook", "")}\n\nARTICLE ({src_lang}.wikipedia.org):\n{text}'
    item = llm_json(sysmsg, user)
    for attempt in range(3):
        sents = '\n'.join(f'{i}. {b["say"]}' for i, b in enumerate(item['beats']))
        bad = llm_json(CHECK, f'ARTICLE:\n{text}\n\nSENTENCES:\n{sents}', 1500).get('bad', [])
        if not bad: break
        if attempt == 2: raise RuntimeError('fact check still failing after two fixes: ' + '; '.join(b.get('why', '') for b in bad)[:300])
        print(f'  fact check: {len(bad)} sentence(s) fixed', flush=True)
        for b in sorted(bad, key=lambda b: -int(b['i'])):
            i = int(b['i'])
            if 0 <= i < len(item['beats']):
                if b.get('fix'): item['beats'][i]['say'] = b['fix']
                elif i not in (0, len(item['beats']) - 1): item['beats'].pop(i)
    words = sum(len(b['say'].split()) for b in item['beats'])
    if not 65 <= words <= 125: raise RuntimeError(f'{words} words (needs 65-125)')
    if any(re.search(r'\b(subscribe|follow (us|for)|daj odber|sleduj nás)\b', b['say'], re.I) for b in item['beats']):
        item['beats'] = [b for b in item['beats'] if not re.search(r'\b(subscribe|follow (us|for)|daj odber|sleduj nás)\b', b['say'], re.I)]
    item.update(channel=channel, lang=lang, date=f'{day:%Y-%m-%d}', author='auto (Cloudflare AI)',
                trend={'title': title, 'views': views, 'wiki': src_lang},
                sources=[f'https://{src_lang}.wikipedia.org/wiki/' + urllib.parse.quote(title.replace(' ', '_'))])
    return item


# ================= PAIR: one story, Nowmation (EN) + Príbehobox (SK), minimal-documentary look (owner, 2026-12-12) =================
# Owner: "nech tam sú hlavne tie pokusy" + "jedno video vždy po anglicky aj slovensky" + any viral topic (history, what-if, animals).
EXPERIMENTS = [
    'Asch conformity experiments', 'Milgram experiment', 'Stanford prison experiment', 'Marshmallow experiment', 'Still face experiment',
    'Rat Park', 'Behavioral sink', 'Bystander effect', 'Little Albert experiment', 'Robbers Cave experiment', 'Pygmalion effect',
    'Hawthorne effect', 'Cognitive dissonance', 'Invisible gorilla test', 'Mere-exposure effect', 'Ultimatum game', 'Dunning–Kruger effect',
    'Ben Franklin effect', 'Zeigarnik effect', 'IKEA effect', 'Endowment effect', 'Halo effect', 'Bobo doll experiment',
    'Facial feedback hypothesis', 'Placebo', 'Randy Gardner (sleep)', 'Ringelmann effect', 'Hedonic treadmill', 'Learned helplessness',
    'Super-chicken model', 'Pecking order', 'Mirror test', 'Capuchin monkey fairness experiment', 'Pavlovian conditioning',
    'Superstition in the pigeon', 'Good Samaritan experiment', 'Harlow\'s monkeys', 'Loftus and Palmer', 'Misinformation effect',
    'Spotlight effect', 'Choice overload', 'Decoy effect', 'Anchoring effect', 'Framing effect (psychology)', 'Broken windows theory',
    'Wolves of Yellowstone', 'Clever Hans', 'Lazarus taxon', 'Pratfall effect', 'Benjamin Libet', 'Split-brain', 'Phineas Gage',
    'Kitty Genovese', 'Sleep deprivation', 'Rosenhan experiment', 'Third Wave (experiment)', 'Blue eyes–brown eyes exercise']

PAIR_SYSTEM = """You write ONE viral vertical Short (35-45 seconds) told twice: in English for the channel Nowmation and in Slovak for
the Instagram channel Príbehobox. Look: calm, minimal, cinematic cartoon (soft characters with faces, dark lab with a spotlight or a
night/dusk landscape), ONE word of caption at a time, a small badge top-left with one key fact, emotional piano.
STORY SHAPE (like the best "experiment" reels):
1. HOOK (sentence 1, 6-12 words): the paradox or the shocking result, mid-action ("You can see the right answer. And you still say the wrong one.").
2. The experiment / event step by step: who, when, what they did (sentences 2-6), concrete and visual.
3. The RESULT with a real number from the ARTICLE (badge shows it).
4. A real QUOTE only if the ARTICLE contains it word for word (then copy it exactly into "quote_exact"), otherwise no quote.
5. The TURN TO THE VIEWER (2-3 sentences): the same thing in YOUR life: work, school, love, family, phone, money. Second person.
6. One SEND line naming a specific person ("Send this to the friend who never says no.").
7. The LAST sentence flows back into the first sentence (loop). No subscribe/follow/like ask. Never "thanks for watching".
RULES: 12-14 sentences, English 95-118 words in total, each sentence 4-16 words. Facts ONLY from the ARTICLE (numbers exactly as written);
general common sense allowed for the "your life" part. Neutral wording about real people; no gore, no graphic animal suffering
(say what happened calmly), no medical advice, no political sides.
SCENE PLAN for every sentence (the renderer only knows these words):
 bg: lab | dark | night | dusk | blood | room
 cast: up to 2 groups: {{"who": person|mouse|cat|dog|monkey|bird|hen, "x": 0.1-0.9, "size": 0.6-1.3, "count": 1-9,
        "color": orange|white|blue|green|pink|grey|brown|yellow|red|purple, "face": neutral|happy|sad|worried|scared|sleep|angry,
        "do": idle|run|jump|shiver|peck|flap|nod|throw, "facing": 1|-1, "sit": true|false, "glow": true|false, "at": "a word of this sentence"}}
 table: true when people sit at a table
 props: up to 2: {{"kind": card|cage|bowl|water|door|button|bars|counter|phone|clock|coins|bulb|box|heart|eggs|marshmallow|crayons|cucumber|grapes|token|bubble|quote, "x": 0.1-0.9,
        "y": 0.45-0.72, "size": 0.6-1.4, "at": "a word"}} plus: counter {{"value": "75 %", "sub": "2 words"}}; bars {{"values": [4, 1],
        "labels": ["..", ".."], "colors": ["red", "green"]}}; bubble {{"text": "max 6 chars", "over": 0, "color": "red|green|white"}};
        door/cage {{"open": 1}}; phone {{"text": "Send"}}; quote {{"lines": ["2-4 short lines"], "author": "Name, year"}}
 badge: {{"label": "1-3 words", "value": "max 12 characters", "color": "green|red|yellow|white", "at": "a word"}} on about half the sentences
 cam: push | pull | still
Use the main character (the person in the experiment = color orange) consistently; never the same bg+cast+props twice in a row.
Return ONLY JSON:
{{"subject": "...", "title_en": "<=60 chars", "title_sk": "<=60 chars", "kicker_en": "3-6 words", "kicker_sk": "3-6 words",
 "cover_en": ["line 1", "line 2 (red)"], "cover_sk": ["..", ".."], "quote_exact": "" ,
 "beats": [{{"say_en": "...", "say_sk": "...", "tts_sk": "", "bg": "...", "cast": [...], "table": false, "props": [...],
            "badge": {{"label_en": "..", "label_sk": "..", "value_en": "..", "value_sk": "..", "color": "..", "at_en": "word", "at_sk": "slovo"}}, "cam": "push"}}],
 "yt_desc_en": "2 sentences", "ig_caption_sk": "138-150 znakov + otázka", "ig_caption_en": "...", "tt_caption_en": "...",
 "pinned_en": "one extra fact", "pinned_sk": "...", "hashtags_en": "#Shorts #psychology ...", "hashtags_sk": "#psychologia #zaujimavosti ..."}}
SLOVAK: natural spoken Slovak written by a native speaker (correct cases and gender, no calques), ONLY plain everyday words that 99 % of Slovaks use (never rare, bookish or literally translated words such as "uklovať", "neklove"; translate the MEANING of English idioms, not the words), 2nd person "ty", the hook as hard as
English (not a translation of a soft line). tts_sk = the Slovak sentence spelled the way it is spoken whenever it has digits, years,
foreign names, abbreviations or symbols (e.g. "1951" -> "tisíc deväťsto päťdesiat jeden", "Milgram" -> "milgram", "%" -> "percent");
otherwise "". In tts_sk write years and numbers as separate words."""

BG_OK = {'lab', 'dark', 'night', 'dusk', 'blood', 'room'}
WHO_OK = {'person', 'mouse', 'rat', 'cat', 'dog', 'monkey', 'bird', 'hen', 'chicken'}
KIND_OK = {'marshmallow', 'crayons', 'cucumber', 'grapes', 'token', 'card', 'cage', 'bowl', 'water', 'door', 'button', 'bars', 'counter', 'phone', 'clock', 'coins', 'bulb', 'box', 'heart', 'eggs', 'bubble', 'quote'}


def _clean_beat(b, lang, quote_ok):
    out = {'say': (b.get('say_' + lang) or '').strip(), 'bg': b.get('bg') if b.get('bg') in BG_OK else 'dark', 'cam': b.get('cam', 'push')}
    if lang == 'sk' and (b.get('tts_sk') or '').strip(): out['tts'] = b['tts_sk'].strip()
    out['cast'] = [a for a in (b.get('cast') or [])[:2] if isinstance(a, dict) and a.get('who') in WHO_OK]
    for a in out['cast']:
        if a.get('at') and lang == 'sk': a.pop('at')   # the word is English; pop in shortly after the sentence starts instead
    props = []
    for p in (b.get('props') or [])[:2]:
        if not isinstance(p, dict) or p.get('kind') not in KIND_OK: continue
        if p['kind'] == 'quote' and not quote_ok: continue
        p = dict(p)
        if lang == 'sk' and p.get('at'): p.pop('at')
        for k in ('text', 'sub', 'author'):
            if isinstance(p.get(k + '_' + lang), str): p[k] = p[k + '_' + lang]
        if p['kind'] == 'quote' and isinstance(p.get('lines_' + lang), list): p['lines'] = p['lines_' + lang]
        props.append(p)
    out['props'] = props
    if b.get('table'): out['table'] = True
    bd = b.get('badge') or {}
    if bd.get('value_' + lang):
        out['badge'] = {'label': bd.get('label_' + lang, ''), 'value': str(bd['value_' + lang])[:14], 'color': bd.get('color', 'yellow'),
                        'at': bd.get('at_' + lang) or 0.2}
    if not (out['cast'] or out['props'] or out.get('badge')): out['props'] = [{'kind': 'bulb', 'x': 0.5, 'y': 0.6, 'size': 0.8}]
    return out



# ---- Slovak helpers: numbers as separate spoken words (the SK voice says "jedeň" in long compounds), plain-Slovak editor pass ----
_SK1 = ['nula', 'jeden', 'dva', 'tri', 'štyri', 'päť', 'šesť', 'sedem', 'osem', 'deväť', 'desať', 'jedenásť', 'dvanásť', 'trinásť',
        'štrnásť', 'pätnásť', 'šestnásť', 'sedemnásť', 'osemnásť', 'devätnásť']
_SK10 = {2: 'dvadsať', 3: 'tridsať', 4: 'štyridsať', 5: 'päťdesiat', 6: 'šesťdesiat', 7: 'sedemdesiat', 8: 'osemdesiat', 9: 'deväťdesiat'}
_SK100 = {1: 'sto', 2: 'dvesto', 3: 'tristo', 4: 'štyristo', 5: 'päťsto', 6: 'šesťsto', 7: 'sedemsto', 8: 'osemsto', 9: 'deväťsto'}


def sk_number(n):
    """integer -> Slovak words, each part a separate word ('tisíc deväťsto päťdesiat jeden')"""
    if n < 20: return _SK1[n]
    if n < 100: return _SK10[n // 10] + ('' if n % 10 == 0 else ' ' + _SK1[n % 10])
    if n < 1000: return _SK100[n // 100] + ('' if n % 100 == 0 else ' ' + sk_number(n % 100))
    if n < 1000000:
        t = n // 1000
        head = 'tisíc' if t == 1 else ('dvetisíc' if t == 2 else sk_number(t) + ' tisíc')
        return head + ('' if n % 1000 == 0 else ' ' + sk_number(n % 1000))
    m = n // 1000000
    head = 'milión' if m == 1 else (sk_number(m) + (' milióny' if m < 5 else ' miliónov'))
    return head + ('' if n % 1000000 == 0 else ' ' + sk_number(n % 1000000))


def sk_tts(text):
    """spell digits for the Slovak voice; % -> percent; keeps everything else"""
    def num(m):
        raw = m.group(0).replace(' ', ' ').replace(' ', '')
        if ',' in raw or '.' in raw:
            a, b = re.split(r'[.,]', raw, 1)
            return (sk_number(int(a)) + (' celá ' if int(a) == 1 else ' celé ' if int(a) in (2, 3, 4) else ' celých ') + ' '.join(_SK1[int(d)] for d in b)) if a.isdigit() and b.isdigit() else raw
        return sk_number(int(raw)) if raw.isdigit() and len(raw) < 10 else raw
    t = re.sub(r'\d[\d  ]*(?:[.,]\d+)?', lambda m: num(m) + ' ', text)
    return re.sub(r'\s+', ' ', t.replace('%', ' percent')).replace(' .', '.').replace(' ,', ',').strip()


SK_EDITOR = """Si profesionálny slovenský jazykový redaktor a korektor.
Uprav očíslované vety do spisovnej, gramaticky správnej a zároveň prirodzenej hovorenej slovenčiny.
Dodrž správne pády, rody, zhody, časovanie, slovosled, interpunkciu a diakritiku.
Nepoužívaj české tvary, doslovné preklady z angličtiny, neprirodzené kalky ani zbytočne odborné slová.
Text má znieť prirodzene pri rozprávaní vo videu, ale musí zostať spisovný.
Zachovaj presný význam, fakty, mená a čísla. Nič nepridávaj ani neuberaj.
Dĺžka každej vety má zostať približne rovnaká (odchýlka najviac 3 slová).
Ak je veta už správna, ponechaj ju. Vráť IBA JSON {"sk": {"<číslo>": "veta"}}."""

SK_FACT_CHECK = """Si prísny slovenský faktický a jazykový kontrolór.
Porovnaj každú očíslovanú slovenskú vetu s dodaným článkom. Článok je jediný zdroj historických a faktických tvrdení.
Označ ako bad každé tvrdenie, číslo, meno, dátum, príčinu alebo citát, ktorý článok nepodporuje alebo ho veta zveličuje.
Bežné všeobecné tvrdenia a vety obracajúce tému na každodenný život diváka sú povolené.
Pri každej chybe navrhni opravenú vetu v spisovnej, prirodzenej slovenčine s rovnakým významom a podobnou dĺžkou.
Ak sa tvrdenie nedá bezpečne opraviť, použi prázdny reťazec.
Vráť IBA JSON: {"bad": [{"i": 0, "why": "...", "fix": "opravená slovenská veta alebo prázdny reťazec"}]}"""

def sk_polish(beats):
    lines = '\n'.join(f'{i}. {b["say"]}' for i, b in enumerate(beats))
    fixed = llm_json(SK_EDITOR, lines, 2000).get('sk', {})
    if not isinstance(fixed, dict) or any(not (fixed.get(str(i)) or '').strip() for i in range(len(beats))):
        raise RuntimeError('Slovak proofreading did not return a correction for every sentence')
    for i, b in enumerate(beats):
        new = (fixed.get(str(i)) or '').strip()
        if abs(len(new.split()) - len(b['say'].split())) > 4:
            raise RuntimeError(f'Slovak proofreading changed sentence {i} too much')
        b['say'] = new
    print('  Slovak proofreading: passed', flush=True)
    return beats


def sk_fact_check(beats, source_text):
    """Check final Slovak narration against the source; fail closed if claims remain unsupported."""
    for attempt in range(2):
        lines = '\n'.join(f'{i}. {b["say"]}' for i, b in enumerate(beats))
        bad = llm_json(SK_FACT_CHECK, f'ZDROJOVÝ ČLÁNOK:\n{source_text}\n\nSLOVENSKÉ VETY:\n{lines}', 1800).get('bad', [])
        if not bad:
            print('  Slovak fact check: passed', flush=True)
            return beats
        if attempt == 1:
            raise RuntimeError('Slovak fact check failed after correction: ' + '; '.join(x.get('why', '') for x in bad)[:300])
        for issue in sorted(bad, key=lambda x: int(x.get('i', -1)) if str(x.get('i', '')).isdigit() else -1, reverse=True):
            i = issue.get('i')
            if not isinstance(i, int) or not 0 <= i < len(beats):
                continue
            fix = (issue.get('fix') or '').strip()
            if fix:
                beats[i]['say'] = fix
                beats[i].pop('tts', None)
            elif i not in (0, len(beats) - 1):
                beats.pop(i)
            else:
                raise RuntimeError('unsupported fact in Slovak hook or loop sentence')
        print(f'  Slovak fact check: corrected {len(bad)} sentence(s)', flush=True)
    return beats


def pick_pair_topic(day, attempt=0, selected_topic=None, selected_lang='en'):
    """Use the exact owner-selected topic, or rank trends when no topic was supplied."""
    if selected_topic:
        if not isinstance(selected_topic, str) or not 2 <= len(selected_topic.strip()) <= 160:
            raise RuntimeError('invalid selected topic title')
        print(f'  owner-selected topic: {selected_topic} ({selected_lang})', flush=True)
        return selected_topic.strip(), 0, selected_lang, 'owner-selected'
    # Rank current page-view trends and evergreen experiments together; do not force experiments only.
    done = done_subjects()
    cands = []
    for lang in ('en', 'sk'):
        try:
            cands.extend((lang, title, views, 'trend') for title, views in trends(lang, day, n=35))
        except Exception as e:
            print(f'  {lang} trends unavailable: {e}', flush=True)

    # Experiments remain an evergreen source, but compete with current topics.
    cands.extend(('en', title, 0, 'experiment') for title in EXPERIMENTS)
    seen, unique = set(), []
    for c in cands:
        key = c[1].strip().lower()
        if key and key not in seen and key not in done:
            seen.add(key)
            unique.append(c)
    if not unique:
        raise RuntimeError('no unused trend or experiment candidates')

    trend_items = [c for c in unique if c[3] == 'trend'][:45]
    experiment_items = [c for c in unique if c[3] == 'experiment'][:30]
    pool = trend_items + experiment_items
    listing = '\n'.join(f'{lang}: {title} | pageviews: {views} | type: {kind}'
                          for lang, title, views, kind in pool)
    rules = ("Choose the strongest topic for a 35-45 second factual cartoon Short. Prefer a topic with a surprising, "
             "easy-to-understand story, a clear sequence or experiment, a memorable result, and a useful connection to the viewer. "
             "Use current trends when they genuinely make a good story; do not choose a topic only because it has many views. "
             "Evergreen experiments are allowed when they are stronger than today's trends. Avoid pure sports scores, routine celebrity "
             "news, private-person deaths, speculation, politics, gore, sensational crime and topics with too little reliable information. "
             "Choose ONLY an exact title from the supplied list.")
    selector = ("You are an experienced short-form documentary topic editor. Score candidates for story potential, surprise, clarity, "
                "visual potential, relevance and factual source quality. Views are only one signal, not the deciding factor. "
                "Return ONLY JSON: {\"title\": \"exact title\", \"lang\": \"en or sk\", "
                "\"kind\": \"trend or experiment\", \"angle\": \"one specific sentence\", "
                "\"hook\": \"strong 6-12 word opening\", \"reason\": \"short reason\"}.")
    pick = llm_json(selector + '\n' + rules, listing, 900)
    hit = next((c for c in pool if c[1].lower() == str(pick.get('title', '')).lower()
                and c[0] == pick.get('lang') and c[3] == pick.get('kind')), None)
    if hit is None:
        hit = next((c for c in pool if c[1].lower() == str(pick.get('title', '')).lower()), None)
    if hit is None:
        hit = max(trend_items, key=lambda c: c[2]) if trend_items else experiment_items[0]
    print(f'  topic selection: {hit[1]} | {hit[3]} | {hit[0]} | {pick.get("reason", "fallback")}', flush=True)
    return hit[1], hit[2], hit[0], hit[3]


def write_pair(day, selected_topic=None, selected_lang='en'):
    last = None
    for k in range(3):
        try:
            return _write_pair(day, k, selected_topic, selected_lang)
        except Exception as e:
            last = e; print(f'  pair attempt {k + 1} failed: {str(e)[:200]}', flush=True)
    raise RuntimeError(f'3 subjects failed, last: {last}')


def _write_pair(day, attempt, selected_topic=None, selected_lang='en'):
    title, views, src_lang, kind = pick_pair_topic(day, attempt, selected_topic, selected_lang)
    text = article(src_lang, title)
    if len(text) < 800: raise RuntimeError(f'article too short: {title}')
    print(f'  pair subject: {title} ({kind}, {views} views)', flush=True)
    plan = llm_json(PAIR_SYSTEM, f'SUBJECT: {title}\n\nARTICLE ({src_lang}.wikipedia.org):\n{text}', 6000)
    for attempt in range(3):
        sents = '\n'.join(f'{i}. {b.get("say_en", "")}' for i, b in enumerate(plan['beats']))
        bad = llm_json(CHECK, f'ARTICLE:\n{text}\n\nSENTENCES:\n{sents}\n(Sentences that speak to the viewer about their own life are ok.)', 1500).get('bad', [])
        if not bad: break
        if attempt == 2:
            idx = sorted({int(b['i']) for b in bad if str(b.get('i', '')).isdigit()}, reverse=True)
            if any(i in (0, len(plan['beats']) - 1) for i in idx): raise RuntimeError('fact check failing on the hook/loop line: ' + '; '.join(b.get('why', '') for b in bad)[:300])
            for i in idx:
                if 0 <= i < len(plan['beats']): plan['beats'].pop(i)
            print(f'  fact check: dropped {len(idx)} unsupported sentence(s)', flush=True); break
        fixed = {int(b['i']): b.get('fix', '') for b in bad if str(b.get('i', '')).isdigit()}
        print(f'  fact check: {len(fixed)} sentence(s) rewritten', flush=True)
        fix_list = '\n'.join(f'{i}. {f}' for i, f in fixed.items() if f)
        sk = llm_json('Translate each numbered English sentence into natural spoken Slovak (2nd person "ty", correct grammar). '
                            'Return ONLY JSON {"sk": {"<number>": "slovak sentence"}}.', fix_list, 1200).get('sk', {}) if fix_list else {}
        for i in sorted(fixed, reverse=True):
            if not 0 <= i < len(plan['beats']): continue
            if fixed[i]:
                plan['beats'][i]['say_en'] = fixed[i]; plan['beats'][i]['say_sk'] = sk.get(str(i), plan['beats'][i].get('say_sk', '')); plan['beats'][i]['tts_sk'] = ''
            elif i not in (0, len(plan['beats']) - 1): plan['beats'].pop(i)
    q = (plan.get('quote_exact') or '').strip().strip('"“”„')
    quote_ok = bool(q) and q.lower()[:40] in text.lower()
    items = {}
    for lang, ch in (('en', 'nowmation'), ('sk', 'pribehobox')):
        beats = [_clean_beat(b, lang, quote_ok) for b in plan['beats']]
        beats = [b for b in beats if b['say']]
        if lang == 'sk':
            beats = sk_polish(beats)
            beats = sk_fact_check(beats, text)
            for b in beats:   # the SK voice needs every number as separate words
                if re.search(r'\d', b['say']): b['tts'] = sk_tts(b.get('tts') or b['say']) if not re.search(r'\d', b.get('tts', '') or '') or not b.get('tts') else sk_tts(b['tts'])
        if not 12 <= len(beats) <= 14:
            raise RuntimeError(f'{lang}: {len(beats)} sentences (needs 12-14)')
        if any(not 4 <= len(b['say'].split()) <= 16 for b in beats):
            raise RuntimeError(f'{lang}: a sentence is outside the 4-16 word limit')
        words = sum(len(b['say'].split()) for b in beats)
        while words > 120 and len(beats) > 9:   # too long: drop a middle sentence without a badge (never hook, turn-to-you or loop lines)
            cand = [i for i in range(2, len(beats) - 4) if not beats[i].get('badge')] or list(range(2, len(beats) - 4))
            beats.pop(max(cand, key=lambda i: len(beats[i]['say'].split()))); words = sum(len(b['say'].split()) for b in beats)
        if not 60 <= words <= 125: raise RuntimeError(f'{lang}: {words} words (needs 60-125)')
        if any(re.search(r'\b(subscribe|follow (us|for)|daj odber|sleduj nás)\b', b['say'], re.I) for b in beats): raise RuntimeError('CTA in script')
        items[lang] = dict(channel=ch, lang=lang, look='minimal', topic_id=re.sub(r'\W+', '_', title.lower()), date=f'{day:%Y-%m-%d}',
                           title=plan.get('title_' + lang) or title, kicker=plan.get('kicker_' + lang, ''), cover=plan.get('cover_' + lang) or [title],
                           music={'mood': ['dark', 'tense', 'warm'][day.toordinal() % 3], 'seed': day.toordinal() % 997}, beats=beats,
                           yt_desc=plan.get('yt_desc_en', '') if lang == 'en' else '', ig_caption=plan.get('ig_caption_' + lang, ''),
                           tt_caption=plan.get('tt_caption_en', '') if lang == 'en' else plan.get('ig_caption_sk', ''),
                           pinned_yt=plan.get('pinned_' + lang, ''), pinned_ig=plan.get('pinned_' + lang, ''), pinned_tt=plan.get('pinned_' + lang, ''),
                           hashtags_yt=plan.get('hashtags_en', '#Shorts') if lang == 'en' else '', hashtags_ig=plan.get('hashtags_' + lang, ''),
                           hashtags_tt=plan.get('hashtags_' + lang, ''), author='auto (Cloudflare AI)',
                           trend={'title': title, 'views': views, 'wiki': src_lang},
                           sources=[f'https://{src_lang}.wikipedia.org/wiki/' + urllib.parse.quote(title.replace(' ', '_'))])
    return items

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('channel', choices=list(CHANNELS)); ap.add_argument('out'); ap.add_argument('--date')
    ap.add_argument('--topic', help='Exact topic selected by the owner in Telegram')
    ap.add_argument('--topic-lang', choices=['en', 'sk'], default='en')
    a = ap.parse_args()
    day = datetime.date.fromisoformat(a.date) if a.date else datetime.date.today()
    try:
        if a.channel in ('nowmation', 'pribehobox'):   # one exact story, shared by EN + SK
            lang = 'en' if a.channel == 'nowmation' else 'sk'
            suffix = '_' + re.sub(r'[^a-z0-9]+', '_', a.topic.lower()).strip('_')[:40] if a.topic else ''
            cache = os.path.join('/tmp', f'pair_{day:%Y-%m-%d}{suffix}.json')
            if os.path.exists(cache): pair = json.load(open(cache, encoding='utf8'))
            else:
                pair = write_pair(day - datetime.timedelta(days=1), a.topic, a.topic_lang)
                json.dump(pair, open(cache, 'w', encoding='utf8'), ensure_ascii=False)
            item = pair[lang]
        else:
            item = write(a.channel, day - datetime.timedelta(days=1))   # yesterday's top list is the newest complete one
    except Exception as e:
        print('WRITE FAILED:', e, flush=True); sys.exit(2)
    item['date'] = f'{day:%Y-%m-%d}'
    json.dump(item, open(a.out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('ok', a.out, item['title'], flush=True)
