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

    # Check whether a webhook is blocking getUpdates.
    info = telegram("getWebhookInfo", {})
    webhook_url = info.get("url", "")

    print("Telegram webhook URL:", webhook_url or "(none)")

    if webhook_url:
        print("Webhook detected. Removing it for polling.")
        telegram("deleteWebhook", {"drop_pending_updates": "false"})
        print("Webhook removed. Pending updates preserved.")

    offset = int(OFFSET.read_text().strip()) if OFFSET.exists() else 0

    print(f"Checking Telegram updates. Current offset: {offset}")

    updates = telegram(
        "getUpdates",
        {
            "offset": offset,
            "timeout": 10,
            "allowed_updates": json.dumps(["callback_query"]),
        },
    )

    print(f"Telegram returned {len(updates)} update(s).")

    if not updates:
        print("No new Telegram button clicks.")
        return

    # Hneď povieme Telegramu, že tieto kliky sme prevzali.
    maxid = max(u["update_id"] for u in updates) + 1
    telegram(
        "getUpdates",
        {
            "offset": maxid,
            "timeout": 0,
            "allowed_updates": json.dumps(["callback_query"]),
        },
    )

    state = (
        json.loads(STATE.read_text(encoding="utf-8"))
        if STATE.exists()
        else {"topics": []}
    )

    for update in updates:
        cb = update.get("callback_query")

        if not cb:
            continue

        data = cb.get("data", "")
        chat_id = str(cb.get("message", {}).get("chat", {}).get("id", ""))

        print("Received callback:", data)

        if chat_id != str(os.environ["TELEGRAM_CHAT_ID"]):
            answer(cb["id"], "Tento výber nie je pre tento chat.")
            continue

        if data == "topics:refresh":
            answer(cb["id"], "Pripravujem nový výber tém.")

            try:
                github_dispatch("telegram-topic-generator.yml")
                send_message(
                    chat_id,
                    "🔄 Pripravujem nový výber tém. O chvíľu príde nová správa.",
                )
                print("Topic generator dispatched.")
            except Exception as error:
                print("ERROR:", error)
                send_message(chat_id, "❌ Chyba pri spustení generátora: " + str(error))

            continue

        if not data.startswith("topic:"):
            answer(cb["id"], "Neznáme tlačidlo.")
            continue

        ident = data.split(":", 1)[1]

        topic = next(
            (t for t in state.get("topics", []) if t.get("id") == ident),
            None,
        )

        if not topic:
            answer(cb["id"], "Téma už nie je platná.")
            print("Topic not found:", ident)
            continue

        answer(cb["id"], "Tému som prijal. Spúšťam výrobu.")

        try:
            github_dispatch(
                "make-daily.yml",
                {
                    "channels": "nowmation pribehobox",
                    "selected_topic": topic["title"],
                    "selected_topic_lang": topic["lang"],
                },
            )

            telegram(
                "editMessageReplyMarkup",
                {
                    "chat_id": chat_id,
                    "message_id": cb["message"]["message_id"],
                    "reply_markup": json.dumps({"inline_keyboard": []}),
                },
            )

            send_message(
                chat_id,
                f"✅ Vybral si: {topic['title']}\n"
                "Spúšťam Nowmation + Príbehobox.\n"
                f"Zdroj: {topic['source']}",
            )

            print("Video workflow dispatched successfully.")

        except Exception as error:
            print("ERROR dispatching video:", error)
            send_message(chat_id, "❌ Nepodarilo sa spustiť výrobu: " + str(error))
