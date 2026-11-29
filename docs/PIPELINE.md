# Production pipeline

## Current state

This is the implementation plan and story package scaffold. The repository is not yet a functioning renderer. The Agnes upstream repository has not been copied into this project yet.

## Proposed stages

1. `trend_research`: collect popular broad themes and audience questions; record source links and dates. Use only as inspiration.
2. `story_ideas`: create original premises and rank hook, relatability, emotional payoff and visual simplicity.
3. `script`: write narration and dialogue with target duration and scene beats.
4. `character_bible`: define immutable character appearance, clothing, palette and personality.
5. `storyboard`: create a scene manifest with unique scene IDs, framing, action, emotion, background and prompt.
6. `assets`: create character references and one image/video asset per scene; store hashes to detect unintended duplicates.
7. `voice`: synthesize English narration/dialogue.
8. `timing`: transcribe final audio with Whisper and align word-level captions.
9. `sound_design`: add music and scene-specific SFX; duck music under speech.
10. `edit`: assemble scene clips, transitions, captions, voice and sound.
11. `qa`: verify every scene has an asset, detect duplicates, inspect audio peaks/loudness, silence, caption timing and final duration.
12. `exports`: render 16:9 master and derive one vertical 9:16 Short for both platforms.

## Upstream projects

### Agnes Video Generator

- Repository: https://github.com/lcy362/agnes-video-generator
- License: MIT (retain copyright and license notice when reusing code).
- Capabilities described upstream: multi-shot stories, TTS narration, word-level subtitles, reference images, task resume and FFmpeg-based output.
- Cloud generation uses Agnes AI; a free API key is still required and the shared queue can be busy.
- Integration plan: vendor or adapt the multi-shot/task/audio/subtitle components after dependency and API review. Replace horror/photorealistic defaults with our 2D cartoon style. Do not import secrets or user data.

### Existing voice workflow

The separate Claude repository is reference-only and must remain untouched. Reimplement compatible provider interfaces in this repository, especially Google Cloud Chirp 3 HD, optional Kokoro/Piper fallback, Whisper timing and audio normalization. Never read, copy or commit the user's private API key. Ask the user to configure credentials locally or through environment variables.

## Quality gates

A render is not publishable unless:
- Every planned scene has a distinct asset or an explicitly approved intentional reuse.
- Main characters match the character bible.
- Narration is intelligible and not clipped.
- Music does not mask speech.
- Captions match spoken words and do not appear early/late.
- There are no accidental black frames, frozen sections or long dead-air gaps.
- Long and vertical exports have correct dimensions and playable audio.
- A human preview/approval is available before publishing.
