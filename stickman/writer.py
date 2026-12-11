#!/usr/bin/env python3
"""Pick a new crazy 'What if you ate/did X' topic and write the Short script (EN + SK) with Cloudflare Workers AI (free).

    python3 studio/writer.py out/script.json [--topic "What if you ate 1 kg of ketchup?"]
Needs env CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID. Avoids topics listed in topics_done.txt.
"""
import json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))   # stickman/ (topics_done.txt lives here)
MODEL = os.environ.get('CF_TEXT_MODEL', '@cf/meta/llama-3.3-70b-instruct-fp8-fast')
ACTIONS = ['intro', 'think', 'eat', 'gulp', 'xray', 'sick', 'hot', 'shock', 'run', 'toilet', 'doctor', 'hospital',
           'faint', 'clock', 'stat', 'happy', 'warning', 'explode', 'outro']

def llm(messages, max_tokens=2500):
    acc, tok = os.environ['CLOUDFLARE_ACCOUNT_ID'].strip(), os.environ['CLOUDFLARE_API_TOKEN'].strip()
    req = urllib.request.Request(f'https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{MODEL}',
                                 data=json.dumps({'messages': messages, 'max_tokens': max_tokens, 'temperature': 0.8}).encode(),
                                 headers={'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json'})
    r = json.load(urllib.request.urlopen(req, timeout=180))['result']['response']
    return r if isinstance(r, str) else json.dumps(r)

def parse_json(txt):
    m = re.search(r'\{.*\}', txt, re.S)
    return json.loads(m.group(0))

def done_topics():
    p = os.path.join(ROOT, 'topics_done.txt')
    return [l.strip() for l in open(p, encoding='utf8') if l.strip()] if os.path.exists(p) else []

SYSTEM = """You write scripts for a viral animated stickman YouTube Shorts channel "What If?" (like the big stickman 'What happens if...' channels).
Style: fast, funny, dramatic, second person ("you"). The stickman does the crazy thing and we watch the consequences step by step, with an x-ray of his belly.
What makes it worth watching (the owner rejected a boring "30 days of pizza" script that was a vague nutrition lecture):
- The viewer must say "wait, WHAT?" at least 3 times. Every beat adds ONE new concrete thing: a consequence, a fact, an escalation or a joke.
- Escalating timeline with concrete markers (second 10, minute 5, hour 17, day 3, day 30...), each step worse or weirder than the last.
- One surprising twist near the end (an unexpected outcome or real-world detail), then answer the title in plain words, then the outro.
- World-scale topics (volcanoes, the Sun, the ocean, the Moon): concrete timeline of what happens to YOU (sky, food, weather, school),
  backed by real events (e.g. Tambora 1815 -> 1816 summer snow and failed harvests). Never end on "nobody knows" or "unpredictable".
- BANNED filler: "may", "might", "depending on", "isn't predictable", "scientists can't say", "balanced diet", "your body needs variety", advice lectures, repeating the question,
  beats that only describe a feeling without new information.
Rules:
- Only well-known, generally accepted facts. NO invented numbers, studies or quotes. If unsure, stay general ("your stomach can't digest it").
- Never give instructions how to do something dangerous. Include one "don't try this" beat near the end ONLY if a viewer could actually do it (eating, not sleeping...); never for impossible scenarios.
- No gore, no suicide, no drugs, no sexual content, nothing that mocks real people. Family friendly humour.
- 12 to 15 beats; each beat is ONE short spoken sentence, max 14 words (EN). Total about 40-55 seconds.
- Beat 1 is ALWAYS just the title as a question, e.g. "What happens if you eat 1 kg of marshmallows?" (sk: "Čo sa stane, ak zješ kilo marshmallow?").
  Beat 2 goes straight into the story.
- For non-eating topics give beats a "scene": an English description of one simple picture of the situation (stick figure if a person is needed), plus "mood" (happy, shock, wow, sad, angry, think, sick, point, talk). Max 6 scenes.
- "main_draw": an English description of ONE object (never a person) (e.g. "a big pile of white fluffy marshmallows").
  Any beat may have "draw": a different concrete object to show in that beat (e.g. "a glass of water", "a toothbrush"). Max 4 different draws. The last beat asks viewers to follow for more crazy what-ifs (action outro).
- Each beat has an "action" from this list: ACTIONS, and a single emoji "prop" that shows the thing (the food/object).
  "stat" also needs "count" (how many props to show, 3-30). Use a varied sequence: intro, think, eat, gulp, xray ... warning, outro.
- "sk" is a natural, fluent Slovak translation (correct grammar and cases, not word by word, informal "ty"), similar length.
Return ONLY JSON:
{"topic": "What if you ate ...?", "main_draw": "...", "slug": "short_snake_case", "title_en": "<=60 chars, with 1 emoji", "title_sk": "...",
 "hook_en": "3-5 WORDS on screen", "hook_sk": "...", "thumb_en": "2-4 words", "thumb_sk": "2-4 words",
 "desc_en": "2 sentences (+ 'Don't try this at home.' only if doable)", "desc_sk": "...",
 "hashtags_en": "#whatif #stickman ... (6)", "hashtags_sk": "#cobybolo ... (6)",
 "beats": [{"en": "...", "sk": "...", "action": "...", "prop": "🍅", "count": 0, "draw": "", "scene": "", "mood": ""}]}""".replace('ACTIONS', ', '.join(ACTIONS))

