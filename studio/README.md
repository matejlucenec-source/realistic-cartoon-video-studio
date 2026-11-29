# Production CLI (first implementation slice)

This is a local Python/FFmpeg production runner. GitHub stores the source and story package; it does not render video by itself.

## Setup
1. Install Python 3.11+ and FFmpeg.
2. Create a virtual environment and install `requirements.txt`.
3. Copy `config/production.example.env` to `.env` and set `GOOGLE_APPLICATION_CREDENTIALS` to a local service-account JSON path. Enable billing/API access for Google Cloud Text-to-Speech in your project.
4. Add approved 1920x1080 PNG scene artwork named `S01.png` ... `S11.png` under `assets/generated/001_the_umbrella_mixup/`.

## Commands
```bash
python -m pip install -r requirements.txt
python studio/validate_story.py
python studio/tts_google.py
python studio/render.py
```

The TTS command writes one MP3 per voice segment. The renderer currently creates a silent 16:9 picture track with subtle Ken Burns motion. Audio assembly, word-level captions, music/SFX mixing, short reframing, web UI and automated image generation are not yet implemented. No cloud image/video generation is assumed.
