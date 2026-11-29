# Product specification

## Product promise

A simple button-driven studio for original, fictional, everyday-life 2D cartoon stories. The user chooses a story and approves its script before production begins.

## User journey

1. **Suggest stories** — show 5 distinct ideas with title, one-line hook, premise, emotional payoff and estimated duration.
2. **Choose an idea** — user selects one concept.
3. **Prepare script** — generate narration, dialogue, character bible, scene list and visual prompts.
4. **Review** — user can edit/rewrite individual scenes and dialogue.
5. **Approve** — explicit approval is required before any video/image/audio generation that consumes external resources.
6. **Produce** — generate assets, voice, subtitles, sound design and final edit.
7. **Review render** — inspect scene coverage, repeated-image detection, speech clarity, subtitle alignment, clipping, silence and aspect ratio.
8. **Export** — one 16:9 YouTube master and one 9:16 cut-down used for both YouTube Shorts and Instagram Reels.

## Content rules

- Fictional, relatable, everyday stories.
- Themes: family, friendship, school, work, neighbours, small acts of kindness, misunderstandings, funny situations, learning and personal growth.
- No horror or crime direction by default.
- Original characters and plots; trend research is inspiration only, never copied scripts.
- The story must have a clear hook, setup, rising complication, emotional turn/payoff and satisfying ending.
- Dialogue should sound natural when read aloud in English.

## Visual rules

- 2D cartoon illustration, not photorealism.
- Keep character identity stable across shots using a character bible and reference images.
- Every scene must have a distinct visual purpose.
- Avoid repeating the same still unless it is a deliberate continuity shot.
- Use varied wide, medium and close-up compositions.
- Prefer simple animation: eye blinks, mouth swaps, arm/hand poses, body shifts, parallax, camera pans and gentle zooms.
- Do not pretend a still-image slideshow is full character animation. Label motion honestly.

## Audio rules

- English narration by default.
- Dialogue voices should be distinguishable and intelligible.
- Voice must remain clearly above music.
- Music is ducked under speech.
- Include restrained scene-specific sound effects.
- Generate word-level timings and align captions to the actual final voice audio.
- Google Cloud Chirp 3 HD is an optional provider; credentials remain outside Git.

## Export rules

- Long master: 16:9, YouTube-ready.
- Short master: 9:16, derived from the long episode's story and assets, reframed and re-edited for vertical viewing.
- The same vertical master is suitable for YouTube Shorts and Instagram Reels.
- Keep clean masters without platform watermarks.