def main():
    out = sys.argv[1]; topic = None
    if '--topic' in sys.argv: topic = sys.argv[sys.argv.index('--topic') + 1].strip() or None
    if '--fill' in sys.argv:   # a ready script (e.g. written by ChatGPT): just clean it up, no AI call
        s = json.load(open(sys.argv[sys.argv.index('--fill') + 1], encoding='utf8'))
        langs = s.get('langs') or ['en', 'sk']   # ["sk"] = Slovak-only Short (owner, 2026-12-11)
        beats = [b for b in s['beats'] if all(b.get(l) for l in langs)]
        ALIAS = {'wow': 'shock', 'sad': 'sick', 'angry': 'hot', 'surprise': 'shock', 'scared': 'shock', 'tired': 'faint', 'sleep': 'faint',
                 'money': 'stat', 'count': 'stat', 'talk': 'think', 'point': 'think', 'cheer': 'happy', 'danger': 'warning'}
        for b in beats:
            if 'en' in langs: b.setdefault('sk', b['en'])
            if b.get('action') not in ACTIONS: b['action'] = ALIAS.get(b.get('action'), 'think')
            b['prop'] = (b.get('prop') or '❓').strip()[:4]; b['count'] = int(b.get('count') or 0)
        beats[0]['action'] = 'intro'; beats[-1]['action'] = 'outro'; s['beats'] = beats
        s.setdefault('topic', s.get('title_en') or s.get('title_sk') or 'What if?')
        for k in ('title', 'hook', 'thumb', 'desc', 'hashtags'):
            s.setdefault(k + '_sk', s.get(k + '_en', ''))
        s['slug'] = re.sub(r'[^a-z0-9_]+', '_', (s.get('slug') or s['topic']).lower()).strip('_')[:40] or 'what_if'
        json.dump(s, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('script (ready) ->', out); return
    done = done_topics()
    if not topic:
        ask = ('Invent ONE new, extremely clickable, absurd but safe-to-watch topic for the channel, in the style of "What if you ate aluminium foil?", '
               '"What if you swallowed chewing gum?", "What if you drank 10 coffees?", "What if you never slept?", "What if you sneezed with your eyes open?". '
               'It must have a SURPRISING, dramatic, well-known answer with clear stages (not just "it is unhealthy, eat a balanced diet"). '
               'It must NOT be any of these already made topics: ' + ('; '.join(done[-200:]) or 'none') + '. Return ONLY JSON {"topic": "..."}')
        topic = parse_json(llm([{'role': 'user', 'content': ask}], 200))['topic']
    print('topic:', topic, flush=True)
    for attempt in range(3):
        try:
            s = parse_json(llm([{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': 'Topic: ' + topic}]))
            beats = [b for b in s['beats'] if b.get('en') and b.get('sk')]
            assert 8 <= len(beats) <= 18
            for b in beats:
                if b.get('action') not in ACTIONS: b['action'] = 'think'
                b['prop'] = (b.get('prop') or '❓').strip()[:4]
                b['count'] = int(b.get('count') or 0)
            beats[0]['action'] = 'intro'; beats[-1]['action'] = 'outro'
            s['beats'] = beats; s['topic'] = topic
            try:   # second pass: a strict editor rewrites boring or vague beats (keeps facts general, same JSON shape)
                crit = ('You are a strict editor of viral "What if?" Shorts. Rewrite the script below so it is NOT boring: every beat must add one '
                        'concrete new consequence, escalation, surprising well-known fact or joke; use an escalating timeline; add one twist near the end; '
                        'remove filler ("may", "might", "depending", "balanced diet", "variety", advice lectures). Do NOT invent numbers, studies or quotes; '
                        'keep only well-known facts. Keep the same JSON keys, 12-15 beats, max 14 words per EN beat, natural Slovak, beat 1 = the title '
                        'question, title answered concretely, last beat = outro, a "don\'t try this" beat before it only if a viewer could really do it. Return ONLY the JSON.\n\n' + json.dumps(s, ensure_ascii=False))
                s2 = parse_json(llm([{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': crit}], 3000))
                b2 = [b for b in s2.get('beats', []) if b.get('en') and b.get('sk')]
                if 10 <= len(b2) <= 18:
                    for b in b2:
                        if b.get('action') not in ACTIONS: b['action'] = 'think'
                        b['prop'] = (b.get('prop') or '❓').strip()[:4]; b['count'] = int(b.get('count') or 0)
                    b2[0]['action'] = 'intro'; b2[-1]['action'] = 'outro'
                    s = {**s, **{k: v for k, v in s2.items() if k in s and k not in ('topic', 'slug')}}; s['beats'] = b2
                    print('editor pass: rewritten', flush=True)
            except Exception as e:
                print('editor pass skipped:', e, flush=True)
            s['slug'] = re.sub(r'[^a-z0-9_]+', '_', (s.get('slug') or topic).lower()).strip('_')[:40] or 'what_if'
            json.dump(s, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
            print('script ->', out, len(beats), 'beats'); return
        except Exception as e:
            print('retry writer:', e, flush=True)
    sys.exit('writer failed')

if __name__ == '__main__':
    main()
