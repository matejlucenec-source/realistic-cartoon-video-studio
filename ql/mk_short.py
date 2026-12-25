#!/usr/bin/env python3
"""Short 2 and 3 of a Quietly Legendary long: mk(long file, out name, slug, hook, script lines, pictures per line, thumb, title, desc, ig, sources). Pictures come from the long's own list."""
import json, os
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'queue')
F = [[.5, .5], [.42, .45], [.58, .5], [.5, .4], [.45, .58], [.55, .42]]; Z = [1.3, 1.25, 1.4, 1.3, 1.45, 1.25]; M = ['in', 'left', 'in', 'right', 'up', 'in']
def mk(long_, out, slug, hook, script, pics, thumb, title, desc, ig, src, tags):
    L = json.load(open(os.path.join(Q, long_), encoding='utf-8')); n, shots = 0, []
    for i, row in enumerate(pics):
        W = len(script[i].split())
        for j, p in enumerate(row):
            img, lab = p if isinstance(p, tuple) else (p, None); shots.append([i if j == 0 else [i, round(W * j / len(row))], img, M[n % 6], F[n % 6], Z[n % 6], lab]); n += 1
    if os.path.exists(os.path.join(Q, out)): thumb = json.load(open(os.path.join(Q, out), encoding='utf-8'))['thumb']      # a thumbnail set by hand in the item stays (keys: poster.py)
    ids = {s[1] for s in shots} | {thumb['img'], thumb.get('bg', thumb['img'])}; h = ' '.join(tags)
    pop = f'# {title}\n\n## YouTube Shorts\n### Názov\n{title}\n### Popis\n{desc}\n\nSources: {src}\n\nPhotos (Wikimedia Commons, public domain / CC):\n{{CREDITS}}\n\n{h}\n\n## Instagram\n### Popis\n{ig}\n{h}\n'
    d = {'slug': slug, 'kind': 'short', 'grade': L.get('grade', 'sepia'), 'grate': 1.0, 'cta': None, 'hook': hook, 'script': script, 'images': {k: v for k, v in L['images'].items() if k in ids}, 'shots': shots, 'thumb': thumb, 'popisy': pop}
    json.dump(d, open(os.path.join(Q, out), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(out, sum(len(s.split()) for s in script), 'words', len(shots), 'pictures')

if __name__ == '__main__':
    LG = '2026-12-28_long_arkhipov_b59.json'; SRC = 'National Security Archive, "The Submarines of October" and "Soviet Submarines in the Cuban Missile Crisis"; U.S. Naval Institute, "One Dark Night in the Sargasso Sea". The order to ready the torpedo comes from one officer\'s account (Vadim Orlov); other commanders doubted it.'
    T = ['#arkhipov', '#cubanmissilecrisis', '#coldwar', '#submarine', '#history']
    mk(LG, '2026-12-29_short_arkhipov_choice.json', 'arkhipov_choice_short', 'FIRE OR SURFACE?', [
        'You are in a steel tube, at fifty degrees, and something is exploding outside.',
        'You cannot reach Moscow.',
        'It is October 1962. For all you know, the war has already started.',
        'By one officer\'s account, your captain orders the nuclear torpedo made ready.',
        'Here is what you don\'t know. Those blasts are only signals, the size of hand grenades. The Americans just want you to come up.',
        'And here is what they don\'t know. There is a nuclear weapon on board.',
        'So what do you do? Fire, or surface between their ships?',
        'One man on board, Vasili Arkhipov, is remembered for keeping his head.'],
        [['torpedo', 'b59'], ['foxtrot'], [('jfknk', 'October 1962'), 'u2'], ['torpedo', 'b36'], ['beale', 'cony', 'p2h', 'english'], ['randolph', 'b59'], ['b59', 'blockade'], ['arkhipov', 'arkhipov2']],
        {'img': 'b59', 'focus': [.5, .5], 'l1': 'FIRE?', 'l2': 'OR SURFACE?', 'kicker': '27 OCT 1962'}, 'Fire the Nuclear Torpedo or Surface? The B-59 Choice, 1962',
        'October 27, 1962. A Soviet submarine near Cuba, heat, bad air, no contact with Moscow, and explosions outside. Nobody on board knew they were only signals. What would you have done?', 'October 1962. Explosions outside, no contact with Moscow, a nuclear torpedo on board. Do you fire, or surface?', SRC, T)
    mk(LG, '2026-12-29_short_arkhipov_secret.json', 'arkhipov_secret_short', 'THEY HAD NO IDEA', [
        'This submarine carried a weapon almost as strong as the Hiroshima bomb. The ships hunting it had no idea.',
        'October 1962, near Cuba. American destroyers have found the Soviet submarine B fifty-nine.',
        'They drop practice charges to make it come up. None of them knows what is in its torpedo tubes.',
        'One nuclear torpedo. About fifteen kilotons.',
        'That evening, the submarine comes up right between them. Some American sailors even cheer.',
        'And it was not the only one. Four submarines had sailed for Cuba, and each carried a torpedo like that.',
        'The wider world heard this story only in 2002. Forty years later.'],
        [['b59', 'cony'], [('beale', 'Near Cuba, October 1962'), 'p2h'], ['cony', 'english', 'torpedo'], ['torpedo'], ['b59', 'randolph'], ['foxtrot', 'b36', 'shipsmap'], ['arkhipov', 'b59']],
        {'img': 'b59', 'focus': [.5, .5], 'l1': 'THEY HAD', 'l2': 'NO IDEA', 'kicker': '15 KILOTONS'}, 'The Ships Hunting This Submarine Had No Idea What It Carried',
        'In October 1962, U.S. destroyers forced the Soviet submarine B-59 to the surface near Cuba. On board was a nuclear torpedo of about 15 kilotons. The story reached the wider world at a conference in Havana in 2002.', 'They forced it to the surface and some sailors cheered. Nobody knew what was in the torpedo tubes.', SRC, T)
    LG = '2027-01-04_long_violet_jessop.json'; SRC = 'Violet Jessop, "Titanic Survivor" (ed. John Maxtone-Graham, 1997); National Geographic on Violet Jessop; Wikipedia, "Violet Jessop" and "HMHS Britannic".'
    T = ['#titanic', '#britannic', '#violetjessop', '#ships', '#history']
    mk(LG, '2027-01-05_short_violet_choice.json', 'violet_choice_short', 'STAY OR JUMP?', [
        'Your lifeboat is drifting straight into the propellers of a sinking ship.',
        'You have seconds. Stay in the boat, or jump into the sea?',
        'It is November 1916. The hospital ship Britannic has hit a mine.',
        'The captain is racing for an island, so the engines are still running.',
        'Your boat was lowered too early. Now the water is pulling it in.',
        'One nurse on board has seen this before. Four years earlier, she left the Titanic in a lifeboat.',
        'This time, Violet Jessop jumps. Under the water, something hits her head.',
        'Thirty people died that day. Most of them were in the boats that reached the propellers.',
        'She lived. And then she did something almost nobody would do.'],
        [['props', 'deck'], ['deck', 'britannic'], [('brsail', 'Aegean Sea, 1916'), 'britannic'], ['bartlett', 'props'], ['deck'], ['jessopc', ('lifeboat', 'Titanic, 1912')], ['jessop', 'props'], ['nyt1916', 'britannic'], ['jessopc', 'olympic']],
        {'img': 'props', 'focus': [.5, .5], 'l1': 'STAY', 'l2': 'OR JUMP?', 'kicker': 'BRITANNIC 1916'}, 'Stay in the Lifeboat or Jump? The Britannic, 1916',
        'November 21, 1916. The hospital ship Britannic, sister of the Titanic, has hit a mine, and lifeboats are being pulled toward the turning propellers. Nurse Violet Jessop had seconds to decide. What would you have done?', 'Your lifeboat is drifting into the propellers. Do you stay, or jump? Violet Jessop had seconds to decide.', SRC, T)
    mk(LG, '2027-01-05_short_violet_baby.json', 'violet_baby_short', 'I WAS THAT BABY', [
        'The phone rings. A stranger says: I was that baby. Then she hangs up.',
        'To understand that call, go back to April 1912.',
        'The Titanic is sinking. A stewardess, Violet Jessop, sits in lifeboat sixteen.',
        'An officer puts a baby into her arms. Look after it.',
        'She holds it all night, in the freezing dark.',
        'At dawn, on the rescue ship, a woman takes the child from her without a single word.',
        'Decades later comes the call. But the records say something strange.',
        'The only baby in lifeboat sixteen was a boy. And he died in 1931.',
        'So who was on the phone? It may have been a prank. And it isn\'t even the strangest part of her life.'],
        [['jessop', 'boats'], [('departure', 'April 1912'), 'titanic'], ['titanic', 'jessopc'], ['lifeboat', 'deck'], ['boats', 'iceberg'], ['cboats', 'deckgroup'], ['jessopc', 'nyt'], ['lifeboat', 'group'], ['jessop', 'britannic']],
        {'img': 'boats', 'focus': [.5, .5], 'l1': 'WHO WAS', 'l2': 'THE BABY?', 'kicker': 'LIFEBOAT 16'}, 'She Saved a Baby on the Titanic. Then the Phone Rang.',
        'Titanic stewardess Violet Jessop was handed a baby in lifeboat 16. Late in life she said a woman phoned her, said "I was that baby" and hung up. Records show the only baby in that boat was a boy who died in 1931. The editor of her memoirs suspected a prank.', '"I was that baby." Then the stranger hung up. The records of lifeboat 16 tell a different story.', SRC, T)
