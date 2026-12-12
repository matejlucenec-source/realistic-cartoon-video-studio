"""Turn the owner's Gemini batch (daily/gemini_pairs_batch1.md) into daily/queue items for Nowmation (EN) + Príbehobox (SK).
python3 daily/import_gemini_pairs.py <start YYYY-MM-DD> <story numbers in order...>
Fixes on the way: badges per language, Slovak timing words (the batch gives English words) -> seconds, spoken Slovak numbers,
the 'Send this...' line replaced by a COMMENT question at the very end (owner 2026-12-12), sources from the batch."""
import sys, os, re, json, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from write import sk_tts

Q = {  # comment questions (EN, SK), owner: every video ends asking people to comment
 1: ('Would you have walked out, or pressed the button? Tell me in the comments.', 'Odišiel by si, alebo by si stlačil tlačidlo? Napíš to do komentárov.'),
 5: ("What is your empty cage right now? Tell me in the comments.", 'Čo je teraz tvoja prázdna klietka? Napíš to do komentárov.'),
 3: ('Who gave you their full attention when you needed it? Tell me in the comments.', 'Kto ti venoval plnú pozornosť, keď si ju potreboval? Napíš to do komentárov.'),
 11: ('Whose hug makes you feel safest? Tell me in the comments.', 'Koho objatie ti dáva najväčší pocit bezpečia? Napíš to do komentárov.'),
 7: ('Have you ever been the one who stepped in? Tell me in the comments.', 'Zasiahol si už niekedy, keď ostatní len pozerali? Napíš to do komentárov.'),
 10: ('Which sound makes you grab your phone instantly? Tell me in the comments.', 'Pri ktorom pípnutí hneď siahneš po mobile? Napíš to do komentárov.'),
 4: ('What small thing once saved your day? Tell me in the comments.', 'Ktorá malá vec ti raz zachránila deň? Napíš to do komentárov.'),
 9: ('Which famous study did you always believe? Tell me in the comments.', 'Ktorému slávnemu pokusu si vždy veril? Napíš to do komentárov.'),
 19: ('Does your dog get jealous too? Tell me in the comments.', 'Žiarli aj tvoj pes? Napíš to do komentárov.'),
 21: ('Who would you make peace with this Christmas? Tell me in the comments.', 'S kým by si sa tieto Vianoce udobril? Napíš to do komentárov.'),
 12: ('What is your lucky ritual? Tell me in the comments.', 'Aký je tvoj rituál pre šťastie? Napíš to do komentárov.'),
 8: ('Who always shares their chocolate with you? Tell me in the comments.', 'Kto sa s tebou vždy podelí o čokoládu? Napíš to do komentárov.'),
}
FIX_SK = {'Krutost ': 'Krutosť ', 'posadnuto': 'ako posadnuté'}
OK_BG = {'lab', 'dark', 'night', 'dusk', 'blood', 'room'}


def load():
    t = open(os.path.join(HERE, 'gemini_pairs_batch1.md'), encoding='utf8').read()
    out = {}
    for n, title, b in re.findall(r'=== STORY (\d+): (.+?) ===(.*?)(?==== STORY|\Z)', t, re.S):
        d = json.loads(re.search(r'```json\s*(\{.*?\})\s*```', b, re.S).group(1))
        d['_sources'] = [l.strip('- ').strip() for l in re.search(r'SOURCES:(.*?)(?:CHECK:|```)', b, re.S).group(1).strip().splitlines() if l.strip()]
        out[int(n)] = d
    return out


def sk_at(word, b):
    """English timing word -> seconds into the Slovak sentence (same position as a fraction of the sentence)"""
    if not isinstance(word, str): return word
    en = b['say_en'].split(); idx = next((i for i, w in enumerate(en) if word.lower().strip('.,!?') in w.lower()), 0)
    return round(idx / max(1, len(en)) * len(b['say_sk'].split()) / 2.9, 2)


