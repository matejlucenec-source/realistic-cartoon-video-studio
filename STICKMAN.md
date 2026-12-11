# Stickman "What if?" Shorts (instructions for ChatGPT)

> **Never delete or change anything.** Only ADD one new file: `stickman/requests/<name>.json` (lowercase, digits, underscores).
> One "create or update file contents" call, straight to `main`. GitHub renders it, makes an English AND a Slovak video and sends both to Telegram.

Before writing: read the quality section below, `stickman/topics_done.txt` and the file names in `stickman/requests/` and never repeat a topic.

## ⭐ What makes a Stickman Short worth watching (owner, 2026-12-04: "the pizza video said nothing interesting")
The pizza script failed because it was a vague nutrition lecture: "may", "depending on the toppings", "your body needs variety",
"eat vegetables". Nobody shares that. Every Short must make the viewer say "wait, WHAT?" at least three times.

**1. Pick a topic with a surprising answer.** Before writing, list 3 concrete, surprising, verified facts or a real person/event
the story can follow. If you can't, pick another topic. Good: a real record or experiment (someone actually did it), a hard limit
of the body or physics, an unexpected twist ending. Bad: anything whose answer is "it's unhealthy, eat a balanced diet".

**2. Structure (12-15 beats, 40-55 s):**
- Beat 1: the title question, said fast.
- Beat 2: immediate stakes or a real person who tried it ("One teenager actually did this.").
- Beats 3-10: an ESCALATING timeline with concrete markers (minute 1 → hour 17 → day 3 → day 11), each step worse or weirder,
  each beat = one concrete fact, number, consequence or joke. Use `clock`, `stat`, `xray`, scenes.
- One twist near the end (what nobody expects: the record was banned, it got better instead of worse, the real reason...).
- The payoff: the last content beats ANSWER the title in plain words (what concretely happens to you / the planet), then the outro.
- "Don't try this!" ONLY when the viewer could really do it (eat, drink, not sleep, carry, wear...). For impossible scenarios
  (all volcanoes erupt, the Sun or the ocean disappears, the Moon falls) a warning is nonsense: end on the strongest fact or a joke.

**3. Banned filler:** "may", "might", "depending on", "can be part of a balanced diet", "your body needs variety", advice
lectures, repeating the question, beats that only say how someone feels without new information.

**4. Facts:** ChatGPT must check every number, record, name and date with web search (2+ reliable sources) and put the links in
`"sources": ["https://...", "https://..."]`. Use specific numbers ONLY when a source states them exactly; otherwise leave the beat out.

**4b. "What if the world...?" topics (owner, 2026-12-05: the volcano video "said nothing" and ended with a pointless "don't try this").**
The volcano script listed generic textbook lines (ash is dangerous, SO2 reflects sunlight) and ended with "the exact impact isn't
predictable", so the title was never answered. For a world-scale what-if: follow a concrete timeline (minute 1, day 1, week 2, the
next summer, year 2...), make every step a concrete consequence for YOU (sky, food, weather, school, phone signal, flights), and use
real events as proof (e.g. Tambora 1815 -> 1816 snow in summer and failed harvests; Eyjafjallajökull 2010 -> flights grounded across
Europe). Never end on "nobody knows / it's unpredictable"; say what the evidence shows. Banned also: "isn't predictable",
"scientists can't say", "it would be catastrophic" without saying what exactly.

**5. Self-check before saving:** (a) at least 3 beats a friend would repeat out loud, (b) no banned filler, (c) every beat adds
something new, (d) the twist is real and sourced, (e) the title question is answered concretely, (f) "Don't try this" only if the viewer could
actually do it. If any fails, rewrite.

Good example (shape and tone, do not submit it as-is): `stickman/example_good.json` ("What if you never slept?": a real teenager,
264 hours, hour 17 = like alcohol in the blood, pinball with a sleep scientist, microsleeps, Guinness stopped the record).

## Format (valid JSON, check commas and quotes)
```json
{
 "topic": "What if you ate 1 kg of marshmallows?",
 "main_draw": "a big pile of white fluffy marshmallows",
 "slug": "marshmallows_1kg",
 "title_en": "What If You Ate 1 KG of Marshmallows? 😳", "title_sk": "Čo ak zješ 1 kg marshmallow? 😳",
 "hook_en": "1 KG OF MARSHMALLOWS", "hook_sk": "1 KG MARSHMALLOW",
 "thumb_en": "He ate 1 KG", "thumb_sk": "Zjedol 1 KG",
 "desc_en": "2 sentences (+ 'Don't try this at home.' only if doable).", "desc_sk": "2 vety.",
 "hashtags_en": "#whatif #stickman #shorts #funny #science #animation",
 "hashtags_sk": "#cobybolo #panacik #shorts #vtipne #veda #animacia",
 "beats": [
  {"en": "What happens if you eat 1 kg of marshmallows?", "sk": "Čo sa stane, ak zješ kilo marshmallow?", "action": "intro", "prop": "😳"},
  {"en": "You open a huge bag, and it smells amazing.", "sk": "Otvoríš obrovské vrecko a vonia úžasne.", "action": "think", "prop": "🛍️", "draw": "a huge open plastic bag full of marshmallows"},
  {"en": "...", "sk": "...", "action": "eat", "prop": "😋"},
  {"en": "Don't try this at home!", "sk": "Neskúšaj to doma!", "action": "warning", "prop": "⚠️"},   (only for things a viewer could do)
  {"en": "Follow for more crazy what ifs!", "sk": "Sleduj ma pre ďalšie šialené čo-keby!", "action": "outro", "prop": "👍"}
 ]
}
```

