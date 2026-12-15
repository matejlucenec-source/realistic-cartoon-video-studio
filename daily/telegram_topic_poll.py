
#!/usr/bin/env python3
"""Poll Telegram callbacks, acknowledge clicks and dispatch workflows."""

import json
import os
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OFFSET = ROOT / "telegram_update_offset.txt"
STATE = ROOT / "pending_topics.json"


def telegram(method, payload):
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    url = f"https://api.telegram.org/bot{token}/{method}"

    req = urllib.request.Request(
        url,
        data=urllib.parse.urlencode(payload).encode(),
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )

    try:
        with urllib.request.urlopen(req, timeout=35) as response:
            result = json.load(response)
    except urllib.error.HTTPError as error:
        body = error.read().decode(errors="replace")
        raise RuntimeError(f"Telegram {method} HTTP {error.code}: {body}")

    if not result.get("ok"):
        raise RuntimeError(f"Telegram {method}: {result}")

    return result["result"]


def github_dispatch(workflow, inputs=None):
    repo = os.environ["GITHUB_REPOSITORY"]
    token = os.environ["GH_DISPATCH_TOKEN"]
    ref = os.environ.get("GITHUB_REF_NAME", "main")

    payload = {"ref": ref}

    if inputs is not None:
        payload["inputs"] = inputs

    url = (
        f"https://api.github.com/repos/{repo}"
        f"/actions/workflows/{workflow}/dispatches"
    )

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "telegram-topic-picker",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            print(f"GitHub dispatch {workflow}: HTTP {response.status}")
    except urllib.error.HTTPError as error:
        body = error.read().decode(errors="replace")
        raise RuntimeError(
            f"GitHub dispatch {workflow} HTTP {error.code}: {body}"
        )


def answer(callback_id, message):
    telegram(
        "answerCallbackQuery",
        {
            "callback_query_id": callback_id,
            "text": message,
        },
    )


def send_message(chat_id, message):
    telegram(
        "sendMessage",
        {
            "chat_id": chat_id,
            "text": message,
        },
    )


def save_offset(value):
    OFFSET.write_text(str(value) + "\n", encoding="utf-8")

    def git(*args):
        subprocess.run(["git", *args], check=True)

    git("config", "user.name", "daily-bot")
    git("config", "user.email", "daily-bot@users.noreply.github.com")
    git("add", "daily/telegram_update_offset.txt")

    changed = subprocess.run(
        ["git", "diff", "--cached", "--quiet"]
    ).returncode != 0

    if not changed:
        print("Telegram offset unchanged.")
        return

    git("commit", "-m", "telegram: save update offset")
    git("pull", "--rebase", "origin", "main")
    git("push", "origin", "HEAD:main")

    print(f"Saved Telegram update offset: {value}")


def main():
    required = [
        "TELEGRAM_BOT_TOKEN",
        "TELEGRAM_CHAT_ID",
        "GH_DISPATCH_TOKEN",
        "GITHUB_REPOSITORY",
    ]

    for name in required:
        if not os.environ.get(name):
            raise RuntimeError(f"Missing environment variable: {name}")

    offset = int(OFFSET.read_text().strip()) if OFFSET.exists() else 0

    print(f"Checking Telegram updates. Current offset: {offset}")

    updates = telegram(
        "getUpdates",
        {
            "offset": offset,
            "timeout": 0,
            "allowed_updates": json.dumps(["callback_query"]),
        },
    )

    print(f"Telegram returned {len(updates)} update(s).")

    if not updates:
        print("No new Telegram button clicks.")
        return

    state = (
        json.loads(STATE.read_text(encoding="utf-8"))
        if STATE.exists()
        else {"topics": []}
    )

    print(f"Loaded {len(state.get('topics', []))} pending topic(s).")

    maxid = offset

    for update in updates:
        maxid = max(maxid, update["update_id"] + 1)

        callback = update.get("callback_query")

        if not callback:
            continue

        callback_id = callback["id"]
        data = callback.get("data", "")
        message = callback.get("message", {})
        chat_id = str(message.get("chat", {}).get("id", ""))

        print(f"Received callback: {data}")

        if chat_id != str(os.environ["TELEGRAM_CHAT_ID"]):
            print("Callback came from an unexpected chat.")
            answer(callback_id, "Tento výber nie je pre tento chat.")
            continue

        if data == "topics:refresh":
            answer(callback_id, "Pripravujem nový výber tém.")

            try:
                github_dispatch("telegram-topic-generator.yml")

                send_message(
                    chat_id,
                    "🔄 Pripravujem nový výber tém. "
                    "O chvíľu ti príde ďalšia správa.",
                )

                print("New topic generator dispatched.")

            except Exception as error:
                print(f"ERROR refreshing topics: {error}")
                send_message(
                    chat_id,
                    "❌ Nepodarilo sa spustiť nový výber tém:\n" + str(error),
                )

            continue

        if not data.startswith("topic:"):
            print(f"Unknown callback data: {data}")
            answer(callback_id, "Neznáme tlačidlo.")
            continue

        ident = data.split(":", 1)[1]

        topic = next(
            (
                item
                for item in state.get("topics", [])
                if item.get("id") == ident
            ),
            None,
        )

        if not topic:
            print(f"Topic ID not found in pending_topics.json: {ident}")
            answer(callback_id, "Tento výber už nie je platný.")
            continue

        title = topic["title"]
        language = topic["lang"]

        print(f"Selected topic: {title}")
        print(f"Selected topic language: {language}")

        answer(callback_id, "Tému som prijal. Spúšťam výrobu.")

        try:
            github_dispatch(
                "make-daily.yml",
                {
                    "channels": "nowmation pribehobox",
                    "selected_topic": title,
                    "selected_topic_lang": language,
                },
            )

            if message.get("message_id"):
                telegram(
                    "editMessageReplyMarkup",
                    {
                        "chat_id": chat_id,
                        "message_id": message["message_id"],
                        "reply_markup": json.dumps(
                            {"inline_keyboard": []}
                        ),
                    },
                )

            send_message(
                chat_id,
                f"✅ Vybral si: {title}\n"
                "Spúšťam Nowmation + Príbehobox.\n"
                "Rovnaká téma bude použitá v anglickej aj slovenskej verzii.\n"
                f"Zdroj: {topic['source']}",
            )

            print("Video workflow successfully dispatched.")

        except Exception as error:
            print(f"ERROR dispatching video workflow: {error}")

            send_message(
                chat_id,
                "❌ Tému som prijal, ale výrobu videí sa nepodarilo spustiť.\n"
                + str(error),
            )

    save_offset(maxid)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"FATAL ERROR: {error}", file=sys.stderr)
        raise
