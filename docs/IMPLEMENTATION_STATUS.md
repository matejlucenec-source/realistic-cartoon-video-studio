# Implementation status

## Implemented in this commit
- Google Cloud Text-to-Speech adapter reading credentials only from local environment.
- Explicit speaker-to-voice configuration for narrator, Maya, Ben and CafeOwner.
- Voice segment manifest for the approved pilot story.
- Story/artwork validation gate.
- FFmpeg still-image renderer producing a 16:9 silent picture track with subtle zoom motion.
- Ignore rules for secrets, local outputs and generated media.

## Not implemented yet
- Character reference-sheet and scene-art generation.
- Automated image generation provider.
- Audio stitching and timeline alignment.
- Whisper word-level subtitle generation and burn-in.
- Music/SFX mix and loudness checks.
- 9:16 Short extraction/reframing.
- Web interface and one-click orchestration.
- End-to-end render test with actual scene images and Google credentials.

## Agnes integration decision
The upstream Agnes repository has a larger application surface (server, core, frontend, Docker and utilities). This project does not vendor it wholesale in this slice: the story-first 2D workflow needs a smaller controlled pipeline, and upstream cloud inference is not a guaranteed free/local renderer. Reuse/adaptation should happen only after reviewing the exact modules and their dependency/license obligations.
