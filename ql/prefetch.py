#!/usr/bin/env python3
"""Download every picture of the queued Quietly Legendary items into ql/imgcache/ slowly, days before they are rendered
(2026-12-23: a long video's burst of ~30 Wikimedia downloads got HTTP 429 and the video failed).
    python3 ql/prefetch.py [max_items]"""
import glob, json, os, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

todo = sorted(glob.glob(os.path.join(B.HERE, 'queue', '*.json')))[: int(sys.argv[1]) if len(sys.argv) > 1 else 99]
got = miss = 0; failed = []
for f in todo:
    it = json.load(open(f, encoding='utf8'))
    for k, src in it.get('images', {}).items():
        kk = B.cache_key(src)
        if os.path.exists(os.path.join(B.CACHE, kk + '.jpg')): continue
        try:
            with tempfile.TemporaryDirectory() as d: B.fetch_image(src, os.path.join(d, 'x.jpg'))
            got += 1; time.sleep(4)
        except BaseException as e:
            miss += 1; failed.append(f'{os.path.basename(f)} {k}: {str(e)[:120]}'); time.sleep(30)
print(f'prefetch: {got} new pictures, {miss} failed')
for x in failed: print('FAILED', x)
