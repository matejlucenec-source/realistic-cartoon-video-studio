# 30 Vertical Cartoon Shorts: Scripts & Shot Plans (Nowmation / Príbehobox)

=== STORY 1: The Obedience Shock Experiment ===
SOURCES:
- Stanley Milgram (1963), "Behavioral Study of Obedience", Journal of Abnormal and Social Psychology - https://psycnet.apa.org/record/1964-03472-001
- Simply Psychology, "Milgram Shock Experiment" - https://www.simplypsychology.org/milgram.html
- Britannica, "Milgram experiment" - https://www.britannica.com/science/Milgram-experiment

CHECK:
- Year: 1961 (experiment conducted starting July 1961 at Yale University) - Milgram 1963 / Britannica.
- Researcher: Stanley Milgram - Milgram 1963.
- Voltage range: 15 to 450 volts - Milgram 1963.
- Percentage delivering maximum 450 volts: 65 % (26 out of 40 participants) - Milgram 1963 / Simply Psychology.

```json
{
  "topic_id": "milgram_obedience_1961",
  "title_en": "Why Good People Follow Dangerous Orders",
  "title_sk": "Prečo dobrí ľudia poslúchnu zlé príkazy",
  "kicker_en": "THE 1961 YALE EXPERIMENT",
  "kicker_sk": "EXPERIMENT Z ROKU 1961",
  "cover_en": ["65 % PRESSED", "THE FINAL BUTTON"],
  "cover_sk": ["65 % STLAČILO", "POSLEDNÉ TLAČIDLO"],
  "music": "tense",
  "beats": [
    {
      "say_en": "Most normal people will hurt a stranger if told to.",
      "say_sk": "Väčšina normálnych ľudí ublíži cudziemu človeku, ak im to prikážu.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "Most"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 1, "color": "blue", "face": "scared", "do": "shiver", "facing": -1, "sit": true, "glow": false, "at": "hurt"}
      ],
      "table": true,
      "props": [
        {"kind": "button", "x": 0.42, "y": 0.62, "size": 0.8, "at": "hurt"}
      ],
      "badge_en": {"label": "OBEDIENCE", "value": "65 %", "color": "red", "at": "hurt"},
      "badge_sk": {"label": "POSLUŠNOSŤ", "value": "65 %", "color": "red", "at": "hurt"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen sixty one, psychologist Stanley Milgram tested ordinary volunteers.",
      "say_sk": "V roku 1961 psychológ Stanley Milgram otestoval obyčajných dobrovoľníkov.",
      "tts_sk": "V roku tisíc deväťsto šesťdesiat jeden psychológ stenli milgram otestoval obyčajných dobrovoľníkov.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Stanley"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "volunteers"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.35, "y": 0.55, "size": 0.7, "at": "tested"}
      ],
      "badge_en": {"label": "YEAR", "value": "1961", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1961", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "A scientist in a white coat ordered them to ask questions.",
      "say_sk": "Vedec v bielom plášti im prikázal klásť otázky.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "scientist"},
        {"who": "person", "x": 0.65, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "nod", "facing": -1, "sit": true, "glow": false, "at": "them"}
      ],
      "table": true,
      "props": [
        {"kind": "bubble", "x": 0.35, "y": 0.45, "size": 0.9, "at": "ordered", "text": "Ask now", "color": "white"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Every wrong answer meant pressing a button for an electric shock.",
      "say_sk": "Každá zlá odpoveď znamenala stlačiť tlačidlo a dať elektrický šok.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "pressing"}
      ],
      "table": true,
      "props": [
        {"kind": "button", "x": 0.52, "y": 0.62, "size": 1.0, "at": "button"},
        {"kind": "bulb", "x": 0.65, "y": 0.55, "size": 0.8, "at": "shock"}
      ],
      "badge_en": {"label": "START", "value": "15 V", "color": "yellow", "at": "shock"},
      "badge_sk": {"label": "ŠTART", "value": "15 V", "color": "yellow", "at": "shock"},
      "cam": "push"
    },
    {
      "say_en": "The learner behind the wall screamed in pain as voltage rose.",
      "say_sk": "Žiak za stenou kričal od bolesti, keď napätie stúpalo.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.65, "size": 1.0, "count": 1, "color": "blue", "face": "scared", "do": "shiver", "facing": -1, "sit": true, "glow": false, "at": "learner"}
      ],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.25, "y": 0.55, "size": 0.9, "at": "voltage", "values": [15, 300], "labels": ["15V", "300V"], "colors": ["yellow", "red"]}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "The shocks were fake, yet the volunteers believed they were real.",
      "say_sk": "Šoky boli falošné, no dobrovoľníci verili, že sú naozajstné.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "volunteers"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "believed"}
      ],
      "table": true,
      "props": [
        {"kind": "button", "x": 0.45, "y": 0.62, "size": 0.9, "at": "shocks"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Whenever someone hesitated, the scientist calmly said they must continue.",
      "say_sk": "Kedykoľvek niekto zaváhal, vedec pokojne povedal, že musí pokračovať.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "hesitated"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "scientist"}
      ],
      "table": true,
      "props": [
        {"kind": "bubble", "x": 0.65, "y": 0.45, "size": 0.9, "at": "continue", "text": "Go on", "color": "red"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Sixty five percent went all the way to four hundred fifty volts.",
      "say_sk": "Až 65 % ľudí zašlo až na 450 voltov.",
      "tts_sk": "Až šesťdesiat päť percent ľudí zašlo až na štyristo päťdesiat voltov.",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "Sixty"}
      ],
      "table": true,
      "props": [
        {"kind": "counter", "x": 0.7, "y": 0.5, "size": 1.1, "at": "percent", "value": "65 %", "sub": "450 volts"},
        {"kind": "button", "x": 0.48, "y": 0.62, "size": 0.9, "at": "volts"}
      ],
      "badge_en": {"label": "MAX SHOCK", "value": "450 V", "color": "red", "at": "four"},
      "badge_sk": {"label": "MAX ŠOK", "value": "450 V", "color": "red", "at": "four"},
      "cam": "push"
    },
    {
      "say_en": "You think you would walk out of that room right away.",
      "say_sk": "Myslíš si, že by si z tej miestnosti hneď odišiel.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "You"}
      ],
      "table": false,
      "props": [
        {"kind": "door", "x": 0.75, "y": 0.55, "size": 1.1, "at": "room", "open": 1}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Yet at work or online, authority easily silences your own gut.",
      "say_sk": "No v práci či na internete autorita ľahko umlčí tvoj vlastný pocit.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "work"},
        {"who": "person", "x": 0.72, "size": 1.1, "count": 1, "color": "white", "face": "angry", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "authority"}
      ],
      "table": true,
      "props": [
        {"kind": "phone", "x": 0.45, "y": 0.62, "size": 0.7, "at": "online", "text": "Obey"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Send this to the friend who never says no to a boss.",
      "say_sk": "Pošli toto kamarátovi, ktorý šéfovi nikdy nepovie nie.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because obedience proves how easily we ignore our own conscience.",
      "say_sk": "Lebo poslušnosť dokazuje, ako ľahko prehliadneme vlastné svedomie.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "obedience"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.8, "at": "conscience"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Why 65% of Normal People Pressed the Lethal Button (Milgram 1961)",
  "yt_desc_en": "In 1961, Stanley Milgram discovered how easily ordinary people obey harmful orders from authority. Here is how a white lab coat silenced human empathy.",
  "ig_caption_sk": "V roku 1961 vedec Stanley Milgram dokázal, že až 65 % bežných ľudí poslúchne príkaz ublížiť inému. Dokázal by si povedať nie autorite?",
  "ig_caption_en": "In 1961, Stanley Milgram proved 65% of ordinary people will obey orders to hurt a stranger. Would you walk out or press the button?",
  "tt_caption_en": "65% of normal people went all the way to 450 volts. #psychology #milgram #experiment #humanbehavior",
  "tt_caption_sk": "65 % normálnych ľudí zašlo až na 450 voltov. #psychologia #experiment #fakty #zaujimavosti",
  "pinned_en": "When the experimenter gave orders by phone instead of in person, obedience dropped from 65% to 20.5%.",
  "pinned_sk": "Keď vedec dával príkazy len cez telefón a nestál v miestnosti, poslušnosť klesla zo 65 % na 20,5 %.",
  "hashtags_en": "#Shorts #psychology #milgram #humanbehavior",
  "hashtags_sk": "#psychologia #zaujimavosti #fakty #experiment"
}
```

=== STORY 2: The Invisible Gorilla Test ===
SOURCES:
- Daniel J. Simons & Christopher F. Chabris (1999), "Gorillas in our midst: sustained inattentional blindness for dynamic events", Perception - https://journals.sagepub.com/doi/10.1068/p281059
- Harvard University / The Invisible Gorilla official site - http://www.theinvisiblegorilla.com/gorilla_experiment.html
- American Psychological Association (APA), "Selective attention" - https://www.apa.org/monitor/2012/04/gorilla

CHECK:
- Year: 1999 - Simons & Chabris 1999.
- Researchers: Daniel Simons and Christopher Chabris - Simons & Chabris 1999.
- Task: Count basketball passes by players in white shirts - Simons & Chabris 1999.
- Result: 50 % (roughly half of observers) missed the person in a gorilla suit - Simons & Chabris 1999 / APA.

```json
{
  "topic_id": "invisible_gorilla_1999",
  "title_en": "Why Your Brain Misses What Is Right In Front Of You",
  "title_sk": "Prečo tvoj mozog nevidí to, čo máš priamo pred očami",
  "kicker_en": "THE 1999 ATTENTION TEST",
  "kicker_sk": "TEST POZORNOSTI Z ROKU 1999",
  "cover_en": ["50 % MISSED", "THE GORILLA"],
  "cover_sk": ["50 % NEVIDELO", "GORILU"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Half of all people completely miss a gorilla walking right past them.",
      "say_sk": "Polovica ľudí si vôbec nevšimne gorilu, ktorá prejde priamo okolo nich.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "people"},
        {"who": "monkey", "x": 0.75, "size": 1.2, "count": 1, "color": "brown", "face": "happy", "do": "run", "facing": -1, "sit": false, "glow": true, "at": "gorilla"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "BLINDNESS", "value": "50 %", "color": "yellow", "at": "Half"},
      "badge_sk": {"label": "SLEPOTA", "value": "50 %", "color": "yellow", "at": "Half"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen ninety nine, psychologists Simons and Chabris filmed a simple game.",
      "say_sk": "V roku 1999 psychológovia Simons a Chabris natočili jednoduchú hru.",
      "tts_sk": "V roku tisíc deväťsto deväťdesiat deväť psychológovia sajmonz a šabris natočili jednoduchú hru.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 3, "color": "white", "face": "neutral", "do": "jump", "facing": 1, "sit": false, "glow": false, "at": "game"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 3, "color": "grey", "face": "neutral", "do": "jump", "facing": -1, "sit": false, "glow": false, "at": "filmed"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1999", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1999", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Viewers had to count how many times the white team passed a ball.",
      "say_sk": "Diváci mali počítať, koľkokrát si biely tím prihrá loptu.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "white"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "team"}
      ],
      "table": false,
      "props": [
        {"kind": "token", "x": 0.3, "y": 0.55, "size": 0.9, "at": "passed", "to": [0.7, 0.55], "move_at": "ball", "arc": 120}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Everyone stared hard at the screen, counting every single pass.",
      "say_sk": "Všetci uprene pozerali na obrazovku a počítali každú jednu prihrávku.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "nod", "facing": 1, "sit": true, "glow": false, "at": "Everyone"}
      ],
      "table": true,
      "props": [
        {"kind": "counter", "x": 0.68, "y": 0.52, "size": 1.0, "at": "counting", "value": "15", "sub": "passes"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Midway through, a person in a gorilla suit walked across the middle.",
      "say_sk": "V polovici videa prešiel cez stred človek v kostýme gorily.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "monkey", "x": 0.2, "size": 1.2, "count": 1, "color": "brown", "face": "happy", "do": "run", "facing": 1, "sit": false, "glow": true, "at": "gorilla"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 2, "color": "white", "face": "neutral", "do": "jump", "facing": -1, "sit": false, "glow": false, "at": "middle"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "The gorilla even stopped, thumped its chest, and walked away.",
      "say_sk": "Gorila dokonca zastavila, zabúchala si na hruď a odišla preč.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "monkey", "x": 0.5, "size": 1.3, "count": 1, "color": "brown", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "stopped"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "When asked afterward, fifty percent of viewers had never seen the gorilla.",
      "say_sk": "Keď sa ich potom spýtali, 50 % divákov gorilu vôbec nevidelo.",
      "tts_sk": "Keď sa ich potom spýtali, päťdesiat percent divákov gorilu vôbec nevidelo.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "viewers"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.68, "y": 0.52, "size": 1.1, "at": "fifty", "value": "50 %", "sub": "missed it"}
      ],
      "badge_en": {"label": "MISSED", "value": "50 %", "color": "red", "at": "fifty"},
      "badge_sk": {"label": "NEVIDELO", "value": "50 %", "color": "red", "at": "fifty"},
      "cam": "still"
    },
    {
      "say_en": "Psychologists call this inattentional blindness.",
      "say_sk": "Psychológovia tento jav nazývajú slepota z nepozornosti.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "blindness"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.8, "at": "Psychologists"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Your brain filters out anything you are not actively looking for.",
      "say_sk": "Tvoj mozog odfiltruje všetko, čo práve aktívne nehľadáš.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "brain"}
      ],
      "table": true,
      "props": [
        {"kind": "phone", "x": 0.45, "y": 0.62, "size": 0.8, "at": "looking", "text": "Focus"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "While chasing small daily tasks, you miss huge chances or red flags.",
      "say_sk": "Kým riešiš drobné denné úlohy, unikajú ti veľké šance alebo varovania.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "tasks"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 1, "color": "pink", "face": "sad", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "chances"}
      ],
      "table": true,
      "props": [
        {"kind": "heart", "x": 0.75, "y": 0.45, "size": 0.8, "at": "flags"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Send this to the friend who always loses their keys while holding them.",
      "say_sk": "Pošli toto kamarátovi, ktorý hľadá kľúče, aj keď ich drží v ruke.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because focusing too narrowly makes the obvious disappear.",
      "say_sk": "Lebo príliš úzke sústredenie spôsobí, že aj jasné veci zmiznú.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "focusing"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Why 50% of People Missed a Gorilla in Plain Sight (1999 Experiment)",
  "yt_desc_en": "In 1999, psychologists Simons and Chabris revealed a startling flaw in human vision. When you focus hard on one task, your brain becomes blind to the unexpected.",
  "ig_caption_sk": "V roku 1999 polovica ľudí počas testu vôbec nevidela gorilu, ktorá prešla priamo cez obrazovku. Čo dôležité ti uniká, keď sa príliš ponáhľaš?",
  "ig_caption_en": "In 1999, 50% of people missed a gorilla walking across their screen. What big signs are you missing while focusing on tiny tasks?",
  "tt_caption_en": "50% of people didn't see the gorilla. Here's why. #psychology #invisiblegorilla #brain #focus",
  "tt_caption_sk": "50 % ľudí si gorilu vôbec nevšimlo. Tu je dôvod. #psychologia #mozog #fakty #zaujimavosti",
  "pinned_en": "Even expert radiologists missed a tiny gorilla image inserted into lung scans in a follow-up study—83% failed to spot it.",
  "pinned_sk": "V podobnom teste si až 83 % skúsených rádiológov nevšimlo malú gorilu vloženú priamo do snímky pľúc.",
  "hashtags_en": "#Shorts #psychology #invisiblegorilla #brainfacts",
  "hashtags_sk": "#psychologia #zaujimavosti #mozog #pozornost"
}
```

=== STORY 3: The Still Face Experiment ===
SOURCES:
- Edward Tronick et al. (1978), "The Infant's Response to Entrapment between Contradictory Messages in Face-to-Face Interaction", Journal of the American Academy of Child Psychiatry - https://www.sciencedirect.com/science/article/abs/pii/S0002713809622731
- Harvard University Center on the Developing Child, "InBrief: The Science of Neglect" - https://developingchild.harvard.edu/resources/inbrief-the-science-of-neglect/
- Zero to Three / Tronick Still Face Paradigm overview - https://www.zerotothree.org/

CHECK:
- Year: 1975 (presented by Edward Tronick in 1975, published 1978) - Tronick 1978 / Harvard Center on the Developing Child.
- Researcher: Dr. Edward Tronick - Tronick 1978.
- Duration of still face phase: 3 minutes in original 1978 paper - Tronick 1978.

```json
{
  "topic_id": "still_face_experiment_1975",
  "title_en": "What Happens When A Parent Stops Reacting For Three Minutes",
  "title_sk": "Čo sa stane, keď rodič prestane na tri minúty reagovať",
  "kicker_en": "THE STILL FACE EXPERIMENT",
  "kicker_sk": "EXPERIMENT KAMENNEJ TVÁRE",
  "cover_en": ["3 MINUTES OF", "ZERO REACTION"],
  "cover_sk": ["3 MINÚTY", "BEZ REAKCIE"],
  "music": "dark",
  "beats": [
    {
      "say_en": "A blank, silent face hurts a baby more than yelling ever could.",
      "say_sk": "Prázdna a tichá tvár bolí dieťa viac než akýkoľvek krik.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.3, "size": 0.7, "count": 1, "color": "orange", "face": "sad", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "baby"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "blank"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "STILL FACE", "value": "3 MIN", "color": "red", "at": "silent"},
      "badge_sk": {"label": "KAMENNÁ TVÁR", "value": "3 MIN", "color": "red", "at": "silent"},
      "cam": "push"
    },
    {
      "say_en": "In the nineteen seventies, psychologist Edward Tronick filmed mothers and babies.",
      "say_sk": "V sedemdesiatych rokoch psychológ Edward Tronick natáčal matky s bábätkami.",
      "tts_sk": "V sedemdesiatych rokoch psychológ edvard tronik natáčal matky s bábätkami.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Edward"},
        {"who": "person", "x": 0.65, "size": 0.7, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "babies"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "First, the mother smiled, talked, and played happily with her child.",
      "say_sk": "Najprv sa matka usmievala, rozprávala a veselo sa s dieťaťom hrala.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.7, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": true, "glow": true, "at": "child"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": true, "glow": false, "at": "mother"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.52, "y": 0.45, "size": 0.8, "at": "happily"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Then she turned away and turned back with a completely frozen face.",
      "say_sk": "Potom sa otočila a pozrela späť s úplne zamrznutou tvárou.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.7, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "turned"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "frozen"}
      ],
      "table": false,
      "props": [
        {"kind": "clock", "x": 0.52, "y": 0.45, "size": 0.8, "at": "face", "speed": 4}
      ],
      "badge_en": {"label": "NO RESPONSE", "value": "0 %", "color": "red", "at": "frozen"},
      "badge_sk": {"label": "BEZ REAKCIE", "value": "0 %", "color": "red", "at": "frozen"},
      "cam": "push"
    },
    {
      "say_en": "For three full minutes, she did not smile, touch, or speak.",
      "say_sk": "Celé 3 minúty sa neusmiala, nedotkla sa ho a neprehovorila.",
      "tts_sk": "Celé tri minúty sa neusmiala, nedotkla sa ho a neprehovorila.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.7, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "three"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "speak"}
      ],
      "table": false,
      "props": [
        {"kind": "clock", "x": 0.52, "y": 0.45, "size": 0.9, "at": "minutes", "speed": 4}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Within seconds, the baby pointed, smiled, and tried desperately to connect.",
      "say_sk": "Do pár sekúnd dieťa ukazovalo, usmievalo sa a zúfalo sa snažilo zaujať.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.7, "count": 1, "color": "orange", "face": "worried", "do": "jump", "facing": 1, "sit": true, "glow": false, "at": "baby"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "connect"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "When nothing worked, the baby panicked, cried, and pulled away in distress.",
      "say_sk": "Keď nič nezabralo, dieťa spanikárilo, rozplakalo sa a odvrátilo pohľad.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.32, "size": 0.7, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": -1, "sit": true, "glow": false, "at": "panicked"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "distress"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Even babies feel sudden emotional abandonment as a real physical threat.",
      "say_sk": "Aj bábätká vnímajú náhly chlad ako skutočné ohrozenie života.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 0.7, "count": 1, "color": "orange", "face": "sad", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "babies"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.8, "at": "threat"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "We never outgrow that need for warm human feedback.",
      "say_sk": "Z tejto potreby vrelého ľudského záujmu nikdy nevyrastieme.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "need"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "feedback"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.7, "y": 0.55, "size": 0.8, "at": "warm", "text": "..."}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Every time you stare at your phone during dinner, you become that blank face.",
      "say_sk": "Vždy, keď pri večeri pozeráš do mobilu, stávaš sa tou kamennou tvárou.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "phone"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "pink", "face": "sad", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "dinner"}
      ],
      "table": true,
      "props": [
        {"kind": "phone", "x": 0.4, "y": 0.62, "size": 0.8, "at": "stare", "text": "Scroll"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to someone who deserves your full attention tonight.",
      "say_sk": "Pošli toto niekomu, kto si dnes večer zaslúži tvoju plnú pozornosť.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because silence from someone you love speaks louder than words.",
      "say_sk": "Lebo ticho od človeka, ktorého miluješ, bolí viac než slová.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "silence"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Still Face Experiment: What Happens When You Ignore Someone",
  "yt_desc_en": "In the 1970s, Dr. Edward Tronick showed how quickly a baby breaks down when a parent stops reacting for just 3 minutes. Here is what it reveals about modern relationships.",
  "ig_caption_sk": "V 70. rokoch Edward Tronick ukázal, ako rýchlo sa bábätko zrúti, keď rodič na 3 minúty zamrzne bez reakcie. Odkladáš mobil, keď si s blízkymi?",
  "ig_caption_en": "In the 1970s, Dr. Edward Tronick showed how 3 minutes of a blank face distresses a baby. Are you giving your loved ones your full presence?",
  "tt_caption_en": "3 minutes of zero reaction breaks a baby's heart. And it hurts adults too. #psychology #stillface #relationships #parenting",
  "tt_caption_sk": "3 minúty bez reakcie zlomia dieťaťu srdce. A bolí to aj dospelých. #psychologia #vztahy #rodina #zaujimavosti",
  "pinned_en": "As soon as the mother smiled and re-engaged after the 3 minutes, the baby quickly recovered and calmed down.",
  "pinned_sk": "Hneď ako sa matka po 3 minútach opäť usmiala a prihovorila, dieťa sa rýchlo upokojilo.",
  "hashtags_en": "#Shorts #psychology #stillface #relationships",
  "hashtags_sk": "#psychologia #zaujimavosti #vztahy #rodina"
}
```

=== STORY 4: Cher Ami - The Pigeon That Saved 194 Men ===
SOURCES:
- Smithsonian National Museum of American History, "Cher Ami" - https://americanhistory.si.edu/collections/object/nmah_425415
- BBC News, "The animals that helped win World War One" - https://www.bbc.com/news/uk-england-26564526
- Britannica, "Cher Ami" - https://www.britannica.com/topic/Cher-Ami

CHECK:
- Date: October 4, 1918 (World War I, Argonne Forest) - Smithsonian / Britannica.
- Unit: "Lost Battalion" of the U.S. 77th Infantry Division - Smithsonian / Britannica.
- Number of men saved: 194 men - Smithsonian / Britannica.
- Injuries: Shot through the breast, blinded in one eye, leg hanging by a tendon - Smithsonian.

```json
{
  "topic_id": "cher_ami_pigeon_1918",
  "title_en": "The Wounded Pigeon That Saved 194 Soldiers",
  "title_sk": "Zranený holub, ktorý zachránil 194 vojakov",
  "kicker_en": "TRUE WWI STORY • 1918",
  "kicker_sk": "SKUTOČNÝ PRÍBEH • 1918",
  "cover_en": ["194 SOLDIERS", "SAVED BY 1 BIRD"],
  "cover_sk": ["194 VOJAKOV", "ZACHRÁNIL 1 HOLUB"],
  "music": "tense",
  "beats": [
    {
      "say_en": "One wounded pigeon saved nearly two hundred trapped soldiers from friendly fire.",
      "say_sk": "Jeden zranený holub zachránil takmer dvesto obkľúčených vojakov pred vlastnou paľbou.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "bird", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "flap", "facing": 1, "sit": false, "glow": true, "at": "pigeon"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "SAVED", "value": "194 MEN", "color": "green", "at": "hundred"},
      "badge_sk": {"label": "ZACHRÁNENÍ", "value": "194 MUŽOV", "color": "green", "at": "hundred"},
      "cam": "push"
    },
    {
      "say_en": "In October nineteen eighteen, five hundred American soldiers were trapped in France.",
      "say_sk": "V októbri 1918 uviazlo 500 amerických vojakov vo francúzskom lese.",
      "tts_sk": "V októbri tisíc deväťsto osemnásť uviazlo päťsto amerických vojakov vo francúzskom lese.",
      "bg": "night",
      "cast": [
        {"who": "person", "x": 0.5, "size": 0.9, "count": 6, "color": "green", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "soldiers"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1918", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1918", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Their own artillery began shelling them by mistake because radios were dead.",
      "say_sk": "Vlastné delostrelectvo ich omylom ostreľovalo, lebo vysielačky nefungovali.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.4, "size": 0.9, "count": 4, "color": "green", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "shelling"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.65, "y": 0.45, "size": 1.1, "at": "artillery"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "They tied a tiny note to their last carrier pigeon, Cher Ami.",
      "say_sk": "Posledný odkaz priviazali na nohu svojho posledného poštového holuba.",
      "tts_sk": "",
      "bg": "night",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "green", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "They"},
        {"who": "bird", "x": 0.65, "size": 0.9, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": true, "at": "pigeon"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.45, "y": 0.55, "size": 0.6, "at": "note", "to": [0.65, 0.58], "move_at": "tied", "arc": 60}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Enemy bullets hit the bird, blinding one eye and shattering a leg.",
      "say_sk": "Nepriateľské guľky holuba zasiahli, oslepili mu jedno oko a rozdrvili nohu.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "bird", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": false, "glow": false, "at": "bird"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "The pigeon fell to the ground, yet somehow rose back into the sky.",
      "say_sk": "Holub spadol na zem, no aj tak sa znova vzniesol do vzduchu.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "bird", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "flap", "facing": 1, "sit": false, "glow": true, "at": "rose"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Cher Ami flew twenty five miles in twenty five minutes and delivered the note.",
      "say_sk": "Preletel 40 kilometrov za 25 minút a doručil záchrannú správu.",
      "tts_sk": "Preletel štyridsať kilometrov za dvadsať päť minút a doručil záchrannú správu.",
      "bg": "dusk",
      "cast": [
        {"who": "bird", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "flap", "facing": 1, "sit": false, "glow": true, "at": "flew"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 1, "color": "green", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "delivered"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.35, "y": 0.55, "size": 0.6, "at": "note", "to": [0.7, 0.55], "move_at": "delivered", "arc": 80}
      ],
      "badge_en": {"label": "DISTANCE", "value": "25 MILES", "color": "yellow", "at": "twenty"},
      "badge_sk": {"label": "VZDIALENOSŤ", "value": "40 KM", "color": "yellow", "at": "twenty"},
      "cam": "push"
    },
    {
      "say_en": "The shelling stopped immediately, saving one hundred ninety four survivors.",
      "say_sk": "Ostreľovanie okamžite prestalo a zachránilo sa 194 preživších vojakov.",
      "tts_sk": "Ostreľovanie okamžite prestalo a zachránilo sa sto deväťdesiat štyri preživších vojakov.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 5, "color": "green", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": false, "at": "survivors"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.5, "y": 0.45, "size": 1.1, "at": "hundred", "value": "194", "sub": "lives saved"}
      ],
      "badge_en": {"label": "SURVIVORS", "value": "194", "color": "green", "at": "saving"},
      "badge_sk": {"label": "PREŽIVŠÍ", "value": "194", "color": "green", "at": "saving"},
      "cam": "pull"
    },
    {
      "say_en": "You often feel too small or exhausted to make any real difference.",
      "say_sk": "Často sa cítiš príliš malý alebo vyčerpaný na to, aby si niečo zmenil.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 0.9, "count": 1, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "exhausted"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Yet pushing through one hard moment can rescue someone counting on you.",
      "say_sk": "No prekonanie jednej ťažkej chvíle môže zachrániť niekoho, kto sa na teba spolieha.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "pushing"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.52, "y": 0.45, "size": 0.8, "at": "rescue"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who never quits when things get tough.",
      "say_sk": "Pošli toto kamarátovi, ktorý sa nikdy nevzdá, keď ide do tuhého.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because courage does not depend on your size.",
      "say_sk": "Lebo odvaha vôbec nezávisí od tvojej veľkosti.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "bird", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "flap", "facing": 1, "sit": false, "glow": true, "at": "courage"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "How One Wounded Pigeon Saved 194 Soldiers in 1918 (Cher Ami)",
  "yt_desc_en": "In October 1918, a carrier pigeon named Cher Ami flew 25 miles despite severe bullet wounds to stop friendly fire and save 194 trapped soldiers.",
  "ig_caption_sk": "V októbri 1918 preletel zranený poštový holub 40 kilometrov pod paľbou a zachránil 194 obkľúčených vojakov. Komu v živote najviac veríš?",
  "ig_caption_en": "In October 1918, a wounded pigeon flew 25 miles under fire to save 194 trapped soldiers. Who is the person who never gives up on you?",
  "tt_caption_en": "One wounded pigeon saved 194 soldiers in 25 minutes. #history #ww1 #cherami #truestory",
  "tt_caption_sk": "Jeden zranený holub zachránil 194 vojakov za 25 minút. #historia #pribeh #odvaha #zaujimavosti",
  "pinned_en": "Army medics saved Cher Ami's life and carved a tiny wooden leg for him; he received the French Croix de Guerre medal.",
  "pinned_sk": "Vojenskí lekári holubovi zachránili život, vyrezali mu malú drevenú nohu a dostal francúzsky vojnový kríž.",
  "hashtags_en": "#Shorts #history #truestory #animals",
  "hashtags_sk": "#historia #zaujimavosti #pribeh #zvierata"
}
```

