#!/usr/bin/env python3
"""Publish a finished story video to YouTube Shorts + Instagram Reels through Upload-Post (pre-approved API).

    python3 publish.py projects/<name> out/<name>

Reads project.json "publish": {"youtube_title", "youtube_description", "youtube_tags": [...], "instagram_caption",
"platforms": ["youtube", "instagram"], "when": "next_slot" | "now" | ISO time}.  Falls back to the hook title.
Env: UPLOAD_POST_API_KEY, UPLOAD_POST_USER (profile name in Upload-Post).
The post is scheduled for the next good slot for a US audience (00:30 Bratislava = 18:30 New York) unless "when" says otherwise.
"""
import datetime as dt, json, os, subprocess, sys
from zoneinfo import ZoneInfo

def next_slot(hour=0, minute=30, tz='Europe/Bratislava', min_ahead=40):
    z = ZoneInfo(tz); now = dt.datetime.now(z); t = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    while t < now + dt.timedelta(minutes=min_ahead): t += dt.timedelta(days=1)
    return t

def main():
    proj, od = sys.argv[1].rstrip('/'), sys.argv[2].rstrip('/'); name = os.path.basename(proj)
    key = (os.environ.get('UPLOAD_POST_API_KEY') or '').strip(); user = (os.environ.get('UPLOAD_POST_USER') or '').strip()
    if not key or not user: print('Upload-Post not set up, skipping publish.'); return
    P = json.load(open(os.path.join(proj, 'project.json'))); pub = P.get('publish') or {}
    if pub.get('enabled') is False: print('publish disabled in project.json'); return
    video = os.path.join(od, f'{name}.mp4'); thumb = os.path.join(od, f'{name}_thumb.jpg')
    if not os.path.exists(video): raise SystemExit(f'no video {video}')
    hook = P.get('hook_title') or name.replace('_', ' ').title()
    yt_title = (pub.get('youtube_title') or hook)[:95]
    if '#shorts' not in yt_title.lower() and '#shorts' not in (pub.get('youtube_description') or '').lower():
        yt_desc = (pub.get('youtube_description') or hook) + '\n\n#shorts'
    else: yt_desc = pub.get('youtube_description') or hook
    ig = pub.get('instagram_caption') or f'{hook}\n\nFollow for more untold stories.'
    platforms = pub.get('platforms') or ['youtube', 'instagram']
    when = pub.get('when', 'next_slot')
    cmd = ['curl', '-sS', '-X', 'POST', 'https://api.upload-post.com/api/upload', '-H', f'Authorization: Apikey {key}',
           '-H', f'Idempotency-Key: {name}-{os.environ.get("GITHUB_SHA", "")[:7]}',
           '--form-string', f'user={user}', '-F', f'video=@{video}',
           '--form-string', f'title={yt_title}', '--form-string', f'youtube_title={yt_title}', '--form-string', f'youtube_description={yt_desc}',
           '--form-string', f'instagram_title={ig}', '--form-string', 'media_type=REELS', '--form-string', 'share_to_feed=true',
           '--form-string', 'privacyStatus=public', '--form-string', 'selfDeclaredMadeForKids=false', '--form-string', 'categoryId=27',
           '--form-string', 'containsSyntheticMedia=true', '--form-string', 'is_ai_generated=true',
           '--form-string', f'external_id={name}', '--form-string', 'async_upload=true']
    for p in platforms: cmd += ['--form-string', f'platform[]={p}']
    for tg in pub.get('youtube_tags') or []: cmd += ['--form-string', f'tags[]={tg}']
    if os.path.exists(thumb): cmd += ['-F', f'thumbnail=@{thumb}', '-F', f'cover_image=@{thumb}']
    if when == 'next_slot': t = next_slot(); cmd += ['--form-string', f'scheduled_date={t.strftime("%Y-%m-%dT%H:%M:%S")}', '--form-string', 'timezone=Europe/Bratislava']
    elif when != 'now': cmd += ['--form-string', f'scheduled_date={when}', '--form-string', 'timezone=Europe/Bratislava']
    shown = [c if not c.startswith('Authorization') else 'Authorization: Apikey ***' for c in cmd]
    print('publishing', name, 'to', platforms, 'at', when if when != 'next_slot' else next_slot().isoformat())
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout[:1500]); print(r.stderr[:500])
    try: ok = json.loads(r.stdout).get('success', False) or 'job_id' in r.stdout or 'request_id' in r.stdout
    except Exception: ok = False
    if not ok: raise SystemExit('Upload-Post did not accept the post (see the answer above).')
    open(os.path.join(od, 'published.txt'), 'w').write(f"{platforms} {when}\n{r.stdout}\n")

if __name__ == '__main__':
    main()
