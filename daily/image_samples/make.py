"""3 style samples (Gemini image) of the same Milgram moment, for the owner's approval. Sends to Telegram, saves jpgs."""
import os, json, base64, urllib.request, sys
key = os.environ['GEMINI_API_KEY'].strip().split()[0]
H = {'x-goog-api-key': key, 'Content-Type': 'application/json'}
SCENE = ("Vertical 9:16 frame. A 1960s psychology lab at night: an ordinary man in a white shirt sits at a big grey shock "
         "generator with a row of switches, his hand on the last red switch, sweating and afraid. Behind him stands a calm scientist "
         "in a grey lab coat holding a clipboard. To the right a thin wall, behind it a man strapped to a chair, a faint electric glow. "
         "One warm lamp from above, deep shadows. Generic people, no real person's likeness, no text, no letters, no logos. "
         "Leave calm empty space in the upper third for captions.")
STYLES = {
 'A_maliarsky': 'Style: moody painterly digital illustration, like a premium animated documentary, soft brush texture, muted teal and amber palette, cinematic.',
 'B_ploche': 'Style: clean modern flat vector illustration, simple shapes, subtle grain, limited palette of navy, cream and one red accent, editorial explainer look.',
 'C_komiks': 'Style: graphic novel ink drawing with bold black lines and halftone shading, limited palette of black, off-white and red, dramatic noir lighting.',
}
lst = json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models?pageSize=200', headers=H)))
names = [m['name'].split('/')[-1] for m in lst['models'] if 'generateContent' in m.get('supportedGenerationMethods', [])]
cands = [n for n in ('gemini-2.5-flash-image', 'gemini-3.1-flash-image', 'gemini-3.1-flash-image-preview', 'gemini-3-pro-image', 'nano-banana-pro-preview') if n in names]
print('image models:', cands, flush=True)
os.makedirs('daily/image_samples/out', exist_ok=True)
log = []
for name, style in STYLES.items():
    ok = False
    for m in cands:
        body = {'contents': [{'parts': [{'text': SCENE + ' ' + style}]}],
                'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': '9:16'}}}
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(
                f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent', data=json.dumps(body).encode(), headers=H), timeout=180))
            for p in r['candidates'][0]['content']['parts']:
                if 'inlineData' in p:
                    raw = base64.b64decode(p['inlineData']['data']); fn = f'daily/image_samples/out/{name}.png'
                    open(fn, 'wb').write(raw); ok = True; break
            if ok: log.append(f'{name}: OK ({m})'); break
        except urllib.error.HTTPError as e:
            msg = e.read().decode().replace(chr(10),' ')[:400]; log.append(f'{name} {m}: HTTP {e.code} {msg}')
        except Exception as e:
            log.append(f'{name} {m}: {str(e)[:200]}')
    print(chr(10).join(log[-6:]), flush=True)
open('daily/image_samples/out/log.txt', 'w').write('\n'.join(log).replace(key, '***'))
