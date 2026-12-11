# Quietly Legendary worker (owner, 2026-12-11)
GitHub Actions `make-ql.yml` renders reviewed items from `ql/queue/` (daily Short, a long video every second day; EN only) and sends
them to Telegram. Claude writes and fact-checks every item (script, NASA / Wikimedia Commons public-domain pictures, sources,
per-platform texts); the runner never writes scripts. File name = due date: `YYYY-MM-DD_short_slug.json` / `YYYY-MM-DD_long_slug.json`.
Done items move to `ql/done/`. Engine copies from kreslene-videa: stills.py, voice.py, telegram_send.py. Fonts: Abril Fatface (OFL), Poppins.