=== STORY 5: Rat Park Addiction Experiment ===
SOURCES:
- Bruce K. Alexander et al. (1978), "The effect of housing and gender on morphine self-administration in rats", Psychopharmacology - https://link.springer.com/article/10.1007/BF00426903
- Bruce K. Alexander (2001), "The Myth of Drug-Induced Addiction" - https://www.brucekalexander.com/articles-speeches/rat-park/148-addiction-the-view-from-rat-park
- Smithsonian Magazine, "What 'Rat Park' Taught Us About Addiction" - https://www.smithsonianmag.com/history/what-rat-park-taught-us-about-addiction-180972551/

CHECK:
- Year: 1978 - Alexander et al. 1978.
- Researcher: Bruce Alexander - Alexander et al. 1978.
- Result: Isolated rats drank up to 19 times more morphine solution than Rat Park rats - Alexander 1978 / Smithsonian.

```json
{
  "topic_id": "rat_park_addiction_1978",
  "title_en": "Why Happy Rats Rejected Drug Water",
  "title_sk": "Prečo šťastné potkany odmietli vodu s drogou",
  "kicker_en": "THE 1978 RAT PARK STUDY",
  "kicker_sk": "ŠTÚDIA POTKANIEHO PARKU 1978",
  "cover_en": ["LONELY RATS DRANK", "19X MORE DRUGS"],
  "cover_sk": ["OSAMELÉ POTKANY", "19X VIAC DROGY"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Addiction is often not caused by chemicals, but by an empty cage.",
      "say_sk": "Závislosť často nespôsobuje samotná látka, ale prázdna klietka.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "mouse", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "sad", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "cage"}
      ],
      "table": false,
      "props": [
        {"kind": "cage", "x": 0.5, "y": 0.6, "size": 1.2, "at": "empty"}
      ],
      "badge_en": {"label": "ISOLATION", "value": "19X MORE", "color": "red", "at": "Addiction"},
      "badge_sk": {"label": "IZOLÁCIA", "value": "19X VIAC", "color": "red", "at": "Addiction"},
      "cam": "push"
    },
    {
      "say_en": "Earlier tests put a single rat in a tiny box with two bottles.",
      "say_sk": "Staršie testy zavreli jedného potkana do malej klietky s dvoma fľašami.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "mouse", "x": 0.35, "size": 0.9, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "rat"}
      ],
      "table": false,
      "props": [
        {"kind": "cage", "x": 0.35, "y": 0.6, "size": 1.1, "at": "box"},
        {"kind": "water", "x": 0.65, "y": 0.55, "size": 0.8, "at": "bottles"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "One held plain water, and the other held water mixed with morphine.",
      "say_sk": "V jednej bola čistá voda a v druhej voda zmiešaná s morfínom.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "mouse", "x": 0.5, "size": 0.9, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "water"}
      ],
      "table": false,
      "props": [
        {"kind": "water", "x": 0.25, "y": 0.55, "size": 0.9, "at": "plain"},
        {"kind": "water", "x": 0.75, "y": 0.55, "size": 0.9, "at": "morphine"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Alone with nothing to do, those rats drank the drug water obsessively.",
      "say_sk": "Osamelé potkany bez podnetov pili vodu s drogou posadnuto.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "mouse", "x": 0.4, "size": 0.9, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "rats"}
      ],
      "table": false,
      "props": [
        {"kind": "water", "x": 0.65, "y": 0.55, "size": 0.9, "at": "drank"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "In nineteen seventy eight, psychologist Bruce Alexander built Rat Park instead.",
      "say_sk": "V roku 1978 však psychológ Bruce Alexander postavil takzvaný Potkaní park.",
      "tts_sk": "V roku tisíc deväťsto sedemdesiat osem však psychológ brús aleksander postavil takzvaný potkaní park.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Bruce"},
        {"who": "mouse", "x": 0.65, "size": 0.9, "count": 5, "color": "orange", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": false, "at": "Park"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1978", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1978", "color": "white", "at": "nineteen"},
      "cam": "pull"
    },
    {
      "say_en": "It had wheels, colorful balls, space to roam, and plenty of friends.",
      "say_sk": "Mali tam kolotoče, farebné loptičky, priestor na behanie a veľa kamarátov.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "mouse", "x": 0.5, "size": 0.9, "count": 6, "color": "orange", "face": "happy", "do": "run", "facing": 1, "sit": false, "glow": true, "at": "friends"}
      ],
      "table": false,
      "props": [
        {"kind": "token", "x": 0.35, "y": 0.65, "size": 0.8, "at": "balls"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "The rats in Rat Park mostly ignored the morphine and chose plain water.",
      "say_sk": "Potkany v parku morfín takmer ignorovali a pili čistú vodu.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "mouse", "x": 0.45, "size": 0.9, "count": 3, "color": "orange", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "Park"}
      ],
      "table": false,
      "props": [
        {"kind": "water", "x": 0.25, "y": 0.55, "size": 0.9, "at": "plain"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Isolated rats consumed up to nineteen times more morphine than connected ones.",
      "say_sk": "Osamelé potkany vypili až 19-krát viac morfínu než tie v spoločnosti.",
      "tts_sk": "Osamelé potkany vypili až devätnásťkrát viac morfínu než tie v spoločnosti.",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "nineteen", "values": [19, 1], "labels": ["Alone", "Park"], "colors": ["red", "green"]}
      ],
      "badge_en": {"label": "DIFFERENCE", "value": "19X", "color": "green", "at": "nineteen"},
      "badge_sk": {"label": "ROZDIEL", "value": "19X", "color": "green", "at": "nineteen"},
      "cam": "push"
    },
    {
      "say_en": "When you endlessly scroll or numb yourself, ask what is missing.",
      "say_sk": "Keď donekonečna scrolluješ alebo utekáš od reality, spýtaj sa, čo ti chýba.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "scroll"}
      ],
      "table": true,
      "props": [
        {"kind": "phone", "x": 0.55, "y": 0.62, "size": 0.8, "at": "numb", "text": "3:00 AM"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Real connection cures habits that willpower alone can never break.",
      "say_sk": "Skutočné vzťahy liečia zlozvyky, ktoré samotná pevná vôľa nikdy nezlomí.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "connection"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 2, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "cures"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.8, "at": "break"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Send this to a friend you want to hang out with offline this week.",
      "say_sk": "Pošli toto kamarátovi, s ktorým chceš tento týždeň vybehnúť von bez mobilov.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because the opposite of addiction is not sobriety, it is connection.",
      "say_sk": "Lebo opakom závislosti nie je len odriekanie, ale blízkosť iných ľudí.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "connection"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Why Happy Rats Rejected Drugs: The 1978 Rat Park Experiment",
  "yt_desc_en": "In 1978, psychologist Bruce Alexander showed that rats in a rich, social park drank 19 times less morphine than isolated rats. Here is what that means for human habits.",
  "ig_caption_sk": "V roku 1978 psychológ Bruce Alexander zistil, že osamelé potkany pili 19-krát viac morfínu než tie v spoločnosti. Kedy si naposledy vypol mobil a šiel medzi ľudí?",
  "ig_caption_en": "In 1978, Bruce Alexander showed isolated rats drank 19x more morphine than rats in a social park. When did you last put your phone down to connect?",
  "tt_caption_en": "Lonely rats drank 19x more morphine than happy rats in Rat Park. #psychology #ratpark #habits #mentalhealth",
  "tt_caption_sk": "Osamelé potkany pili 19x viac drogy než šťastné potkany v parku. #psychologia #zvyky #vztahy #zaujimavosti",
  "pinned_en": "Even rats that were already dependent on morphine voluntarily switched back to plain water once moved into Rat Park.",
  "pinned_sk": "Dokonca aj potkany, ktoré už boli na morfíne závislé, prešli späť na čistú vodu, keď ich presunuli do Potkanieho parku.",
  "hashtags_en": "#Shorts #psychology #ratpark #mentalhealth",
  "hashtags_sk": "#psychologia #zaujimavosti #vztahy #zdravie"
}
```

=== STORY 6: The Pygmalion Effect (Expectancy Effect) ===
SOURCES:
- Robert Rosenthal & Lenore Jacobson (1968), "Pygmalion in the Classroom", The Urban Review - https://link.springer.com/article/10.1007/BF02322211
- APA PsycNet, "Pygmalion in the classroom: Teacher expectation and pupils' intellectual development" - https://psycnet.apa.org/record/1968-35022-000
- NPR, "Teachers' Expectations Can Influence How Students Perform" - https://www.npr.org/sections/health-shots/2012/09/18/161159263/teachers-expectations-can-influence-how-students-perform

CHECK:
- Year: 1968 - Rosenthal & Jacobson 1968.
- Researchers: Robert Rosenthal and Lenore Jacobson - Rosenthal & Jacobson 1968.
- Percentage labeled "bloomers": 20 % chosen completely at random - Rosenthal & Jacobson 1968 / NPR.

```json
{
  "topic_id": "pygmalion_effect_1968",
  "title_en": "How A Fake Label Made Random Kids Smarter",
  "title_sk": "Ako falošná nálepka urobila z náhodných detí géniov",
  "kicker_en": "THE PYGMALION EFFECT",
  "kicker_sk": "PYGMALIONOV EFEKT",
  "cover_en": ["20 % CHOSEN", "BY PURE LUCK"],
  "cover_sk": ["20 % VYBRANÝCH", "ÚPLNOU NÁHODOU"],
  "music": "warm",
  "beats": [
    {
      "say_en": "What people expect from you quietly shapes how smart you become.",
      "say_sk": "To, čo od teba druhí očakávajú, potichu mení, aký múdry sa staneš.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 0.7, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "smart"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.9, "at": "become"}
      ],
      "badge_en": {"label": "EXPECTATION", "value": "IQ BOOST", "color": "green", "at": "shapes"},
      "badge_sk": {"label": "OČAKÁVANIE", "value": "VYŠŠIE IQ", "color": "green", "at": "shapes"},
      "cam": "push"
    },
    {
      "say_en": "In the nineteen sixties, Robert Rosenthal gave grade school kids a fake test.",
      "say_sk": "V šesťdesiatych rokoch dal Robert Rosenthal školákom falošný test.",
      "tts_sk": "V šesťdesiatych rokoch dal robert rozentál školákom falošný test.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Rosenthal"},
        {"who": "person", "x": 0.7, "size": 0.7, "count": 4, "color": "blue", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "kids"}
      ],
      "table": true,
      "props": [
        {"kind": "card", "x": 0.55, "y": 0.6, "size": 0.7, "at": "test"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "He told teachers that twenty percent of the class were hidden geniuses.",
      "say_sk": "Učiteľom povedal, že 20 % detí v triede sú skrytí géniovia.",
      "tts_sk": "Učiteľom povedal, že dvadsať percent detí v triede sú skrytí géniovia.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "nod", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "teachers"},
        {"who": "person", "x": 0.7, "size": 0.7, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": true, "at": "geniuses"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.45, "y": 0.45, "size": 0.9, "at": "twenty", "text": "20 % Top", "color": "green"}
      ],
      "badge_en": {"label": "LABELED", "value": "20 %", "color": "yellow", "at": "twenty"},
      "badge_sk": {"label": "OZNAČENÍ", "value": "20 %", "color": "yellow", "at": "twenty"},
      "cam": "still"
    },
    {
      "say_en": "In reality, those names were picked completely at random from a hat.",
      "say_sk": "V skutočnosti však tie mená vyžreboval úplne náhodne.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "picked"}
      ],
      "table": true,
      "props": [
        {"kind": "box", "x": 0.55, "y": 0.6, "size": 0.9, "at": "hat"},
        {"kind": "card", "x": 0.55, "y": 0.5, "size": 0.6, "at": "random", "to": [0.7, 0.45], "move_at": "random", "arc": 80}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Teachers unconsciously gave those chosen kids warmer smiles and extra patience.",
      "say_sk": "Učitelia dávali týmto vybraným deťom podvedome viac trpezlivosti a úsmevov.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Teachers"},
        {"who": "person", "x": 0.7, "size": 0.7, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": true, "at": "kids"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.8, "at": "warmer"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Eight months later, every child took a real intelligence test.",
      "say_sk": "O 8 mesiacov neskôr urobilo každé dieťa skutočný test inteligencie.",
      "tts_sk": "O osem mesiacov neskôr urobilo každé dieťa skutočný test inteligencie.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.5, "size": 0.7, "count": 4, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "child"}
      ],
      "table": true,
      "props": [
        {"kind": "clock", "x": 0.25, "y": 0.45, "size": 0.8, "at": "months", "speed": 4}
      ],
      "badge_en": {"label": "LATER", "value": "8 MONTHS", "color": "white", "at": "Eight"},
      "badge_sk": {"label": "NESKÔR", "value": "8 MESIACOV", "color": "white", "at": "Eight"},
      "cam": "still"
    },
    {
      "say_en": "The randomly picked kids gained far more IQ points than their classmates.",
      "say_sk": "Náhodne vybrané deti získali oveľa viac bodov IQ než ich spolužiaci.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 0.7, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "picked"}
      ],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.68, "y": 0.55, "size": 1.0, "at": "IQ", "values": [27, 12], "labels": ["Chosen", "Others"], "colors": ["green", "grey"]}
      ],
      "badge_en": {"label": "RESULT", "value": "HIGHER IQ", "color": "green", "at": "gained"},
      "badge_sk": {"label": "VÝSLEDOK", "value": "VYŠŠIE IQ", "color": "green", "at": "gained"},
      "cam": "push"
    },
    {
      "say_en": "Belief alone turned an ordinary child into a top performer.",
      "say_sk": "Samotná viera zmenila obyčajné dieťa na najlepšieho žiaka v triede.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 0.7, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "child"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 1.0, "at": "Belief"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "The labels you put on your partner or coworkers become self fulfilling.",
      "say_sk": "Nálepky, ktoré dáš partnerovi alebo kolegom, sa nakoniec samy naplnia.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "labels"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "sad", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "partner"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Treat someone like they are capable, and watch them rise to prove you right.",
      "say_sk": "Správaj sa k ľuďom, akoby to dokázali, a sleduj, ako vyrastú.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Treat"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": true, "at": "rise"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to someone whose belief in you changed your life.",
      "say_sk": "Pošli toto niekomu, koho viera v teba ti zmenila život.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because people rarely rise higher than the ceiling you set for them.",
      "say_sk": "Lebo ľudia málokedy vyskočia vyššie, než je strop, ktorý im nastavíš.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "ceiling"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Pygmalion Effect: How False Praise Boosted Random Kids' IQ",
  "yt_desc_en": "In 1968, Robert Rosenthal and Lenore Jacobson showed that telling teachers 20% of random students were geniuses actually raised their IQ scores. Here is how expectations work.",
  "ig_caption_sk": "V roku 1968 vedci povedali učiteľom, že 20 % náhodne vybraných žiakov sú géniovia. O 8 mesiacov im reálne stúplo IQ. Komu v okolí dávaš krídla?",
  "ig_caption_en": "In 1968, researchers told teachers 20% of randomly chosen kids were geniuses. Eight months later, their real IQ scores jumped. Who are you lifting up?",
  "tt_caption_en": "Teachers thought 20% of random kids were geniuses—and those kids' IQs actually rose. #psychology #pygmalion #mindset #education",
  "tt_caption_sk": "Učitelia verili, že 20 % náhodných detí sú géniovia, a deťom reálne stúplo IQ. #psychologia #skola #motivacia #zaujimavosti",
  "pinned_en": "The reverse is called the Golem Effect: low expectations from bosses or teachers measurably lower performance.",
  "pinned_sk": "Opačný jav sa volá Golemov efekt: nízke očakávania šéfov alebo učiteľov preukázateľne zhoršujú výkon ľudí.",
  "hashtags_en": "#Shorts #psychology #pygmalion #mindset",
  "hashtags_sk": "#psychologia #zaujimavosti #motivacia #vzdelavanie"
}
```

=== STORY 7: The Bystander Effect ===
SOURCES:
- John M. Darley & Bibb Latané (1968), "Bystander intervention in emergencies: Diffusion of responsibility", Journal of Personality and Social Psychology - https://psycnet.apa.org/record/1968-08862-001
- Simply Psychology, "Bystander Effect" - https://www.simplypsychology.org/bystander-effect.html
- Britannica, "Bystander effect" - https://www.britannica.com/topic/bystander-effect

CHECK:
- Year: 1968 - Darley & Latané 1968.
- Researchers: John Darley and Bibb Latané - Darley & Latané 1968.
- Result: 85 % helped when they thought they were alone, compared to only 31 % when they thought four others were listening - Darley & Latané 1968 / Simply Psychology.

```json
{
  "topic_id": "bystander_effect_1968",
  "title_en": "Why Crowds Make People Less Likely To Help You",
  "title_sk": "Prečo ti v dave pomôže menej ľudí než osamote",
  "kicker_en": "THE 1968 BYSTANDER STUDY",
  "kicker_sk": "ŠTÚDIA PRÍHLÍŽAJÚCEHO 1968",
  "cover_en": ["85 % HELPED ALONE", "31 % IN A GROUP"],
  "cover_sk": ["85 % POMOHLO SAMO", "31 % V SKUPINE"],
  "music": "tense",
  "beats": [
    {
      "say_en": "The more people watch an emergency, the less likely anyone is to help.",
      "say_sk": "Čím viac ľudí sleduje núdzovú situáciu, tým menej ochotne niekto pomôže.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": true, "at": "emergency"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 5, "color": "grey", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "watch"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "IN CROWD", "value": "31 % HELP", "color": "red", "at": "less"},
      "badge_sk": {"label": "V DAVE", "value": "31 % POMôŽE", "color": "red", "at": "less"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen sixty eight, psychologists Darley and Latane staged a medical crisis.",
      "say_sk": "V roku 1968 psychológovia Darley a Latané zinscenovali zdravotný kolaps.",
      "tts_sk": "V roku tisíc deväťsto šesťdesiat osem psychológovia dárli a latané zinscenovali zdravotný kolaps.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Darley"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "staged"}
      ],
      "table": true,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1968", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1968", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Students sat in private booths talking over an intercom system.",
      "say_sk": "Študenti sedeli v oddelených kabínkach a rozprávali sa cez mikrofón.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "Students"}
      ],
      "table": true,
      "props": [
        {"kind": "bubble", "x": 0.65, "y": 0.48, "size": 0.9, "at": "talking", "text": "Hello?", "color": "white"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Suddenly, one voice choked and cried out for help during a seizure.",
      "say_sk": "Zrazu sa jeden hlas zadrhol a začal kričať o pomoc pri záchvate.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "voice"}
      ],
      "table": true,
      "props": [
        {"kind": "bubble", "x": 0.65, "y": 0.48, "size": 1.0, "at": "help", "text": "Help me!", "color": "red"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "When students thought they were alone with him, eighty five percent rushed out.",
      "say_sk": "Keď si študenti mysleli, že sú s ním sami, až 85 % vybehlo na pomoc.",
      "tts_sk": "Keď si študenti mysleli, že sú s ním sami, až osemdesiat päť percent vybehlo na pomoc.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "run", "facing": 1, "sit": false, "glow": true, "at": "rushed"}
      ],
      "table": false,
      "props": [
        {"kind": "door", "x": 0.72, "y": 0.55, "size": 1.1, "at": "out", "open": 1}
      ],
      "badge_en": {"label": "ALONE", "value": "85 %", "color": "green", "at": "eighty"},
      "badge_sk": {"label": "OSAMOTE", "value": "85 %", "color": "green", "at": "eighty"},
      "cam": "still"
    },
    {
      "say_en": "When they believed four others were also listening, help dropped to thirty one percent.",
      "say_sk": "Keď verili, že počúvajú aj ďalší štyria ľudia, pomoc klesla na 31 %.",
      "tts_sk": "Keď verili, že počúvajú aj ďalší štyria ľudia, pomoc klesla na tridsať jeden percent.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "believed"},
        {"who": "person", "x": 0.72, "size": 0.9, "count": 4, "color": "grey", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "four"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "GROUP OF 5", "value": "31 %", "color": "red", "at": "thirty"},
      "badge_sk": {"label": "SKUPINA 5", "value": "31 %", "color": "red", "at": "thirty"},
      "cam": "push"
    },
    {
      "say_en": "Everyone assumed somebody else would step up and handle it.",
      "say_sk": "Každý predpokladal, že sa zodpovednosti ujme niekto iný.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "assumed", "values": [85, 31], "labels": ["Alone", "Crowd"], "colors": ["green", "red"]}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Psychologists call this diffusion of responsibility.",
      "say_sk": "Psychológovia to nazývajú rozptýlenie zodpovednosti.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 4, "color": "grey", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "responsibility"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "If you ever need help in public, never shout to the whole crowd.",
      "say_sk": "Ak niekedy budeš potrebovať pomoc na verejnosti, nekrič na celý dav.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "need"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 4, "color": "grey", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "crowd"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Point directly at one person and give them a clear job.",
      "say_sk": "Ukáž prstom na jedného konkrétneho človeka a daj mu jasnú úlohu.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Point"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "blue", "face": "worried", "do": "run", "facing": -1, "sit": false, "glow": true, "at": "person"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.5, "y": 0.45, "size": 0.9, "at": "job", "text": "You, call!", "color": "green"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to someone who always steps up when others freeze.",
      "say_sk": "Pošli toto niekomu, kto vždy zasiahne, keď ostatní len zamrznú.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because safety in numbers is often just a dangerous illusion.",
      "say_sk": "Lebo bezpečie v dave je často len nebezpečná ilúzia.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "illusion"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Why Crowds Freeze During Emergencies: The 1968 Bystander Effect",
  "yt_desc_en": "In 1968, John Darley and Bibb Latané proved that 85% of people help when alone, while only 31% help in a group. Here is the one rule that saves lives in a crowd.",
  "ig_caption_sk": "V roku 1968 vedci zistili, že osamote pomôže až 85 % ľudí, no v skupine len 31 %. Vieš, čo treba urobiť, keď potrebuješ pomoc v dave?",
  "ig_caption_en": "In 1968, psychologists found 85% of people help when alone, compared to just 31% in a group. Always single out one person when you need help.",
  "tt_caption_en": "85% helped when alone. Only 31% helped in a group. #psychology #bystandereffect #safety #lifehack",
  "tt_caption_sk": "Osamote pomohlo 85 % ľudí, v skupine len 31 %. #psychologia #bezpecnost #fakty #zaujimavosti",
  "pinned_en": "The study was inspired by the 1964 murder of Kitty Genovese in New York, where neighbors heard cries but assumed others had called police.",
  "pinned_sk": "Štúdiu inšpiroval prípad z roku 1964 v New Yorku, kde susedia počuli krik o pomoc, no každý si myslel, že políciu už zavolal niekto iný.",
  "hashtags_en": "#Shorts #psychology #bystandereffect #safety",
  "hashtags_sk": "#psychologia #zaujimavosti #bezpecnost #fakty"
}
```

=== STORY 8: Rats Freeing a Trapped Friend ===
SOURCES:
- Inbal Ben-Ami Bartal, Jean Decety, & Peggy Mason (2011), "Empathy and Pro-Social Behavior in Rats", Science - https://www.science.org/doi/10.1126/science.1210789
- University of Chicago Press Release, "Rats free trapped companions, even when given chocolate instead" - https://www.uchicagomedicine.org/forefront/neurosciences-articles/rats-free-trapped-companions-even-when-given-chocolate-instead
- NIH / PubMed Central, "Empathy and Pro-Social Behavior in Rats" - https://pmc.ncbi.nlm.nih.gov/articles/PMC3760221/

CHECK:
- Year: 2011 - Bartal, Decety, & Mason 2011.
- Researchers: Inbal Ben-Ami Bartal, Jean Decety, and Peggy Mason at the University of Chicago - University of Chicago Press Release.
- Result: Most rats learned to open the door to free their friend and shared chocolate chips - Bartal et al. 2011.

