# Daily routine for ChatGPT (every day at 5:12, Bratislava time)

The owner runs this as a ChatGPT scheduled task. Every day you add exactly TWO things to this repository
(`matejlucenec-source/realistic-cartoon-video-studio`, branch `main`). GitHub Actions then renders them for free and sends the
videos to the owner's Telegram. You never render anything yourself.

> **Never delete or change anything that exists.** Only ADD new files, one "create or update file contents" call per file,
> straight to `main`. Never touch `.github/`, `kreslene/`, `stickman/*.py`, other projects or other requests.
> Valid JSON only (check every comma and quote before saving).

## 1. Legends: one true-story Short (English)
1. Read `STORIES.md` completely: it is the exact format (`projects/<name>/project.json` + `script.json`, with `publish`,
   `hook_auto: true`, `thumb_text`, `thumb_prompt`, `characters`).
2. List the folders in `projects/` and never repeat a person or event that already has a folder.
3. Pick ONE real, little-known but well-documented true story of an extraordinary person: survival, rescue, courage, wartime spies
   and codebreakers, explorers, scientists, accidental heroes (like the existing ones: Violet Jessop, Juliane Koepcke, Frank Foley,
   Vasili Arkhipov, Tilly Smith, Doug Hegdahl...). Family friendly: no gore, no glorified violence.
4. Check the facts with web search (at least 2 reliable sources). Only well-established facts: no invented numbers, quotes or scenes
   presented as fact.
5. The FIRST sentence of `script.json` is the strongest hook of the story (danger, surprising number, decisive moment), sentence 2
   opens a curiosity loop. 45-90 s of narration. Every new picture gets a concrete `image` prompt that uses the character names.
6. Fill `publish` (YouTube title max 90 chars, description, tags, Instagram caption with a question). The video is published
   automatically at 00:30 Bratislava.
7. Save `projects/<name>/project.json` first, then `projects/<name>/script.json` (lowercase name, digits, underscores).

## 2. Stickman: one "What if?" Short (English + Slovak)
1. Read `STICKMAN.md` completely: it is the exact format of `stickman/requests/<name>.json`.
2. Read `stickman/topics_done.txt` and the file names in `stickman/requests/`; never repeat a topic.
3. Follow the section "What makes a Stickman Short worth watching" in STICKMAN.md exactly (the owner called the pizza video
   boring). Pick a fresh, family-friendly "What if...?" topic with a SURPRISING answer: best when a real person actually tried it,
   a real record or experiment exists, or it hits a hard limit of the body or physics. Before writing, find 3 surprising facts with
   web search (2+ reliable sources each) and put the links in `"sources"`. Never explain how to do anything dangerous.
4. Write 12-15 beats in English and natural, correct Slovak (informal "ty"): escalating timeline, one concrete new thing per beat,
   one real twist, no filler ("may", "balanced diet", "isn't predictable"...), the title answered in plain words, then the outro.
   "Don't try this!" only if the viewer could really do it (never for volcanoes, the Sun, the ocean...). Look at `stickman/example_good.json`
   for the tone. Run the self-check from STICKMAN.md before saving.
5. Save it as ONE new file `stickman/requests/<name>.json`.
   (If no request arrives by 9:17, GitHub makes a Stickman Short on its own with an AI-picked topic, so there is always one a day.)

## 3. Report to the owner (in Slovak, short)
Which story and which What-if topic you added (titles), the two file paths, and that the videos arrive on Telegram in a few minutes
(Legends is also published automatically at 00:30). If saving a file failed, say exactly which one and why.

---
## Paste this into ChatGPT as a scheduled task (daily, 5:12)
```
Každý deň o 5:12: otvor GitHub repozitár matejlucenec-source/realistic-cartoon-video-studio (vetva main), prečítaj súbor
DAILY_CHATGPT.md a urob presne jeho dnešné kroky: 1) Legends – jeden nový pravdivý príbeh podľa STORIES.md (priečinok
projects/<nazov>/ s project.json a script.json), 2) Stickman – jedna nová požiadavka „What if?“ podľa STICKMAN.md
(stickman/requests/<nazov>.json). Nič nemaž ani nemeň, len pridaj nové súbory, každý zvlášť priamo do main. Témy neopakuj.
Na konci mi po slovensky napíš, čo si pridal.
```
