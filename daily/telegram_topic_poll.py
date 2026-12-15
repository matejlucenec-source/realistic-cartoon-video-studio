#!/usr/bin/env python3
"""Poll Telegram inline-button callbacks and dispatch the selected topic workflow."""
import json, os, urllib.parse, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OFFSET=ROOT/'telegram_update_offset.txt'
STATE=ROOT/'pending_topics.json'

def call(method,payload):
    token=os.environ['TELEGRAM_BOT_TOKEN']
    req=urllib.request.Request(f'https://api.telegram.org/bot{token}/{method}',data=urllib.parse.urlencode(payload).encode(),headers={'Content-Type':'application/x-www-form-urlencoded'})
    with urllib.request.urlopen(req,timeout=35) as r: data=json.load(r)
    if not data.get('ok'): raise RuntimeError(f'Telegram {method}: {data}')
    return data['result']

def main():
    offset=int(OFFSET.read_text().strip()) if OFFSET.exists() else 0
    updates=call('getUpdates',{'offset':offset,'timeout':0,'allowed_updates':json.dumps(['callback_query'])})
    state=json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else {'topics':[]}
    maxid=offset
    for u in updates:
        maxid=max(maxid,u['update_id']+1)
        cb=u.get('callback_query')
        if not cb: continue
        data=cb.get('data','')
        chat_id=str(cb.get('message',{}).get('chat',{}).get('id',''))
        if chat_id != str(os.environ['TELEGRAM_CHAT_ID']):
            call('answerCallbackQuery',{'callback_query_id':cb['id'],'text':'Tento výber nie je pre tento chat.'})
            continue
        if data=='topics:refresh':
            repo=os.environ['GITHUB_REPOSITORY']; token=os.environ['GH_DISPATCH_TOKEN']; workflow=os.environ.get('TARGET_WORKFLOW','make-daily.yml')
            payload={'ref':os.environ.get('GITHUB_REF_NAME','main'),'inputs':{'channels':'nowmation pribehobox storybox','selected_topic':'','selected_topic_lang':'en'}}
            req=urllib.request.Request(f'https://api.github.com/repos/{repo}/actions/workflows/{workflow}/dispatches',data=json.dumps(payload).encode(),headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','Content-Type':'application/json','User-Agent':'telegram-topic-picker'})
            with urllib.request.urlopen(req,timeout=30) as r:
                if r.status not in (201,204): raise RuntimeError(f'GitHub dispatch returned {r.status}')
            call('answerCallbackQuery',{'callback_query_id':cb['id'],'text':'Pripravujem nový výber tém.'})
            call('sendMessage',{'chat_id':chat_id,'text':'🔄 Pripravujem nový výber tém. O chvíľu ti príde ďalšia správa.'})
            continue
        if not data.startswith('topic:'): continue
        ident=data.split(':',1)[1]
        topic=next((t for t in state.get('topics',[]) if t.get('id')==ident),None)
        if not topic:
            call('answerCallbackQuery',{'callback_query_id':cb['id'],'text':'Tento výber už nie je platný.'})
            continue
        repo=os.environ['GITHUB_REPOSITORY']; token=os.environ['GH_DISPATCH_TOKEN']; workflow=os.environ.get('TARGET_WORKFLOW','make-daily.yml')
        payload={'ref':os.environ.get('GITHUB_REF_NAME','main'),'inputs':{'channels':'nowmation pribehobox storybox','selected_topic':topic['title'],'selected_topic_lang':topic['lang']}}
        req=urllib.request.Request(f'https://api.github.com/repos/{repo}/actions/workflows/{workflow}/dispatches',data=json.dumps(payload).encode(),headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','Content-Type':'application/json','User-Agent':'telegram-topic-picker'})
        with urllib.request.urlopen(req,timeout=30) as r:
            if r.status not in (201,204): raise RuntimeError(f'GitHub dispatch returned {r.status}')
        call('answerCallbackQuery',{'callback_query_id':cb['id'],'text':'Téma vybraná! Spúšťam výrobu.'})
        call('editMessageReplyMarkup',{'chat_id':chat_id,'message_id':cb['message']['message_id'],'reply_markup':json.dumps({'inline_keyboard':[]})})
        call('sendMessage',{'chat_id':chat_id,'text':f"✅ Vybral si: {topic['title']}\nSpúšťam Nowmation + Príbehobox. Téma zostane zachovaná v oboch verziách.\nZdroj: {topic['source']}"})
    if maxid!=offset:
        OFFSET.write_text(str(maxid)+'\n')
        os.system('git config user.name "daily-bot"')
        os.system('git config user.email "daily-bot@users.noreply.github.com"')
        os.system('git add daily/telegram_update_offset.txt')
        os.system('git commit -m "telegram: save update offset" >/dev/null 2>&1 || true')
        os.system('git pull --rebase -q >/dev/null 2>&1 || true')
        os.system('git push -q >/dev/null 2>&1 || true')

if __name__=='__main__': main()