```json
{
  "topic_id": "rats_empathy_chocolate_2011",
  "title_en": "Rats Chose To Free A Trapped Friend Before Eating Chocolate",
  "title_sk": "Potkany najprv oslobodili kamaráta a až potom jedli čokoládu",
  "kicker_en": "2011 UNIVERSITY OF CHICAGO STUDY",
  "kicker_sk": "ŠTÚDIA Z ROKU 2011",
  "cover_en": ["THEY FREED A FRIEND", "AND SHARED TREATS"],
  "cover_sk": ["OSLOBODILI KAMARÁTA", "A PODELILI SA"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Even rats will pause their favorite treat to rescue a trapped friend.",
      "say_sk": "Aj potkany odložia svoju obľúbenú maškrtu, aby zachránili uväzneného kamaráta.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "mouse", "x": 0.3, "size": 0.9, "count": 1, "color": "orange", "face": "worried", "do": "run", "facing": 1, "sit": false, "glow": true, "at": "rats"},
        {"who": "mouse", "x": 0.7, "size": 0.9, "count": 1, "color": "brown", "face": "scared", "do": "shiver", "facing": -1, "sit": true, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "cage", "x": 0.7, "y": 0.6, "size": 1.1, "at": "trapped"}
      ],
      "badge_en": {"label": "EMPATHY", "value": "PROVEN", "color": "green", "at": "rescue"},
      "badge_sk": {"label": "EMPATIA", "value": "DOKÁZANÁ", "color": "green", "at": "rescue"},
      "cam": "push"
    },
    {
      "say_en": "In twenty eleven, neuroscientists at Chicago placed a rat inside a clear tube.",
      "say_sk": "V roku 2011 zavreli vedci v Chicagu potkana do priehľadnej rúrky.",
      "tts_sk": "V roku dvetisíc jedenásť zavreli vedci v šikágu potkana do priehľadnej rúrky.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "neuroscientists"},
        {"who": "mouse", "x": 0.7, "size": 0.9, "count": 1, "color": "brown", "face": "scared", "do": "shiver", "facing": -1, "sit": true, "glow": false, "at": "rat"}
      ],
      "table": false,
      "props": [
        {"kind": "cage", "x": 0.7, "y": 0.6, "size": 1.1, "at": "tube"}
      ],
      "badge_en": {"label": "YEAR", "value": "2011", "color": "white", "at": "twenty"},
      "badge_sk": {"label": "ROK", "value": "2011", "color": "white", "at": "twenty"},
      "cam": "still"
    },
    {
      "say_en": "The door could only be opened from the outside by a free cagemate.",
      "say_sk": "Dvierka mohol zvonku otvoriť iba jeho voľný kamarát.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "mouse", "x": 0.35, "size": 0.9, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "cagemate"},
        {"who": "mouse", "x": 0.7, "size": 0.9, "count": 1, "color": "brown", "face": "sad", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "door"}
      ],
      "table": false,
      "props": [
        {"kind": "cage", "x": 0.7, "y": 0.6, "size": 1.1, "at": "opened"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Even with zero food reward, the free rat worked hard until the door popped open.",
      "say_sk": "Aj bez akejkoľvek odmeny voľný potkan pracoval, kým dvierka neotvoril.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "mouse", "x": 0.45, "size": 0.9, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "worked"},
        {"who": "mouse", "x": 0.7, "size": 0.9, "count": 1, "color": "brown", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": false, "at": "open"}
      ],
      "table": false,
      "props": [
        {"kind": "door", "x": 0.6, "y": 0.6, "size": 0.9, "at": "popped", "open": 1}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Next, researchers added a second tube filled with delicious chocolate chips.",
      "say_sk": "Potom vedci pridali druhú rúrku plnú chutných kúskov čokolády.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "mouse", "x": 0.25, "size": 0.9, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "added"},
        {"who": "mouse", "x": 0.75, "size": 0.9, "count": 1, "color": "brown", "face": "scared", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "tube"}
      ],
      "table": false,
      "props": [
        {"kind": "token", "x": 0.5, "y": 0.65, "size": 0.9, "at": "chocolate"},
        {"kind": "cage", "x": 0.75, "y": 0.6, "size": 1.0, "at": "second"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "The free rat could have easily eaten every single piece alone.",
      "say_sk": "Voľný potkan mohol celú čokoládu bez problémov zjesť úplne sám.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "mouse", "x": 0.35, "size": 0.9, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "rat"}
      ],
      "table": false,
      "props": [
        {"kind": "token", "x": 0.55, "y": 0.65, "size": 1.0, "at": "eaten"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Instead, the rats still freed their friend and shared the chocolate together.",
      "say_sk": "Namiesto toho potkany kamaráta oslobodili a o čokoládu sa spolu podelili.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "mouse", "x": 0.35, "size": 0.9, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "freed"},
        {"who": "mouse", "x": 0.65, "size": 0.9, "count": 1, "color": "brown", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "token", "x": 0.5, "y": 0.65, "size": 0.8, "at": "shared"}
      ],
      "badge_en": {"label": "CHOICE", "value": "SHARED", "color": "green", "at": "shared"},
      "badge_sk": {"label": "VOĽBA", "value": "PODELILI SA", "color": "green", "at": "shared"},
      "cam": "push"
    },
    {
      "say_en": "Helping another in distress is wired deep into social brains.",
      "say_sk": "Pomoc druhému v núdzi je hlboko zapísaná v mozgoch spoločenských tvorov.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "mouse", "x": 0.5, "size": 0.9, "count": 2, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "brains"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.9, "at": "Helping"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Yet adult life often tricks us into guarding our own tiny pile of treats.",
      "say_sk": "Dospelý život nás však často prinúti strážiť si len vlastnú kôpku výhod.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "adult"}
      ],
      "table": true,
      "props": [
        {"kind": "coins", "x": 0.55, "y": 0.62, "size": 0.9, "at": "treats"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Success tastes hollow when you leave everyone else locked outside.",
      "say_sk": "Úspech chutí prázdno, ak necháš všetkých ostatných zamknutých vonku.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "Success"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "everyone"}
      ],
      "table": false,
      "props": [
        {"kind": "door", "x": 0.52, "y": 0.55, "size": 1.0, "at": "locked", "open": 1}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who always shares what they have with you.",
      "say_sk": "Pošli toto kamarátovi, ktorý sa s tebou vždy podelí o všetko, čo má.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because kindness is older and stronger than selfishness.",
      "say_sk": "Lebo láskavosť je staršia a silnejšia než sebectvo.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "mouse", "x": 0.5, "size": 0.9, "count": 2, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "kindness"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Rats Freed a Trapped Friend Before Eating Chocolate (2011 Study)",
  "yt_desc_en": "In 2011, neuroscientists at the University of Chicago discovered that rats will open a door to free a trapped companion and even share chocolate with them.",
  "ig_caption_sk": "V roku 2011 vedci zistili, že potkany najprv oslobodia uväzneného kamaráta a až potom sa spolu podelia o čokoládu. Komu by si hneď pomohol ty?",
  "ig_caption_en": "In 2011, researchers found rats free a trapped companion first and even share chocolate chips with them. Tag the friend who always has your back.",
  "tt_caption_en": "Rats chose to rescue a trapped friend and share their chocolate. #psychology #animals #empathy #science",
  "tt_caption_sk": "Potkany najprv zachránili kamaráta a podelili sa o čokoládu. #psychologia #zvierata #empatia #zaujimavosti",
  "pinned_en": "Rats did not open the tube when it was empty or held a toy rat—they only acted to relieve real distress.",
  "pinned_sk": "Potkany rúrku neotvorili, keď bola prázdna alebo v nej bol len plyšový potkan – konali len vtedy, keď išlo o živého kamaráta.",
  "hashtags_en": "#Shorts #psychology #animals #empathy",
  "hashtags_sk": "#psychologia #zaujimavosti #zvierata #empatia"
}
```

=== STORY 9: The Stanford Prison Experiment & Its Criticism ===
SOURCES:
- Philip G. Zimbardo (1971), "The Stanford Prison Experiment" - https://www.prisonexp.org/
- Thibault Le Texier (2019), "Debunking the Stanford Prison Experiment", American Psychologist - https://psycnet.apa.org/record/2019-45337-001
- BBC News, "The real lesson of the Stanford Prison Experiment" - https://www.bbc.com/news/world-us-canada-44472364

CHECK:
- Year: August 1971 (stopped after 6 days) - Stanford Prison Experiment / BBC.
- Participants: 24 male college students split into guards and prisoners - Stanford Prison Experiment.
- Criticism (2018/2019): Archival recordings uncovered by Thibault Le Texier showed researchers coached guards to be tough - Le Texier 2019 / BBC.

```json
{
  "topic_id": "stanford_prison_truth_1971",
  "title_en": "The Hidden Truth Behind The Famous 1971 Prison Experiment",
  "title_sk": "Skrytá pravda o slávnom väzenskom experimente z roku 1971",
  "kicker_en": "STANFORD EXPERIMENT • 1971",
  "kicker_sk": "STANFORDSKÝ EXPERIMENT • 1971",
  "cover_en": ["STOPPED IN 6 DAYS", "COACHED BY SCIENTISTS"],
  "cover_sk": ["ZASTAVENÝ PO 6 DŇOCH", "VEDCI ICH NAVÁDZALI"],
  "music": "tense",
  "beats": [
    {
      "say_en": "One of psychology's most famous experiments was secretly coached from behind the scenes.",
      "say_sk": "Jeden z najslávnejších psychologických experimentov bol v zákulisí tajne režírovaný.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "scenes"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "experiment"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "ENDED EARLY", "value": "DAY 6", "color": "red", "at": "famous"},
      "badge_sk": {"label": "UKONČENÝ", "value": "6. DEŇ", "color": "red", "at": "famous"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen seventy one, Philip Zimbardo turned a basement into a fake prison.",
      "say_sk": "V roku 1971 premenil Philip Zimbardo suterén univerzity na falošné väzenie.",
      "tts_sk": "V roku tisíc deväťsto sedemdesiat jeden premenil filip zimbardo suterén univerzity na falošné väzenie.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 3, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "prison"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 2, "color": "blue", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "basement"}
      ],
      "table": false,
      "props": [
        {"kind": "cage", "x": 0.3, "y": 0.6, "size": 1.2, "at": "prison"}
      ],
      "badge_en": {"label": "YEAR", "value": "1971", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1971", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Twenty four ordinary students were randomly split into guards and prisoners.",
      "say_sk": "24 obyčajných študentov náhodne rozdelili na dozorcov a väzňov.",
      "tts_sk": "Dvadsať štyri obyčajných študentov náhodne rozdelili na dozorcov a väzňov.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 3, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "prisoners"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 3, "color": "blue", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "guards"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "STUDENTS", "value": "24", "color": "yellow", "at": "Twenty"},
      "badge_sk": {"label": "ŠTUDENTI", "value": "24", "color": "yellow", "at": "Twenty"},
      "cam": "still"
    },
    {
      "say_en": "Within days, guards grew cruel and the study stopped after just six days.",
      "say_sk": "Po pár dňoch začali byť dozorcovia krutí a štúdiu zastavili už po 6 dňoch.",
      "tts_sk": "Po pár dňoch začali byť dozorcovia krutí a štúdiu zastavili už po šiestich dňoch.",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "stopped"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "angry", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "guards"}
      ],
      "table": false,
      "props": [
        {"kind": "clock", "x": 0.5, "y": 0.45, "size": 0.8, "at": "days", "speed": 4}
      ],
      "badge_en": {"label": "STOPPED", "value": "6 DAYS", "color": "red", "at": "six"},
      "badge_sk": {"label": "KONIEC", "value": "6 DNÍ", "color": "red", "at": "six"},
      "cam": "push"
    },
    {
      "say_en": "For decades, textbooks claimed uniforms automatically turn good people evil.",
      "say_sk": "Desaťročia učebnice tvrdili, že uniforma automaticky urobí z dobrých ľudí zlých.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "blue", "face": "angry", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "uniforms"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.25, "y": 0.5, "size": 0.9, "at": "textbooks"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Then in twenty eighteen, archived tapes revealed what really happened.",
      "say_sk": "Potom však v roku 2018 archívne nahrávky odhalili, čo sa naozaj stalo.",
      "tts_sk": "Potom však v roku dvetisíc osemnásť archívne nahrávky odhalili, čo sa naozaj stalo.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "revealed"}
      ],
      "table": true,
      "props": [
        {"kind": "box", "x": 0.5, "y": 0.62, "size": 0.9, "at": "tapes"}
      ],
      "badge_en": {"label": "EXPOSED", "value": "2018", "color": "yellow", "at": "twenty"},
      "badge_sk": {"label": "ODHALENIE", "value": "2018", "color": "yellow", "at": "twenty"},
      "cam": "push"
    },
    {
      "say_en": "Researchers had explicitly told the guards to act tough and create fear.",
      "say_sk": "Vedci dozorcom priamo povedali, aby boli tvrdí a vyvolávali strach.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "white", "face": "angry", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Researchers"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "worried", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "guards"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.5, "y": 0.45, "size": 0.9, "at": "tough", "text": "Be tough", "color": "red"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Even one prisoner admitted he faked a breakdown just to go home early.",
      "say_sk": "Jeden väzeň dokonca priznal, že zrútenie len zahral, aby mohol ísť skôr domov.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "run", "facing": 1, "sit": false, "glow": false, "at": "prisoner"}
      ],
      "table": false,
      "props": [
        {"kind": "door", "x": 0.75, "y": 0.55, "size": 1.1, "at": "home", "open": 1}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "People do not simply become monsters because of a job title.",
      "say_sk": "Ľudia sa nestanú monštrami len preto, že dostanú nejakú funkciu.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "People"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Cruelty happens when leaders actively reward it and call it necessary.",
      "say_sk": "Krutost vzniká vtedy, keď ju lídri aktívne odmeňujú a tvária sa, že je nutná.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "white", "face": "angry", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "leaders"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "Cruelty"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who always questions viral psychology stories.",
      "say_sk": "Pošli toto kamarátovi, ktorý vždy overuje slávne psychologické príbehy.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because even famous science stories deserve a closer look.",
      "say_sk": "Lebo aj slávne vedecké príbehy si zaslúžia bližší pohľad.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "science"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Dark Secret Behind the 1971 Stanford Prison Experiment",
  "yt_desc_en": "In 1971, the Stanford Prison Experiment was stopped after 6 days. Decades later, archived tapes revealed researchers actually coached the guards to be cruel.",
  "ig_caption_sk": "Slávny Stanfordský väzenský experiment z roku 1971 skončil po 6 dňoch. Archívne nahrávky však ukázali, že vedci dozorcov k krutosti navádzali. Vedel si o tom?",
  "ig_caption_en": "The 1971 Stanford Prison Experiment ended in 6 days—but hidden tapes revealed researchers coached the guards to act cruel. Did you know this twist?",
  "tt_caption_en": "The 1971 Stanford Prison Experiment wasn't what textbooks claimed. #psychology #stanford #history #facts",
  "tt_caption_sk": "Stanfordský väzenský experiment nebol taký, ako písali učebnice. #psychologia #historia #fakty #zaujimavosti",
  "pinned_en": "French researcher Thibault Le Texier uncovered the original audio recordings in the Stanford archives in 2018.",
  "pinned_sk": "Pôvodné zvukové nahrávky objavil v archívoch Stanfordovej univerzity v roku 2018 francúzsky výskumník Thibault Le Texier.",
  "hashtags_en": "#Shorts #psychology #stanford #history",
  "hashtags_sk": "#psychologia #zaujimavosti #historia #fakty"
}
```

=== STORY 10: Pavlov's Classical Conditioning ===
SOURCES:
- Ivan P. Pavlov (1927), "Conditioned Reflexes: An Investigation of the Physiological Activity of the Cerebral Cortex" - https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4116985/
- Britannica, "Ivan Pavlov" - https://www.britannica.com/biography/Ivan-Pavlov
- Nobel Prize Official Website, "Ivan Pavlov – Biographical" - https://www.nobelprize.org/prizes/medicine/1904/pavlov/biographical/

CHECK:
- Timeframe: Nobel Prize awarded in 1904 - Nobel Prize / Britannica.
- Researcher: Ivan Pavlov - Britannica.

```json
{
  "topic_id": "pavlov_conditioning_1904",
  "title_en": "How A Simple Sound Tricks Your Body Into Craving",
  "title_sk": "Ako obyčajný zvuk oklame tvoje telo a vyvolá chuť",
  "kicker_en": "PAVLOV'S DISCOVERY • 1904",
  "kicker_sk": "PAVLOVOV OBJAV • 1904",
  "cover_en": ["ONE SOUND", "REWIRED THE BRAIN"],
  "cover_sk": ["JEDEN ZVUK", "PREPROGRAMOVAL MOZOG"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Your body reacts to reminders long before the real reward ever arrives.",
      "say_sk": "Tvoje telo reaguje na signály dávno predtým, než príde skutočná odmena.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "dog", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "body"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.8, "at": "reminders"}
      ],
      "badge_en": {"label": "REFLEX", "value": "LEARNED", "color": "yellow", "at": "reacts"},
      "badge_sk": {"label": "REFLEX", "value": "NAUČENÝ", "color": "yellow", "at": "reacts"},
      "cam": "push"
    },
    {
      "say_en": "Over a century ago, Russian scientist Ivan Pavlov studied digestion in dogs.",
      "say_sk": "Pred viac než storočím skúmal ruský vedec Ivan Pavlov trávenie psov.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Pavlov"},
        {"who": "dog", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "dogs"}
      ],
      "table": false,
      "props": [
        {"kind": "bowl", "x": 0.55, "y": 0.69, "size": 0.9, "at": "digestion"}
      ],
      "badge_en": {"label": "NOBEL PRIZE", "value": "1904", "color": "white", "at": "century"},
      "badge_sk": {"label": "NOBELOVA CENA", "value": "1904", "color": "white", "at": "century"},
      "cam": "still"
    },
    {
      "say_en": "He noticed the dogs started drooling just from hearing assistants' footsteps.",
      "say_sk": "Všimol si, že psy začali slintať už pri zvuku krokov jeho asistentov.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "dog", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": true, "glow": false, "at": "dogs"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "run", "facing": -1, "sit": false, "glow": false, "at": "footsteps"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "To test this, Pavlov played a ticking sound right before serving food.",
      "say_sk": "Aby to otestoval, púšťal tikajúci zvuk tesne pred podaním jedla.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "dog", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "sound"}
      ],
      "table": false,
      "props": [
        {"kind": "clock", "x": 0.55, "y": 0.45, "size": 0.8, "at": "ticking", "speed": 4},
        {"kind": "bowl", "x": 0.65, "y": 0.69, "size": 0.9, "at": "food", "hand": "right"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "After repeating this, the sound alone triggered the exact same physical reaction.",
      "say_sk": "Po opakovaní vyvolal samotný zvuk presne tú istú telesnú reakciu.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "dog", "x": 0.45, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": true, "glow": true, "at": "reaction"}
      ],
      "table": false,
      "props": [
        {"kind": "clock", "x": 0.65, "y": 0.45, "size": 0.9, "at": "sound", "speed": 4}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Even with no food in sight, their bodies prepared to eat.",
      "say_sk": "Aj bez jedla na dohľad sa ich telá pripravili na kŕmenie.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "dog", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": true, "glow": false, "at": "bodies"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Pavlov won the nineteen oh four Nobel Prize for uncovering conditioned reflexes.",
      "say_sk": "Pavlov získal v roku 1904 Nobelovu cenu za objav podmienených reflexov.",
      "tts_sk": "Pavlov získal v roku tisíc deväťsto štyri nobelovu cenu za objav podmienených reflexov.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "Pavlov"}
      ],
      "table": false,
      "props": [
        {"kind": "token", "x": 0.5, "y": 0.45, "size": 0.9, "at": "Prize"}
      ],
      "badge_en": {"label": "DISCOVERY", "value": "REFLEXES", "color": "green", "at": "uncovering"},
      "badge_sk": {"label": "OBJAV", "value": "REFLEXY", "color": "green", "at": "uncovering"},
      "cam": "push"
    },
    {
      "say_en": "Every ping on your phone works the exact same way on your brain.",
      "say_sk": "Každé pípnutie tvojho mobilu funguje na tvoj mozog úplne rovnako.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "jump", "facing": 1, "sit": true, "glow": false, "at": "phone"}
      ],
      "table": true,
      "props": [
        {"kind": "phone", "x": 0.55, "y": 0.62, "size": 0.9, "at": "ping", "text": "Ping!"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "You reach for the screen before you even realize your hand moved.",
      "say_sk": "Siahneš po obrazovke skôr, než si vôbec uvedomíš, že sa tvoja ruka pohla.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "screen"}
      ],
      "table": true,
      "props": [
        {"kind": "phone", "x": 0.55, "y": 0.62, "size": 0.9, "at": "hand", "text": "1 New"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Turn off unnecessary notifications, and you instantly break the spell.",
      "say_sk": "Vypni zbytočné upozornenia a okamžite zlomíš toto kúzlo.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "break"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.65, "y": 0.55, "size": 0.8, "at": "notifications", "text": "Muted"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Send this to the friend who checks their phone every two minutes.",
      "say_sk": "Pošli toto kamarátovi, ktorý kontroluje mobil každé dve minúty.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because once you spot the trigger, you decide how you respond.",
      "say_sk": "Lebo keď spoznáš spúšťač, sám rozhodneš, ako zareaguješ.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "decide"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "How Pavlov's Dogs Explain Your Phone Addiction (1904 Discovery)",
  "yt_desc_en": "Over a century ago, Ivan Pavlov discovered how simple cues trigger automatic physical cravings. Here is how phone notifications use the exact same brain loop.",
  "ig_caption_sk": "Pred viac než storočím Ivan Pavlov objavil, ako obyčajný zvuk spustí automatickú reakciu tela. Presne takto na teba fungujú notifikácie. Máš ich vypnuté?",
  "ig_caption_en": "Over a century ago, Ivan Pavlov showed how a simple sound triggers automatic cravings. Phone pings use the exact same loop. Have you muted yours?",
  "tt_caption_en": "Pavlov's dogs explain why you check your phone 100 times a day. #psychology #pavlov #habits #phoneaddiction",
  "tt_caption_sk": "Pavlovove psy vysvetľujú, prečo kontroluješ mobil 100-krát denne. #psychologia #zvyky #mobil #zaujimavosti",
  "pinned_en": "Pavlov actually used metronomes, buzzers, and tuning forks in his experiments—he rarely used a hand bell.",
  "pinned_sk": "Pavlov v experimentoch v skutočnosti používal metronóm, bzučiak alebo ladičku – klasický zvonček použil len výnimočne.",
  "hashtags_en": "#Shorts #psychology #pavlov #habits",
  "hashtags_sk": "#psychologia #zaujimavosti #zvyky #fakty"
}
```

=== STORY 11: Harlow's Wire vs. Cloth Mother Monkeys ===
SOURCES:
- Harry F. Harlow (1958), "The Nature of Love", American Psychologist - https://psycnet.apa.org/record/1959-07504-001
- Association for Psychological Science (APS), "Harlow's Classic Studies Revealed the Importance of Maternal Contact" - https://www.psychologicalscience.org/publications/observer/obsonline/harlows-classic-studies-revealed-the-importance-of-maternal-contact.html
- Simply Psychology, "Harry Harlow's Monkey Experiment" - https://www.simplypsychology.org/harlow-monkey.html

CHECK:
- Year: 1958 - Harlow 1958.
- Researcher: Harry Harlow - Harlow 1958.
- Setup: Infant rhesus monkeys separated at birth given two surrogate mothers: one made of bare wire with a milk bottle, one covered in soft terry cloth with no milk - Harlow 1958.
- Result: Monkeys spent up to 18 hours a day clinging to the soft cloth mother and only went to the wire mother briefly to feed - Harlow 1958 / Simply Psychology.

```json
{
  "topic_id": "harlow_cloth_mother_1958",
  "title_en": "Why Baby Monkeys Chose A Soft Hug Over Food",
  "title_sk": "Prečo si mláďatá opíc vybrali mäkké objatie namiesto jedla",
  "kicker_en": "HARLOW'S LOVE STUDY • 1958",
  "kicker_sk": "HARLOWOV EXPERIMENT • 1958",
  "cover_en": ["18 HOURS A DAY", "HUGGING SOFT CLOTH"],
  "cover_sk": ["18 HODÍN DENNE", "OBJÍMALI LÁTKOVÚ MAMU"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Warmth and comfort matter even more to a child than food alone.",
      "say_sk": "Teplo a neha sú pre dieťa ešte dôležitejšie než samotné jedlo.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "monkey", "x": 0.5, "size": 0.8, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "child"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.9, "at": "Warmth"}
      ],
      "badge_en": {"label": "COMFORT", "value": "18 HRS/DAY", "color": "green", "at": "comfort"},
      "badge_sk": {"label": "NEHA", "value": "18 HOD/DEŇ", "color": "green", "at": "comfort"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen fifty eight, psychologist Harry Harlow tested infant monkeys.",
      "say_sk": "V roku 1958 psychológ Harry Harlow skúmal mláďatá opíc.",
      "tts_sk": "V roku tisíc deväťsto päťdesiat osem psychológ heri harlou skúmal mláďatá opíc.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Harry"},
        {"who": "monkey", "x": 0.7, "size": 0.8, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "monkeys"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1958", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1958", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Each baby monkey had two fake mothers inside its cage.",
      "say_sk": "Každé mláďa malo v klietke dve umelé mamy.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "monkey", "x": 0.5, "size": 0.8, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "monkey"}
      ],
      "table": false,
      "props": [
        {"kind": "cage", "x": 0.25, "y": 0.58, "size": 0.9, "at": "two"},
        {"kind": "heart", "x": 0.75, "y": 0.58, "size": 0.9, "at": "mothers"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "One was cold bare wire that held a bottle of milk.",
      "say_sk": "Jedna bola zo studeného drôtu, no držala fľašu s mliekom.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "monkey", "x": 0.65, "size": 0.8, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "wire"}
      ],
      "table": false,
      "props": [
        {"kind": "cage", "x": 0.3, "y": 0.58, "size": 1.0, "at": "cold"},
        {"kind": "water", "x": 0.35, "y": 0.55, "size": 0.7, "at": "milk"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "The other had zero food, but was wrapped in warm, soft cloth.",
      "say_sk": "Druhá nemala žiadne jedlo, no bola obalená v teplej mäkkej látke.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "monkey", "x": 0.35, "size": 0.8, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "cloth"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.68, "y": 0.55, "size": 1.0, "at": "soft"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "The babies went to the wire mother only long enough to drink.",
      "say_sk": "Mláďatá chodili k drôtenej mame len na chvíľu, aby sa napili.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "monkey", "x": 0.45, "size": 0.8, "count": 1, "color": "orange", "face": "neutral", "do": "run", "facing": -1, "sit": false, "glow": false, "at": "drink"}
      ],
      "table": false,
      "props": [
        {"kind": "water", "x": 0.25, "y": 0.55, "size": 0.8, "at": "wire"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Then they clung to the soft cloth mother for up to eighteen hours daily.",
      "say_sk": "Potom sa túlili k mäkkej látkovej mame až 18 hodín denne.",
      "tts_sk": "Potom sa túlili k mäkkej látkovej mame až osemnásť hodín denne.",
      "bg": "room",
      "cast": [
        {"who": "monkey", "x": 0.5, "size": 0.85, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "clung"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.5, "y": 0.42, "size": 1.0, "at": "eighteen", "value": "18 HRS", "sub": "every day"}
      ],
      "badge_en": {"label": "CLOTH MOTHER", "value": "18 HRS", "color": "green", "at": "eighteen"},
      "badge_sk": {"label": "LÁTKOVÁ MAMA", "value": "18 HOD", "color": "green", "at": "eighteen"},
      "cam": "push"
    },
    {
      "say_en": "When scared, they always ran straight to the soft mother for safety.",
      "say_sk": "Keď sa zľakli, vždy utekali hľadať bezpečie k mäkkej mame.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "monkey", "x": 0.35, "size": 0.8, "count": 1, "color": "orange", "face": "scared", "do": "run", "facing": 1, "sit": false, "glow": true, "at": "ran"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.7, "y": 0.55, "size": 1.0, "at": "safety"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "You can pay every bill and buy every gift for your family.",
      "say_sk": "Môžeš svojej rodine zaplatiť každý účet a kúpiť každý darček.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "pay"}
      ],
      "table": true,
      "props": [
        {"kind": "coins", "x": 0.5, "y": 0.62, "size": 0.9, "at": "bill"},
        {"kind": "box", "x": 0.68, "y": 0.62, "size": 0.8, "at": "gift"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Yet the people you love remember your warmth, not just what you provided.",
      "say_sk": "No ľudia, ktorých miluješ, si pamätajú tvoju nehu, nie len peniaze.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "warmth"},
        {"who": "person", "x": 0.68, "size": 0.7, "count": 1, "color": "blue", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": false, "at": "love"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.52, "y": 0.45, "size": 0.9, "at": "remember"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to someone who gives the safest hugs in your life.",
      "say_sk": "Pošli toto niekomu, koho objatie ti dáva najväčší pocit bezpečia.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because love is built on touch and presence, not just survival.",
      "say_sk": "Lebo láska stojí na blízkosti a dotyku, nie len na plnom bruchu.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "monkey", "x": 0.5, "size": 0.85, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "love"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Why Baby Monkeys Chose a Soft Hug Over Food (Harlow 1958)",
  "yt_desc_en": "In 1958, Harry Harlow proved that infant monkeys clung to a soft cloth mother for 18 hours a day, visiting a wire mother with milk only briefly to eat.",
  "ig_caption_sk": "V roku 1958 Harry Harlow dokázal, že mláďatá opíc sa túlili k mäkkej látkovej mame až 18 hodín denne a k drôtenej chodili len jesť. Koho dnes objímeš?",
  "ig_caption_en": "In 1958, Harry Harlow showed baby monkeys hugged a soft cloth mother 18 hours a day, only leaving briefly for milk. Who needs your warmth today?",
  "tt_caption_en": "Baby monkeys chose a soft hug 18 hours a day over the mother with milk. #psychology #harlow #love #family",
  "tt_caption_sk": "Mláďatá opíc si vybrali mäkké objatie na 18 hodín denne pred mamou s mliekom. #psychologia #laska #rodina #zaujimavosti",
  "pinned_en": "Harlow's work overturned the 1950s parenting advice that warned parents against hugging or kissing their children too much.",
  "pinned_sk": "Harlowov výskum vyvrátil rady z 50. rokov, ktoré rodičov varovali, aby deti príliš neobjímali a nebozkávali.",
  "hashtags_en": "#Shorts #psychology #harlow #family",
  "hashtags_sk": "#psychologia #zaujimavosti #laska #rodina"
}
```

