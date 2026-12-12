"""Hand-choreographed shot plans (picture = words) for the Gemini batch stories; writes the beats into the queue items."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); Q = os.path.join(HERE, '..', 'queue')
sys.path.insert(0, os.path.join(HERE, '..')); from write import sk_tts

def B(en, sk, at_en=None, at_sk=None, tts=None, **v):
    """one beat in both languages; 'AT' inside v is replaced by the language's timing word"""
    out = {}
    for lang, say, at in (('en', en, at_en), ('sk', sk, at_sk)):
        b = json.loads(json.dumps(v, ensure_ascii=False).replace('"AT"', json.dumps(at) if at is not None else '0.3'))
        for k in ('badge',):
            if k in b and isinstance(b[k].get('label'), list): b[k]['label'] = b[k]['label'][0 if lang == 'en' else 1]
            if k in b and isinstance(b[k].get('value'), list): b[k]['value'] = b[k]['value'][0 if lang == 'en' else 1]
        for p in b.get('props', []):
            for kk in ('text', 'label', 'sub'):
                if isinstance(p.get(kk), list): p[kk] = p[kk][0 if lang == 'en' else 1]
            if p.get('labels') and isinstance(p['labels'][0], list): p['labels'] = [l[0 if lang == 'en' else 1] for l in p['labels']]
        b['say'] = say
        if lang == 'sk' and (tts or any(ch.isdigit() for ch in say)): b['tts'] = tts or sk_tts(say)
        out[lang] = b
    return out

COMMENT = lambda en, sk: B(en, sk, bg='dark', props=[{'kind': 'phone', 'x': 0.5, 'y': 0.74, 'text': ['Comment', 'Komentár'], 'at': 0.2},
                                                    {'kind': 'bubble', 'text': '...', 'color': 'white', 'x': 0.5, 'y': 0.5, 'at': 0.6}])
OR, BL, GR = 'orange', 'blue', 'grey'

