# Production CLI (first implementation slice)

This is a local Python/FFmpeg production runner. GitHub stores the source and story package; it does not render video by itself.

## Setup
1. Install Python 3.11+ and FFmpeg.
2. Create a virtual environment and install `requirements.txt`.
3. Copy `config/production.example.env` to `.env` and set `GOOGLE_API_KEY` to your Google Cloud API key. Enable the Cloud Text-to-Speech API and billing for the Google Cloud project, and restrict the key to the Text-to-Speech API.
4. For GitHub Actions, store the key as the repository secret `GOOGLE_API_KEY`; a workflow must explicitly pass that secret into the process environment before a GitHub-hosted run can use it.
5. Add approved 1920x1080 PNG scene artwork named `S01.png` ... `S11.png` under `assets/generated/001_the_umbrella_mixup/`.

## Commands
```bash
python -m pip install -r requirements.txt
python studio/validate_story.py
python studio/tts_google.py
python studio/render.py
```

The TTS command calls the Google Cloud Text-to-Speech REST API and writes one MP3 per voice segment. The API key is read from the environment (or local `.env`) and is never written to generated files. The renderer currently creates a silent 16:9 picture track with subtle Ken Burns motion. Audio assembly, word-level captions, music/SFX mixing, short reframing, web UI and automated image generation are not yet implemented. No cloud image/video generation is assumed.
