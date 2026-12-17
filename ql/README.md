# Quietly Legendary worker (owner, 2026-12-11)
GitHub Actions `make-ql.yml` renders reviewed items from `ql/queue/` (daily Short, a long video every second day; EN only) and sends
them to Telegram. Claude writes and fact-checks every item (script, NASA / Wikimedia Commons public-domain pictures, sources,
per-platform texts); the runner never writes scripts. File name = due date: `YYYY-MM-DD_short_slug.json` / `YYYY-MM-DD_long_slug.json`.
Done items move to `ql/done/`. Engine copies from kreslene-videa: stills.py, voice.py, telegram_send.py. Fonts: Abril Fatface (OFL), Poppins.

Long items (kind "long", 16:9): put the subscribe line in the middle of `script` (40-60 %) and set `"cta": null`, end on one comment
question. A shot may start inside a long sentence (`[sentence, word_index]`) so the picture changes every 2-3 s, and `"chapters"`
(`[[sentence, "title"], ...]`) fills `{CHAPTERS}` in popisy with timestamps from the real voice. Nothing is stored on GitHub: a video
over 48 MB (every long one) is re-encoded to 720p two-pass and that Telegram copy is the file to upload.
Pictures: `ql-images.yml` (QL picture finder) lists NASA/Commons search results, `cat:Category` lists a Commons category, and
`file:Exact name.jpg` confirms one file exists and shows its licence (result on the `preview` branch, pictures.txt).
