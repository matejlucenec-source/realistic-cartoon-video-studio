#!/usr/bin/env python3
"""Create a daily ranked topic shortlist and send it to Telegram with inline buttons."""
import datetime, hashlib, json, os, sys, urllib.parse, urllib.request, subprocess
from pathlib import Path
import write as writer

ROOT = Path(__file__).resolve().parent
STATE = ROOT / 'pending_topics.json'

def api(method, payload):
    token = os.environ['TELEGRAM_BOT_TOKEN']
    req = urllib.request.Request(f'https://api.telegram.org/bot{token}/{method}', data=urllib.parse.urlencode(payload).encode(), headers={'Content-Type':'application/x-www-form-urlencoded'})
    with urllib.request.urlopen(req, timeout=45) as r:
        data=json.load(r)
    if not data.get('ok'):
        raise RuntimeError(f'Telegram {method} failed: {data}')
    return data['result']

def main():
    day = datetime.date.today()
    source_day = day - datetime.timedelta(days=1)
    done = writer.done_subjects()
    candidates=[]
    for lang in ('en','sk'):
        try:
            candidates += [{'title':t,'lang':lang,'views':v,'kind':'trend'} for t,v in writer.trends(lang,source_day,n=40)]
        except Exception as e:
            print(f'WARN trends {lang}: {e}', file=sys.stderr)
    candidates += [{'title':t,'lang':'en','views':0,'kind':'experiment'} for t in writer.EXPERIMENTS]
    seen=set(); unique=[]
    for c in candidates:
        key=c['title'].strip().lower()
        if key and key not in seen and key not in done:
            seen.add(key); unique.append(c)
    if len(unique)<5:
        raise RuntimeError('Not enough topic candidates; trend source may be unavailable')
    listing='\n'.join(f"{i+1}. {c['title']} | language={c['lang']} | pageviews={c['views']} | type={c['kind']}" for i,c in enumerate(unique[:75]))
    prompt='''You are a senior editor choosing topics for short factual animated documentary videos. Select the 8 strongest DISTINCT topics from the supplied list. Prioritize a clear surprising story, visual potential, broad audience interest, reliable source potential and a useful takeaway. Pageviews are only one signal. Mix current trends and evergreen experiments when appropriate. Avoid routine celebrity gossip, pure sports scores, private-person tragedies, gore, speculation and topics that cannot be responsibly explained in 35-45 seconds. Choose only exact titles from the list. Return ONLY JSON: {"topics":[{"title":"exact title","lang":"en or sk","kind":"trend or experiment","angle":"one-sentence story angle in Slovak","why":"short reason in Slovak"}]}'''
    ranked=writer.llm_json(prompt, listing, 2200).get('topics',[])
    selected=[]
    for item in ranked:
        hit=next((c for c in unique if c['title'].lower()==str(item.get('title','')).lower() and c['lang']==item.get('lang')),None)
        if not hit: hit=next((c for c in unique if c['title'].lower()==str(item.get('title','')).lower()),None)
        if not hit or any(x['title'].lower()==hit['title'].lower() for x in selected): continue
        try:
            extract=writer.article(hit['lang'],hit['title'],maxc=1800)
        except Exception:
            extract=''
        if len(extract)<250: continue
        ident=hashlib.sha256((hit['lang']+'|'+hit['title']).encode()).hexdigest()[:10]
        selected.append({**hit,'id':ident,'angle':str(item.get('angle','')).strip(),'why':str(item.get('why','')).strip(),'summary':' '.join(extract.split())[:220], 'source':f"https://{hit['lang']}.wikipedia.org/wiki/"+urllib.parse.quote(hit['title'].replace(' ','_'))})
        if len(selected)>=8: break
    if len(selected)<5: raise RuntimeError(f'AI/source checks returned only {len(selected)} usable topics')
    STATE.write_text(json.dumps({'date':day.isoformat(),'topics':selected},ensure_ascii=False,indent=2),encoding='utf-8')
    # Publish the exact button-to-topic mapping before Telegram users can click a button.
    subprocess.run(['git','config','user.name','daily-bot'],check=True)
    subprocess.run(['git','config','user.email','daily-bot@users.noreply.github.com'],check=True)
    subprocess.run(['git','add','daily/pending_topics.json'],check=True)
    changed=subprocess.run(['git','diff','--cached','--quiet']).returncode != 0
    if changed:
        subprocess.run(['git','commit','-m','daily: publish topic choices'],check=True)
        subprocess.run(['git','pull','--rebase'],check=True)
        subprocess.run(['git','push'],check=True)
    lines=[f"🎬 VÝBER TÉM NA {day.strftime('%d.%m.%Y')}\n\nVyber jednu tému. Po kliknutí sa začne tvorba anglickej a slovenskej verzie.\n"]
    keyboard=[]
    for i,t in enumerate(selected,1):
        lines.append(f"\n{i}. {t['title']}\n{t['angle']}\n{t['why']}\n{t['summary']}\nZdroj: {t['source']}")
        keyboard.append([{'text':f"{i}. {t['title'][:42]}",'callback_data':'topic:'+t['id']}])
    keyboard.append([{'text':'🔄 Nový výber tém','callback_data':'topics:refresh'}])
    api('sendMessage',{'chat_id':os.environ['TELEGRAM_CHAT_ID'],'text':'\n'.join(lines)[:3900],'disable_web_page_preview':'true','reply_markup':json.dumps({'inline_keyboard':keyboard},ensure_ascii=False)})
    print(f'Sent {len(selected)} topics to Telegram')

if __name__=='__main__': main()
