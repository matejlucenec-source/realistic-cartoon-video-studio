#!/usr/bin/env python3
"""Quietly Legendary thumbnail / Short cover (owner 2026-12-25: the old cover "nikoho v živote nepriláka": empty sky, black people).
One black-white person or thing cut out of an archive photo, HUGE, thick white edge, on a red picture of the event, 2-4 giant words.
    item key "thumb": {"img": hero photo key, "keep": .6 (upper part of the hero that is shown), "bg": photo key behind it, "l1": "WHITE WORDS", "l2": "WORDS ON GOLD",
                       "kicker": "1962", "mode": "cut" | "photo", "focus": [x, y], "zoom": 1.6 (mode photo), "flip": true, "bgfocus": [x, y], "bgzoom": 1.0}
mode photo = the photo itself fills the picture (groups, ships, machines), zoomed on the subject. Words never stand where YouTube puts the length badge or the title.
    python3 ql/poster.py ql/queue/item.json out.jpg     (photos from ql/imgcache)"""
import json, os, random, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'week')); import thumbguard as G
ABRIL, BLOCK = (os.path.join(HERE, 'fonts', n) for n in ('AbrilFatface-Regular.ttf', 'ArchivoBlack-Regular.ttf')); GOLD, INK, CREAM = (255, 205, 60), (14, 8, 8), (255, 250, 238); _S = [None]


def bw(im, clip=2.6):
    g = np.asarray(ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1)); g = cv2.createCLAHE(clip, (6, 6)).apply(g); return cv2.addWeighted(g, 1.5, cv2.GaussianBlur(g, (0, 0), 3), -.5, 0)


def crop(im, W, H, focus=(.5, .5), zoom=1.0):
    r = W / H; w, h = (im.width, im.width / r) if im.width / im.height < r else (im.height * r, im.height); w, h = w / zoom, h / zoom
    x = min(max(0, focus[0] * im.width - w / 2), im.width - w); y = min(max(0, focus[1] * im.height - h / 2), im.height - h); return im.crop((int(x), int(y), int(x + w), int(y + h))).resize((W, H), Image.LANCZOS)


def cutout(im):
    """(grey picture, alpha) of the main subject, cropped to it; None when there is no clear one"""
    from rembg import new_session, remove
    _S[0] = _S[0] or new_session('u2net'); im = im.convert('RGB'); im.thumbnail((1600, 1600)); a = np.asarray(remove(im, session=_S[0]))[..., 3]
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 110).astype(np.uint8)); 
    if n < 2: return None
    k = 1 + int(np.argmax(st[1:, 4])); x, y, w, h, area = st[k]
    if area < .04 * a.size: return None
    a = np.where(cv2.dilate((lab == k).astype(np.uint8), np.ones((9, 9))) > 0, a, 0).astype(np.uint8); return Image.fromarray(np.dstack([bw(im, 1.6)[y:y + h, x:x + w], a[y:y + h, x:x + w]]), 'LA')


def red(im, W, H, focus, zoom):
    g = cv2.GaussianBlur(bw(crop(im, W, H, focus, zoom), 3.0), (0, 0), W / 700).astype(np.float32) / 255; g = np.clip((g - .5) * 1.15 + .5, 0, 1)[..., None]
    return Image.fromarray((np.array([52, 2, 6]) * (1 - g) + np.array([246, 62, 36]) * g).astype(np.uint8))


def torn(d, box, col, s, seed):
    x0, y0, x1, y1 = box; r = random.Random(seed); n = 22; up = [(x0 + (x1 - x0) * i / n, y0 + r.uniform(-.05, .05) * s) for i in range(n + 1)]; lo = [(x0 + (x1 - x0) * i / n, y1 + r.uniform(-.05, .05) * s) for i in range(n, -1, -1)]
    d.polygon([(a + s * .06, b + s * .09) for a, b in up + lo], fill=(10, 0, 2)); d.polygon(up + lo, fill=col)


def lines(t, tall): return [l.strip() for l in t.upper().split('|') if l.strip()]


