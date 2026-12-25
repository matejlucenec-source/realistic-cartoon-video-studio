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
    ids = {s[1] for s in shots} | {thumb['img']}; h = ' '.join(tags)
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
