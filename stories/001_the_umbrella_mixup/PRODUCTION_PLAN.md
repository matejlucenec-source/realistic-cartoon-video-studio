# Production plan — The Umbrella Mix-Up

**Approval:** User approved the story on 2026-11-29.  
**Production state:** Ready for asset and voice generation setup; not rendered.

## Master deliverables

- YouTube master: 1920×1080, 16:9, 24 fps, H.264 MP4 + AAC audio.
- Vertical cut: 1080×1920, 9:16, 30–50 seconds, selected and re-edited from the master story.
- Use the same vertical file for YouTube Shorts and Instagram Reels.
- English narration and English burned-in captions; also export SRT.

## Art direction

- Friendly 2D storybook cartoon, clean hand-drawn outlines, softly textured painted backgrounds, warm expressive faces, simple readable shapes.
- Contemporary small-town setting; rainy day palette of muted blue-grey with warm cafe amber.
- Not photorealistic, not 3D, not horror, no gritty crime-comic look.
- Keep character model sheets as image references for every scene.
- Do not render text inside generated images; add titles, notes and captions in post.

## Character continuity lock

- Maya: late 20s, short dark curly hair, mustard-yellow raincoat, teal scarf, expressive eyebrows. Her umbrella is navy with a small white star sticker by the handle.
- Ben: early 30s, wavy brown hair, round glasses, forest-green jacket. His umbrella is navy with a small silver moon sticker by the handle.
- Cafe owner: middle-aged woman, warm smile, cream cardigan, dark apron.
- Keep clothing, hair, age, body proportions and umbrella identifiers identical in every appearance.

## Shot/asset plan

Create a distinct asset for each of the 11 scenes. Close-up inserts may be separate assets, not crops reused as a substitute for an entire scene.

1. S01 — Wide exterior: cozy cafe on a rainy street; Maya walks toward it, holding her teal scarf; yellow coat clearly visible.
2. S02 — Cafe entrance medium shot: two matching navy umbrellas beside the door; star and moon stickers both readable; Maya and Ben appear in separate beats.
3. S03 — Insert close-up: hands take the wrong navy umbrellas; unmistakable white star and silver moon sticker details.
4. S04 — Bus stop medium close-up: Maya turns the umbrella handle, sees the silver moon, confused expression; rainy street behind.
5. S05 — Office entrance medium close-up: Ben sees the white star on his umbrella, puzzled expression; office doorway behind.
6. S06 — Cafe counter over-shoulder: Maya writes a polite note; cafe owner in cream cardigan and dark apron in background.
7. S07 — Cafe door medium shot: a light gust moves a paper note beneath a menu as Ben enters; he writes his own note.
8. S08 — Wide exterior split-action composition: Maya approaches as Ben exits the opposite door; they pass without eye contact.
9. S09 — Alternating close-up pair: Maya and Ben each read a note and look mildly worried; maintain the same designs.
10. S10 — Cafe entrance medium two-shot: Maya and Ben arrive together, hold the mismatched umbrellas and recognize the mix-up.
11. S11 — Warm wide cafe-window shot: Maya and Ben share coffee; both umbrellas stand beside them with their correct stickers; rain eases outside.

## Motion plan

Use simple 2D motion rather than expensive full video generation:
- Parallax layers for foreground, characters and background.
- Subtle breathing, blinking, head turns and hand/umbrella pose changes.
- Rain loop outside; small paper flutter in S07.
- Slow camera pans/zooms only where motivated.
- Use purposeful cuts between wide, medium and insert shots.
- Do not repeat a scene image as a different scene. Intentional reuse is allowed only for a continuity shot and must be marked in the manifest.

## Voice and sound

- Narrator: warm, clear, conversational US English voice; moderate pace; friendly comic timing.
- Maya: young adult feminine voice, natural and lightly expressive.
- Ben: adult masculine voice, warm, slightly awkward.
- Cafe owner: mature feminine voice, brief and reassuring.
- Preferred provider: Google Cloud Text-to-Speech Chirp 3 HD if the user's own Google Cloud project and credentials are configured. Do not assume an API key or free quota exists.
- Fallback: Kokoro or Piper local voice. Edge TTS may be an optional no-key fallback if available.
- Generate separate WAV files per speaker/line, then align subtitles to final audio with Whisper.
- Music: light playful piano/marimba, ducked under speech.
- SFX: soft rain, cafe bell, umbrella opening, footsteps, paper flutter. Keep all SFX below dialogue.

## Quality checks before export

- 11/11 scene assets exist and have unique perceptual hashes unless intentionally reused.
- Character continuity and umbrella sticker continuity reviewed.
- Full voice track is intelligible; no clipping, long silence or abrupt cuts.
- Music ducking keeps speech clearly in front.
- Captions match final audio.
- Preview full video and vertical cut before declaring complete.