=== STORY 12: Skinner's Superstitious Pigeons ===
SOURCES:
- B. F. Skinner (1948), "'Superstition' in the Pigeon", Journal of Experimental Psychology - https://psycnet.apa.org/record/1948-04299-001
- Simply Psychology, "Superstition in the Pigeon" - https://www.simplypsychology.org/skinner-box.html
- Smithsonian Magazine, "B.F. Skinner's Superstitious Pigeons" - https://www.smithsonianmag.com/science-nature/bf-skinner-the-man-who-taught-pigeons-to-play-ping-pong-and-other-weird-feats-180949328/

CHECK:
- Year: 1948 - Skinner 1948.
- Researcher: B. F. Skinner - Skinner 1948.
- Setup: Hungry pigeons placed in boxes where food hoppers opened automatically every 15 seconds regardless of behavior - Skinner 1948.
- Result: 6 out of 8 birds (75 %) developed bizarre repetitive rituals (spinning, head-bobbing) believing their actions caused the food - Skinner 1948.

```json
{
  "topic_id": "skinner_superstition_1948",
  "title_en": "How Random Rewards Turn Pigeons And Humans Superstitious",
  "title_sk": "Ako náhodné odmeny robia z holubov aj ľudí poverčivých",
  "kicker_en": "SKINNER'S 1948 EXPERIMENT",
  "kicker_sk": "SKINNEROV EXPERIMENT • 1948",
  "cover_en": ["75 % INVENTED", "FAKE LUCKY RITUALS"],
  "cover_sk": ["75 % SI VYMYSLELO", "FALOŠNÉ RITUÁLY"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Your brain invents fake rules whenever good luck happens by pure chance.",
      "say_sk": "Tvoj mozog si vymyslí falošné pravidlá vždy, keď máš šťastie úplnou náhodou.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "bird", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "brain"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.8, "at": "rules"}
      ],
      "badge_en": {"label": "SUPERSTITION", "value": "75 %", "color": "yellow", "at": "fake"},
      "badge_sk": {"label": "POVERČIVOSŤ", "value": "75 %", "color": "yellow", "at": "fake"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen forty eight, psychologist B F Skinner fed eight hungry pigeons.",
      "say_sk": "V roku 1948 kŕmil psychológ B. F. Skinner osem hladných holubov.",
      "tts_sk": "V roku tisíc deväťsto štyridsať osem kŕmil psychológ bí ef skiner osem hladných holubov.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Skinner"},
        {"who": "bird", "x": 0.7, "size": 0.9, "count": 4, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "pigeons"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1948", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1948", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "A machine dropped grain every fifteen seconds no matter what the birds did.",
      "say_sk": "Stroj im nasypal zrno každých 15 sekúnd bez ohľadu na to, čo robili.",
      "tts_sk": "Stroj im nasypal zrno každých pätnásť sekúnd bez ohľadu na to, čo robili.",
      "bg": "lab",
      "cast": [
        {"who": "bird", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "peck", "facing": 1, "sit": false, "glow": false, "at": "birds"}
      ],
      "table": false,
      "props": [
        {"kind": "clock", "x": 0.25, "y": 0.45, "size": 0.8, "at": "fifteen", "speed": 4},
        {"kind": "bowl", "x": 0.65, "y": 0.69, "size": 0.9, "at": "grain"}
      ],
      "badge_en": {"label": "TIMER", "value": "15 SEC", "color": "white", "at": "fifteen"},
      "badge_sk": {"label": "ČASOVAČ", "value": "15 SEK", "color": "white", "at": "fifteen"},
      "cam": "still"
    },
    {
      "say_en": "One bird happened to turn counter clockwise right before the food appeared.",
      "say_sk": "Jeden holub sa náhodou otočil doľava tesne predtým, než sa objavilo jedlo.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "bird", "x": 0.45, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": true, "at": "turn"}
      ],
      "table": false,
      "props": [
        {"kind": "bowl", "x": 0.68, "y": 0.69, "size": 0.9, "at": "food"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Another bird happened to thrust its head toward the upper corner.",
      "say_sk": "Ďalší holub práve v tej chvíli mykol hlavou smerom do horného rohu.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "bird", "x": 0.5, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "head"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Soon, seventy five percent of the pigeons repeated strange dances non stop.",
      "say_sk": "Čoskoro až 75 % holubov opakovalo čudné tance neustále dokola.",
      "tts_sk": "Čoskoro až sedemdesiat päť percent holubov opakovalo čudné tance neustále dokola.",
      "bg": "lab",
      "cast": [
        {"who": "bird", "x": 0.35, "size": 0.9, "count": 3, "color": "orange", "face": "worried", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "dances"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.72, "y": 0.5, "size": 1.0, "at": "seventy", "value": "75 %", "sub": "rituals"}
      ],
      "badge_en": {"label": "AFFECTED", "value": "6 OF 8", "color": "red", "at": "seventy"},
      "badge_sk": {"label": "POSTIHNUTÍ", "value": "6 Z 8", "color": "red", "at": "seventy"},
      "cam": "push"
    },
    {
      "say_en": "Each bird truly believed its weird ritual was making the food drop.",
      "say_sk": "Každý vták úprimne veril, že práve jeho čudný rituál privoláva jedlo.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "bird", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "flap", "facing": 1, "sit": false, "glow": true, "at": "believed"}
      ],
      "table": false,
      "props": [
        {"kind": "bowl", "x": 0.5, "y": 0.69, "size": 0.9, "at": "food"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Humans do the exact same thing with lucky socks, charms, and routines.",
      "say_sk": "Ľudia robia presne to isté so šťastnými ponožkami, talizmanmi a rituálmi.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": false, "at": "Humans"}
      ],
      "table": false,
      "props": [
        {"kind": "token", "x": 0.65, "y": 0.55, "size": 0.9, "at": "charms"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "When life feels uncertain, rituals give us a comforting illusion of control.",
      "say_sk": "Keď je život neistý, rituály nám dávajú upokojujúcu ilúziu kontroly.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "control"}
      ],
      "table": false,
      "props": [
        {"kind": "coins", "x": 0.5, "y": 0.65, "size": 0.8, "at": "uncertain"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Send this to the friend who always knocks on wood for good luck.",
      "say_sk": "Pošli toto kamarátovi, ktorý pre šťastie vždy zaklope na drevo.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because our minds hate coincidence far more than a silly habit.",
      "say_sk": "Lebo náš mozog neznáša náhodu oveľa viac než smiešny zvyk.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "bird", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "minds"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "How B.F. Skinner Made Pigeons Superstitious in 1948",
  "yt_desc_en": "In 1948, B.F. Skinner fed pigeons every 15 seconds at random, causing 75% of them to invent bizarre superstitious dances. Here is why humans do the exact same thing.",
  "ig_caption_sk": "V roku 1948 kŕmil psychológ Skinner holuby každých 15 sekúnd úplne náhodne. Až 75 % z nich si vymyslelo čudné rituály. Aký rituál pre šťastie máš ty?",
  "ig_caption_en": "In 1948, B.F. Skinner fed pigeons every 15 seconds at random, and 75% invented bizarre lucky rituals. What superstition do you still follow?",
  "tt_caption_en": "75% of pigeons invented weird lucky dances when fed at random. #psychology #skinner #superstition #brain",
  "tt_caption_sk": "75 % holubov si vymyslelo šťastné rituály, keď dostávali jedlo náhodne. #psychologia #povery #mozog #zaujimavosti",
  "pinned_en": "One pigeon swung its head like a pendulum so hard that it kept doing it over 10,000 times even after the food machine was turned off.",
  "pinned_sk": "Jeden holub kýval hlavou ako kyvadlo tak urputne, že v tom pokračoval viac než 10 000-krát aj po vypnutí stroja.",
  "hashtags_en": "#Shorts #psychology #skinner #superstition",
  "hashtags_sk": "#psychologia #zaujimavosti #povery #fakty"
}
```

=== STORY 13: Little Albert Fear Conditioning ===
SOURCES:
- John B. Watson & Rosalie Rayner (1920), "Conditioned Emotional Reactions", Journal of Experimental Psychology - https://psycnet.apa.org/record/1920-10313-001
- Simply Psychology, "Little Albert Experiment" - https://www.simplypsychology.org/little-albert.html
- Britannica, "John B. Watson" - https://www.britannica.com/biography/John-B-Watson

CHECK:
- Year: 1920 - Watson & Rayner 1920.
- Researchers: John B. Watson and Rosalie Rayner - Watson & Rayner 1920.
- Subject: 9-month-old infant ("Little Albert") - Watson & Rayner 1920.
- Procedure: Paired a white rat (which Albert initially liked) with a loud steel bar clang behind his head, causing fear of the rat and other furry white objects - Watson & Rayner 1920.

```json
{
  "topic_id": "little_albert_fear_1920",
  "title_en": "How Scientists Taught A Fearless Baby To Fear Fluffy Things",
  "title_sk": "Ako vedci naučili nebojácne dieťa báť sa chlpatých vecí",
  "kicker_en": "THE 1920 JOHNS HOPKINS STUDY",
  "kicker_sk": "EXPERIMENT Z ROKU 1920",
  "cover_en": ["9 MONTHS OLD", "TAUGHT TO FEAR"],
  "cover_sk": ["9-MESAČNÉ DIEŤA", "NAUČILI SA BÁŤ"],
  "music": "dark",
  "beats": [
    {
      "say_en": "Most of your deepest fears were not born with you; they were learned.",
      "say_sk": "Väčšina tvojich najväčších strachov nie je vrodená, ale naučená.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.7, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "fears"},
        {"who": "mouse", "x": 0.7, "size": 0.9, "count": 1, "color": "white", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "learned"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "PHOBIAS", "value": "LEARNED", "color": "red", "at": "fears"},
      "badge_sk": {"label": "FÓBIE", "value": "NAUČENÉ", "color": "red", "at": "fears"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen twenty, John Watson tested a nine month old baby named Albert.",
      "say_sk": "V roku 1920 testoval John Watson deväťmesačné bábätko menom Albert.",
      "tts_sk": "V roku tisíc deväťsto dvadsať testoval džon votson deväťmesačné bábätko menom albert.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Watson"},
        {"who": "person", "x": 0.7, "size": 0.7, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "Albert"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1920", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1920", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "At first, Little Albert happily petted a gentle white lab rat.",
      "say_sk": "Malý Albert spočiatku veselo hladkal krotkého bieleho laboratórneho potkana.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.7, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": true, "glow": true, "at": "Albert"},
        {"who": "mouse", "x": 0.65, "size": 0.85, "count": 1, "color": "white", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "rat"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.7, "at": "happily"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Then, every time Albert touched the rat, Watson struck a loud steel bar.",
      "say_sk": "Potom vždy, keď sa Albert potkana dotkol, Watson udrel do kovovej tyče.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.7, "count": 1, "color": "orange", "face": "scared", "do": "jump", "facing": 1, "sit": true, "glow": false, "at": "Albert"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "Watson"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.65, "y": 0.42, "size": 1.0, "at": "loud"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "The sudden crash terrified the baby and made him burst into tears.",
      "say_sk": "Náhly rachot dieťa vydesil a rozplakal ho.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.5, "size": 0.7, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "baby"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "After just seven pairings, the sight of the rat alone made Albert cry.",
      "say_sk": "Už po siedmich opakovaniach rozplakal Alberta aj samotný pohľad na potkana.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.32, "size": 0.7, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": -1, "sit": true, "glow": false, "at": "Albert"},
        {"who": "mouse", "x": 0.68, "size": 0.85, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "rat"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "PAIRINGS", "value": "7 TIMES", "color": "red", "at": "seven"},
      "badge_sk": {"label": "OPAKOVANIA", "value": "7-KRÁT", "color": "red", "at": "seven"},
      "cam": "still"
    },
    {
      "say_en": "Worse, his fear spread to rabbits, fur coats, and anything white and fluffy.",
      "say_sk": "Horšie bolo, že jeho strach sa preniesol aj na králiky, kožuchy a všetko biele.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.32, "size": 0.7, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": -1, "sit": true, "glow": false, "at": "fear"},
        {"who": "cat", "x": 0.7, "size": 0.9, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "fluffy"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "One painful moment can make your brain fear everything that looks similar.",
      "say_sk": "Jedna bolestivá skúsenosť naučí tvoj mozog báť sa všetkého, čo ju pripomína.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "brain"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.8, "at": "painful"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Maybe you do not fear love or speaking up; you fear an old echo.",
      "say_sk": "Možno sa nebojíš lásky ani prehovoriť; bojíš sa len starej ozveny.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "fear"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "pink", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": true, "at": "love"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to someone brave enough to unlearn an old fear.",
      "say_sk": "Pošli toto niekomu, kto má odvahu odnaučiť sa starému strachu.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because anything your mind learned to fear, it can also learn to trust.",
      "say_sk": "Lebo čokoľvek sa tvoja myseľ naučila báť, tomu sa môže naučiť aj dôverovať.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "trust"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The 1920 Little Albert Experiment: How Fears Are Learned",
  "yt_desc_en": "In 1920, John B. Watson conditioned a fearless 9-month-old baby to fear white rats in just 7 pairings. Here is how our brains generalize past trauma.",
  "ig_caption_sk": "V roku 1920 vedec John Watson naučil 9-mesačné dieťa báť sa bieleho potkana už po 7 opakovaniach. Aký starý strach ťa brzdí dodnes?",
  "ig_caption_en": "In 1920, John Watson conditioned a fearless 9-month-old baby to fear white rats in just 7 pairings. What old fear are you ready to unlearn?",
  "tt_caption_en": "How a 9-month-old baby was taught to fear fluffy things in 7 steps. #psychology #littlealbert #fear #mindset",
  "tt_caption_sk": "Ako 9-mesačné dieťa naučili báť sa chlpatých vecí v 7 krokoch. #psychologia #strach #mozog #zaujimavosti",
  "pinned_en": "Today, this experiment would never pass ethics boards—which is why modern psychology uses safe, gentle methods like exposure therapy to undo fears.",
  "pinned_sk": "Dnes by takýto experiment nikdy neprešiel etickou komisiou – moderná psychológia dnes naopak pomáha strachy bezpečne odbúrať.",
  "hashtags_en": "#Shorts #psychology #littlealbert #mindset",
  "hashtags_sk": "#psychologia #zaujimavosti #strach #fakty"
}
```

=== STORY 14: The Rosenhan Experiment ("On Being Sane in Insane Places") ===
SOURCES:
- David L. Rosenhan (1973), "On Being Sane in Insane Places", Science - https://www.science.org/doi/10.1126/science.179.4070.250
- Britannica, "David Rosenhan" - https://www.britannica.com/biography/David-Rosenhan
- BBC Radio 4, "The Rosenhan Experiment" - https://www.bbc.co.uk/programmes/b00s9318

CHECK:
- Year: 1973 - Rosenhan 1973.
- Researcher: David Rosenhan - Rosenhan 1973.
- Pseudopatients: 8 completely sane people sent to 12 psychiatric hospitals across the US - Rosenhan 1973.
- Result: All 8 were admitted; once inside, they acted completely normal, yet stayed between 7 and 52 days (average 19 days) - Rosenhan 1973 / Britannica.

```json
{
  "topic_id": "rosenhan_sane_hospitals_1973",
  "title_en": "Eight Healthy People Faked One Symptom And Got Locked Up",
  "title_sk": "Osem zdravých ľudí predstieralo jeden príznak a zavreli ich na psychiatriu",
  "kicker_en": "THE 1973 ROSENHAN EXPERIMENT",
  "kicker_sk": "ROSENHANOV EXPERIMENT • 1973",
  "cover_en": ["8 HEALTHY PEOPLE", "LOCKED UP FOR 19 DAYS"],
  "cover_sk": ["8 ZDRAVÝCH ĽUDÍ", "ZAVRETÝCH NA 19 DNÍ"],
  "music": "tense",
  "beats": [
    {
      "say_en": "Once doctors label you sick, even normal behavior looks like madness.",
      "say_sk": "Keď ťa lekári raz označia za chorého, aj normálne správanie vyzerá ako šialenstvo.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "label"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "doctors"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "ADMITTED", "value": "100 %", "color": "red", "at": "sick"},
      "badge_sk": {"label": "PRIJATÍ", "value": "100 %", "color": "red", "at": "sick"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen seventy three, psychologist David Rosenhan tested psychiatric hospitals.",
      "say_sk": "V roku 1973 otestoval psychológ David Rosenhan psychiatrické nemocnice.",
      "tts_sk": "V roku tisíc deväťsto sedemdesiat tri otestoval psychológ dejvid rouzenhan psychiatrické nemocnice.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Rosenhan"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 4, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "tested"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1973", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1973", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Eight completely healthy people visited twelve hospitals across America.",
      "say_sk": "Osem úplne zdravých ľudí navštívilo 12 nemocníc po celej Amerike.",
      "tts_sk": "Osem úplne zdravých ľudí navštívilo dvanásť nemocníc po celej amerike.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 8, "color": "orange", "face": "happy", "do": "run", "facing": 1, "sit": false, "glow": false, "at": "Eight"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "HOSPITALS", "value": "12", "color": "yellow", "at": "twelve"},
      "badge_sk": {"label": "NEMOCNICE", "value": "12", "color": "yellow", "at": "twelve"},
      "cam": "still"
    },
    {
      "say_en": "Each person claimed they heard a single voice saying empty or hollow.",
      "say_sk": "Každý z nich povedal, že počuje jediný hlas, ktorý hovorí prázdny alebo dutý.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "person"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "white", "face": "worried", "do": "nod", "facing": -1, "sit": true, "glow": false, "at": "claimed"}
      ],
      "table": true,
      "props": [
        {"kind": "bubble", "x": 0.5, "y": 0.45, "size": 0.9, "at": "hollow", "text": "Hollow", "color": "white"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "All eight were admitted, and then they immediately acted completely normal.",
      "say_sk": "Všetkých osem prijali a hneď potom sa začali správať úplne normálne.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "normal"}
      ],
      "table": false,
      "props": [
        {"kind": "door", "x": 0.72, "y": 0.55, "size": 1.1, "at": "admitted", "open": 0}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Yet staff treated their calm note taking as a sign of paranoia.",
      "say_sk": "Personál však ich pokojné písanie poznámok bral ako prejav paranoje.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "note"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "white", "face": "worried", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "staff"}
      ],
      "table": true,
      "props": [
        {"kind": "card", "x": 0.45, "y": 0.62, "size": 0.7, "at": "taking"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "It took an average of nineteen days before they were finally released.",
      "say_sk": "Trvalo v priemere 19 dní, kým ich konečne pustili na slobodu.",
      "tts_sk": "Trvalo v priemere devätnásť dní, kým ich konečne pustili na slobodu.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "released"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.68, "y": 0.5, "size": 1.1, "at": "nineteen", "value": "19 DAYS", "sub": "average stay"}
      ],
      "badge_en": {"label": "AVERAGE STAY", "value": "19 DAYS", "color": "red", "at": "nineteen"},
      "badge_sk": {"label": "PRIEMER", "value": "19 DNÍ", "color": "red", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Interestingly, real patients inside spotted right away that they were fake.",
      "say_sk": "Zaujímavé je, že skutoční pacienti vnútri hneď spoznali, že sú zdraví.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "fake"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 2, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "patients"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.52, "y": 0.45, "size": 0.9, "at": "spotted", "text": "You're ok", "color": "green"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Once people stick a label on you, they twist everything to fit it.",
      "say_sk": "Keď ti raz ľudia nalepia nálepku, prekrútia všetko tak, aby do nej zapadlo.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "label"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Be careful how fast you judge someone based on one bad moment.",
      "say_sk": "Dávaj si pozor, ako rýchlo niekoho odsúdiš podľa jednej zlej chvíle.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "judge"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": true, "at": "someone"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who always sees the real you behind the rumors.",
      "say_sk": "Pošli toto kamarátovi, ktorý v tebe vždy vidí pravdu aj napriek klebetám.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because labels blind us to the human standing right in front of us.",
      "say_sk": "Lebo nálepky nás oslepujú voči človeku, ktorý stojí priamo pred nami.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "human"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "8 Healthy People Got Locked in Psych Wards for 19 Days (Rosenhan 1973)",
  "yt_desc_en": "In 1973, David Rosenhan sent 8 sane volunteers to 12 psychiatric hospitals. Even after acting completely normal, they were held for an average of 19 days.",
  "ig_caption_sk": "V roku 1973 sa 8 úplne zdravých ľudí dostalo do psychiatrických nemocníc a držali ich tam v priemere 19 dní, aj keď sa správali normálne. Súdiš ľudí podľa nálepiek?",
  "ig_caption_en": "In 1973, 8 completely sane people were admitted to 12 psychiatric hospitals and held for an average of 19 days despite acting normal. Beware of labels.",
  "tt_caption_en": "8 healthy people faked 1 symptom and got held for 19 days. #psychology #rosenhan #history #facts",
  "tt_caption_sk": "8 zdravých ľudí predstieralo 1 príznak a zavreli ich na 19 dní. #psychologia #historia #fakty #zaujimavosti",
  "pinned_en": "One volunteer stayed locked inside for 52 days, and every single one was only discharged with a diagnosis of schizophrenia 'in remission'.",
  "pinned_sk": "Jeden dobrovoľník zostal v nemocnici až 52 dní a všetkých prepustili len s diagnózou schizofrénie v remisii.",
  "hashtags_en": "#Shorts #psychology #rosenhan #history",
  "hashtags_sk": "#psychologia #zaujimavosti #historia #fakty"
}
```

=== STORY 15: The Robbers Cave Experiment ===
SOURCES:
- Muzafer Sherif et al. (1961), "Intergroup Conflict and Cooperation: The Robbers Cave Experiment" - https://psychclassics.yorku.ca/Sherif/
- Simply Psychology, "Robbers Cave Experiment" - https://www.simplypsychology.org/robbers-cave.html
- Britannica, "Muzafer Sherif" - https://www.britannica.com/biography/Muzafer-Sherif

CHECK:
- Year: 1954 (conducted summer 1954 in Robbers Cave State Park, Oklahoma) - Sherif 1961 / Simply Psychology.
- Participants: 22 boys (aged 11–12) split into two groups: the Eagles and the Rattlers - Sherif 1961.
- Resolution: Competitive games worsened hostility, but shared emergencies (fixing the camp water supply, pulling a stalled food truck) united them - Sherif 1961 / Simply Psychology.

```json
{
  "topic_id": "robbers_cave_conflict_1954",
  "title_en": "How Scientists Turned Normal Kids Into Rival Gangs And United Them",
  "title_sk": "Ako vedci urobili z chlapcov nepriateľské gangy a potom ich spojili",
  "kicker_en": "ROBBERS CAVE • 1954",
  "kicker_sk": "EXPERIMENT ROBBERS CAVE • 1954",
  "cover_en": ["22 KIDS DIVIDED", "UNITED BY ONE CRISIS"],
  "cover_sk": ["22 DETÍ ROZDELENÝCH", "SPOJILA ICH AŽ KRÍZA"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Nothing unites bitter enemies faster than facing a shared problem together.",
      "say_sk": "Nič nespojí znepriatelených ľudí rýchlejšie než spoločný problém, ktorý musia vyriešiť.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.75, "count": 2, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "unites"},
        {"who": "person", "x": 0.65, "size": 0.75, "count": 2, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "together"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.8, "at": "shared"}
      ],
      "badge_en": {"label": "GROUP PEACE", "value": "SHARED GOAL", "color": "green", "at": "unites"},
      "badge_sk": {"label": "MIER", "value": "SPOLOČNÝ CIEĽ", "color": "green", "at": "unites"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen fifty four, Muzafer Sherif took twenty two boys to a summer camp.",
      "say_sk": "V roku 1954 vzal Muzafer Sherif 22 chlapcov na letný tábor.",
      "tts_sk": "V roku tisíc deväťsto päťdesiat štyri vzal muzafer šerif dvadsať dva chlapcov na letný tábor.",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Sherif"},
        {"who": "person", "x": 0.7, "size": 0.75, "count": 6, "color": "orange", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": false, "at": "boys"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1954", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1954", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "He split them into two separate teams who did not know each other existed.",
      "say_sk": "Rozdelil ich do dvoch oddelených skupín, ktoré o sebe spočiatku nevedeli.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.28, "size": 0.75, "count": 3, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "two"},
        {"who": "person", "x": 0.72, "size": 0.75, "count": 3, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "teams"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "BOYS", "value": "11 VS 11", "color": "yellow", "at": "split"},
      "badge_sk": {"label": "CHLAPCI", "value": "11 VS 11", "color": "yellow", "at": "split"},
      "cam": "still"
    },
    {
      "say_en": "Then researchers set up fiercely competitive games with prizes for only one side.",
      "say_sk": "Potom vedci pripravili tvrdé súťaže s odmenami len pre jedného víťaza.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.3, "size": 0.75, "count": 3, "color": "orange", "face": "angry", "do": "jump", "facing": 1, "sit": false, "glow": false, "at": "competitive"},
        {"who": "person", "x": 0.7, "size": 0.75, "count": 3, "color": "blue", "face": "angry", "do": "jump", "facing": -1, "sit": false, "glow": false, "at": "side"}
      ],
      "table": false,
      "props": [
        {"kind": "token", "x": 0.5, "y": 0.45, "size": 0.9, "at": "prizes"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Within days, the two groups burned flags, raided cabins, and refused to eat together.",
      "say_sk": "Do pár dní si skupiny pálili vlajky, prepadávali chatky a odmietali spolu jesť.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.3, "size": 0.75, "count": 3, "color": "orange", "face": "angry", "do": "throw", "facing": 1, "sit": false, "glow": false, "at": "groups"},
        {"who": "person", "x": 0.7, "size": 0.75, "count": 3, "color": "blue", "face": "angry", "do": "throw", "facing": -1, "sit": false, "glow": false, "at": "raided"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Simply putting them in the same room only sparked more shouting.",
      "say_sk": "Obyčajné stretnutia v jednej miestnosti vyvolali len ďalšie hádky.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.75, "count": 2, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "room"},
        {"who": "person", "x": 0.65, "size": 0.75, "count": 2, "color": "blue", "face": "angry", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "shouting"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.5, "y": 0.45, "size": 0.9, "at": "sparked", "text": "No way!", "color": "red"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "So scientists cut the camp's water supply and staged a broken food truck.",
      "say_sk": "Vedci preto v tábore odstavili vodu a zinscenovali pokazené auto s jedlom.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.5, "size": 0.75, "count": 4, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "camp"}
      ],
      "table": false,
      "props": [
        {"kind": "water", "x": 0.25, "y": 0.55, "size": 0.9, "at": "water", "gone_at": "cut"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Neither team could solve the crisis alone, so they worked side by side.",
      "say_sk": "Ani jeden tím krízu sám nevyriešil, a tak museli zabrať bok po boku.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 0.75, "count": 3, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "team"},
        {"who": "person", "x": 0.68, "size": 0.75, "count": 3, "color": "blue", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": true, "at": "worked"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "OUTCOME", "value": "FRIENDS", "color": "green", "at": "worked"},
      "badge_sk": {"label": "VÝSLEDOK", "value": "PRIATELIA", "color": "green", "at": "worked"},
      "cam": "pull"
    },
    {
      "say_en": "At home or at work, arguing over who is right only deepens the wall.",
      "say_sk": "Doma aj v práci hádky o to, kto má pravdu, len prehlbujú priepasť.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "arguing"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "angry", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "wall"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Team up on one shared goal, and rivals quickly become allies.",
      "say_sk": "Spojte sily pre jeden spoločný cieľ a zo súperov sa rýchlo stanú spojenci.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "Team"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "allies"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.52, "y": 0.45, "size": 0.8, "at": "goal"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to someone you love tackling big challenges with.",
      "say_sk": "Pošli toto niekomu, s kým rád prekonávaš veľké výzvy.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because we stop fighting each other the moment we fight for the same thing.",
      "say_sk": "Lebo prestaneme bojovať proti sebe vo chvíli, keď bojujeme za tú istú vec.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 2, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "same"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The 1954 Robbers Cave Experiment: How Enemies Become Friends",
  "yt_desc_en": "In 1954, Muzafer Sherif split 22 boys at summer camp into bitter rivals, then united them through shared emergencies. Here is the secret to ending conflict.",
  "ig_caption_sk": "V roku 1954 rozdelil Muzafer Sherif 22 chlapcov v tábore na nepriateľské skupiny. Spojila ich až spoločná kríza. Čo najlepšie spája ľudí podľa teba?",
  "ig_caption_en": "In 1954, Muzafer Sherif turned 22 boys at camp into bitter rivals—until shared emergencies forced them to cooperate. What unites people best?",
  "tt_caption_en": "How 22 rival kids became best friends in 1954. #psychology #robberscave #teamwork #history",
  "tt_caption_sk": "Ako sa z 22 znepriatelených detí stali najlepší kamaráti. #psychologia #timovapraca #historia #zaujimavosti",
  "pinned_en": "By the end of the camp, the two rival groups asked to ride home on the exact same bus together.",
  "pinned_sk": "Na konci tábora obe pôvodne nepriateľské skupiny požiadali, aby mohli ísť domov spoločne v jednom autobuse.",
  "hashtags_en": "#Shorts #psychology #robberscave #teamwork",
  "hashtags_sk": "#psychologia #zaujimavosti #spolupraca #historia"
}
```

