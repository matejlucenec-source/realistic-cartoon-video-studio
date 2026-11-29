#!/usr/bin/env python3
"""Make the finished video(s) of one project folder.

    python3 kreslene/make_project.py projects/<name> [--out out]

A project folder holds:
  project.json   {"lang": "en"|"sk", "channel": "en"|"sk"|"animals", "format": "long"|"short", "silent": false,
                  "voice": optional Google voice name, "short": optional {"from": 0, "to": 45, "title": "Hook text"}}
  script.json    list of sentences (strings, or {"text": ..., "voice": ..., "pitch": 1.2} for character voices)
  scenes.json    the picture (see CHATGPT.md), or make_scenes.py that writes scenes.json into the current folder
Outputs in <out>/<name>/: <name>.mp4 (with the channel end card) and, if "short" is given, <name>_short.mp4.
"""
import json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import assemble

def run(*a, cwd=None): print('+', ' '.join(a), flush=True); subprocess.run(a, check=True, cwd=cwd)

def main():
    src = os.path.abspath(sys.argv[1].rstrip('/')); name = os.path.basename(src)
    out_root = os.path.abspath(sys.argv[sys.argv.index('--out') + 1]) if '--out' in sys.argv else os.path.join(os.path.dirname(HERE), 'out')
    P = json.load(open(os.path.join(src, 'project.json')))
    lang, ch, fmt = P.get('lang', 'en'), P.get('channel', 'en'), P.get('format', 'long')
    work = os.path.join(HERE, 'videos', name)
    shutil.copytree(src, work, dirs_exist_ok=True)
    if P.get('mode') == 'story':   # AI-illustrated story (story.py): pictures + narration + one-word captions
        od = os.path.join(out_root, name); os.makedirs(od, exist_ok=True)
        run(sys.executable, os.path.join(HERE, 'story.py'), work, os.path.join(od, f'{name}.mp4'))
        return
    if os.path.exists(os.path.join(work, 'make_scenes.py')): run(sys.executable, 'make_scenes.py', cwd=work)
    S = json.load(open(os.path.join(work, 'scenes.json')))
    S.setdefault('format', fmt); json.dump(S, open(os.path.join(work, 'scenes.json'), 'w'), ensure_ascii=False)
    silent = P.get('silent', S.get('silent', False))
    if not silent:
        cmd = [sys.executable, os.path.join(HERE, 'voice.py'), work, '--lang', lang]
        if P.get('voice'): cmd += ['--voice', P['voice']]
        run(*cmd)
    for f in ('long', 'short'):   # end cards for this channel, once per run
        if not os.path.exists(os.path.join(HERE, 'assets', 'brand', 'endcards', f'{ch}_{f}.mp4')): run(sys.executable, os.path.join(HERE, 'endcard.py'), ch, f)
    raw = os.path.join(work, 'raw.mp4')
    run(sys.executable, os.path.join(HERE, 'render.py'), work, '--out', 'raw.mp4')
    od = os.path.join(out_root, name); os.makedirs(od, exist_ok=True)
    final = os.path.join(od, f'{name}.mp4')
    end = os.path.join(HERE, 'assets', 'brand', 'endcards', f'{ch}_{S["format"]}.mp4')
    if S['format'] == 'long': assemble.concat(raw, end, final, 1920, 1080)
    else: assemble.concat(raw, end, final, 1080, 1920)
    print('video:', final)
    if P.get('short') and S['format'] == 'long':
        sh = P['short']
        run(sys.executable, os.path.join(HERE, 'assemble.py'), 'short', raw, ch, os.path.join(od, f'{name}_short.mp4'),
            '--from', str(sh.get('from', 0)), '--to', str(sh['to']), '--title', sh.get('title', ''))
        print('short:', os.path.join(od, f'{name}_short.mp4'))

if __name__ == '__main__':
    main()
