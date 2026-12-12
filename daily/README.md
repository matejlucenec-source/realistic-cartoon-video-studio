# daily/: free daily Shorts for Nowmation (EN), Príbehobox (SK Instagram) and StoryBox (EN kids)

Owner, 2026-12-12: these channels are made by GitHub every day, for free, also when Claude has no limit left.
- `.github/workflows/make-daily.yml` runs at 6:13 Bratislava (and by hand: Actions > Daily free Shorts > Run workflow).
- For each channel: `daily/queue/<YYYY-MM-DD>_<channel>_<slug>.json` written and fact-checked by Claude wins. Otherwise
  `daily/write.py` takes yesterday's most-read Wikipedia subjects, picks the best one for the channel, writes the script and the
  picture plan with Cloudflare Workers AI (free allowance; GitHub Models was retired in July 2026) using ONLY that article's facts,
  and a second AI pass checks every sentence against the article (unsupported -> fixed or no video).
- `daily/build.py` voices it (Google Chirp), builds the scenes in the look of the owner's best Shorts (props from the kreslene engine,
  FLUX stickers for missing objects), renders, runs qa_check.py and sends only a pass to Telegram (mp4, cover, one message per platform).
- Engine: `daily/engine` = a copy of kreslene-videa (render.py, props.py, props2.py, ...). Re-copy it when the engine changes there.
- Item format: see daily/write.py SYSTEM (title, hook_text, cover_l1/l2, beats[{say, show{set, prop, sticker, you, text, number, fx}}],
  captions, pinned comments, hashtags, sources).
- Quietly Legendary keeps its own worker (ql/, make-ql.yml). Get New Infos and Naučíme sa are made by Claude (kreslene-videa).