=== STORY 16: The Benjamin Franklin Effect ===
SOURCES:
- Jon Jecker & David Landy (1969), "Liking a Person as a Function of Doing Him a Favor", Human Relations - https://journals.sagepub.com/doi/10.1177/001872676902200407
- Benjamin Franklin (1791), Autobiography of Benjamin Franklin (1736 Pennsylvania Assembly book story) - https://www.gutenberg.org/files/20203/20203-h/20203-h.htm
- Scientific American, "The Benjamin Franklin Effect" - https://www.scientificamerican.com/article/the-benjamin-franklin-effect/

CHECK:
- Historical year: 1736 (Pennsylvania General Assembly) - Franklin's Autobiography.
- Scientific test year: 1969 (Jon Jecker and David Landy) - Jecker & Landy 1969.
- Quote: "He that has once done you a kindness will be more ready to do you another, than he whom you yourself have obliged." - Benjamin Franklin, Autobiography (1791).

```json
{
  "topic_id": "ben_franklin_effect_1736",
  "title_en": "Why Asking For A Small Favor Makes People Like You More",
  "title_sk": "Prečo ťa ľudia budú mať radšej, keď ich poprosíš o malú láskavosť",
  "kicker_en": "THE BEN FRANKLIN EFFECT",
  "kicker_sk": "EFEKT BENJAMINA FRANKLINA",
  "cover_en": ["ASK FOR A FAVOR", "WIN OVER A RIVAL"],
  "cover_sk": ["POPROS O LÁSKAVOSŤ", "ZÍSKAJ SI SÚPERA"],
  "music": "warm",
  "beats": [
    {
      "say_en": "If someone dislikes you, do not do them a favor; ask them for one.",
      "say_sk": "Ak ťa niekto nemá rád, nerob mu láskavosť; popros o ňu ty jeho.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "ask"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "blue", "face": "angry", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "dislikes"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "PARADOX", "value": "ASK HELP", "color": "green", "at": "favor"},
      "badge_sk": {"label": "PARADOX", "value": "POPROS", "color": "green", "at": "favor"},
      "cam": "push"
    },
    {
      "say_en": "In seventeen thirty six, Benjamin Franklin had a bitter rival in Pennsylvania.",
      "say_sk": "V roku 1736 mal Benjamin Franklin v Pensylvánii zatrpknutého politického súpera.",
      "tts_sk": "V roku tisíc sedemsto tridsať šesť mal bendžamin frenklin v pensylvánii zatrpknutého politického súpera.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Franklin"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "angry", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "rival"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1736", "color": "white", "at": "seventeen"},
      "badge_sk": {"label": "ROK", "value": "1736", "color": "white", "at": "seventeen"},
      "cam": "still"
    },
    {
      "say_en": "Instead of flattering him, Franklin wrote a polite note asking to borrow a rare book.",
      "say_sk": "Namiesto lichôtok mu Franklin napísal zdvorilý list s prosbou o požičanie vzácnej knihy.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Franklin"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "worried", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "borrow"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.45, "y": 0.55, "size": 0.7, "at": "note", "to": [0.68, 0.55], "move_at": "wrote", "arc": 80}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Flattered that Franklin valued his library, the rival sent the book right away.",
      "say_sk": "Súpera potešilo, že si Franklin cení jeho knižnicu, a knihu mu hneď poslal.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "Franklin"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "rival"}
      ],
      "table": false,
      "props": [
        {"kind": "box", "x": 0.65, "y": 0.55, "size": 0.8, "at": "book", "to": [0.35, 0.55], "move_at": "sent", "arc": 100}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "When they next met, the man spoke warmly and they became lifelong friends.",
      "say_sk": "Keď sa nabudúce stretli, muž sa mu prihovoril priateľsky a zostali priateľmi navždy.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "friends"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "warmly"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.52, "y": 0.45, "size": 0.8, "at": "lifelong"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "In nineteen sixty nine, psychologists confirmed this effect in a lab study.",
      "say_sk": "V roku 1969 psychológovia tento jav potvrdili aj v laboratórnej štúdii.",
      "tts_sk": "V roku tisíc deväťsto šesťdesiat deväť psychológovia tento jav potvrdili aj v laboratórnej štúdii.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "psychologists"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "confirmed"}
      ],
      "table": true,
      "props": [
        {"kind": "coins", "x": 0.55, "y": 0.62, "size": 0.8, "at": "study"}
      ],
      "badge_en": {"label": "PROVEN", "value": "1969", "color": "green", "at": "nineteen"},
      "badge_sk": {"label": "POTVRDENÉ", "value": "1969", "color": "green", "at": "nineteen"},
      "cam": "push"
    },
    {
      "say_en": "Franklin wrote that people who do you a kindness grow ready to do another.",
      "say_sk": "Franklin napísal, že ten, kto ti raz pomôže, ti rád pomôže znova.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "quote", "x": 0.5, "y": 0.52, "size": 1.0, "at": "Franklin", "lines": ["He that has once done", "you a kindness will be", "more ready to do another."], "author": "B. Franklin, 1791"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Your brain justifies helping someone by deciding you must actually like them.",
      "say_sk": "Tvoj mozog si pomoc zdôvodní tým, že toho človeka máš vlastne rád.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "brain"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.9, "at": "justifies"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Next time a coworker feels distant, ask them for a quick piece of advice.",
      "say_sk": "Keď sa k tebe kolega nabudúce správa chladne, popros ho o krátku radu.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "ask"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "coworker"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.5, "y": 0.45, "size": 0.9, "at": "advice", "text": "Your tip?", "color": "green"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who always knows how to charm anyone.",
      "say_sk": "Pošli toto kamarátovi, ktorý si dokáže získať úplne každého.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because letting someone help you is one of the fastest ways to build trust.",
      "say_sk": "Lebo dovoliť niekomu, aby ti pomohol, je najrýchlejšia cesta k dôvere.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "trust"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Benjamin Franklin Effect: How Asking a Favor Wins People Over",
  "yt_desc_en": "In 1736, Benjamin Franklin turned a bitter political enemy into a lifelong friend simply by asking to borrow a book. Here is the psychology behind it.",
  "ig_caption_sk": "V roku 1736 urobil Benjamin Franklin z úhlavného nepriateľa priateľa tým, že ho poprosil o požičanie knihy. Skúsil si už tento trik?",
  "ig_caption_en": "In 1736, Benjamin Franklin turned a bitter rival into a lifelong friend simply by asking to borrow a book. Have you ever used this trick?",
  "tt_caption_en": "Want someone to like you? Ask them for a small favor. #psychology #benfranklin #socialskills #communication",
  "tt_caption_sk": "Chceš, aby ťa niekto mal radšej? Popros ho o malú láskavosť. #psychologia #komunikacia #vztahy #zaujimavosti",
  "pinned_en": "Psychologists call the underlying mechanism cognitive dissonance: our brains align our feelings with our helpful actions.",
  "pinned_sk": "Psychológovia tento mechanizmus nazývajú kognitívna disonancia – mozog prispôsobí naše pocity našim činom.",
  "hashtags_en": "#Shorts #psychology #benfranklin #socialskills",
  "hashtags_sk": "#psychologia #zaujimavosti #komunikacia #vztahy"
}
```

=== STORY 17: The Zeigarnik Effect ===
SOURCES:
- Bluma Zeigarnik (1927), "Über das Behalten von erledigten und unerledigten Handlungen", Psychologische Forschung - https://link.springer.com/article/10.1007/BF02409755
- Association for Psychological Science (APS), "The Zeigarnik Effect Explained" - https://www.psychologicalscience.org/observer/zeigarnik-effect
- Simply Psychology, "Zeigarnik Effect" - https://www.simplypsychology.org/zeigarnik-effect.html

CHECK:
- Year: 1927 - Zeigarnik 1927.
- Researcher: Bluma Zeigarnik (and Kurt Lewin) - Zeigarnik 1927.
- Observation: Waiters in a Vienna café remembered complex unpaid bills perfectly, yet forgot them right after payment - APS / Simply Psychology.
- Lab result: Participants remembered interrupted, unfinished tasks nearly twice as well (about 90 % better) as completed ones - Zeigarnik 1927 / Simply Psychology.

```json
{
  "topic_id": "zeigarnik_unfinished_tasks_1927",
  "title_en": "Why Your Brain Cannot Stop Thinking About Unfinished Tasks",
  "title_sk": "Prečo tvoj mozog nevie prestať myslieť na nedokončené úlohy",
  "kicker_en": "THE ZEIGARNIK EFFECT • 1927",
  "kicker_sk": "ZEIGARNIKOVEJ EFEKT • 1927",
  "cover_en": ["UNFINISHED TASKS", "STICK 2X LONGER"],
  "cover_sk": ["NEDOKONČENÉ ÚLOHY", "DRŽIA 2X DLHŠIE"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Your brain clings tightly to unfinished tasks and deletes completed ones fast.",
      "say_sk": "Tvoj mozog sa pevne drží nedokončených úloh a tie hotové okamžite maže.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "brain"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.68, "y": 0.52, "size": 0.9, "at": "unfinished"}
      ],
      "badge_en": {"label": "MEMORY", "value": "2X STRONGER", "color": "yellow", "at": "clings"},
      "badge_sk": {"label": "PAMÄŤ", "value": "2X SILNEJŠIA", "color": "yellow", "at": "clings"},
      "cam": "push"
    },
    {
      "say_en": "In the nineteen twenties, psychologist Bluma Zeigarnik sat in a busy cafe.",
      "say_sk": "V dvadsiatych rokoch sedela psychologička Bluma Zeigarniková v rušnej kaviarni.",
      "tts_sk": "V dvadsiatych rokoch sedela psychologička bluma cajgarniková v rušnej kaviarni.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "Zeigarnik"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "cafe"}
      ],
      "table": true,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1927", "color": "white", "at": "twenties"},
      "badge_sk": {"label": "ROK", "value": "1927", "color": "white", "at": "twenties"},
      "cam": "still"
    },
    {
      "say_en": "She noticed waiters remembered huge unpaid orders without writing anything down.",
      "say_sk": "Všimla si, že čašníci si pamätali obrovské nezaplatené účty bez zapisovania.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "waiters"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.9, "at": "remembered"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Yet the moment a table paid the bill, the waiter forgot every single item.",
      "say_sk": "No vo chvíli, keď hostia zaplatili, čašník okamžite zabudol každú položku.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "waiter"}
      ],
      "table": true,
      "props": [
        {"kind": "coins", "x": 0.55, "y": 0.62, "size": 0.9, "at": "paid", "gone_at": "forgot"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "In nineteen twenty seven, she tested this in the lab with simple puzzles.",
      "say_sk": "V roku 1927 to otestovala v laboratóriu na jednoduchých hlavolamoch.",
      "tts_sk": "V roku tisíc deväťsto dvadsať sedem to otestovala v laboratóriu na jednoduchých hlavolamoch.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "tested"}
      ],
      "table": true,
      "props": [
        {"kind": "box", "x": 0.55, "y": 0.62, "size": 0.8, "at": "puzzles"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "People interrupted halfway remembered tasks almost twice as well as finished ones.",
      "say_sk": "Ľudia prerušení v polovici si úlohy pamätali takmer dvakrát lepšie než tie hotové.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "twice", "values": [90, 47], "labels": ["Open", "Done"], "colors": ["yellow", "grey"]}
      ],
      "badge_en": {"label": "RECALL", "value": "2X BETTER", "color": "green", "at": "twice"},
      "badge_sk": {"label": "PAMÄŤ", "value": "2X LEPŠIA", "color": "green", "at": "twice"},
      "cam": "push"
    },
    {
      "say_en": "An open loop creates mental tension until your brain gets closure.",
      "say_sk": "Otvorená slučka vytvára v hlave napätie, kým ju mozog neuzavrie.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "shiver", "facing": 1, "sit": false, "glow": false, "at": "tension"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "That is why unreplied texts and half done projects keep you awake at night.",
      "say_sk": "Preto ťa nezodpovedané správy a rozrobené projekty držia v noci hore.",
      "tts_sk": "",
      "bg": "night",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "awake"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.65, "y": 0.55, "size": 0.8, "at": "texts", "text": "Draft"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Just starting a scary task for two minutes hooks your brain into finishing it.",
      "say_sk": "Stačí začať ťažkú úlohu na dve minúty a mozog ju bude chcieť dokončiť.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": true, "glow": true, "at": "starting"}
      ],
      "table": true,
      "props": [
        {"kind": "clock", "x": 0.65, "y": 0.48, "size": 0.8, "at": "minutes", "speed": 4}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Send this to the friend with fifty open browser tabs right now.",
      "say_sk": "Pošli toto kamarátovi, ktorý má práve teraz otvorených päťdesiat kariet v prehliadači.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because nothing drains your energy faster than unfinished business.",
      "say_sk": "Lebo nič nevyčerpáva energiu rýchlejšie než nedokončené veci.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "unfinished"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Zeigarnik Effect: Why Unfinished Tasks Haunt Your Brain",
  "yt_desc_en": "In 1927, Bluma Zeigarnik discovered that our brains remember interrupted tasks almost twice as well as completed ones. Here is how to use this to beat procrastination.",
  "ig_caption_sk": "V roku 1927 psychologička Bluma Zeigarniková zistila, že mozog si pamätá nedokončené úlohy takmer 2-krát silnejšie než hotové. Čo dnes konečne uzavrieš?",
  "ig_caption_en": "In 1927, Bluma Zeigarnik found our brains remember unfinished tasks nearly 2x stronger than finished ones. Start a task for 2 minutes to hook your brain.",
  "tt_caption_en": "Why you can't stop thinking about unfinished tasks (and how to use it). #psychology #zeigarnik #productivity #focus",
  "tt_caption_sk": "Prečo nevieš prestať myslieť na nedokončené úlohy. #psychologia #produktivita #mozog #zaujimavosti",
  "pinned_en": "TV shows use the Zeigarnik Effect every week with cliffhangers—leaving a story open forces your brain to keep thinking about it.",
  "pinned_sk": "Seriály využívajú tento efekt na konci každej epizódy – otvorený koniec prinúti tvoj mozog myslieť na dej až do ďalšieho dielu.",
  "hashtags_en": "#Shorts #psychology #zeigarnik #productivity",
  "hashtags_sk": "#psychologia #zaujimavosti #produktivita #fakty"
}
```

=== STORY 18: Elizabeth Loftus False Memory Car Crash Experiment ===
SOURCES:
- Elizabeth F. Loftus & John C. Palmer (1974), "Reconstruction of Automobile Destruction", Journal of Verbal Learning and Verbal Behavior - https://www.sciencedirect.com/science/article/abs/pii/S0022537174800113
- Simply Psychology, "Loftus and Palmer (1974): Car Crash Experiment" - https://www.simplypsychology.org/loftus-palmer.html
- Association for Psychological Science (APS), "Elizabeth Loftus: False Memories" - https://www.psychologicalscience.org/observer/elizabeth-loftus

CHECK:
- Year: 1974 - Loftus & Palmer 1974.
- Researchers: Elizabeth Loftus and John Palmer - Loftus & Palmer 1974.
- Setup: 45 participants watched films of car accidents and estimated speed based on the verb used: "smashed" vs. "contacted" - Loftus & Palmer 1974.
- Result: "Smashed" yielded an average speed estimate of 40.8 mph vs. 31.8 mph for "contacted"; a week later, 32 % of the "smashed" group falsely remembered seeing broken glass (vs. 14 % for "hit") when there was none - Loftus & Palmer 1974 / Simply Psychology.

```json
{
  "topic_id": "loftus_false_memory_1974",
  "title_en": "How One Single Word Can Plant A Fake Memory In Your Brain",
  "title_sk": "Ako jediné slovo dokáže do tvojho mozgu zasadiť falošnú spomienku",
  "kicker_en": "LOFTUS MEMORY STUDY • 1974",
  "kicker_sk": "ŠTÚDIA PAMÄTE • 1974",
  "cover_en": ["32 % SAW GLASS", "THAT NEVER EXISTED"],
  "cover_sk": ["32 % VIDELO SKLO", "KTORÉ TAM NEBOLO"],
  "music": "dark",
  "beats": [
    {
      "say_en": "Your memory does not play back video; it rewrites the past every time.",
      "say_sk": "Tvoja pamäť neprehráva video; pri každom spomínaní minulosť prepisuje.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "memory"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.9, "at": "rewrites"}
      ],
      "badge_en": {"label": "FALSE MEMORY", "value": "32 %", "color": "red", "at": "rewrites"},
      "badge_sk": {"label": "FALOŠNÁ PAMÄŤ", "value": "32 %", "color": "red", "at": "rewrites"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen seventy four, Elizabeth Loftus showed people videos of car crashes.",
      "say_sk": "V roku 1974 pustila Elizabeth Loftusová ľuďom videá dopravných nehôd.",
      "tts_sk": "V roku tisíc deväťsto sedemdesiat štyri pustila elizabet loftusová ľuďom videá dopravných nehôd.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Loftus"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 3, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "people"}
      ],
      "table": true,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1974", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1974", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Everyone saw the exact same clip, then answered one simple question.",
      "say_sk": "Všetci videli úplne rovnaký záznam a potom odpovedali na jednu otázku.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "Everyone"}
      ],
      "table": true,
      "props": [
        {"kind": "card", "x": 0.6, "y": 0.6, "size": 0.8, "at": "question"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "One group was asked how fast the cars were going when they contacted.",
      "say_sk": "Jednej skupiny sa spýtali, ako rýchlo autá išli, keď sa dotkli.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "group"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.65, "y": 0.48, "size": 0.9, "at": "contacted", "text": "32 mph", "color": "white"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Another group was asked the exact same question using the word smashed.",
      "say_sk": "Druhej skupiny sa spýtali to isté, no použili slovo rozmlátili.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "group"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.65, "y": 0.48, "size": 0.9, "at": "smashed", "text": "41 mph", "color": "red"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Just changing that one verb made people estimate much higher speeds.",
      "say_sk": "Obyčajná zmena jediného slovesa spôsobila, že ľudia odhadli oveľa vyššiu rýchlosť.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "speeds", "values": [41, 32], "labels": ["Smashed", "Touched"], "colors": ["red", "green"]}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "A week later, thirty two percent of the smashed group remembered broken glass.",
      "say_sk": "O týždeň neskôr si 32 % ľudí zo skupiny rozmlátili pamätalo rozbité sklo.",
      "tts_sk": "O týždeň neskôr si tridsať dva percent ľudí zo skupiny rozmlátili pamätalo rozbité sklo.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "remembered"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.68, "y": 0.5, "size": 1.1, "at": "thirty", "value": "32 %", "sub": "fake glass"}
      ],
      "badge_en": {"label": "FALSE RECALL", "value": "32 %", "color": "red", "at": "thirty"},
      "badge_sk": {"label": "FALOŠNÁ SPOMIENKA", "value": "32 %", "color": "red", "at": "thirty"},
      "cam": "push"
    },
    {
      "say_en": "There was zero broken glass anywhere in the original video.",
      "say_sk": "V pôvodnom videu pritom nebolo vôbec žiadne rozbité sklo.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "zero"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Every argument you replay in your head bends a little further from truth.",
      "say_sk": "Každá hádka, ktorú si v hlave prehrávaš dokola, sa trochu vzdiali od pravdy.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "argument"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "worried", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "truth"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Send this to the friend who swears they remember every detail perfectly.",
      "say_sk": "Pošli toto kamarátovi, ktorý prisahá, že si pamätá každý detail úplne presne.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because confidence in a memory never proves it actually happened.",
      "say_sk": "Lebo istota v spomienke ešte nikdy nedokázala, že sa to naozaj stalo.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "memory"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "How One Word Plants a Fake Memory (Elizabeth Loftus 1974)",
  "yt_desc_en": "In 1974, Elizabeth Loftus showed that changing a single word in a question caused 32% of witnesses to remember broken glass that never existed.",
  "ig_caption_sk": "V roku 1974 Elizabeth Loftusová ukázala, že zmena jediného slova v otázke spôsobila, že si 32 % ľudí vymyslelo rozbité sklo. Veríš vždy svojej pamäti?",
  "ig_caption_en": "In 1974, Elizabeth Loftus proved changing a single word made 32% of people remember broken glass that wasn't there. How reliable is your memory?",
  "tt_caption_en": "One single word planted a fake memory in 32% of people. #psychology #memory #loftus #brainfacts",
  "tt_caption_sk": "Jediné slovo vytvorilo falošnú spomienku u 32 % ľudí. #psychologia #pamat #mozog #zaujimavosti",
  "pinned_en": "Loftus's research revolutionized the legal system by showing how leading police questions can unintentionally distort eyewitness testimony.",
  "pinned_sk": "Výskum Elizabeth Loftusovej zmenil súdnictvo, pretože ukázal, ako nevhodne položené otázky dokážu skresliť svedecké výpovede.",
  "hashtags_en": "#Shorts #psychology #memory #brainfacts",
  "hashtags_sk": "#psychologia #zaujimavosti #pamat #fakty"
}
```

=== STORY 19: Dogs and Jealousy (Unequal Reward & Green-Eyed Monster) ===
SOURCES:
- Friederike Range et al. (2009), "The absence of reward induces inequity aversion in dogs", Proceedings of the National Academy of Sciences (PNAS) - https://www.pnas.org/doi/10.1073/pnas.0810957105
- Christine R. Harris & Caroline Prouvost (2014), "Jealousy in Dogs", PLOS ONE - https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0094597
- BBC News, "Dogs 'show signs of jealousy' in study" - https://www.bbc.com/news/science-environment-28425563

CHECK:
- Year: 2014 (Harris & Prouvost, UC San Diego) - PLOS ONE / BBC.
- Subjects: 36 dogs filmed in their homes while owners ignored them to pet a realistic stuffed dog that barked/whined vs. a novel object (book/bucket) - Harris & Prouvost 2014.
- Result: 78 % of dogs pushed or touched their owner when the owner petted the fake dog (vs. 42 % with the bucket and 22 % with the book), and 30 % tried to get between the owner and the fake dog - Harris & Prouvost 2014 / BBC.

```json
{
  "topic_id": "dogs_jealousy_study_2014",
  "title_en": "Dogs Really Do Get Jealous When You Pet Another Dog",
  "title_sk": "Psy naozaj žiarlia, keď hladkáš iného psa",
  "kicker_en": "2014 UC SAN DIEGO STUDY",
  "kicker_sk": "ŠTÚDIA Z ROKU 2014",
  "cover_en": ["78 % PUSHED OWNER", "WHEN PETTING A RIVAL"],
  "cover_sk": ["78 % ŠTUCHLO MAJITEĽA", "PRI HLADKANÍ SÚPERA"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Jealousy is not just a human emotion; dogs feel it just as sharply.",
      "say_sk": "Žiarlivosť nie je len ľudská emócia; psy ju prežívajú úplne rovnako ostro.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "dog", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "dogs"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "human"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "JEALOUSY", "value": "78 % DOGS", "color": "yellow", "at": "Jealousy"},
      "badge_sk": {"label": "ŽIARLIVOSŤ", "value": "78 % PSOV", "color": "yellow", "at": "Jealousy"},
      "cam": "push"
    },
    {
      "say_en": "In twenty fourteen, psychologists tested thirty six dogs inside their own homes.",
      "say_sk": "V roku 2014 otestovali psychológovia 36 psov priamo v ich domovoch.",
      "tts_sk": "V roku dvetisíc štrnásť otestovali psychológovia tridsať šesť psov priamo v ich domovoch.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "psychologists"},
        {"who": "dog", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "dogs"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "2014", "color": "white", "at": "twenty"},
      "badge_sk": {"label": "ROK", "value": "2014", "color": "white", "at": "twenty"},
      "cam": "still"
    },
    {
      "say_en": "Each owner ignored their pet while lovingly petting a realistic stuffed dog.",
      "say_sk": "Majitelia ignorovali svojho psa a s láskou hladkali realistického plyšového psa.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "dog", "x": 0.25, "size": 1.0, "count": 1, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "ignored"},
        {"who": "person", "x": 0.65, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": 1, "sit": true, "glow": false, "at": "owner"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.75, "y": 0.45, "size": 0.8, "at": "lovingly"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Next, owners gave the exact same attention to a plastic bucket or a book.",
      "say_sk": "Potom venovali majitelia rovnakú pozornosť plastovému vedru alebo knihe.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "dog", "x": 0.25, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "attention"},
        {"who": "person", "x": 0.65, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "owners"}
      ],
      "table": false,
      "props": [
        {"kind": "box", "x": 0.78, "y": 0.62, "size": 0.8, "at": "book"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "When owners petted the rival dog, seventy eight percent nudged or pushed them.",
      "say_sk": "Keď hladkali cudzieho psa, až 78 % psov do majiteľa štuchlo alebo ho odstrčilo.",
      "tts_sk": "Keď hladkali cudzieho psa, až sedemdesiat osem percent psov do majiteľa štuchlo alebo ho odstrčilo.",
      "bg": "room",
      "cast": [
        {"who": "dog", "x": 0.45, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "pushed"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "blue", "face": "worried", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "owners"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "FAKE DOG", "value": "78 %", "color": "red", "at": "seventy"},
      "badge_sk": {"label": "CUDZÍ PES", "value": "78 %", "color": "red", "at": "seventy"},
      "cam": "push"
    },
    {
      "say_en": "Only twenty two percent bothered interrupting when the owner read a book.",
      "say_sk": "Iba 22 % psov zasiahlo, keď si majiteľ len čítal knihu.",
      "tts_sk": "Iba dvadsať dva percent psov zasiahlo, keď si majiteľ len čítal knihu.",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "twenty", "values": [78, 22], "labels": ["Rival Dog", "Book"], "colors": ["red", "green"]}
      ],
      "badge_en": {"label": "WITH BOOK", "value": "22 %", "color": "green", "at": "twenty"},
      "badge_sk": {"label": "PRI KNIHE", "value": "22 %", "color": "green", "at": "twenty"},
      "cam": "still"
    },
    {
      "say_en": "Nearly a third even wedged their bodies right between the owner and the fake dog.",
      "say_sk": "Takmer tretina sa dokonca natlačila priamo medzi majiteľa a falošného psa.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "dog", "x": 0.52, "size": 1.05, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "wedged"},
        {"who": "person", "x": 0.75, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "owner"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Jealousy evolved to protect precious social bonds from being stolen.",
      "say_sk": "Žiarlivosť sa vyvinula na ochranu vzácnych vzťahov pred ich stratou.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "dog", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "bonds"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.9, "at": "protect"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "When someone you love acts jealous, they are often just afraid of losing you.",
      "say_sk": "Keď niekto blízky žiarli, často sa len bojí, že o teba príde.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "jealous"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "pink", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "love"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.52, "y": 0.45, "size": 0.8, "at": "losing"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Send this to the friend whose dog gets jealous of everyone.",
      "say_sk": "Pošli toto kamarátovi, ktorého pes žiarli na každého v okolí.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because loyalty always wants to know its place is still safe.",
      "say_sk": "Lebo vernosť chce mať vždy istotu, že jej miesto je stále bezpečné.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "dog", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "loyalty"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Do Dogs Get Jealous? The 2014 Stuffed Dog Experiment",
  "yt_desc_en": "In 2014, researchers at UC San Diego showed that 78% of dogs pushed their owner when the owner petted a fake rival dog, proving jealousy is deeply rooted in social animals.",
  "ig_caption_sk": "V roku 2014 vedci zistili, že 78 % psov odstrčilo majiteľa, keď hladkal plyšového psa, no pri knihe to urobilo len 22 %. Žiarli aj tvoj pes?",
  "ig_caption_en": "In 2014, researchers found 78% of dogs pushed their owner when they petted a fake dog, vs. 22% with a book. Does your dog get jealous?",
  "tt_caption_en": "78% of dogs got visibly jealous when owners petted a fake dog. #dogs #psychology #animals #jealousy",
  "tt_caption_sk": "78 % psov začalo žiarliť, keď majiteľ hladkal plyšového psa. #psy #psychologia #zvierata #zaujimavosti",
  "pinned_en": "Even after the test ended, 86% of the dogs sniffed the fake dog's rear end, showing they treated it as a real social rival.",
  "pinned_sk": "Aj po skončení testu 86 % psov oňuchalo zadnú časť plyšového psa, čo dokazuje, že ho brali ako skutočného rivala.",
  "hashtags_en": "#Shorts #dogs #psychology #animals",
  "hashtags_sk": "#psychologia #zaujimavosti #psy #zvierata"
}
```

