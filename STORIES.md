# Illustrated story videos (instructions for ChatGPT)

> **IMPORTANT — never delete anything.** Only ADD the new files of your project folder. Do not replace the repository tree,
> do not create a commit that contains only your files, do not touch `.github/`, `kreslene/` or other projects.
> Use the GitHub "create or update file contents" call once per file. A commit that removes other files breaks video production.


Style: semi-realistic graphic-novel illustrations, one AI picture per scene, slow camera moves, a narrator,
one big word at a time on screen (like popular "story of ..." Shorts). Pictures are made by Google Imagen (Google Cloud credit) when the secret GOOGLE_IMAGEN_KEY is set, otherwise (or when the credit is over) by Cloudflare Workers AI (free daily quota).
Image prompts: describe plainly what is visible; avoid violence/gore words, Google may refuse them (that picture then falls back to Cloudflare).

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
  "mood": "night",
  "hook_auto": true,
  "hook_title": "AUTO: selected from the strongest sentence in script.json",
  "thumb_text": "UNSINKABLE?",
  "thumb_prompt": "A dramatic cinematic close-up portrait of the main character, showing the defining danger or object of the story in the same frame, expressive face, intense but historically grounded atmosphere, strong directional lighting, dark uncluttered background, clear focal point, vertical poster composition, leave clean negative space in the upper third for a short headline, no text, no letters, no watermark"
}
```
- `publish` (REQUIRED): the video is published AUTOMATICALLY to YouTube Shorts and Instagram Reels after rendering
  (scheduled for 00:30 Bratislava = 18:30 New York). Fill it in, in English:
  ```json
  "publish": {
    "youtube_title": "She Survived the Titanic... and Two More Disasters (max 90 chars, curiosity + name/event)",
    "youtube_description": "2 short sentences.\n\n#shorts #history #titanic",
    "youtube_tags": ["violet jessop", "titanic survivor", "true story", "history shorts", "untold history"],
    "instagram_caption": "1-2 short sentences + a question for comments.\n\n#history #titanic #truestory #untoldhistory #violetjessop"
  }
  ```
  Hashtags: 1 big (#history), 2 topic (#titanic), 1-2 exact (#violetjessop). Never #fyp/#viral/#foryou. YouTube tags: max 450 chars total.
  `"enabled": false` inside publish = render only, do not post.
- `hook_auto`: set to `true` for every new story. The renderer scores the narration sentences and automatically selects the strongest short line (danger, surprising number, decisive action, stakes, or twist), then displays a concise version of up to 6 words as the opening hook.
- The FIRST spoken sentence in `script.json` must itself be the strongest fast hook from the story. Put that exact sentence first, then use sentence 2 to open a curiosity loop. Do not start with dates, background, or "This is the story of".
- `hook_title` is a manual override only when `hook_auto` is false or omitted. When automatic mode is on, the renderer derives the on-screen hook from the story text.
- `thumb_text` (2-4 words): text on the thumbnail (sent to Telegram with the video).
- `thumb_prompt` (recommended): a separate image-generation prompt for a cinematic vertical thumbnail. The image is generated independently and cached as `images/thumbnail.jpg`; it is not reused from a story scene. Compose for one expressive face + one unmistakable story object/moment, high contrast, simple background, and leave clear space in the upper third for the headline. Do not ask the image model to draw text. If omitted, the renderer keeps using `thumb_image` as a backwards-compatible fallback.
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
Effects: add `"fx": "shake"` (camera shake + hit), `"flash"` (white flash + hit) or `"boom"` (hit only) to the sentence of a twist or shock.
Use 2-4 per Short, never two in a row. Every video already opens with a flash, a hit and a punch-in zoom.
Numbers and names in the captions are highlighted automatically, so write numbers as digits (3, 1912) and use names.

Rules for a good video (the first 3 seconds decide everything):
- Sentence 1 (max 12 words) = the hook. Use one of: an impossible-sounding fact ("This woman survived three sinking ships."),
  a direct challenge ("You've never heard of the man who..."), a shocking number, or the ending first ("He died rich. He started with nothing.").
  Never start with background, dates alone or "This is the story of".
- Sentence 2 opens a loop: promise what is coming ("But the third time was the strangest of all.").
- First 3 sentences each get their own picture (fast cuts), close-ups of faces for emotion.
- Middle: rising tension, one surprising turn marked with fx. End: the payoff of the hook + a one-line twist or lesson.
- First sentence = the hook (a surprising promise or question). Short sentences, spoken style, past tense, a clear ending or twist.
- A new picture every 1-2 sentences (every 3-5 seconds). Shorts: 12-25 pictures. Long videos: 40-120 pictures.
- Image prompts: describe only what is visible (who, where, action, emotion, light, camera angle). No text in pictures.
  Vary shots: wide establishing shot, medium shot, close-up of the face, over-the-shoulder, detail of hands/objects.
- Avoid violence shown graphically, real famous people's faces, brand logos and copyrighted characters.
- Last sentence: "Follow for more stories."