MILGRAM = [
 B('Two out of three ordinary people pressed the strongest shock.', 'Dvaja z troch obyčajných ľudí stlačili najsilnejší šok.', 'pressed', 'stlačili',
   bg='lab', table=True, cast=[{'who': 'person', 'x': 0.3, 'color': OR, 'face': 'worried', 'look': 0.6}],
   props=[{'kind': 'button', 'x': 0.55, 'y': 0.69, 'at': 'AT'}, {'kind': 'bolt', 'x': 0.78, 'y': 0.55, 'at': 'AT'}],
   badge={'label': ['Pressed', 'Stlačili'], 'value': '65 %', 'color': 'red'}),
 B('In 1961, Stanley Milgram invited volunteers to Yale.', 'V roku 1961 pozval Stanley Milgram dobrovoľníkov na univerzitu Yale.', 'volunteers', 'dobrovoľníkov',
   tts='V roku tisíc deväťsto šesťdesiat jeden pozval Stenli Milgrem dobrovoľníkov na univerzitu Jejl.',
   bg='room', cast=[{'who': 'person', 'x': 0.68, 'color': GR, 'face': 'neutral', 'facing': -1}, {'who': 'person', 'x': 0.3, 'color': OR, 'face': 'happy', 'at': 'AT', 'look': 0.6}],
   props=[{'kind': 'door', 'x': 0.3, 'y': 0.69, 'open': 1, 'at': 0.1}], badge={'label': 'Yale', 'value': '1961', 'color': 'yellow'}),
 B('You sit at a button. Behind a wall sits a stranger.', 'Sedíš pri tlačidle. Za stenou sedí cudzí človek.', 'stranger', 'cudzí',
   bg='lab', table=True, cast=[{'who': 'person', 'x': 0.22, 'color': OR, 'face': 'neutral', 'size': 0.85}, {'who': 'person', 'x': 0.78, 'color': BL, 'face': 'neutral', 'size': 0.85, 'facing': -1, 'at': 'AT'}],
   props=[{'kind': 'wall', 'x': 0.5, 'y': 0.72, 'at': 0.1}, {'kind': 'button', 'x': 0.36, 'y': 0.69, 'at': 0.15}]),
 B('Every wrong answer means a stronger shock.', 'Za každú zlú odpoveď dáš silnejší šok.', 'shock', 'šok',
   bg='lab', table=True, cast=[{'who': 'person', 'x': 0.22, 'color': OR, 'face': 'worried', 'size': 0.85}, {'who': 'person', 'x': 0.78, 'color': BL, 'face': 'scared', 'size': 0.85, 'facing': -1}],
   props=[{'kind': 'wall', 'x': 0.5, 'y': 0.72, 'at': 0}, {'kind': 'button', 'x': 0.36, 'y': 0.69, 'at': 'AT'}, {'kind': 'bolt', 'x': 0.78, 'y': 0.45, 'size': 0.8, 'at': 'AT'}],
   badge={'label': ['Shock', 'Šok'], 'value': '15 → 450 V', 'color': 'red'}),
 B('He screams. He begs you to stop.', 'Človek za stenou kričí. Prosí, aby si prestal.', 'begs', 'Prosí',
   bg='lab', cast=[{'who': 'person', 'x': 0.22, 'color': OR, 'face': 'scared', 'size': 0.85}, {'who': 'person', 'x': 0.78, 'color': BL, 'face': 'scared', 'size': 0.85, 'facing': -1}],
   props=[{'kind': 'wall', 'x': 0.5, 'y': 0.72, 'at': 0}, {'kind': 'bubble', 'text': 'STOP!', 'color': 'red', 'x': 0.78, 'y': 0.5, 'at': 'AT'}]),
 B('You turn around. The man in the grey coat says: please continue.', 'Otočíš sa. Muž v sivom plášti povie: pokračujte, prosím.', 'continue', 'pokračujte',
   bg='lab', cast=[{'who': 'person', 'x': 0.3, 'color': OR, 'face': 'worried', 'look': 0.7}, {'who': 'person', 'x': 0.7, 'color': GR, 'face': 'neutral', 'facing': -1}],
   props=[{'kind': 'bubble', 'text': ['Continue.', 'Pokračujte.'], 'color': 'white', 'x': 0.7, 'y': 0.5, 'at': 'AT'}]),
 B('Twenty-six of forty went all the way to 450 volts.', 'Dvadsaťšesť zo štyridsiatich išlo až na 450 voltov.', 'volts', 'voltov',
   tts='Dvadsaťšesť zo štyridsiatich išlo až na štyristo päťdesiat voltov.',
   bg='lab', badge={'label': ['All the way', 'Až na'], 'value': '450 V', 'color': 'red', 'at': 'AT'}, props=[{'kind': 'bars', 'x': 0.5, 'y': 0.78, 'values': [26, 14], 'labels': ['26', '14'], 'colors': ['red', 'green'], 'at': 0.1}]),
 B('The twist: the shocks were fake. The stranger was an actor.', 'Háčik je v tom, že šoky boli falošné. Ten človek bol herec.', 'actor', 'herec',
   bg='lab', cast=[{'who': 'person', 'x': 0.5, 'color': BL, 'face': 'happy', 'at': 'AT'}], badge={'label': ['Actor', 'Herec'], 'value': '100 %', 'color': 'green', 'at': 'AT'}),
 B('But the volunteers did not know that.', 'Ale dobrovoľníci to nevedeli.', 'know', 'nevedeli',
   bg='lab', table=True, cast=[{'who': 'person', 'x': 0.4, 'color': OR, 'face': 'sad', 'look': 0.5}], props=[{'kind': 'button', 'x': 0.65, 'y': 0.69, 'at': 0.1}]),
 B('And you think you would be the one in three who walks out.', 'A ty si myslíš, že by si bol ten tretí, čo odíde.', 'walks', 'odíde',
   bg='room', cast=[{'who': 'person', 'x': 0.35, 'color': OR, 'face': 'neutral', 'look': 0.6}], props=[{'kind': 'door', 'x': 0.7, 'y': 0.69, 'open': 1, 'at': 'AT'}]),
 COMMENT('Would you have walked out? Tell me in the comments.', 'Odišiel by si? Napíš to do komentárov.'),
]