=== STORY 20: The Dunning-Kruger Effect ===
SOURCES:
- Justin Kruger & David Dunning (1999), "Unskilled and Unaware of It: How Difficulties in Recognizing One's Own Incompetence Lead to Inflated Self-Assessments", Journal of Personality and Social Psychology - https://psycnet.apa.org/record/1999-15054-002
- Cornell University News, "Why losers have delusions of grandeur" - https://news.cornell.edu/stories/2000/01/why-losers-have-delusions-grandeur
- Britannica, "Dunning-Kruger effect" - https://www.britannica.com/science/Dunning-Kruger-effect

CHECK:
- Year: 1999 - Kruger & Dunning 1999.
- Researchers: Justin Kruger and David Dunning (Cornell University) - Kruger & Dunning 1999.
- Result: Participants who scored in the bottom 12 % (bottom quartile) estimated their performance was above average—in the 62nd percentile - Kruger & Dunning 1999 / Cornell News.

```json
{
  "topic_id": "dunning_kruger_effect_1999",
  "title_en": "Why The Least Skilled People Often Feel The Most Confident",
  "title_sk": "Prečo sa najmenej schopní ľudia často cítia najsebavedomejšie",
  "kicker_en": "DUNNING-KRUGER EFFECT • 1999",
  "kicker_sk": "DUNNING-KRUGEROV EFEKT • 1999",
  "cover_en": ["BOTTOM 12 % SCORE", "THOUGHT THEY WERE TOP 40 %"],
  "cover_sk": ["NAJHORŠÍCH 12 %", "MYLNE VERILO, ŽE SÚ TOP"],
  "music": "warm",
  "beats": [
    {
      "say_en": "The less someone knows about a skill, the more confident they often sound.",
      "say_sk": "Čím menej niekto o danej veci vie, tým sebavedomejšie o nej často hovorí.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "confident"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.68, "y": 0.45, "size": 0.9, "at": "sound", "text": "I'm #1!", "color": "yellow"}
      ],
      "badge_en": {"label": "ILLUSION", "value": "62ND %ILE", "color": "yellow", "at": "confident"},
      "badge_sk": {"label": "ILÚZIA", "value": "NADPRIEMER", "color": "yellow", "at": "confident"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen ninety nine, David Dunning and Justin Kruger tested college students.",
      "say_sk": "V roku 1999 otestovali David Dunning a Justin Kruger vysokoškolských študentov.",
      "tts_sk": "V roku tisíc deväťsto deväťdesiat deväť otestovali dejvid daning a džastin krúger vysokoškolských študentov.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Dunning"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 3, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "students"}
      ],
      "table": true,
      "props": [
        {"kind": "card", "x": 0.55, "y": 0.62, "size": 0.7, "at": "tested"}
      ],
      "badge_en": {"label": "YEAR", "value": "1999", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1999", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "They graded tests on logic, grammar, and humor, then asked for self ratings.",
      "say_sk": "Oznámkovali testy z logiky, gramatiky a humoru a pýtali sa na sebahodnotenie.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": true, "glow": false, "at": "ratings"}
      ],
      "table": true,
      "props": [
        {"kind": "card", "x": 0.55, "y": 0.62, "size": 0.8, "at": "tests"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Students who scored in the bottom twelve percent thought they beat most peers.",
      "say_sk": "Študenti, ktorí skončili v najhorších 12 %, si mysleli, že porazili väčšinu.",
      "tts_sk": "Študenti, ktorí skončili v najhorších dvanástich percentách, si mysleli, že porazili väčšinu.",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "twelve", "values": [62, 12], "labels": ["Guessed", "Actual"], "colors": ["yellow", "red"]}
      ],
      "badge_en": {"label": "ACTUAL SCORE", "value": "BOTTOM 12 %", "color": "red", "at": "twelve"},
      "badge_sk": {"label": "SKUTOČNOSŤ", "value": "SPODNÝCH 12 %", "color": "red", "at": "twelve"},
      "cam": "push"
    },
    {
      "say_en": "Meanwhile, top performers actually underestimated how well they did.",
      "say_sk": "Naopak, najlepší študenti svoj skutočný výkon skôr podcenili.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "blue", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "top"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.65, "y": 0.48, "size": 0.9, "at": "underestimated"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "The exact same knowledge needed to succeed is needed to spot your mistakes.",
      "say_sk": "Presne tie isté vedomosti, ktoré treba na úspech, potrebuješ aj na odhalenie chýb.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "mistakes"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.9, "at": "knowledge"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "When you begin learning anything new, false confidence peaks early.",
      "say_sk": "Keď sa začneš učiť niečo nové, falošné sebavedomie vyletí hore hneď na začiatku.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": false, "at": "confidence"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Feeling unsure as you grow is not failure; it is proof you finally see clearly.",
      "say_sk": "Pochybnosti pri učení nie sú zlyhaním; sú dôkazom, že konečne vidíš realitu.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "clearly"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who always doubts themselves despite being brilliant.",
      "say_sk": "Pošli toto kamarátovi, ktorý o sebe stále pochybuje, hoci je skvelý.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because true wisdom starts the moment you realize how much you do not know.",
      "say_sk": "Lebo skutočná múdrosť začína vo chvíli, keď zistíš, koľko toho ešte nevieš.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "wisdom"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Dunning-Kruger Effect: Why Beginners Feel Like Experts",
  "yt_desc_en": "In 1999, David Dunning and Justin Kruger found that people scoring in the bottom 12% estimated they were in the 62nd percentile. Here is why self-doubt means you are improving.",
  "ig_caption_sk": "V roku 1999 vedci zistili, že ľudia v najhorších 12 % si mysleli, že sú nadpriemerní. Ak o sebe pochybuješ, je to znak, že sa zlepšuješ. Máš to tak?",
  "ig_caption_en": "In 1999, Dunning and Kruger found people in the bottom 12% thought they outperformed 62% of peers. Self-doubt is actually a sign of real growth.",
  "tt_caption_en": "Why the least skilled people feel the most confident. #psychology #dunningkruger #mindset #growth",
  "tt_caption_sk": "Prečo najmenej skúsení ľudia pôsobia najsebavedomejšie. #psychologia #sebarozvoj #mozog #zaujimavosti",
  "pinned_en": "When Dunning and Kruger trained the lowest-scoring students in logic, their test scores went up—and their self-ratings actually went down as they realized what they had missed.",
  "pinned_sk": "Keď vedci najslabších študentov doučili logiku, ich výsledky stúpli, no ich vlastné hodnotenie kleslo – konečne totiž videli svoje chyby.",
  "hashtags_en": "#Shorts #psychology #dunningkruger #mindset",
  "hashtags_sk": "#psychologia #zaujimavosti #sebarozvoj #fakty"
}
```

=== STORY 21: The 1914 Christmas Truce ===
SOURCES:
- Imperial War Museums (IWM), "The Real Story of the Christmas Truce" - https://www.iwm.org.uk/history/the-real-story-of-the-christmas-truce
- Smithsonian Magazine, "The Story of the WWI Christmas Truce" - https://www.smithsonianmag.com/history/the-story-of-the-wwi-christmas-truce-11972213/
- BBC History, "Christmas Truce of 1914" - https://www.bbc.co.uk/history/events/christmas_truce

CHECK:
- Date: December 24–25, 1914 (Western Front, World War I) - IWM / BBC.
- Number of troops involved: Roughly 100,000 British and German soldiers along the Western Front - Smithsonian / IWM.
- Events: Sang Christmas carols ("Silent Night" / "Stille Nacht"), emerged into No Man's Land, exchanged cigarettes/buttons/food, played informal football matches - IWM / Smithsonian.

```json
{
  "topic_id": "christmas_truce_1914",
  "title_en": "The Night 100,000 Enemy Soldiers Stopped Fighting To Play Football",
  "title_sk": "Noc, keď 100 000 nepriateľských vojakov prestalo bojovať a hralo futbal",
  "kicker_en": "TRUE WWI STORY • DEC 1914",
  "kicker_sk": "SKUTOČNÝ PRÍBEH • VIANOCE 1914",
  "cover_en": ["100,000 ENEMIES", "CALLED A TRUCE"],
  "cover_sk": ["100 000 NEPRIATEĽOV", "ZASTAVILO VOJNU"],
  "music": "warm",
  "beats": [
    {
      "say_en": "On Christmas Eve, one hundred thousand enemy soldiers simply stopped fighting.",
      "say_sk": "Na Štedrý večer 100 000 nepriateľských vojakov jednoducho prestalo bojovať.",
      "tts_sk": "Na Štedrý večer sto tisíc nepriateľských vojakov jednoducho prestalo bojovať.",
      "bg": "night",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 3, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "soldiers"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 3, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": true, "at": "stopped"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "TRUCE", "value": "100,000 MEN", "color": "green", "at": "hundred"},
      "badge_sk": {"label": "PRÍMERIE", "value": "100 000 MUŽOV", "color": "green", "at": "hundred"},
      "cam": "push"
    },
    {
      "say_en": "In December nineteen fourteen, British and German troops sat freezing in muddy trenches.",
      "say_sk": "V decembri 1914 mrzli britskí a nemeckí vojaci v zablatených zákopoch.",
      "tts_sk": "V decembri tisíc deväťsto štrnásť mrzli britskí a nemeckí vojaci v zablatených zákopoch.",
      "bg": "night",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 2, "color": "orange", "face": "sad", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "British"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 2, "color": "blue", "face": "sad", "do": "shiver", "facing": -1, "sit": true, "glow": false, "at": "German"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1914", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1914", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Suddenly, German soldiers placed lit candles along their trench walls and sang carols.",
      "say_sk": "Zrazu nemeckí vojaci rozsvietili na okraji zákopov sviečky a začali spievať koledy.",
      "tts_sk": "",
      "bg": "night",
      "cast": [
        {"who": "person", "x": 0.65, "size": 1.0, "count": 3, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "sang"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.55, "y": 0.55, "size": 0.9, "at": "candles"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Across the frozen mud, British soldiers recognized the tune and sang right back.",
      "say_sk": "Na druhej strane zamrznutého blata Briti spoznali melódiu a pridali sa.",
      "tts_sk": "",
      "bg": "night",
      "cast": [
        {"who": "person", "x": 0.32, "size": 1.0, "count": 3, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "British"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 3, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "sang"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "One by one, unarmed men climbed out and met in the middle.",
      "say_sk": "Jeden po druhom vyliezli neozbrojení muži von a stretli sa uprostred.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.38, "size": 1.0, "count": 2, "color": "orange", "face": "happy", "do": "run", "facing": 1, "sit": false, "glow": false, "at": "climbed"},
        {"who": "person", "x": 0.62, "size": 1.0, "count": 2, "color": "blue", "face": "happy", "do": "run", "facing": -1, "sit": false, "glow": false, "at": "middle"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "They shook hands, shared food, showed family photos, and played football together.",
      "say_sk": "Podali si ruky, delili sa o jedlo, ukazovali fotky rodín a hrali spolu futbal.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.32, "size": 1.0, "count": 2, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "played"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 2, "color": "blue", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": true, "at": "together"}
      ],
      "table": false,
      "props": [
        {"kind": "token", "x": 0.4, "y": 0.65, "size": 0.8, "at": "football", "to": [0.6, 0.65], "move_at": "football", "arc": 90}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Generals were furious and issued strict orders forbidding any future truces.",
      "say_sk": "Generáli zúrili a vydali prísne rozkazy zakazujúce akékoľvek ďalšie prímerie.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.1, "count": 1, "color": "white", "face": "angry", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Generals"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.5, "y": 0.45, "size": 0.9, "at": "orders", "text": "No truce!", "color": "red"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "For one brief night, ordinary people remembered they were never real enemies.",
      "say_sk": "Na jednu krátku noc si obyčajní ľudia spomenuli, že nikdy neboli skutoční nepriatelia.",
      "tts_sk": "",
      "bg": "night",
      "cast": [
        {"who": "person", "x": 0.38, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "ordinary"},
        {"who": "person", "x": 0.62, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": true, "at": "people"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.9, "at": "remembered"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Online algorithms profit by making you hate strangers you have never met.",
      "say_sk": "Internetové algoritmy zarábajú na tom, že ťa nútia nenávidieť cudzích ľudí.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "hate"}
      ],
      "table": true,
      "props": [
        {"kind": "phone", "x": 0.55, "y": 0.62, "size": 0.9, "at": "algorithms", "text": "Outrage"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Sit across from almost anyone in real life, and the anger melts away.",
      "say_sk": "Sadni si oproti takmer komukoľvek v reálnom živote a hnev sa rozplynie.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": true, "glow": true, "at": "Sit"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": true, "glow": false, "at": "anyone"}
      ],
      "table": true,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Send this to someone who always chooses peace over drama.",
      "say_sk": "Pošli toto niekomu, kto si vždy vyberie pokoj namiesto zbytočnej drámy.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because our shared humanity is always stronger than whatever divides us.",
      "say_sk": "Lebo naša spoločná ľudskosť je vždy silnejšia než čokoľvek, čo nás rozdeľuje.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 2, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "humanity"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The 1914 Christmas Truce: When 100,000 Enemy Soldiers Stopped Fighting",
  "yt_desc_en": "On Christmas Eve 1914, roughly 100,000 British and German soldiers climbed out of their trenches to sing carols, share food, and play football in No Man's Land.",
  "ig_caption_sk": "Na Štedrý večer v roku 1914 vyliezlo 100 000 britských a nemeckých vojakov zo zákopov, aby si zaspievali koledy a zahrali futbal. Čo spája ľudí podľa teba?",
  "ig_caption_en": "On Christmas Eve 1914, 100,000 enemy soldiers climbed out of the trenches to share food and play football. Humanity is stronger than division.",
  "tt_caption_en": "100,000 enemy soldiers called a truce on Christmas Eve 1914. #history #ww1 #christmastruce #humanity",
  "tt_caption_sk": "100 000 nepriateľských vojakov zastavilo vojnu na Štedrý večer 1914. #historia #pribeh #ludskost #zaujimavosti",
  "pinned_en": "Some soldiers even gave each other haircuts in No Man's Land and buried their fallen comrades side by side during the truce.",
  "pinned_sk": "Niektorí vojaci sa počas prímeria v území nikoho dokonca navzájom ostrihali a spoločne pochovali padlých kamarátov.",
  "hashtags_en": "#Shorts #history #ww1 #humanity",
  "hashtags_sk": "#historia #zaujimavosti #pribeh #ludskost"
}
```

=== STORY 22: The Hawthorne Effect (Being Watched Changes Behavior) ===
SOURCES:
- Elton Mayo & Fritz Roethlisberger (1933/1939), Hawthorne Works Studies at Western Electric - https://www.library.hbs.edu/hc/hawthorne/
- Britannica, "Hawthorne research" - https://www.britannica.com/event/Hawthorne-research
- Simply Psychology, "Hawthorne Effect" - https://www.simplypsychology.org/hawthorne-effect.html

