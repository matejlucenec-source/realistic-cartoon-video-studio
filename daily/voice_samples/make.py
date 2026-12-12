"""Gemini TTS voice samples (owner 2026-12-12: natural voice with emotion). Run by .github/workflows/voice-samples.yml."""
import os, sys, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'engine'))
from voice import gemini_tts
HERE = os.path.dirname(os.path.abspath(__file__))
SK = ("Štrnásť detí čakalo na druhý cukrík. Vydržalo len jedno. Najprv im dospelý niečo sľúbil. Nové, lepšie pastelky. "
      "A potom sa vrátil s prázdnymi rukami. Kto ti naposledy nesplnil sľub? Napíš to do komentárov.")
EN = ("Fourteen children waited for a second marshmallow. Only one made it. First, an adult made them a promise. New, better crayons. "
      "Then he came back with nothing. Who broke a promise to you? Tell me in the comments.")
SSK = ("Rozprávaj po slovensky ako pokojný, osobný nočný rozprávač: tichším hlasom, s emóciou a napätím, s krátkymi pauzami pred "
       "dôležitými slovami, poslednú otázku vrelo a zvedavo, ako keď sa pýtaš kamaráta")
SEN = ("Narrate like an intimate late-night storyteller: soft, warm and emotional, with suspense and short pauses before key words; "
       "the last question warm and curious, like asking a friend")
jobs = [('SK', v, SK, SSK) for v in ('Charon', 'Enceladus', 'Algieba', 'Sadaltager')] + [('EN', v, EN, SEN) for v in ('Charon', 'Enceladus', 'Algenib', 'Sadaltager')]
for lang, v, text, style in jobs:
    wav = os.path.join(HERE, f'{lang}_{v}.wav')
    try:
        m = gemini_tts(text, v, wav, style)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-c:a', 'aac', '-b:a', '128k', wav[:-4] + '.m4a'], check=True)
        os.remove(wav); print('ok', lang, v, m, flush=True)
    except Exception as e:
        print('FAILED', lang, v, e, flush=True)