RATPARK = [
 B('A rat alone in a cage drinks the drugged water.', 'Potkan sám v klietke pije vodu s drogou.', 'drugged', 'drogou',
   bg='lab', cast=[{'who': 'mouse', 'x': 0.42, 'color': 'white', 'face': 'sad', 'look': 0.6, 'size': 0.9}],
   props=[{'kind': 'cage', 'x': 0.5, 'y': 0.69, 'at': 0}, {'kind': 'bottle', 'x': 0.66, 'y': 0.66, 'size': 1.4, 'color': 'purple', 'label': ['DRUG', 'DROGA'], 'at': 'AT'}],
   badge={'label': ['Alone', 'Sám'], 'value': ['1 rat', '1 potkan'], 'color': 'red'}),
 B('Again and again. Scientists said: the drug is that strong.', 'Znova a znova. Vedci povedali: droga je jednoducho silná.', 'strong', 'silná',
   bg='lab', cast=[{'who': 'mouse', 'x': 0.62, 'color': 'white', 'face': 'sad', 'look': 0.6, 'size': 0.8}, {'who': 'person', 'x': 0.25, 'color': GR, 'face': 'neutral', 'look': 0.6}],
   props=[{'kind': 'bottle', 'x': 0.78, 'y': 0.69, 'size': 1.4, 'color': 'purple', 'label': ['DRUG', 'DROGA'], 'at': 0}, {'kind': 'bubble', 'text': '!!!', 'color': 'white', 'x': 0.25, 'y': 0.5, 'at': 'AT'}]),
 B('Then Bruce Alexander in Canada asked: what if the problem is the cage?', 'Potom sa Bruce Alexander v Kanade spýtal: čo ak je problém v klietke?', 'cage', 'klietke',
   tts='Potom sa Brús Alexander v Kanade spýtal: čo ak je problém v klietke?',
   bg='lab', cast=[{'who': 'person', 'x': 0.3, 'color': OR, 'face': 'neutral', 'look': 0.6}], props=[{'kind': 'cage', 'x': 0.68, 'y': 0.69, 'at': 0.1}, {'kind': 'bubble', 'text': '?', 'color': 'yellow', 'x': 0.45, 'y': 0.5, 'at': 'AT'}]),
 B('So he built a rat park, about two hundred times bigger.', 'Tak postavil potkaní park, asi dvestokrát väčší.', 'park', 'park',
   bg='dusk', cast=[{'who': 'mouse', 'x': 0.5, 'count': 5, 'color': 'white', 'face': 'happy', 'size': 0.7, 'at': 'AT'}],
   props=[{'kind': 'cage', 'x': 0.2, 'y': 0.69, 'size': 0.6, 'open': 1, 'at': 0.1}], badge={'label': ['Rat Park', 'Potkaní park'], 'value': '200×', 'color': 'green'}),
 B('Toys, space, and lots of friends.', 'Hračky, miesto a kopa kamarátov.', 'Toys', 'Hračky',
   bg='dusk', cast=[{'who': 'mouse', 'x': 0.5, 'count': 6, 'color': 'white', 'face': 'happy', 'size': 0.7}],
   props=[{'kind': 'ball', 'x': 0.3, 'y': 0.69, 'size': 0.8, 'color': 'red', 'at': 'AT'}, {'kind': 'ball', 'x': 0.75, 'y': 0.69, 'size': 0.7, 'color': 'yellow', 'at': 'AT'}]),
 B('And the same two bottles: water, and the drug.', 'A tie isté dve fľaše: voda a droga.', 'water', 'voda',
   bg='dusk', cast=[{'who': 'mouse', 'x': 0.5, 'count': 4, 'color': 'white', 'face': 'happy', 'size': 0.6}],
   props=[{'kind': 'bottle', 'x': 0.32, 'y': 0.69, 'size': 1.4, 'color': 'blue', 'label': ['WATER', 'VODA'], 'at': 'AT'}, {'kind': 'bottle', 'x': 0.68, 'y': 0.69, 'size': 1.4, 'color': 'purple', 'label': ['DRUG', 'DROGA'], 'at': 0.7}]),
 B('The park rats mostly left the drug alone. They drank the water.', 'Potkany v parku drogu skoro nechali tak. Pili vodu.', 'alone', 'tak',
   bg='dusk', cast=[{'who': 'mouse', 'x': 0.32, 'count': 3, 'color': 'white', 'face': 'happy', 'size': 0.6}],
   props=[{'kind': 'bottle', 'x': 0.32, 'y': 0.62, 'size': 1.4, 'color': 'blue', 'label': ['WATER', 'VODA'], 'at': 0}, {'kind': 'bottle', 'x': 0.75, 'y': 0.69, 'size': 1.4, 'color': 'purple', 'label': ['DRUG', 'DROGA'], 'at': 0, 'gone_at': 'AT'}]),
 B('The lonely rats drank far more of it.', 'Osamelé potkany jej vypili oveľa viac.', 'more', 'viac',
   bg='lab', props=[{'kind': 'bars', 'x': 0.5, 'y': 0.75, 'values': [4, 1], 'labels': [['alone', 'sám'], ['park', 'park']], 'colors': ['red', 'green'], 'at': 0.1}],
   cast=[{'who': 'mouse', 'x': 0.3, 'color': 'white', 'face': 'sad', 'size': 0.6}]),
 B('Not every lab got the same result later. But the question stuck.', 'Nie každé laboratórium to neskôr zopakovalo. Ale otázka zostala.', 'question', 'otázka',
   bg='lab', cast=[{'who': 'person', 'x': 0.5, 'color': GR, 'face': 'neutral'}], props=[{'kind': 'bubble', 'text': '?', 'color': 'yellow', 'x': 0.66, 'y': 0.5, 'at': 'AT'}]),
 B('When you can not put your phone down, ask: what is my cage?', 'Keď nevieš odložiť mobil, spýtaj sa: aká je moja klietka?', 'cage', 'klietka',
   bg='room', cast=[{'who': 'person', 'x': 0.4, 'color': OR, 'face': 'sad', 'look': 0.5, 'sit': True}],
   props=[{'kind': 'phone', 'x': 0.62, 'y': 0.62, 'size': 0.6, 'at': 0.1}, {'kind': 'cage', 'x': 0.4, 'y': 0.69, 'size': 1.2, 'at': 'AT'}]),
 B('Because a rat alone in a cage drinks the drug.', 'Lebo potkan sám v klietke pije drogu.', 'alone', 'sám',
   bg='lab', cast=[{'who': 'mouse', 'x': 0.42, 'color': 'white', 'face': 'sad', 'size': 0.9}], props=[{'kind': 'cage', 'x': 0.5, 'y': 0.69, 'at': 0}]),
 COMMENT('What is your empty cage right now? Tell me in the comments.', 'Čo je teraz tvoja prázdna klietka? Napíš to do komentárov.'),
]

EXTRA_SRC = {'ratpark': ['Alexander, Coambs & Hadaway (1978), Psychopharmacology 58: 175-179', 'Petrie (1996), Addiction Research: replication attempt with mixed results']}

for date, slug, beats in (('2026-12-15', 'milgram_obedience_1961', MILGRAM), ('2026-12-16', 'rat_park_addiction_1978', RATPARK)):
    for ch, lang in (('nowmation', 'en'), ('pribehobox', 'sk')):
        p = os.path.join(Q, f'{date}_{ch}_{slug}.json'); it = json.load(open(p, encoding='utf8'))
        it['beats'] = [b[lang] for b in beats]; it['author'] = 'Gemini batch (owner) + Claude rewrite, hand shot plan'
        if 'rat_park' in slug: it['sources'] = it.get('sources', []) + EXTRA_SRC['ratpark']
        json.dump(it, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
        print(p, sum(len(b['say'].split()) for b in it['beats']), 'words')