CHECK:
- Years: 1924–1932 (Western Electric's Hawthorne Works near Chicago) - Harvard Business School / Britannica.
- Finding: Worker productivity rose whether factory lighting was turned brighter or dimmer, because workers knew researchers were observing and caring about them - Britannica / Simply Psychology.

```json
{
  "topic_id": "hawthorne_effect_1924",
  "title_en": "Why People Work Better The Moment Someone Pays Attention",
  "title_sk": "Prečo ľudia pracujú lepšie vo chvíli, keď im niekto venuje pozornosť",
  "kicker_en": "THE HAWTHORNE EFFECT",
  "kicker_sk": "HAWTHORNSKÝ EFEKT",
  "cover_en": ["DIMMED THE LIGHTS", "OUTPUT STILL WENT UP"],
  "cover_sk": ["STLMIILI SVETLÁ", "VÝKON AJ TAK STÚPOL"],
  "music": "warm",
  "beats": [
    {
      "say_en": "People perform better simply because they know someone is paying attention.",
      "say_sk": "Ľudia podávajú lepší výkon už len preto, že vedia, že si ich niekto všíma.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 2, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": true, "glow": true, "at": "perform"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "attention"}
      ],
      "table": true,
      "props": [],
      "badge_en": {"label": "OBSERVED", "value": "OUTPUT UP", "color": "green", "at": "perform"},
      "badge_sk": {"label": "POZORNOSŤ", "value": "VÝKON HORE", "color": "green", "at": "perform"},
      "cam": "push"
    },
    {
      "say_en": "In the nineteen twenties, researchers studied factory workers near Chicago.",
      "say_sk": "V dvadsiatych rokoch skúmali vedci robotníkov v továrni pri Chicagu.",
      "tts_sk": "V dvadsiatych rokoch skúmali vedci robotníkov v továrni pri šikágu.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "researchers"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 3, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "workers"}
      ],
      "table": true,
      "props": [],
      "badge_en": {"label": "DECADE", "value": "1920S", "color": "white", "at": "twenties"},
      "badge_sk": {"label": "OBDOBIE", "value": "1920", "color": "white", "at": "twenties"},
      "cam": "still"
    },
    {
      "say_en": "They wanted to test if brighter lights made employees assemble parts faster.",
      "say_sk": "Chceli zistiť, či jasnejšie svetlo prinúti zamestnancov skladať súčiastky rýchlejšie.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 2, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": true, "glow": true, "at": "employees"}
      ],
      "table": true,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 1.1, "at": "lights"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "When scientists turned the lights way up, productivity immediately climbed.",
      "say_sk": "Keď vedci pridali svetlo naplno, produktivita okamžite stúpla.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 2, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": true, "glow": true, "at": "climbed"}
      ],
      "table": true,
      "props": [
        {"kind": "bulb", "x": 0.35, "y": 0.45, "size": 1.1, "at": "lights"},
        {"kind": "bars", "x": 0.72, "y": 0.55, "size": 0.9, "at": "productivity", "values": [70, 95], "labels": ["Before", "Bright"], "colors": ["grey", "green"]}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Then they dimmed the lights down to near moonlight, expecting output to crash.",
      "say_sk": "Potom svetlá stlmili takmer na úroveň mesačného svitu a čakali pokles.",
      "tts_sk": "",
      "bg": "night",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 2, "color": "orange", "face": "neutral", "do": "nod", "facing": 1, "sit": true, "glow": false, "at": "dimmed"}
      ],
      "table": true,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.6, "at": "lights"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Shockingly, productivity went up again every single time they changed anything.",
      "say_sk": "Prekvapivo však výkon stúpol znova pri každej jednej zmene, ktorú urobili.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "white", "face": "scared", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Shockingly"}
      ],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.68, "y": 0.55, "size": 1.0, "at": "up", "values": [70, 98], "labels": ["Start", "Dim"], "colors": ["grey", "green"]}
      ],
      "badge_en": {"label": "SURPRISE", "value": "STILL UP", "color": "green", "at": "up"},
      "badge_sk": {"label": "PREKVAPENIE", "value": "STÁLE HORE", "color": "green", "at": "up"},
      "cam": "push"
    },
    {
      "say_en": "It was not the bulbs; workers felt valued because researchers asked their opinions.",
      "say_sk": "Nebolo to žiarovkami; ľudia sa cítili dôležití, lebo sa ich vedci pýtali na názor.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "researchers"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "valued"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.5, "y": 0.45, "size": 0.8, "at": "valued"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Most people do not slack off because they are lazy; they feel invisible.",
      "say_sk": "Väčšina ľudí nepoľaví preto, že sú leniví, ale preto, že sa cítia neviditeľní.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "sad", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "invisible"}
      ],
      "table": true,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Notice someone's effort today, and watch their energy transform overnight.",
      "say_sk": "Všimni si dnes niečiu snahu a sleduj, ako sa jeho energia zo dňa na deň zmení.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Notice"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "jump", "facing": -1, "sit": false, "glow": true, "at": "energy"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to a teammate or partner whose hard work you truly appreciate.",
      "say_sk": "Pošli toto kolegovi alebo partnerovi, ktorého tvrdú prácu si naozaj vážiš.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "teammate"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because being genuinely seen is the strongest motivation on earth.",
      "say_sk": "Lebo úprimný záujem druhých je tá najsilnejšia motivácia na svete.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "seen"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Hawthorne Effect: Why Being Noticed Boosts Performance",
  "yt_desc_en": "In the 1920s, researchers at Hawthorne Works found that factory output rose whether lights got brighter or dimmer—because workers felt seen and valued.",
  "ig_caption_sk": "V 20. rokoch vedci zistili, že výkon v továrni stúpol, či svetlá pridali alebo stlmili – ľudia totiž cítili záujem. Koho dnes pochváliš za dobrú prácu?",
  "ig_caption_en": "In the 1920s, researchers found factory output rose whether lights got brighter or dimmer—because workers felt noticed. Who deserves credit today?",
  "tt_caption_en": "They dimmed the lights and productivity STILL went up. Here's why. #psychology #hawthorneeffect #leadership #work",
  "tt_caption_sk": "Stlmili svetlá v továrni a výkon AJ TAK stúpol. Tu je dôvod. #psychologia #praca #motivacia #zaujimavosti",
  "pinned_en": "The Hawthorne studies also discovered that informal peer pressure among coworkers often shapes productivity more than management rules.",
  "pinned_sk": "Hawthornské štúdie tiež odhalili, že vzťahy medzi kolegami ovplyvňujú výkon viac než samotné nariadenia vedenia.",
  "hashtags_en": "#Shorts #psychology #leadership #work",
  "hashtags_sk": "#psychologia #zaujimavosti #praca #motivacia"
}
```

=== STORY 23: Clever Hans - The Horse That Read Micro-Expressions ===
SOURCES:
- Oskar Pfungst (1911), "Clever Hans (The Horse of Mr. Von Osten)", Henry Holt and Company - https://www.gutenberg.org/ebooks/33936
- Britannica, "Clever Hans" - https://www.britannica.com/topic/Clever-Hans
- Smithsonian Magazine, "Clever Hans, the Math-Whiz Horse" - https://www.smithsonianmag.com/history/clever-hans-the-math-whiz-horse-180976015/

CHECK:
- Year: 1907 (investigation published in German by Oskar Pfungst; English 1911) - Britannica / Pfungst.
- Horse & Trainer: Clever Hans, trained by Wilhelm von Osten in Berlin - Britannica.
- Investigator: Psychologist Oskar Pfungst - Britannica / Smithsonian.
- Finding: Hans answered correctly 89 % of the time when the questioner knew the answer and was visible, dropping to 6 % (or near zero) when the questioner did not know the answer or wore blinders - Pfungst / Britannica.

```json
{
  "topic_id": "clever_hans_microcues_1907",
  "title_en": "The Horse That Fooled Scientists Without Knowing Any Math",
  "title_sk": "Kôň, ktorý oklamal vedcov bez toho, aby vedel počítať",
  "kicker_en": "THE CLEVER HANS MYSTERY • 1907",
  "kicker_sk": "ZÁHADA MÚDREHO HANSA • 1907",
  "cover_en": ["89 % RIGHT WHEN SEEN", "6 % WHEN BLINDFOLDED"],
  "cover_sk": ["89 % SPRÁVNE S POHĽADOM", "6 % BEZ NÁPOVEDY"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Your body gives away secret answers even when your mouth stays shut.",
      "say_sk": "Tvoje telo prezradí tajné odpovede aj vtedy, keď tvoje ústa mlčia.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "body"},
        {"who": "dog", "x": 0.7, "size": 1.1, "count": 1, "color": "brown", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "answers"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "BODY CUES", "value": "89 % HIT", "color": "yellow", "at": "secret"},
      "badge_sk": {"label": "REČ TELA", "value": "89 % ÚSPECH", "color": "yellow", "at": "secret"},
      "cam": "push"
    },
    {
      "say_en": "In early nineteen hundreds Berlin, a horse named Clever Hans amazed crowds.",
      "say_sk": "Na začiatku 20. storočia udivoval v Berlíne davy kôň menom Múdry Hans.",
      "tts_sk": "Na začiatku dvadsiateho storočia udivoval v berline davy kôň menom múdry hans.",
      "bg": "room",
      "cast": [
        {"who": "dog", "x": 0.35, "size": 1.1, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "horse"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 4, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "crowds"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1907", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1907", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "People asked math problems, and Hans tapped the exact answer with his hoof.",
      "say_sk": "Ľudia mu dávali príklady z matematiky a Hans presný výsledok vyťukal kopytom.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "People"},
        {"who": "dog", "x": 0.68, "size": 1.1, "count": 1, "color": "orange", "face": "happy", "do": "peck", "facing": -1, "sit": false, "glow": false, "at": "tapped"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.45, "y": 0.45, "size": 0.9, "at": "math", "text": "3 + 4 = ?", "color": "white"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Even when his trainer stepped away, Hans still got eighty nine percent right.",
      "say_sk": "Aj keď jeho tréner odišiel nabok, Hans mal stále 89 % odpovedí správnych.",
      "tts_sk": "Aj keď jeho tréner odišiel nabok, hans mal stále osemdesiat deväť percent odpovedí správnych.",
      "bg": "lab",
      "cast": [
        {"who": "dog", "x": 0.4, "size": 1.1, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "Hans"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.72, "y": 0.5, "size": 1.0, "at": "eighty", "value": "89 %", "sub": "correct"}
      ],
      "badge_en": {"label": "ACCURACY", "value": "89 %", "color": "green", "at": "eighty"},
      "badge_sk": {"label": "ÚSPEŠNOSŤ", "value": "89 %", "color": "green", "at": "eighty"},
      "cam": "push"
    },
    {
      "say_en": "Then psychologist Oskar Pfungst tested Hans when questioners did not know the answer.",
      "say_sk": "Potom psychológ Oskar Pfungst otestoval Hansa tak, že pýtajúci sa odpoveď nepoznal.",
      "tts_sk": "Potom psychológ oskar pfungst otestoval hansa tak, že pýtajúci sa odpoveď nepoznal.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Oskar"},
        {"who": "dog", "x": 0.7, "size": 1.1, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "Hans"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.35, "y": 0.55, "size": 0.7, "at": "answer"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Immediately, the horse's accuracy crashed down to just six percent.",
      "say_sk": "Úspešnosť koňa okamžite klesla na obyčajných 6 %.",
      "tts_sk": "Úspešnosť koňa okamžite klesla na obyčajných šesť percent.",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "six", "values": [89, 6], "labels": ["Visible", "Hidden"], "colors": ["green", "red"]}
      ],
      "badge_en": {"label": "BLIND TEST", "value": "6 %", "color": "red", "at": "six"},
      "badge_sk": {"label": "SLEPÝ TEST", "value": "6 %", "color": "red", "at": "six"},
      "cam": "push"
    },
    {
      "say_en": "Hans could not count; he watched tiny posture shifts when people expected him to stop.",
      "say_sk": "Hans nevedel počítať; sledoval nepatrné napätie tela ľudí, keď čakali, že prestane.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "dog", "x": 0.35, "size": 1.1, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "watched"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "white", "face": "worried", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "shifts"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Just like Hans, people around you read your posture, tone, and sighs.",
      "say_sk": "Presne ako Hans, aj ľudia okolo teba čítajú tvoj postoj, tón hlasu a povzdychy.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "your"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "blue", "face": "worried", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "people"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "You never have to say you are stressed or annoyed for everyone to feel it.",
      "say_sk": "Nemusíš ani povedať, že si v strese alebo nahnevaný, a všetci to aj tak vycítia.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "shiver", "facing": 1, "sit": false, "glow": false, "at": "stressed"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend whose face gives away every secret instantly.",
      "say_sk": "Pošli toto kamarátovi, ktorého tvár okamžite prezradí každé tajomstvo.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because your body always speaks louder than the words you choose.",
      "say_sk": "Lebo reč tvojho tela vždy kričí hlasnejšie než slová, ktoré si vyberieš.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "body"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Clever Hans: The Horse That Read Tiny Human Body Signals (1907)",
  "yt_desc_en": "In 1907, psychologist Oskar Pfungst discovered that Clever Hans, the famous math-solving horse, was actually reading microscopic posture shifts from human faces.",
  "ig_caption_sk": "V roku 1907 vedci odhalili, že slávny kôň Múdry Hans nevedel počítať – len čítal nepatrné pohyby ľudského tela. Prezradí ťa vždy tvoja tvár?",
  "ig_caption_en": "In 1907, scientists proved Clever Hans didn't know math—he read tiny unconscious shifts in human posture. What does your body language say?",
  "tt_caption_en": "This horse fooled scientists by reading micro-expressions. #psychology #cleverhans #bodylanguage #history",
  "tt_caption_sk": "Tento kôň oklamal vedcov tým, že čítal mikro-výrazy tváre. #psychologia #rectela #historia #zaujimavosti",
  "pinned_en": "In science, unconscious cues given by a researcher to a subject are still officially named the 'Clever Hans Effect'.",
  "pinned_sk": "Vo vede sa nevedomé signály, ktorými výskumník ovplyvní výsledok pokusu, dodnes oficiálne volajú efekt Múdreho Hansa.",
  "hashtags_en": "#Shorts #psychology #bodylanguage #history",
  "hashtags_sk": "#psychologia #zaujimavosti #rectela #historia"
}
```

=== STORY 24: The Mere Exposure Effect (Zajonc 1968) ===
SOURCES:
- Robert B. Zajonc (1968), "Attitudinal Effects of Mere Exposure", Journal of Personality and Social Psychology - https://psycnet.apa.org/record/1968-12019-001
- Britannica, "Mere-exposure effect" - https://www.britannica.com/science/mere-exposure-effect
- Simply Psychology, "Mere Exposure Effect" - https://www.simplypsychology.org/mere-exposure-effect.html

CHECK:
- Year: 1968 - Zajonc 1968.
- Researcher: Robert Zajonc - Zajonc 1968.
- Setup: Showed participants unfamiliar symbols (Chinese-like characters), nonsense words, and faces between 0 and 25 times, then asked how much they liked them - Zajonc 1968.
- Result: The more frequently a symbol or face appeared (up to 25 times), the more positively people rated it - Zajonc 1968 / Britannica.

```json
{
  "topic_id": "mere_exposure_effect_1968",
  "title_en": "Why Seeing Something Repeatedly Makes You Fall In Love With It",
  "title_sk": "Prečo si obľúbiš takmer čokoľvek, čo vidíš dostatočne často",
  "kicker_en": "THE MERE EXPOSURE EFFECT • 1968",
  "kicker_sk": "EFEKT OPAKOVANÉHO VYSTAVENIA • 1968",
  "cover_en": ["SEEN 25 TIMES", "RATED FAR HIGHER"],
  "cover_sk": ["VIDENÉ 25-KRÁT", "HODNOTENÉ OVEĽA LEPŠIE"],
  "music": "warm",
  "beats": [
    {
      "say_en": "You do not like things because they are great; you like them because they are familiar.",
      "say_sk": "Veci nemáš rád preto, že sú skvelé; máš ich rád preto, že ich poznáš.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "like"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.68, "y": 0.48, "size": 0.9, "at": "familiar"}
      ],
      "badge_en": {"label": "EXPOSURE", "value": "25 TIMES", "color": "green", "at": "familiar"},
      "badge_sk": {"label": "OPAKOVANIE", "value": "25-KRÁT", "color": "green", "at": "familiar"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen sixty eight, psychologist Robert Zajonc tested how humans form preferences.",
      "say_sk": "V roku 1968 skúmal psychológ Robert Zajonc, ako si ľudia vytvárajú obľúbené veci.",
      "tts_sk": "V roku tisíc deväťsto šesťdesiat osem skúmal psychológ robert zajonc, ako si ľudia vytvárajú obľúbené veci.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Zajonc"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "humans"}
      ],
      "table": true,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1968", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1968", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "He flashed unfamiliar symbols and faces on a screen up to twenty five times.",
      "say_sk": "Premietal ľuďom na obrazovke neznáme symboly a tváre až dvadsaťpäťkrát.",
      "tts_sk": "Premietal ľuďom na obrazovke neznáme symboly a tváre až dvadsať päťkrát.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "screen"}
      ],
      "table": true,
      "props": [
        {"kind": "card", "x": 0.62, "y": 0.52, "size": 0.9, "at": "symbols"},
        {"kind": "counter", "x": 0.62, "y": 0.7, "size": 0.8, "at": "twenty", "value": "25X", "sub": "shown"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Some symbols appeared only once, while others flashed twenty five times.",
      "say_sk": "Niektoré symboly sa objavili len raz, zatiaľ čo iné blikli 25-krát.",
      "tts_sk": "Niektoré symboly sa objavili len raz, zatiaľ čo iné blikli dvadsať päťkrát.",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "twenty", "values": [25, 1], "labels": ["25x Shown", "1x Shown"], "colors": ["green", "grey"]}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "The more often people saw a symbol, the warmer and prettier they rated it.",
      "say_sk": "Čím častejšie ľudia symbol videli, tým krajšie a príjemnejšie ho hodnotili.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "people"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.65, "y": 0.52, "size": 0.9, "at": "symbol"},
        {"kind": "heart", "x": 0.65, "y": 0.4, "size": 0.8, "at": "warmer"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "This worked even when flashes were so fast people barely noticed them.",
      "say_sk": "Fungovalo to dokonca aj vtedy, keď záblesky trvali tak krátko, že si ich sotva všimli.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "people"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.9, "at": "flashes"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Our ancient brains treat anything familiar as safe, and anything new as risky.",
      "say_sk": "Náš praveký mozog berie všetko známe ako bezpečné a všetko nové ako riziko.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "brains"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "That is why a song you hated on first listen becomes your favorite by week two.",
      "say_sk": "Preto sa pesnička, ktorú si najprv neznášal, stane po dvoch týždňoch tvojím hitom.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "favorite"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 0.9, "at": "song", "text": "Replay"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "It is also why simply showing up consistently builds deep trust in relationships.",
      "say_sk": "A preto aj obyčajná pravidelná prítomnosť buduje vo vzťahoch hlbokú dôveru.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "showing"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "pink", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "relationships"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.52, "y": 0.45, "size": 0.8, "at": "trust"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Send this to the friend who plays the exact same song fifty times in a row.",
      "say_sk": "Pošli toto kamarátovi, ktorý si púšťa tú istú pesničku päťdesiatkrát za sebou.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because familiarity quietly turns strangers into people we cannot live without.",
      "say_sk": "Lebo blízkosť potichu mení cudzích ľudí na tých, bez ktorých nevieme žiť.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 2, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "familiarity"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Mere Exposure Effect: Why Familiarity Breeds Attraction (1968)",
  "yt_desc_en": "In 1968, Robert Zajonc showed that seeing a symbol or face up to 25 times makes people rate it significantly higher. Here is how familiarity shapes love and taste.",
  "ig_caption_sk": "V roku 1968 Robert Zajonc dokázal, že čím častejšie niečo vidíme (až 25-krát), tým viac sa nám to páči. Ktorú pesničku si najprv neznášal a dnes ju miluješ?",
  "ig_caption_en": "In 1968, Robert Zajonc proved seeing something up to 25 times makes you rate it far higher. What song did you hate at first that you now love?",
  "tt_caption_en": "You don't like things because they're good—you like them because they're familiar. #psychology #mereexposure #attraction #brain",
  "tt_caption_sk": "Veci nemáš rád preto, že sú skvelé, ale preto, že ich poznáš. #psychologia #vztahy #mozog #zaujimavosti",
  "pinned_en": "This also explains why you usually prefer mirror-reversed selfies of yourself over standard camera photos—you see your mirror reflection every day.",
  "pinned_sk": "Tento efekt vysvetľuje aj to, prečo sa sebe viac páčiš v zrkadle než na bežnej fotke – svoj odraz v zrkadle totiž vídaš každý deň.",
  "hashtags_en": "#Shorts #psychology #attraction #brainfacts",
  "hashtags_sk": "#psychologia #zaujimavosti #vztahy #fakty"
}
```

=== STORY 25: The Framing Effect (Tversky & Kahneman 1981) ===
SOURCES:
- Amos Tversky & Daniel Kahneman (1981), "The Framing of Decisions and the Psychology of Choice", Science - https://www.science.org/doi/10.1126/science.7455683
- Nobel Prize Official Website, "Daniel Kahneman – Biographical" - https://www.nobelprize.org/prizes/economic-sciences/2002/kahneman/biographical/
- Britannica, "Framing effect" - https://www.britannica.com/topic/framing-effect

CHECK:
- Year: 1981 - Tversky & Kahneman 1981.
- Researchers: Amos Tversky and Daniel Kahneman - Tversky & Kahneman 1981.
- Asian Disease Problem numbers: Outbreak expected to kill 600 people. Program A saves 200 people (chosen by 72 %) vs. Program B (1/3 chance all 600 saved, 2/3 chance 0 saved). When framed as losses—Program C: 400 people will die (chosen by only 22 %) vs. Program D (1/3 chance nobody dies, 2/3 chance 600 die) - Tversky & Kahneman 1981.

```json
{
  "topic_id": "framing_effect_kahneman_1981",
  "title_en": "How Changing A Few Words Makes You Pick The Exact Opposite Choice",
  "title_sk": "Ako zmena pár slov spôsobí, že si vyberieš presný opak",
  "kicker_en": "THE FRAMING EFFECT • 1981",
  "kicker_sk": "EFEKT RÁMCOVANIA • 1981",
  "cover_en": ["SAME EXACT ODDS", "72 % VS 22 % CHOICE"],
  "cover_sk": ["ÚPLNE ROVNAKÁ ŠANCA", "72 % PROTI 22 %"],
  "music": "tense",
  "beats": [
    {
      "say_en": "You do not choose based on facts; you choose based on how they are wrapped.",
      "say_sk": "Nerozhoduješ sa podľa faktov, ale podľa toho, ako sú zabalené.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "choose"}
      ],
      "table": false,
      "props": [
        {"kind": "box", "x": 0.25, "y": 0.55, "size": 0.8, "at": "wrapped"},
        {"kind": "box", "x": 0.75, "y": 0.55, "size": 0.8, "at": "facts"}
      ],
      "badge_en": {"label": "FRAMING", "value": "72 % VS 22 %", "color": "yellow", "at": "choose"},
      "badge_sk": {"label": "RÁMCOVANIE", "value": "72 % VS 22 %", "color": "yellow", "at": "choose"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen eighty one, Kahneman and Tversky gave people a life or death puzzle.",
      "say_sk": "V roku 1981 dali Kahneman a Tversky ľuďom dilemu o živote a smrti.",
      "tts_sk": "V roku tisíc deväťsto osemdesiat jeden dali káneman a tverski ľuďom dilemu o živote a smrti.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Kahneman"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "people"}
      ],
      "table": true,
      "props": [
        {"kind": "card", "x": 0.55, "y": 0.62, "size": 0.7, "at": "puzzle"}
      ],
      "badge_en": {"label": "YEAR", "value": "1981", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1981", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "A rare disease threatened six hundred people, and two plans were offered.",
      "say_sk": "Vzácna choroba ohrozovala 600 ľudí a na výber boli dva plány záchrany.",
      "tts_sk": "Vzácna choroba ohrozovala šesťsto ľudí a na výber boli dva plány záchrany.",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.5, "size": 0.9, "count": 6, "color": "blue", "face": "scared", "do": "shiver", "facing": 1, "sit": false, "glow": false, "at": "disease"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.5, "y": 0.42, "size": 1.0, "at": "six", "value": "600", "sub": "at risk"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "When told Plan A would definitely save two hundred lives, seventy two percent picked it.",
      "say_sk": "Keď im povedali, že plán A určite zachráni 200 životov, vybralo si ho 72 % ľudí.",
      "tts_sk": "Keď im povedali, že plán A určite zachráni dvesto životov, vybralo si ho sedemdesiat dva percent ľudí.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "picked"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.68, "y": 0.5, "size": 1.1, "at": "seventy", "value": "72 %", "sub": "200 saved"}
      ],
      "badge_en": {"label": "GAIN FRAME", "value": "72 %", "color": "green", "at": "seventy"},
      "badge_sk": {"label": "ZISK", "value": "72 %", "color": "green", "at": "seventy"},
      "cam": "push"
    },
    {
      "say_en": "Next, another group got the exact same math phrased as a loss.",
      "say_sk": "Ďalšia skupina dostala úplne rovnaké čísla, no vyjadrené ako strata.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "group"}
      ],
      "table": true,
      "props": [
        {"kind": "card", "x": 0.58, "y": 0.62, "size": 0.8, "at": "loss"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Told that four hundred people would definitely die, only twenty two percent chose it.",
      "say_sk": "Keď počuli, že 400 ľudí určite zomrie, tento plán si vybralo iba 22 %.",
      "tts_sk": "Keď počuli, že štyristo ľudí určite zomrie, tento plán si vybralo iba dvadsať dva percent.",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "twenty", "values": [72, 22], "labels": ["200 Saved", "400 Die"], "colors": ["green", "red"]}
      ],
      "badge_en": {"label": "LOSS FRAME", "value": "22 %", "color": "red", "at": "twenty"},
      "badge_sk": {"label": "STRATA", "value": "22 %", "color": "red", "at": "twenty"},
      "cam": "push"
    },
    {
      "say_en": "Saving two hundred out of six hundred is identical to losing four hundred.",
      "say_sk": "Zachrániť 200 zo 600 je pritom úplne to isté ako stratiť 400.",
      "tts_sk": "Zachrániť dvesto zo šesťsto je pritom úplne to isté ako stratiť štyristo.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "identical"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Yet our brains hate the sound of losing twice as much as we love winning.",
      "say_sk": "Náš mozog však neznáša pocit straty dvakrát viac, než miluje výhru.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": false, "glow": false, "at": "losing"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Stores use this every day with ninety percent fat free instead of ten percent fat.",
      "say_sk": "Obchody to využívajú denne: píšu 90 % bez tuku namiesto 10 % tuku.",
      "tts_sk": "Obchody to využívajú denne: píšu deväťdesiat percent bez tuku namiesto desať percent tuku.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Stores"}
      ],
      "table": false,
      "props": [
        {"kind": "bubble", "x": 0.65, "y": 0.48, "size": 0.9, "at": "ninety", "text": "90% Free", "color": "green"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who never misses a fake fifty percent off sale.",
      "say_sk": "Pošli toto kamarátovi, ktorý nikdy nevynechá falošnú päťdesiatpercentnú zľavu.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because whoever frames the question usually controls your answer.",
      "say_sk": "Lebo ten, kto položí otázku, väčšinou ovláda aj tvoju odpoveď.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "controls"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Framing Effect: How Wording Hijacks Your Decisions (1981)",
  "yt_desc_en": "In 1981, Daniel Kahneman and Amos Tversky proved that phrasing identical odds as lives saved vs. lives lost flipped choices from 72% to 22%.",
  "ig_caption_sk": "V roku 1981 Kahneman a Tversky ukázali, že rovnaké čísla zmenia rozhodnutie zo 72 % na 22 % len podľa slov. Nalietiš často na zľavy v obchodoch?",
  "ig_caption_en": "In 1981, Kahneman and Tversky proved identical math flipped choices from 72% to 22% just by changing words. Watch how ads frame things.",
  "tt_caption_en": "Same math, opposite choice (72% vs 22%). Here's how framing tricks you. #psychology #kahneman #decisions #marketing",
  "tt_caption_sk": "Rovnaké čísla, opačná voľba (72 % proti 22 %). Takto ťa klame rámcovanie. #psychologia #marketing #mozog #zaujimavosti",
  "pinned_en": "Daniel Kahneman won the 2002 Nobel Prize in Economics for showing how human decisions systematically depart from pure logic.",
  "pinned_sk": "Daniel Kahneman získal v roku 2002 Nobelovu cenu za ekonómiu za výskum toho, ako sa naše rozhodnutia odkláňajú od čistej logiky.",
  "hashtags_en": "#Shorts #psychology #kahneman #marketing",
  "hashtags_sk": "#psychologia #zaujimavosti #marketing #fakty"
}
```

=== STORY 26: The Foot-in-the-Door Technique (Freedman & Fraser 1966) ===
SOURCES:
- Jonathan L. Freedman & Scott C. Fraser (1966), "Compliance without pressure: The foot-in-the-door technique", Journal of Personality and Social Psychology - https://psycnet.apa.org/record/1966-11220-001
- Simply Psychology, "Foot in the Door Technique" - https://www.simplypsychology.org/foot-in-the-door.html
- Britannica, "Foot-in-the-door technique" - https://www.britannica.com/topic/foot-in-the-door-technique

CHECK:
- Year: 1966 - Freedman & Fraser 1966.
- Researchers: Jonathan Freedman and Scott Fraser - Freedman & Fraser 1966.
- Setup: Asked California homeowners to place a huge, ugly "Drive Carefully" billboard on their front lawn. Direct ask: only 17 % agreed. Those who first agreed to put a tiny 3-inch sticker in their window two weeks earlier: 76 % agreed to the giant billboard - Freedman & Fraser 1966 / Simply Psychology.

```json
{
  "topic_id": "foot_in_the_door_1966",
  "title_en": "How Saying Yes To A Tiny Sticker Makes You Agree To Almost Anything",
  "title_sk": "Ako súhlas s malou nálepkou spôsobí, že prikývneš takmer na čokoľvek",
  "kicker_en": "FOOT-IN-THE-DOOR STUDY • 1966",
  "kicker_sk": "TECHNIKA NOHY VO DVERÁCH • 1966",
  "cover_en": ["17 % SAID YES", "76 % AFTER ONE TINY STEP"],
  "cover_sk": ["17 % SÚHLASILO PRIAMO", "76 % PO MALOM KROKU"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Once you say yes to a tiny request, saying yes to a huge one gets four times easier.",
      "say_sk": "Keď raz povieš áno malej prosbe, súhlasiť s obrovskou je štyrikrát ľahšie.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "yes"}
      ],
      "table": false,
      "props": [
        {"kind": "door", "x": 0.7, "y": 0.55, "size": 1.1, "at": "easier", "open": 1}
      ],
      "badge_en": {"label": "COMPLIANCE", "value": "76 % YES", "color": "green", "at": "huge"},
      "badge_sk": {"label": "SÚHLAS", "value": "76 % ÁNO", "color": "green", "at": "huge"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen sixty six, psychologists Freedman and Fraser knocked on suburban doors.",
      "say_sk": "V roku 1966 zaklopali psychológovia Freedman a Fraser na dvere rodinných domov.",
      "tts_sk": "V roku tisíc deväťsto šesťdesiat šesť zaklopali psychológovia frídmen a frejzer na dvere rodinných domov.",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Freedman"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "doors"}
      ],
      "table": false,
      "props": [
        {"kind": "door", "x": 0.52, "y": 0.55, "size": 1.0, "at": "knocked", "open": 1}
      ],
      "badge_en": {"label": "YEAR", "value": "1966", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1966", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "They asked homeowners to put a giant ugly billboard on their front lawn.",
      "say_sk": "Požiadali majiteľov, aby si na predný trávnik postavili obrovský škaredý bilbord.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "homeowners"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.68, "y": 0.52, "size": 1.3, "at": "billboard"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Predictably, only seventeen percent agreed to ruin their view.",
      "say_sk": "Podľa očakávania súhlasilo so zničením výhľadu iba 17 % ľudí.",
      "tts_sk": "Podľa očakávania súhlasilo so zničením výhľadu iba sedemnásť percent ľudí.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "agreed"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.68, "y": 0.5, "size": 1.0, "at": "seventeen", "value": "17 %", "sub": "direct ask"}
      ],
      "badge_en": {"label": "DIRECT ASK", "value": "17 %", "color": "red", "at": "seventeen"},
      "badge_sk": {"label": "PRIAMA PROSBA", "value": "17 %", "color": "red", "at": "seventeen"},
      "cam": "push"
    },
    {
      "say_en": "With a second group, researchers first asked for a tiny window sticker.",
      "say_sk": "Pri druhej skupine však vedci najprv poprosili len o nalepenie malej nálepky do okna.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "researchers"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "group"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.5, "y": 0.55, "size": 0.5, "at": "sticker"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Two weeks later, they came back and asked for the giant lawn billboard.",
      "say_sk": "O dva týždne sa vrátili a požiadali o ten istý obrovský bilbord.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "came"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.68, "y": 0.52, "size": 1.3, "at": "billboard"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "This time, seventy six percent of homeowners gladly said yes.",
      "say_sk": "Tentoraz s tým ochotne súhlasilo až 76 % majiteľov domov.",
      "tts_sk": "Tentoraz s tým ochotne súhlasilo až sedemdesiat šesť percent majiteľov domov.",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "seventy", "values": [76, 17], "labels": ["Tiny First", "Direct"], "colors": ["green", "red"]}
      ],
      "badge_en": {"label": "SMALL FIRST", "value": "76 %", "color": "green", "at": "seventy"},
      "badge_sk": {"label": "MALÝ KROK", "value": "76 %", "color": "green", "at": "seventy"},
      "cam": "push"
    },
    {
      "say_en": "Once you see yourself as a helpful person, you act to stay consistent.",
      "say_sk": "Keď sa raz vnímaš ako ochotný človek, konáš tak, aby si zostal dôsledný.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "helpful"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Every subscription, scam, or toxic habit starts with one harmless little yes.",
      "say_sk": "Každé predplatné, podvod či zlozvyk začína jedným neškodným malým áno.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "starts"}
      ],
      "table": true,
      "props": [
        {"kind": "phone", "x": 0.58, "y": 0.62, "size": 0.9, "at": "yes", "text": "Free Trial"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who always gets talked into extra favors.",
      "say_sk": "Pošli toto kamarátovi, ktorého vždy nahovoria na ďalšie a ďalšie láskavosti.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because protecting your boundaries starts with guarding your smallest yes.",
      "say_sk": "Lebo ochrana tvojich hraníc začína strážením tvojho najmenšieho áno.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "boundaries"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Foot-in-the-Door Technique: How One Tiny Yes Leads to 76% Compliance",
  "yt_desc_en": "In 1966, Freedman and Fraser proved that asking homeowners to put up a tiny sticker first boosted agreement to a giant lawn billboard from 17% to 76%.",
  "ig_caption_sk": "V roku 1966 vedci zistili, že priamo súhlasilo s obrovským bilbordom na trávniku len 17 % ľudí, no po malej nálepke do okna až 76 %. Vieš povedať nie?",
  "ig_caption_en": "In 1966, researchers showed asking for a tiny window sticker first boosted agreement to a giant yard billboard from 17% to 76%. Guard your small yes.",
  "tt_caption_en": "How saying yes to a tiny sticker makes 76% agree to a giant billboard. #psychology #persuasion #boundaries #socialskills",
  "tt_caption_sk": "Ako súhlas s malou nálepkou spôsobí, že 76 % ľudí prikývne na veľký bilbord. #psychologia #hranice #komunikacia #zaujimavosti",
  "pinned_en": "Even when a completely different researcher returned two weeks later with a different topic, compliance stayed remarkably high.",
  "pinned_sk": "Fungovalo to dokonca aj vtedy, keď sa po dvoch týždňoch vrátil úplne iný človek s úplne inou prosbou.",
  "hashtags_en": "#Shorts #psychology #persuasion #boundaries",
  "hashtags_sk": "#psychologia #zaujimavosti #hranice #komunikacia"
}
```

=== STORY 27: Phineas Gage - The Iron Rod Through The Brain (1848) ===
SOURCES:
- John Martyn Harlow (1848/1868), "Passage of an Iron Rod Through the Head", Boston Medical and Surgical Journal - https://www.nejm.org/doi/full/10.1056/NEJM184812130392001
- Smithsonian Magazine, "Phineas Gage: Neuroscience's Most Famous Patient" - https://www.smithsonianmag.com/history/phineas-gage-neurosciences-most-famous-patient-11390067/
- Britannica, "Phineas Gage" - https://www.britannica.com/biography/Phineas-Gage

CHECK:
- Date: September 13, 1848 (Cavendish, Vermont) - Harlow 1848 / Smithsonian.
- Subject: 25-year-old railroad foreman Phineas Gage - Smithsonian / Britannica.
- Dimensions of iron tamping rod: 3 feet 7 inches (1.1 m) long, 1.25 inches (3.2 cm) thick, weighing 13.25 pounds (6 kg) - Smithsonian / Britannica.
- Result: Survived without losing consciousness for long, could walk and talk minutes later, yet his personality changed drastically (impulse control, frontal lobe function) - Smithsonian.

```json
{
  "topic_id": "phineas_gage_1848",
  "title_en": "The Man Who Survived An Iron Rod Through His Skull And Changed Forever",
  "title_sk": "Muž, ktorý prežil železnú tyč cez lebku a navždy zmenil svoju povahu",
  "kicker_en": "TRUE MEDICAL CASE • 1848",
  "kicker_sk": "SKUTOČNÝ PRÍPAD • 1848",
  "cover_en": ["13-POUND IRON ROD", "CHANGED HIS PERSONALITY"],
  "cover_sk": ["6-KILOVÁ ŽELEZNÁ TYČ", "ZMENILA JEHO POVAHU"],
  "music": "dark",
  "beats": [
    {
      "say_en": "A six kilogram iron rod blasted through his skull, yet he walked away talking.",
      "say_sk": "Šesťkilová železná tyč mu prerazila lebku, no on odišiel po vlastných a rozprával.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.45, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "walked"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "SURVIVED", "value": "1848 CASE", "color": "red", "at": "skull"},
      "badge_sk": {"label": "PREŽIL", "value": "ROK 1848", "color": "red", "at": "skull"},
      "cam": "push"
    },
    {
      "say_en": "In September eighteen forty eight, Phineas Gage worked building a railroad in Vermont.",
      "say_sk": "V septembri 1848 pracoval Phineas Gage na stavbe železnice vo Vermonte.",
      "tts_sk": "V septembri tisíc osemsto štyridsať osem pracoval fineas gejdž na stavbe železnice vo vermonte.",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.45, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Gage"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1848", "color": "white", "at": "eighteen"},
      "badge_sk": {"label": "ROK", "value": "1848", "color": "white", "at": "eighteen"},
      "cam": "still"
    },
    {
      "say_en": "He was a calm, kind, and deeply respected foreman among his crew.",
      "say_sk": "Bol to pokojný, láskavý a medzi robotníkmi mimoriadne obľúbený predák.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "kind"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 3, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "crew"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Suddenly, blasting powder sparked early and fired his meter long tamping iron upward.",
      "say_sk": "Zrazu pušný prach predčasne vybuchol a vystrelil mu metrovú železnú tyč nahor.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.45, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "jump", "facing": 1, "sit": false, "glow": false, "at": "fired"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.45, "y": 0.65, "size": 1.2, "at": "sparked"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "The rod entered under his left cheek, pierced his brain, and landed meters away.",
      "say_sk": "Tyč vletela pod ľavým lícom, prešla mozgom a dopadla o desiatky metrov ďalej.",
      "tts_sk": "",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "brain"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Miraculously, Gage sat up within minutes and spoke clearly to the stunned doctor.",
      "say_sk": "Zázrakom sa Gage po pár minútach posadil a jasne hovoril so šokovaným lekárom.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": true, "glow": true, "at": "Gage"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "white", "face": "scared", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "doctor"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "His body healed, yet friends said the old Phineas Gage was completely gone.",
      "say_sk": "Telo sa mu zahojilo, no priatelia hovorili, že starý Phineas Gage je navždy preč.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Gage"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 2, "color": "blue", "face": "sad", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "friends"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "The injury damaged his frontal lobe, turning him impulsive, impatient, and reckless.",
      "say_sk": "Zranenie mu poškodilo čelný lalok a urobilo z neho prchkého a bezohľadného muža.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "jump", "facing": 1, "sit": false, "glow": false, "at": "impulsive"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.9, "at": "frontal"}
      ],
      "badge_en": {"label": "FRONTAL LOBE", "value": "SELF-CONTROL", "color": "yellow", "at": "frontal"},
      "badge_sk": {"label": "ČELNÝ LALOK", "value": "SEBAOVLÁDANIE", "color": "yellow", "at": "frontal"},
      "cam": "push"
    },
    {
      "say_en": "Scientists realized for the first time that personality lives physically inside the brain.",
      "say_sk": "Vedci vtedy prvýkrát pochopili, že naša povaha sídli priamo v štruktúre mozgu.",
      "tts_sk": "",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "Scientists"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 1.0, "at": "brain"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Lack of sleep and chronic stress temporarily weaken that exact same brain region.",
      "say_sk": "Nedostatok spánku a chronický stres dočasne oslabujú presne tú istú časť mozgu.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "stress"}
      ],
      "table": true,
      "props": [
        {"kind": "clock", "x": 0.65, "y": 0.48, "size": 0.8, "at": "sleep", "speed": 4}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who gets angry whenever they skip sleep or lunch.",
      "say_sk": "Pošli toto kamarátovi, ktorý je nervózny vždy, keď sa nevyspí alebo nenaje.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because protecting your brain protects who you actually are.",
      "say_sk": "Lebo ochrana tvojho mozgu chráni to, kým naozaj si.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "brain"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "Phineas Gage: The Man Who Survived an Iron Rod Through His Brain (1848)",
  "yt_desc_en": "In 1848, a 13-pound iron rod blasted through Phineas Gage's skull. He survived, but damage to his frontal lobe completely changed his personality.",
  "ig_caption_sk": "V roku 1848 prerazila Phineasovi Gageovi lebku 6-kilová železná tyč. Prežil, no poškodenie čelného laloku úplne zmenilo jeho povahu. Zaujímavé, však?",
  "ig_caption_en": "In 1848, a 13-pound iron rod pierced Phineas Gage's skull. He survived, yet frontal lobe damage changed his personality forever.",
  "tt_caption_en": "He survived an iron rod through his skull—and changed neuroscience forever. #history #neuroscience #brain #truestory",
  "tt_caption_sk": "Prežil železnú tyč cez lebku a navždy zmenil vedu o mozgu. #historia #mozog #pribeh #zaujimavosti",
  "pinned_en": "Later in life, Gage moved to Chile and worked as a stagecoach driver, showing the brain can partially adapt and recover over time.",
  "pinned_sk": "Neskôr sa Gage presťahoval do Čile a pracoval ako kočiš dostavníka, čo ukázalo, že mozog sa časom dokáže čiastočne zotaviť.",
  "hashtags_en": "#Shorts #history #neuroscience #brain",
  "hashtags_sk": "#historia #zaujimavosti #mozog #pribeh"
}
```

=== STORY 28: The Selective Attention / Door Study (Simons & Levin 1998) ===
SOURCES:
- Daniel J. Simons & Daniel T. Levin (1998), "Failure to detect changes to people during a real-world interaction", Psychonomic Bulletin & Review - https://link.springer.com/article/10.3758/BF03208840
- Britannica, "Change blindness" - https://www.britannica.com/science/change-blindness
- Harvard / Simons Lab summary - https://www.simonslab.com/

CHECK:
- Year: 1998 - Simons & Levin 1998.
- Researchers: Daniel Simons and Daniel Levin (Cornell University) - Simons & Levin 1998.
- Setup: An experimenter asked a pedestrian for directions on campus; two workers carried a wooden door between them, swapping the experimenter for a different person of different height, voice, and clothes - Simons & Levin 1998.
- Result: About 50 % (7 out of 15 in Experiment 1; 4 out of 12 in Experiment 2) failed to notice they were suddenly talking to a completely different stranger - Simons & Levin 1998.

```json
{
  "topic_id": "change_blindness_door_1998",
  "title_en": "Half Of People Did Not Notice The Stranger They Talked To Was Swapped",
  "title_sk": "Polovica ľudí si nevšimla, že sa im uprostred rozhovoru vymenil človek",
  "kicker_en": "THE 1998 DOOR EXPERIMENT",
  "kicker_sk": "EXPERIMENT S DVERAMI • 1998",
  "cover_en": ["SWAPPED MID-SENTENCE", "50 % NEVER NOTICED"],
  "cover_sk": ["VYMENENÝ POČAS VETY", "50 % SI TO NEVŠIMLO"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Half of all people will not notice if you swap the stranger talking to them.",
      "say_sk": "Polovica ľudí si nevšimne, ak im uprostred rozhovoru vymeníte človeka.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "people"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "idle", "facing": -1, "sit": false, "glow": true, "at": "stranger"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "CHANGE BLIND", "value": "50 %", "color": "yellow", "at": "Half"},
      "badge_sk": {"label": "SLEPOTA", "value": "50 %", "color": "yellow", "at": "Half"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen ninety eight, psychologists Simons and Levin staged a clever campus prank.",
      "say_sk": "V roku 1998 pripravili psychológovia Simons a Levin šikovný pokus na ulici.",
      "tts_sk": "V roku tisíc deväťsto deväťdesiat osem pripravili psychológovia sajmonz a levin šikovný pokus na ulici.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "white", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Simons"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "staged"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "YEAR", "value": "1998", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1998", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "An actor stopped pedestrians and asked for directions using a paper map.",
      "say_sk": "Herec zastavil okoloidúcich a pýtal sa ich na cestu podľa papierovej mapy.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.32, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "pedestrians"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "actor"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.5, "y": 0.55, "size": 0.8, "at": "map"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Mid conversation, two workers walked right between them carrying a wooden door.",
      "say_sk": "Uprostred vety prešli priamo medzi nimi dvaja robotníci nesúci drevené dvere.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "conversation"},
        {"who": "person", "x": 0.78, "size": 1.0, "count": 1, "color": "blue", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "between"}
      ],
      "table": false,
      "props": [
        {"kind": "door", "x": 0.52, "y": 0.55, "size": 1.2, "at": "door", "open": 0}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Behind the door, a different actor in different clothes swapped places instantly.",
      "say_sk": "Za dverami si v sekunde vymenil miesto iný herec v úplne inom oblečení.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "door"},
        {"who": "person", "x": 0.72, "size": 1.15, "count": 1, "color": "green", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "different"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Roughly fifty percent of people kept talking as if nothing had happened.",
      "say_sk": "Približne 50 % ľudí pokračovalo v rozhovore, akoby sa vôbec nič nestalo.",
      "tts_sk": "Približne päťdesiat percent ľudí pokračovalo v rozhovore, akoby sa vôbec nič nestalo.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.32, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "talking"},
        {"who": "person", "x": 0.68, "size": 1.15, "count": 1, "color": "green", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": true, "at": "people"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.5, "y": 0.42, "size": 1.0, "at": "fifty", "value": "50 %", "sub": "never noticed"}
      ],
      "badge_en": {"label": "UNNOTICED", "value": "50 %", "color": "red", "at": "fifty"},
      "badge_sk": {"label": "NEVŠIMLI SI", "value": "50 %", "color": "red", "at": "fifty"},
      "cam": "push"
    },
    {
      "say_en": "Even when the new person had a different height and voice, brains filled the gap.",
      "say_sk": "Aj keď mal nový človek inú výšku a hlas, mozog rozdiel jednoducho doplnil.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "brains"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.9, "at": "gap"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "We rarely look closely at people; we see a quick category and stop looking.",
      "say_sk": "Málokedy sa na ľudí pozeráme pozorne; zaradíme si ich a prestaneme vnímať.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "look"},
        {"who": "person", "x": 0.72, "size": 1.0, "count": 2, "color": "grey", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "people"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Slow down today and really look at the faces of the people you pass.",
      "say_sk": "Spomaľ dnes a naozaj sa pozri do tvárí ľuďom, ktorých stretávaš.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "Slow"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "blue", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "faces"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to the friend who never notices when you get a new haircut.",
      "say_sk": "Pošli toto kamarátovi, ktorý si nikdy nevšimne, keď máš nový účes.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "friend"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because seeing with your eyes is never the same as truly paying attention.",
      "say_sk": "Lebo pozerať sa očami nie je to isté ako naozaj vnímať.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "attention"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The 1998 Door Study: 50% Didn't Notice the Person Talking Was Swapped",
  "yt_desc_en": "In 1998, Daniel Simons and Daniel Levin swapped an actor behind a passing door mid-conversation—and roughly 50% of pedestrians never noticed.",
  "ig_caption_sk": "V roku 1998 vymenili vedci herca za prechádzajúcimi dverami uprostred rozhovoru a 50 % ľudí si to vôbec nevšimlo. Všímaš si detaily na ľuďoch?",
  "ig_caption_en": "In 1998, researchers swapped an actor behind a passing door mid-conversation, and 50% of people never noticed. How observant are you?",
  "tt_caption_en": "50% of people didn't notice the stranger they were talking to got swapped. #psychology #changeblindness #brain #perception",
  "tt_caption_sk": "50 % ľudí si nevšimlo, že sa im uprostred rozhovoru vymenil človek. #psychologia #mozog #pozornost #zaujimavosti",
  "pinned_en": "When the experimenters wore construction worker uniforms, almost no one noticed the swap—people assumed both were just 'workers'.",
  "pinned_sk": "Keď mali herci na sebe montérky, zámenu si nevšimol takmer nikto – mozog oboch jednoducho zaradil do kolónky 'robotník'.",
  "hashtags_en": "#Shorts #psychology #perception #brainfacts",
  "hashtags_sk": "#psychologia #zaujimavosti #mozog #fakty"
}
```

=== STORY 29: The 1974 Terracotta Army Discovery ===
SOURCES:
- UNESCO World Heritage Centre, "Mausoleum of the First Qin Emperor" - https://whc.unesco.org/en/list/441/
- Smithsonian Magazine, "Terra-Cotta Soldiers on the March" - https://www.smithsonianmag.com/history/terra-cotta-soldiers-on-the-march-30942673/
- Britannica, "Terra-cotta army" - https://www.britannica.com/topic/terra-cotta-army

CHECK:
- Date: March 1974 (near Xi'an, Shaanxi province, China) - UNESCO / Britannica.
- Discoverers: Local farmers (Yang Zhifa and brothers) digging a water well during a drought - Smithsonian / Britannica.
- Scale: Over 8,000 life-size clay soldiers, horses, and chariots buried for over 2,000 years (since ~210 BCE) for Emperor Qin Shi Huang - UNESCO / Britannica.
- Detail: Every single warrior has unique facial features - Smithsonian / Britannica.

```json
{
  "topic_id": "terracotta_army_discovery_1974",
  "title_en": "Farmers Digging A Well Found An Underground Army Of 8,000 Soldiers",
  "title_sk": "Roľníci pri kopaní studne objavili podzemnú armádu 8 000 vojakov",
  "kicker_en": "TRUE DISCOVERY • MARCH 1974",
  "kicker_sk": "OBJAV STOROČIA • MAREC 1974",
  "cover_en": ["DUG FOR WATER", "FOUND 8,000 WARRIORS"],
  "cover_sk": ["KOPALI STUDŇU", "NAŠLI 8 000 VOJAKOV"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Poor farmers digging for water accidentally uncovered an army hidden for two thousand years.",
      "say_sk": "Chudobní roľníci pri kopaní studne náhodou objavili armádu ukrytú dvetisíc rokov.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "farmers"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 5, "color": "brown", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": true, "at": "army"}
      ],
      "table": false,
      "props": [],
      "badge_en": {"label": "BURIED", "value": "8,000 TROOPS", "color": "yellow", "at": "army"},
      "badge_sk": {"label": "UKRYTÍ", "value": "8 000 VOJAKOV", "color": "yellow", "at": "army"},
      "cam": "push"
    },
    {
      "say_en": "In March nineteen seventy four, a severe drought hit rural China.",
      "say_sk": "V marci 1974 zasiahlo čínsky vidiek kruté sucho.",
      "tts_sk": "V marci tisíc deväťsto sedemdesiat štyri zasiahlo čínsky vidiek kruté sucho.",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 3, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "China"}
      ],
      "table": false,
      "props": [
        {"kind": "water", "x": 0.5, "y": 0.45, "size": 0.8, "at": "drought", "gone_at": "drought"}
      ],
      "badge_en": {"label": "YEAR", "value": "1974", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1974", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "Brothers digging a deep well struck hard red clay instead of water.",
      "say_sk": "Bratia kopajúci hlbokú studňu narazili namiesto vody na tvrdú červenú hlinu.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 2, "color": "orange", "face": "worried", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "Brothers"}
      ],
      "table": false,
      "props": [
        {"kind": "box", "x": 0.68, "y": 0.62, "size": 0.9, "at": "clay"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "As they cleared the dirt, a life sized clay head stared right back.",
      "say_sk": "Keď odhrnuli hlinu, pozrela sa na nich hlinená hlava v životnej veľkosti.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.32, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "jump", "facing": 1, "sit": false, "glow": false, "at": "cleared"},
        {"who": "person", "x": 0.68, "size": 1.0, "count": 1, "color": "brown", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": true, "at": "head"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Archaeologists soon uncovered over eight thousand clay warriors, horses, and chariots.",
      "say_sk": "Archeológovia čoskoro odkryli vyše 8 000 hlinených bojovníkov, koní a vozov.",
      "tts_sk": "Archeológovia čoskoro odkryli vyše osemtisíc hlinených bojovníkov, koní a vozov.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 8, "color": "brown", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "warriors"}
      ],
      "table": false,
      "props": [
        {"kind": "counter", "x": 0.5, "y": 0.42, "size": 1.1, "at": "eight", "value": "8,000+", "sub": "warriors"}
      ],
      "badge_en": {"label": "ARMY SIZE", "value": "8,000+", "color": "green", "at": "eight"},
      "badge_sk": {"label": "ARMÁDA", "value": "8 000+", "color": "green", "at": "eight"},
      "cam": "pull"
    },
    {
      "say_en": "China's first emperor built them to guard his tomb in the afterlife.",
      "say_sk": "Prvý čínsky cisár ich dal vyrobiť, aby strážili jeho hrobku v posmrtnom živote.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.3, "size": 1.1, "count": 1, "color": "yellow", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "emperor"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 4, "color": "brown", "face": "neutral", "do": "idle", "facing": -1, "sit": false, "glow": false, "at": "guard"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Amazingly, every single soldier has a completely unique face, mustache, and hairstyle.",
      "say_sk": "Úžasné je, že každý jeden vojak má úplne jedinečnú tvár, fúzy aj účes.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 4, "color": "brown", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "unique"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Sometimes you dig for something ordinary and uncover a treasure you never imagined.",
      "say_sk": "Niekedy kopeš pre obyčajnú vec a narazíš na poklad, aký si si ani nepredstavoval.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "jump", "facing": 1, "sit": false, "glow": true, "at": "treasure"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.68, "y": 0.48, "size": 1.0, "at": "uncover"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "A rejected job or a random detour often leads straight to your real path.",
      "say_sk": "Odmietnutá práca alebo náhodná obchádzka často vedú priamo k tvojej pravej ceste.",
      "tts_sk": "",
      "bg": "dusk",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "run", "facing": 1, "sit": false, "glow": true, "at": "path"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Send this to someone who turned an unexpected setback into something huge.",
      "say_sk": "Pošli toto niekomu, kto premenil nečakanú prekážku na niečo veľké.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because the biggest breakthroughs rarely look like what we first went looking for.",
      "say_sk": "Lebo najväčšie objavy málokedy vyzerajú tak, ako to, čo sme pôvodne hľadali.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "breakthroughs"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "How Farmers Digging a Well Found 8,000 Terracotta Warriors (1974)",
  "yt_desc_en": "In March 1974, farmers digging a drought well in China accidentally uncovered an underground army of over 8,000 unique life-size clay warriors buried for 2,000 years.",
  "ig_caption_sk": "V marci 1974 kopali čínski roľníci studňu a náhodou objavili vyše 8 000 hlinených vojakov ukrytých 2 000 rokov. Aká náhoda zmenila život tebe?",
  "ig_caption_en": "In March 1974, farmers digging a well accidentally uncovered over 8,000 unique clay warriors buried for 2,000 years. Happy accidents change lives.",
  "tt_caption_en": "They dug for water and found an army of 8,000 clay soldiers. #history #terracottaarmy #archaeology #discovery",
  "tt_caption_sk": "Kopali studňu a našli armádu 8 000 hlinených vojakov. #historia #objav #archeologia #zaujimavosti",
  "pinned_en": "Originally, all 8,000 warriors were painted in bright colors like pink, red, and blue, which faded within minutes of hitting the dry air.",
  "pinned_sk": "Pôvodne bolo všetkých 8 000 vojakov namaľovaných pestrými farbami, no tie po kontakte so vzduchom za pár minút vybledli.",
  "hashtags_en": "#Shorts #history #archaeology #discovery",
  "hashtags_sk": "#historia #zaujimavosti #objav #archeologia"
}
```

=== STORY 30: The Peak-End Rule (Kahneman & Redelmeier 1993) ===
SOURCES:
- Daniel Kahneman, Barbara L. Fredrickson, Charles A. Schreiber, & Donald A. Redelmeier (1993), "When More Pain Is Preferred to Less: Adding a Better End", Psychological Science - https://journals.sagepub.com/doi/10.1111/j.1467-9280.1993.tb00589.x
- Donald A. Redelmeier & Daniel Kahneman (1996), "Patients' memories of painful medical treatments: real-time and retrospective evaluations of two minimally invasive procedures", Pain - https://www.sciencedirect.com/science/article/abs/pii/0304395996029946
- Britannica, "Peak-end rule" - https://www.britannica.com/science/peak-end-rule

CHECK:
- Year: 1993 - Kahneman et al. 1993.
- Researchers: Daniel Kahneman and colleagues - Kahneman et al. 1993.
- Setup: Cold-water immersion experiment: Trial 1: 60 seconds in 14°C cold water. Trial 2: 60 seconds in 14°C water + 30 extra seconds where water warmed slightly to 15°C (still cold/painful, just less intense at the end) - Kahneman et al. 1993.
- Result: 69 % (22 out of 32 participants) chose to repeat the longer 90-second trial because it ended on a milder note - Kahneman et al. 1993 / Britannica.

```json
{
  "topic_id": "peak_end_rule_kahneman_1993",
  "title_en": "Why People Preferred 90 Seconds Of Pain Over 60 Seconds",
  "title_sk": "Prečo si ľudia vybrali 90 sekúnd bolesti namiesto 60 sekúnd",
  "kicker_en": "THE PEAK-END RULE • 1993",
  "kicker_sk": "PRAVIDLO VRCHOLU A KONCA • 1993",
  "cover_en": ["69 % CHOSE MORE PAIN", "BECAUSE IT ENDED BETTER"],
  "cover_sk": ["69 % ZVOLILO DLHŠIU BOLESŤ", "LEBO MALA LEPŠÍ KONIEC"],
  "music": "warm",
  "beats": [
    {
      "say_en": "Your brain judges an entire experience by its sharpest peak and its final moment.",
      "say_sk": "Tvoj mozog hodnotí celý zážitok podľa jeho najsilnejšieho vrcholu a samotného konca.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "brain"}
      ],
      "table": false,
      "props": [
        {"kind": "bulb", "x": 0.5, "y": 0.45, "size": 0.9, "at": "judges"}
      ],
      "badge_en": {"label": "MEMORY RULE", "value": "69 % CHOSE", "color": "yellow", "at": "final"},
      "badge_sk": {"label": "PRAVIDLO", "value": "69 % ZVOLILO", "color": "yellow", "at": "final"},
      "cam": "push"
    },
    {
      "say_en": "In nineteen ninety three, Daniel Kahneman ran a chilly cold water test.",
      "say_sk": "V roku 1993 urobil Daniel Kahneman pokus s ľadovou vodou.",
      "tts_sk": "V roku tisíc deväťsto deväťdesiat tri urobil daniel káneman pokus s ľadovou vodou.",
      "bg": "lab",
      "cast": [
        {"who": "person", "x": 0.25, "size": 1.0, "count": 1, "color": "white", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "Kahneman"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": -1, "sit": true, "glow": false, "at": "test"}
      ],
      "table": true,
      "props": [
        {"kind": "water", "x": 0.55, "y": 0.62, "size": 0.9, "at": "water"}
      ],
      "badge_en": {"label": "YEAR", "value": "1993", "color": "white", "at": "nineteen"},
      "badge_sk": {"label": "ROK", "value": "1993", "color": "white", "at": "nineteen"},
      "cam": "still"
    },
    {
      "say_en": "First, people held one hand in freezing fourteen degree water for sixty seconds.",
      "say_sk": "Najprv ľudia držali ruku v ľadovej 14-stupňovej vode celých 60 sekúnd.",
      "tts_sk": "Najprv ľudia držali ruku v ľadovej štrnásťstupňovej vode celých šesťdesiat sekúnd.",
      "bg": "blood",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "scared", "do": "shiver", "facing": 1, "sit": true, "glow": false, "at": "people"}
      ],
      "table": true,
      "props": [
        {"kind": "water", "x": 0.55, "y": 0.62, "size": 0.9, "at": "freezing"},
        {"kind": "clock", "x": 0.72, "y": 0.45, "size": 0.8, "at": "sixty", "speed": 4}
      ],
      "badge_en": {"label": "TRIAL 1", "value": "60 SEC", "color": "red", "at": "sixty"},
      "badge_sk": {"label": "POKUS 1", "value": "60 SEK", "color": "red", "at": "sixty"},
      "cam": "still"
    },
    {
      "say_en": "Next, they repeated those exact sixty seconds, plus thirty more slightly warmer seconds.",
      "say_sk": "Potom zopakovali tých istých 60 sekúnd a pridali ešte 30 sekúnd o stupeň teplejšej vody.",
      "tts_sk": "Potom zopakovali tých istých šesťdesiat sekúnd a pridali ešte tridsať sekúnd o stupeň teplejšej vody.",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "worried", "do": "idle", "facing": 1, "sit": true, "glow": false, "at": "repeated"}
      ],
      "table": true,
      "props": [
        {"kind": "water", "x": 0.55, "y": 0.62, "size": 0.9, "at": "warmer"},
        {"kind": "clock", "x": 0.72, "y": 0.45, "size": 0.8, "at": "thirty", "speed": 4}
      ],
      "badge_en": {"label": "TRIAL 2", "value": "90 SEC", "color": "yellow", "at": "thirty"},
      "badge_sk": {"label": "POKUS 2", "value": "90 SEK", "color": "yellow", "at": "thirty"},
      "cam": "push"
    },
    {
      "say_en": "When asked which trial to repeat, sixty nine percent chose the longer ninety seconds.",
      "say_sk": "Keď si mali vybrať, ktorý pokus zopakujú, 69 % zvolilo dlhších 90 sekúnd.",
      "tts_sk": "Keď si mali vybrať, ktorý pokus zopakujú, šesťdesiat deväť percent zvolilo dlhších deväťdesiat sekúnd.",
      "bg": "lab",
      "cast": [],
      "table": false,
      "props": [
        {"kind": "bars", "x": 0.5, "y": 0.55, "size": 1.1, "at": "sixty", "values": [69, 31], "labels": ["90s Mild End", "60s Sharp"], "colors": ["green", "red"]}
      ],
      "badge_en": {"label": "PREFERRED", "value": "69 %", "color": "green", "at": "sixty"},
      "badge_sk": {"label": "ZVOLILO", "value": "69 %", "color": "green", "at": "sixty"},
      "cam": "push"
    },
    {
      "say_en": "They willingly chose more total pain just because the ending felt gentler.",
      "say_sk": "Dobrovoľne si vybrali viac bolesti len preto, že záver bol o niečo miernejší.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "ending"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    },
    {
      "say_en": "Your memory ignores duration and saves a snapshot of how things finish.",
      "say_sk": "Tvoja pamäť ignoruje dĺžku trvania a uloží si najmä to, ako sa veci skončia.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "neutral", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "memory"}
      ],
      "table": false,
      "props": [
        {"kind": "card", "x": 0.5, "y": 0.45, "size": 0.8, "at": "snapshot"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "A great vacation ruined by a stressful airport ride feels like a bad trip.",
      "say_sk": "Skvelá dovolenka pokazená stresujúcou cestou na letisko pôsobí ako zlý výlet.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.4, "size": 1.0, "count": 1, "color": "orange", "face": "angry", "do": "idle", "facing": 1, "sit": false, "glow": false, "at": "ruined"}
      ],
      "table": false,
      "props": [
        {"kind": "clock", "x": 0.68, "y": 0.48, "size": 0.8, "at": "airport", "speed": 4}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "still"
    },
    {
      "say_en": "Always end a date, a meeting, or a tough talk on a warm, clear note.",
      "say_sk": "Vždy ukonči rande, stretnutie alebo ťažký rozhovor vrelým a jasným slovom.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": true, "at": "warm"},
        {"who": "person", "x": 0.7, "size": 1.0, "count": 1, "color": "pink", "face": "happy", "do": "nod", "facing": -1, "sit": false, "glow": false, "at": "date"}
      ],
      "table": false,
      "props": [
        {"kind": "heart", "x": 0.52, "y": 0.45, "size": 0.8, "at": "end"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Send this to someone who always leaves the best lasting impression.",
      "say_sk": "Pošli toto niekomu, kto vždy zanechá ten najlepší posledný dojem.",
      "tts_sk": "",
      "bg": "room",
      "cast": [
        {"who": "person", "x": 0.35, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "nod", "facing": 1, "sit": false, "glow": false, "at": "someone"}
      ],
      "table": false,
      "props": [
        {"kind": "phone", "x": 0.68, "y": 0.55, "size": 1.0, "at": "Send", "text": "Send"}
      ],
      "badge_en": null,
      "badge_sk": null,
      "cam": "push"
    },
    {
      "say_en": "Because how you close a moment decides how people remember the whole story.",
      "say_sk": "Lebo to, ako uzavrieš chvíľu, rozhoduje o tom, ako si ľudia zapamätajú celý príbeh.",
      "tts_sk": "",
      "bg": "dark",
      "cast": [
        {"who": "person", "x": 0.5, "size": 1.0, "count": 1, "color": "orange", "face": "happy", "do": "idle", "facing": 1, "sit": false, "glow": true, "at": "remember"}
      ],
      "table": false,
      "props": [],
      "badge_en": null,
      "badge_sk": null,
      "cam": "pull"
    }
  ],
  "yt_title_en": "The Peak-End Rule: Why 69% Chose 90 Seconds of Pain Over 60 Seconds",
  "yt_desc_en": "In 1993, Daniel Kahneman proved that 69% of people preferred 90 seconds of cold-water pain over 60 seconds because the final 30 seconds were slightly warmer.",
  "ig_caption_sk": "V roku 1993 Daniel Kahneman zistil, že 69 % ľudí si vybralo 90 sekúnd bolesti v ľadovej vode namiesto 60, lebo záver bol miernejší. Dávaš si záležať na konci stretnutí?",
  "ig_caption_en": "In 1993, Daniel Kahneman proved 69% of people preferred 90 seconds of cold pain over 60 seconds because the ending was milder. Always finish strong.",
  "tt_caption_en": "69% chose MORE pain just because the ending was slightly better. #psychology #kahneman #peakendrule #memory",
  "tt_caption_sk": "69 % ľudí si vybralo VIAC bolesti len preto, že záver bol miernejší. #psychologia #pamat #mozog #zaujimavosti",
  "pinned_en": "Smart restaurants and hotels use the Peak-End Rule by giving a free dessert or small gift right as you leave.",
  "pinned_sk": "Šikovné reštaurácie a hotely využívajú toto pravidlo tým, že vám pri odchode dajú malý darček alebo dezert zadarmo.",
  "hashtags_en": "#Shorts #psychology #kahneman #memory",
  "hashtags_sk": "#psychologia #zaujimavosti #pamat #fakty"
}
```