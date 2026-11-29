# How to make a video in this repository (instructions for ChatGPT or any assistant)

> **IMPORTANT — never delete anything.** Only ADD the new files of your project folder. Do not replace the repository tree,
> do not create a commit that contains only your files, do not touch `.github/`, `kreslene/` or other projects.
> Use the GitHub "create or update file contents" call once per file. A commit that removes other files breaks video production.


You do NOT render anything yourself. You create one folder under `projects/` and commit it to `main`.
GitHub Actions (`.github/workflows/make-video.yml`) then renders it for free and attaches the MP4 files to the run.
The owner downloads them from the repository's **Actions** tab → the "Make video" run → **Artifacts**.

## 1. Folder

`projects/<name>/` where `<name>` is lowercase letters, digits and underscores, e.g. `projects/cats_see_en/`.
Changing any file in the folder later renders it again.

## 2. `project.json`

```json
{
  "lang": "en",
  "channel": "en",
  "format": "long",
  "short": {"from": 0, "to": 45, "title": "Your cat sees THIS"}
}
```
- `lang`: `en` or `sk` (voice language). `channel`: `en` (Get New Infos), `sk` (Naučíme sa) or `animals` (StoryBox) — picks the end card.
- `format`: `long` = 16:9 1920x1080, `short` = 9:16 1080x1920.
- `short` (only for long videos): seconds to cut into a vertical Short, with a title bar. Omit if not wanted.
- `silent: true` for videos without narration (animals games); then every scene needs `"dur"` in seconds.
- Optional `voice`: a Google Chirp 3 HD voice, default `en-US-Chirp3-HD-Charon` / `sk-SK-Chirp3-HD-Puck`.

## 3. `script.json`

A JSON list of sentences, in order. Each sentence is spoken and gets a number: 0, 1, 2, ...
```json
["Your cat is not staring at nothing.", "She sees light you can't.", "..."]
```
For several characters use objects: `{"text": "Fúkaj!", "voice": "sk-SK-Chirp3-HD-Charon", "pitch": 0.85}`
(`pitch` > 1 higher/cartoonish, < 1 deeper; length stays the same).

## 4. `scenes.json` (the picture)

```json
{
  "format": "long",
  "mascots": {"host": {"shirt": "#1fd5ff", "hair": "#2b1a12"}},
  "music": {"track": "brand", "level": 0.3},
  "sting": false,
  "captions": true,
  "scenes": [
    {"at": {"sent": 0}, "bg": "#3a86ff", "pattern": "rays", "transition": "whip", "items": [
      {"type": "emoji", "e": "🐱", "x": 0.38, "y": 0.45, "s": 0.22, "anim": "bounce"},
      {"type": "punch", "text": "SHE SEES IT", "x": 0.38, "y": 0.15, "size": 0.07, "box": "#ffffff", "at": {"sent": 0, "word": "nothing"}, "sound": "boing"},
      {"type": "mascot", "who": "host", "x": 0.86, "y": 0.98, "s": 0.17, "expr": "wow", "pose": "point"}
    ]}
  ]
}
```
Coordinates are fractions of the frame (0..1). `s` = width as a fraction of the frame width.

**When things happen (`at`)**: `{"sent": 3}` start of sentence 3; `{"sent": 3, "plus": 1.2}` 1.2 s later;
`{"sent": 3, "word": "cheese"}` when that word is spoken; a plain number = seconds after the scene starts. `out` hides an item.

**Scene keys**: `bg` colour, `pattern` (`rays`, `dots`, `grid`, `stripes`, `none`), `floor` true + `floor_y` + `floor_color`,
`transition` (`wipe`, `whip`, `zoom`, `slice`, `cut`), `zoom` (slow camera push, e.g. 0.05). Start a new scene every 2-3 s.

**Items** (`type`):
- `emoji` (`e`: any emoji, drawn as a sticker; `rot`), `text` (`text`, `size`, `color`, `box`), `punch` (big slammed word; `box`, `rot`)
- `list` (`items`: [...], `ats`: [...]), `arrow` (`from`: [x,y], `to`: [x,y], `color`), `counter` (`from`, `to`, `dur`, `size`), `bars`
- `mascot` (`who`: a key of `mascots`; `expr`: happy, wow, think, sad, angry, mad, flat, grin, cool, blow; `pose`: down, wave, point,
  pointL, up, hips, think, shrug, present, cheer, talk, rant, scoop, blow, show, nono; `look` -1..1; `flip`; `talk_sents`: [sentence numbers it speaks])
  `expr` and `pose` can change over time: `[[null, "happy"], [{"sent": 4}, "wow"]]`.
  Character look (`mascots` entries): `skin`, `hair`, `shirt`, `style` ("bald"), `hat` ("cap" or "police"), `vest`, `collar`, `tee`, `tie`, `badge`, `fringe`, `stubble`.
- `shape` (`shape`: rect/circle, `w`, `h`, `r`, `color`), `burst` (starburst with `text`), `confetti`
- props: `car` (`color`, `door` 0..1), `block` (prefab building), `newsmic`, `critter` (`kind`: frog, toad, tadpole), `steamburst`, `halo`, `bottle`, `tumbleweed`, `policecap`
- any item: `anim` (`pop`, `bounce`, `slide` + `from`, `drop`, `fade`), `xs`/`ys` keyframes to move it, `spin`, `wobble`, `sound`

**Sounds** (`"sound"` on any item, plays when it appears): pop, whoosh, boing, ding, thud, record_scratch, choir, kettle, tick,
steam, bass_car, car_door, engine_rev, brake_squeal, glass_tinkle, horn, cash_register, phone_ring, camera_beep.

A full real example: `projects/example_tickle_en/`. The engine reference: `kreslene/render.py` (top docstring).

## Rules
- Keep the screen clean: at most one text element besides the captions. Every punchline gets a visual gag or a sound.
- Facts must be true; put 2-4 real sources in the video description (not in the video).
- Never commit API keys. The voice key is the repository secret `GOOGLE_TTS_KEY`.