def words(im, l1, l2, kicker, tall, side):
    W, H = im.size; d = ImageDraw.Draw(im); box_w = W * (.88 if tall else .54); room = H * (.3 if tall else .84); L = [(t, 0) for t in lines(l1, tall)] + [(t, 1) for t in lines(l2, tall)]
    size = lambda t, top: next(s for s in range(int(top), 20, -2) if ImageFont.truetype(ABRIL, s).getlength(t) <= box_w * .96)
    Z = [size(t, H * (.125 if tall else .34)) for t, _ in L]; k = min(1, room / sum(z * 1.04 for z in Z)); Z = [int(z * k) for z in Z]; tot = sum(z * 1.04 for z in Z)
    y = H * (.1 if tall else 0) + (0 if tall else (H - tot) * .52); seen = []
    if kicker:
        f = ImageFont.truetype(BLOCK, int(W * (.043 if tall else .026))); w = f.getlength(kicker); kx, ky = ((W - w) / 2 if tall else W * .045), H * (.068 if tall else .045); d.rectangle([kx - 14, ky - 5, kx + w + 14, ky + f.size * 1.25], fill=INK); d.text((kx, ky), kicker, font=f, fill=GOLD); seen.append((kx, ky, kx + w, ky + f.size * 1.2)); y = max(y, ky + f.size * 1.75)
    for i, ((t, hot), z) in enumerate(zip(L, Z)):
        f = ImageFont.truetype(ABRIL, z); w = f.getlength(t); x = (W - w) / 2 if tall else (W * .045 if side == 'l' else W * .955 - w); b = f.getbbox(t); top, bot = y + b[1], y + b[3]
        if hot: torn(d, (x - z * .13, top - z * .1, x + w + z * .13, bot + z * .1), GOLD, z, i + 3); d.text((x, y), t, font=f, fill=INK)
        else: d.text((x + z * .04, y + z * .06), t, font=f, fill=(20, 0, 2), stroke_width=int(z * .06), stroke_fill=(20, 0, 2)); d.text((x, y), t, font=f, fill=CREAM, stroke_width=int(z * .05), stroke_fill=INK)
        seen.append((x, top, x + w, bot)); y += z * 1.04
    for b in seen: assert G.free(W, H, b), f'words in the zone YouTube covers: {b}'
    return y


def make(th, load, W, H, out):
    """load(key) -> PIL picture"""
    tall = H > W; side = th.get('side', 'l'); hero = load(th['img']); hero = ImageOps.mirror(hero) if th.get('flip') else hero; cut = None
    if th.get('mode', 'cut') == 'cut':
        try: cut = cutout(hero)
        except Exception as e: print('cut-out off, whole photo instead:', repr(e)[:160])
    if cut is None:
        im = Image.fromarray(np.dstack([bw(crop(hero, W, H, th.get('focus', (.5, .5)), th.get('zoom', 1.25)))] * 3)); a = np.asarray(im).astype(np.float32); u = np.linspace(0, 1, H if tall else W); u = u if tall or side == 'l' else u[::-1]
        m = np.clip(1 - u / (.5 if tall else .72), 0, 1) ** .7 * .93; m = m[:, None, None] if tall else m[None, :, None]; im = Image.fromarray((a * (1 - m) + np.array([176, 12, 18]) * m).astype(np.uint8))
    else:
        im = red(load(th.get('bg') or th['img']), W, H, th.get('bgfocus', (.5, .5)), th.get('bgzoom', 1.0)); cut = cut.crop((0, 0, cut.width, int(cut.height * th.get('keep', 1.0)))); bh, bw_ = H * (.63 if tall else .97), W * (1.04 if tall else .56) * th.get('wide', 1)
        k = min(bh / cut.height, bw_ / cut.width); cut = cut.resize((int(cut.width * k), int(cut.height * k)), Image.LANCZOS); a = np.asarray(cut.split()[1]); e = max(6, W // 130) if not tall else 11; P = e * 3; a = cv2.copyMakeBorder(a, P, 0, P, P, cv2.BORDER_CONSTANT)
        edge = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * e + 1, 2 * e + 1))), (0, 0), 1.4); g = cv2.copyMakeBorder(np.asarray(cut.split()[0]), P, 0, P, P, cv2.BORDER_REPLICATE); cx = W * (.5 if tall else .735 if side == 'l' else .265) + W * th.get('dx', 0)
        ox, oy = int(cx - g.shape[1] / 2), H - cut.height - P + 2; sh = Image.fromarray(edge); im.paste((20, 0, 3), (ox + e, oy + e), sh.filter(ImageFilter.GaussianBlur(e * 2)).point(lambda v: v * 8 // 10)); im.paste((255, 255, 255), (ox, oy), sh); im.paste(Image.fromarray(np.dstack([g] * 3)), (ox, oy), Image.fromarray(a))
    words(im, th.get('l1', ''), th.get('l2', ''), th.get('kicker', ''), tall, side); f = G.picture_faults(im); im.save(out, quality=94)
    if f: print('THUMBNAIL WEAK:', out, f)
    return f


def cached(item):
    import glob; ix = {json.dumps(json.load(open(f))['src'], sort_keys=True): f[:-5] + '.jpg' for f in glob.glob(os.path.join(HERE, 'imgcache', '*.json'))}
    return lambda k: Image.open(ix[json.dumps(item['images'][k], sort_keys=True)]).convert('RGB')


if __name__ == '__main__':
    it = json.load(open(sys.argv[1], encoding='utf-8')); s = it['kind'] == 'short'; print(sys.argv[1].split('/')[-1], make(it['thumb'], cached(it), *((1080, 1920) if s else (1280, 720)), sys.argv[2]) or 'OK')
