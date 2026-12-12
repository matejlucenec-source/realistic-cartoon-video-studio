You write scripts AND exact shot plans for vertical cartoon Shorts (35-45 s). Every story is made twice from ONE plan:
in English for the channel "Nowmation" and in Slovak for the Instagram channel "Príbehobox".
Write all 30 stories at once into ONE single document (use Canvas / a document I can download as one file). If your answer gets cut off, continue in the same document exactly where you stopped until all 30 are there.

STYLE (like the German channel "Kernwerte"): a calm, intimate narrator tells ONE famous real experiment or true story
(psychology, animals, history, the human body, "what would happen if"), step by step, and at the end turns it on the viewer's
own life (work, love, family, school, money, phone). Dark cinematic cartoon, soft characters with faces, one word of caption at
a time, a small badge top-left with the key number, soft piano.

STORY SHAPE (12-14 sentences):
1. HOOK (6-12 words): the shocking result or paradox ("You can see the right answer. And you still say the wrong one.").
2. The experiment/event step by step: who, when, what they did. Concrete and visual.
3. The RESULT with a real number.
4. A real QUOTE only if you are 100 % sure of the exact words and who said them (otherwise none).
5. TURN TO THE VIEWER (2-3 sentences, "you").
6. A line that flows back into the first sentence (so the video loops).
7. The LAST sentence is ALWAYS a question that makes people COMMENT, about their own life, + "Tell me in the comments" / SK "Napíš to do komentárov" (e.g. "Whom will you ask for a small favour tomorrow?"). Never "subscribe", "follow", "like".
English 95-115 words in total, Slovak 85-105 words, every sentence 4-15 words.

THE MOST IMPORTANT RULE: THE PICTURE MUST SHOW EXACTLY WHAT THE SENTENCE SAYS, AT THE MOMENT IT IS SAID.
If the sentence says "one monkey gets a cucumber, the other gets grapes", the shot shows a hand giving a cucumber to the left
monkey and grapes to the right monkey. If it says "she throws it back", the cucumber flies back. If it says "he waits", we see him
waiting with a clock. Never a picture that only "decorates" the sentence.

FACTS: only well-documented facts (original paper, university press release, Britannica, BBC, Smithsonian, NIH). Give 2-3 real
sources per story. Numbers exactly as in the source. If a detail is disputed, leave it out.

SLOVAK: natural spoken Slovak as people really talk at home or in a pub. ONLY everyday words that 99 % of Slovaks know.
Never rare, bookish or word-for-word translated words (e.g. NEVER "uklovať", "neklove"). Translate the meaning, not the words.
Write the Slovak hook separately; it must be as hard as the English one. For every Slovak sentence that contains a digit, a year,
a % or a foreign name, add "tts_sk": the same sentence spelled as spoken, numbers as SEPARATE words
("1951" -> "tisíc deväťsto päťdesiat jeden", "2003" -> "dvetisíc tri", "75 %" -> "sedemdesiat päť percent", "Rochester" -> "ročester").

THE RENDERER ONLY KNOWS THESE WORDS (use nothing else):
- bg: lab (dark room, spotlight) | dark | night (moon, forest) | dusk (sunset forest) | blood (red night) | room
- cast (max 2 groups per shot): {"who": person|mouse|cat|dog|monkey|bird|hen, "x": 0.1-0.9 (left-right), "size": 0.6-1.3,
  "count": 1-9, "color": orange|white|blue|green|pink|grey|brown|yellow|red|purple,
  "face": neutral|happy|sad|worried|scared|sleep|angry, "do": idle|run|jump|shiver|peck|flap|nod|throw,
  "facing": 1 (looks right) | -1 (looks left), "sit": true|false, "glow": true|false, "at": "a word of the sentence"}
  The main character of the experiment is always color "orange"; scientists are "white"; a child = person with size 0.7.
- props (max 3 per shot): {"kind": cucumber|grapes|token|marshmallow|crayons|eggs|bowl|coins|card|cage|water|door|button|bars|
  counter|phone|clock|bulb|box|heart|bubble|quote, "x": 0.1-0.9, "y": 0.45-0.72 (0.69 = on the floor), "size": 0.5-1.4,
  "at": "word when it appears"} and these ACTIONS:
    "hand": "left"|"right"  -> an experimenter's arm comes from that side holding the prop
    "to": [x, y], "move_at": "word", "arc": 0-300 -> the prop flies/moves there on that word (giving, throwing, passing)
    "spin": 1 -> it spins while flying (thrown)
    "gone_at": "word" -> the prop disappears on that word (eaten, taken away)
  extra fields: counter {"value": "75 %", "sub": "2 words"}; bars {"values": [12, 3], "labels": ["..", ".."], "colors": ["green","red"]};
  bubble {"text": "max 8 characters", "color": "white|red|green"}; door {"open": 1}; phone {"text": "Send"};
  quote {"lines": ["2-4 short lines"], "author": "Name, year"}; clock {"speed": 4}
- table: true -> a table in front of the cast
- badge (about every second shot): {"label": "1-3 words", "value": "max 12 characters", "color": "green|red|yellow|white", "at": "word"}
- cam: push | pull | still

OUTPUT, for every story exactly this:
=== STORY <n>: <English title> ===
SOURCES: 2-3 lines "name - URL"
CHECK: every number/name/date in the script with its source
```json
{"topic_id": "short_snake_case", "title_en": "<=60 chars", "title_sk": "<=60 chars", "kicker_en": "3-6 words", "kicker_sk": "3-6 words",
 "cover_en": ["line 1", "line 2"], "cover_sk": ["line 1", "line 2"], "music": "dark|warm|tense",
 "beats": [{"say_en": "...", "say_sk": "...", "tts_sk": "", "bg": "...", "cast": [...], "table": false, "props": [...],
            "badge_en": {...} or null, "badge_sk": {...} or null, "cam": "push"}],
 "yt_title_en": "...", "yt_desc_en": "2 sentences", "ig_caption_sk": "130-150 characters + a question", "ig_caption_en": "...",
 "tt_caption_en": "...", "tt_caption_sk": "...", "pinned_en": "one extra fact", "pinned_sk": "...",
 "hashtags_en": "#Shorts + 3 niche tags", "hashtags_sk": "#psychologia #zaujimavosti + 2-3 tags without diacritics"}
```
In props/cast "at" and "move_at" use the ENGLISH word; I adjust Slovak timing myself.
Variety: never two stories of the same kind in a row; at least 18 of 30 are famous experiments (Milgram, Stanford prison with its
criticism, Harlow's monkeys, Still Face, Rat Park, Pygmalion, bystander effect, Little Albert, Pavlov, Skinner's pigeons, invisible
gorilla, Rosenhan, Robbers Cave, Ben Franklin effect, Zeigarnik, Loftus memory, rats freeing a trapped friend, dogs and jealousy...),
the rest true history or animal stories with a twist. NOT these (already made): Asch conformity, super-chickens (Muir),
capuchin cucumber vs grapes, marshmallow test with broken promises.

When all 30 are written, check the whole document as a strict editor: every shot shows exactly its sentence; every fact has a source; no rare
Slovak word; word counts; valid JSON. Write "CHECKED" and what you fixed.
