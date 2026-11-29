# Illustrated story videos (instructions for ChatGPT)

> **IMPORTANT — never delete anything.** Only ADD the new files of your project folder. Do not replace the repository tree,
> do not create a commit that contains only your files, do not touch `.github/`, `kreslene/` or other projects.
> Use the GitHub "create or update file contents" call once per file. A commit that removes other files breaks video production.


Style: semi-realistic graphic-novel illustrations, one AI picture per scene, slow camera moves, a narrator,
one big word at a time on screen (like popular "story of ..." Shorts). Pictures are made by Cloudflare Workers AI (free daily quota).

Create `projects/<name>/` (lowercase, digits, underscores) with two files and commit them to `main`.
GitHub renders the video and sends it to the owner's Telegram.

## project.json
```json
{
  "mode": "story",
  "lang": "en",
  "format": "short",
  "characters": {
    "Leo": "young man in his 20s, messy dark brown hair, thin face, brown wool coat, dark vest, white shirt, grey trousers"
  },
  "style": "semi-realistic 2D graphic novel illustration, clean ink outlines, soft cel shading, muted natural colors, cinematic lighting, detailed background, expressive faces, no text, no letters, no watermark",
  "mood": "night"
}
```
- `format`: `short` = vertical 1080x1920 (TikTok, Reels, Shorts, 45-90 s), `long` = 1920x1080 (YouTube, 3-10 min).
- `characters`: describe every recurring character ONCE, very concretely (age, hair, face, clothes, colours). Whenever the name
  appears in an image prompt, this description is added, so the character looks the same in every picture. Use the names in prompts.
- `style` is optional (the default above). `mood`: `night` (calm), `day` (lighter), `rain` (sad). Optional `voice`
  (default narrator en-US-Chirp3-HD-Charon; sk-SK-Chirp3-HD-Puck for Slovak), `music_level` (default 0.12), `captions` (default true).

## script.json
A list of narration sentences. A sentence with `"image"` starts a new picture; the next sentences keep it until the next `"image"`.
```json
[
  {"text": "In 1914, a young man named Leo walked through a grey city with a gun in his pocket.", "image": "Leo walking alone down a wet cobblestone street of an old European city, worried face, grey overcast sky"},
  {"text": "He did not know that one moment would change the world."},
  {"text": "Years later, Leo was drifting alone in the middle of the ocean.", "image": "Leo standing in a small wooden rowing boat in the middle of a calm blue ocean, exhausted, looking down"}
]
```
Rules for a good video:
- First sentence = the hook (a surprising promise or question). Short sentences, spoken style, past tense, a clear ending or twist.
- A new picture every 1-2 sentences (every 3-5 seconds). Shorts: 12-25 pictures. Long videos: 40-120 pictures.
- Image prompts: describe only what is visible (who, where, action, emotion, light, camera angle). No text in pictures.
  Vary shots: wide establishing shot, medium shot, close-up of the face, over-the-shoulder, detail of hands/objects.
- Avoid violence shown graphically, real famous people's faces, brand logos and copyrighted characters.
- Last sentence: "Follow for more stories."