## Slovak-only Shorts (owner, 2026-12-11)
Add `"langs": ["sk"]` to make ONLY the Slovak video (Slovak stories: business, Slovak mafia, Slovak events). Then every beat has only
`"sk"` and the script only `title_sk`, `hook_sk`, `thumb_sk`, `desc_sk`, `hashtags_sk`. Without `langs` the Short is EN + SK as before.
`punch` is shared by both languages: use numbers or words that read in both (e.g. "2004", "-10 KG"), never English-only words in an EN + SK script.

## Rules
- **Any interesting topic**: "What if you ate 1 kg of ketchup?", "What if you won the lottery (10,000 €)?",
  "What if you put water in a car's fuel tank?", "What if you never slept?"...
- **Eating / drinking topics**: use the built-in animations (eat, gulp, xray, sick, toilet, doctor, hospital...).
- **Every other topic** (and any beat that needs a concrete situation): give the beat a `"scene"` = an English description of ONE
  simple picture showing exactly what happens, with a stick figure if a person is needed:
  "a stick figure pouring a bottle of water into a car fuel tank", "a stick figure holding a giant lottery check, money flying",
  "a broken car engine with white smoke at the side of a road". The picture is drawn by AI as a big card; the stickman reacts
  below it. Add `"mood"`: happy, shock, wow, sad, angry, think, sick, point or talk.
  Max 6 beats with a scene per video (each picture costs part of the free daily picture quota). The other beats use the animations.
- `main_draw` is ONE object (never a person): the food, the lottery ticket, the fuel pump... It slams in at the start and is on the thumbnail.
- `title_en` / `title_sk` = the same question as beat 1, short (max 7 words + 1 emoji), e.g. "What If You Ate 1 KG of Marshmallows? 😳".
- **Thumbnail** (made automatically, like our best educational Shorts): `thumb_en` / `thumb_sk` = 2-4 SHOCKING words, NOT the title
  (first half white, second half yellow): "1 KG OF SUGAR?!", "11 DAYS AWAKE", "WATER IN THE TANK?!". Under it the `main_draw`
  object huge, and the shocked stickman with a red arrow pointing at it. So `main_draw` must be the most striking object of the topic.
- Optional per beat: `"punch"`: 1-3 words slammed on top of the screen for the biggest moments ("DAY 3", "PLOT TWIST", "BOOM!"),
  max 4 per video; `"number"`: `{"to": 10000, "suffix": " €"}` = a counter that counts up (use it for the key number of the topic).
  Never both in one beat.
- `main_draw` (REQUIRED): plain English description of the main object. It is drawn as a real cartoon picture and shown in the
  belly, in the hand while eating, in thought bubbles, in piles. Without it only emoji appear.
- `draw` (optional, per beat, max 4 different in the whole video): another concrete object for that beat ("a glass of water",
  "a red hot chili pepper", "a toothbrush"). One object, no people, no text.
- `prop`: one emoji, only a fallback when no picture can be drawn.
- `action` ONLY from (never "wow", "sad" or a mood name; moods go into `mood` of a scene beat): intro, think, eat, gulp, xray, sick, hot, shock, run, toilet, doctor, hospital, faint, clock, stat, happy,
  warning, explode, outro. Vary them. `stat` needs `"count"` 3-30 (a pile of that many objects is shown).
- 12-15 beats, each max 14 words, funny and dramatic, talk to "you". Total 40-55 s.
- `sk` = natural, grammatically correct Slovak, informal "ty" (not word by word). Same meaning as `en`.
- Facts: verified (see "What makes a Stickman Short worth watching"): specific numbers only with sources in `sources`. No invented numbers, studies or quotes. Family friendly: no drugs, weapons, suicide, blood.
  Never explain how to do anything dangerous. One "Don't try this!" beat before the outro ONLY when the viewer could actually do it; never for impossible world scenarios.

## Pictures are required (owner, 2026-12-04)
A Short without its AI pictures (a stickman surrounded by question marks) is never sent. If the free daily Cloudflare picture quota
(10,000 neurons, resets 01:00 Bratislava) is used up, the run stops, the script waits in `stickman/pending/`, the owner gets a
Telegram note, and the next morning's 9:17 run renders it with pictures. Keep scenes + draws to max 8 per video.
