# Realistic Cartoon Video Studio

A story-first 2D cartoon video studio for fictional, everyday-life stories.

## Workflow

1. Generate several original story concepts.
2. The user selects one.
3. Prepare and review the complete script, dialogue, characters and scene-by-scene storyboard.
4. The user explicitly approves the script.
5. Generate illustrated 2D scenes, narration, music, sound effects and subtitles.
6. Render one 16:9 YouTube episode.
7. Create one 9:16 Short from that finished episode and publish-ready export it for YouTube Shorts and Instagram Reels.

**No video is generated before the user approves the script.**

## Visual direction

- Simple 2D illustrated/cartoon storytelling.
- Everyday fictional situations, relationships, small misunderstandings, kindness, work, family, friendship and personal growth.
- Consistent recurring characters.
- Expressive poses and faces, readable staging, varied scenes and camera framing.
- No horror, crime, gore or photorealistic look.

## Planned technical foundation

- Agnes Video Generator: evaluate and integrate its MIT-licensed multi-shot pipeline and task handling. Upstream: https://github.com/lcy362/agnes-video-generator
- FFmpeg: assembly, audio mix, subtitles and final exports.
- Google Cloud Text-to-Speech Chirp 3 HD: optional primary narration provider, reusing the separate credential configuration from the user's existing workflow (never commit credentials).
- Kokoro/Piper: optional offline voice fallback.
- Whisper: word-level transcription/timing and subtitle alignment.
- Character bible + scene manifest: enforce character consistency and prevent accidental repeated stills.

## Important

The repository now includes an initial local production CLI: Google Cloud TTS segment synthesis, a story/artwork validation gate, and a basic FFmpeg 16:9 still-image renderer. It is not yet a one-click studio or complete video pipeline. See `docs/IMPLEMENTATION_STATUS.md` and `studio/README.md` for exact implemented and missing parts. The upstream project requires an Agnes AI API key for cloud video generation; "free app" does not mean model inference is local or guaranteed unlimited.

## Project map

- `docs/PRODUCT_SPEC.md` — product and UX requirements.
- `docs/PIPELINE.md` — production pipeline and integration plan.
- `stories/IDEA_BACKLOG.md` — original story concepts.
- `stories/001_the_umbrella_mixup/` — first pilot story package.

## Approval rule

The interface must keep separate actions for **Suggest stories**, **Prepare script**, **Approve script**, and **Create video**. Never start paid or cloud generation implicitly.
