# Stickman "What if?" Shorts (instructions for ChatGPT)

> **Never delete or change anything.** Only ADD one new file: `stickman/requests/<name>.json` (lowercase, digits, underscores).
> One "create or update file contents" call, straight to `main`. GitHub renders it, makes an English AND a Slovak video and sends both to Telegram.

Before writing: read `stickman/topics_done.txt` and the file names in `stickman/requests/` and never repeat a topic.

## Format (valid JSON, check commas and quotes)
```json
{
 "topic": "What if you ate 1 kg of marshmallows?",
 "main_draw": "a big pile of white fluffy marshmallows",
 "slug": "marshmallows_1kg",
 "title_en": "What If You Ate 1 KG of Marshmallows? 😳", "title_sk": "Čo ak zješ 1 kg marshmallow? 😳",
 "hook_en": "1 KG OF MARSHMALLOWS", "hook_sk": "1 KG MARSHMALLOW",
 "thumb_en": "He ate 1 KG", "thumb_sk": "Zjedol 1 KG",
 "desc_en": "2 sentences. Don't try this at home.", "desc_sk": "2 vety. Neskúšaj to doma.",
 "hashtags_en": "#whatif #stickman #shorts #funny #science #animation",
 "hashtags_sk": "#cobybolo #panacik #shorts #vtipne #veda #animacia",
 "beats": [
  {"en": "What happens if you eat 1 kg of marshmallows?", "sk": "Čo sa stane, ak zješ kilo marshmallow?", "action": "intro", "prop": "😳"},
  {"en": "You open a huge bag, and it smells amazing.", "sk": "Otvoríš obrovské vrecko a vonia úžasne.", "action": "think", "prop": "🛍️", "draw": "a huge open plastic bag full of marshmallows"},
  {"en": "...", "sk": "...", "action": "eat", "prop": "😋"},
  {"en": "Don't try this at home!", "sk": "Neskúšaj to doma!", "action": "warning", "prop": "⚠️"},
  {"en": "Follow for more crazy what ifs!", "sk": "Sleduj ma pre ďalšie šialené čo-keby!", "action": "outro", "prop": "👍"}
 ]
}
```

## Rules
- **ONLY eating or drinking topics**: "What if you ate / drank / swallowed X?" (1 kg of ketchup, 10 coffees, a whole lemon,
  50 chili peppers, a bucket of popcorn...). The animation can only show eating, swallowing, the x-ray stomach, feeling sick,
  the toilet, the doctor and the hospital. Topics like wearing, sleeping, running or touching things CANNOT be shown: never pick them.
- `main_draw` is the FOOD or DRINK itself, never a person: "a big pile of white fluffy marshmallows", "a big glass bottle of ketchup".
- **Beat 1 is ALWAYS the title as a question**: "What happens if you eat 1 kg of marshmallows?" / "Čo sa stane, ak zješ kilo marshmallow?"
  (no other words). It is read faster than the rest; the object slams in huge and rains down, `hook_en`/`hook_sk` (2-4 words, CAPS)
  is a yellow banner. Beat 2 goes straight into the story (no "let's rewind").
- `title_en` / `title_sk` = the same question as beat 1, short (max 7 words + 1 emoji). The WHOLE title is printed big on the
  thumbnail (number and object in yellow), so keep it short and punchy, e.g. "What If You Ate 1 KG of Marshmallows? 😳".
- `main_draw` (REQUIRED): plain English description of the main object. It is drawn as a real cartoon picture and shown in the
  belly, in the hand while eating, in thought bubbles, in piles. Without it only emoji appear.
- `draw` (optional, per beat, max 4 different in the whole video): another concrete object for that beat ("a glass of water",
  "a red hot chili pepper", "a toothbrush"). One object, no people, no text.
- `prop`: one emoji, only a fallback when no picture can be drawn.
- `action` ONLY from: intro, think, eat, gulp, xray, sick, hot, shock, run, toilet, doctor, hospital, faint, clock, stat, happy,
  warning, explode, outro. Vary them. `stat` needs `"count"` 3-30 (a pile of that many objects is shown).
- 12-15 beats, each max 14 words, funny and dramatic, talk to "you". Total 40-55 s.
- `sk` = natural, grammatically correct Slovak, informal "ty" (not word by word). Same meaning as `en`.
- Facts: only well-known, general facts. No invented numbers, studies or quotes. Family friendly: no drugs, weapons, suicide, blood.
  Never explain how to do anything dangerous. Always one "Don't try this!" beat before the outro.