def beat(b, lang):
    out = {'say': b['say_' + lang].strip(), 'bg': b.get('bg') if b.get('bg') in OK_BG else 'dark', 'cam': b.get('cam', 'push')}
    if lang == 'sk':
        for a, z in FIX_SK.items(): out['say'] = out['say'].replace(a, z)
        tts = (b.get('tts_sk') or '').strip()
        if tts: out['tts'] = sk_tts(tts) if re.search(r'\d', tts) else tts
        elif re.search(r'\d', out['say']): out['tts'] = sk_tts(out['say'])
    out['cast'] = []
    for c in (b.get('cast') or [])[:2]:
        c = dict(c)
        if lang == 'sk' and 'at' in c: c['at'] = sk_at(c['at'], b)
        out['cast'].append(c)
    out['props'] = []
    for p in (b.get('props') or [])[:3]:
        p = dict(p)
        for k in ('at', 'move_at', 'gone_at'):
            if lang == 'sk' and k in p: p[k] = sk_at(p[k], b)
        out['props'].append(p)
    if b.get('table'): out['table'] = True
    bd = b.get('badge_' + lang)
    if bd and bd.get('value'):
        bd = dict(bd); bd['value'] = str(bd['value'])[:14]
        if lang == 'sk' and 'at' in bd: bd['at'] = sk_at(bd['at'], b)
        out['badge'] = bd
    return out


def convert(n, d, date):
    beats = d['beats']
    send = [i for i, b in enumerate(beats) if re.match(r'\s*(send|share) this', b['say_en'], re.I)]
    keep = [b for i, b in enumerate(beats) if i not in send]
    items = {}
    for lang, ch in (('en', 'nowmation'), ('sk', 'pribehobox')):
        bs = [beat(b, lang) for b in keep]
        q = Q[n][0 if lang == 'en' else 1]
        bs.append({'say': q, 'bg': 'dark', 'cam': 'push', 'props': [
            {'kind': 'phone', 'x': 0.5, 'y': 0.74, 'text': 'Comment' if lang == 'en' else 'Komentár', 'at': 0.2},
            {'kind': 'bubble', 'text': '...', 'color': 'white', 'x': 0.5, 'y': 0.5, 'at': 0.6}]})
        it = dict(channel=ch, lang=lang, look='minimal', topic_id=d['topic_id'], date=date,
                  title=(d.get('yt_title_en') if lang == 'en' else d.get('title_sk')) or d['title_' + lang],
                  kicker=d.get('kicker_' + lang, ''), cover=d.get('cover_' + lang) or [d['title_' + lang]],
                  music={'mood': d.get('music', 'dark') if d.get('music') in ('dark', 'warm', 'tense') else 'dark', 'seed': 100 + n}, beats=bs,
                  yt_desc=d.get('yt_desc_en', '') if lang == 'en' else '', ig_caption=d.get('ig_caption_' + lang, ''),
                  tt_caption=d.get('tt_caption_' + lang, ''), pinned_yt=d.get('pinned_' + lang, ''), pinned_ig=d.get('pinned_' + lang, ''),
                  pinned_tt=d.get('pinned_' + lang, ''), hashtags_yt=d.get('hashtags_en', '#Shorts') if lang == 'en' else '',
                  hashtags_ig=d.get('hashtags_' + lang, ''), hashtags_tt=d.get('hashtags_' + lang, ''),
                  author='Gemini batch (owner) + Claude review', trend={'title': d['title_en'], 'views': 0, 'wiki': ''},
                  sources=d.get('_sources', []))
        items[ch] = it
    return items


if __name__ == '__main__':
    start = datetime.date.fromisoformat(sys.argv[1]); nums = [int(x) for x in sys.argv[2:]]
    D = load()
    for k, n in enumerate(nums):
        date = (start + datetime.timedelta(days=k)).isoformat()
        for ch, it in convert(n, D[n], date).items():
            p = os.path.join(HERE, 'queue', f'{date}_{ch}_{D[n]["topic_id"]}.json')
            json.dump(it, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
            print(p, sum(len(b['say'].split()) for b in it['beats']), 'words')
