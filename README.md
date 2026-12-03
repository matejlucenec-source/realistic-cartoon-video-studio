# Realistic Cartoon Video Studio

## Ako tu vznikne video (rýchly návod)

1. ChatGPT (alebo ty) vytvorí v repozitári priečinok `projects/<nazov>/` s tromi súbormi: `project.json`, `script.json`, `scenes.json`.
   Presný návod pre ChatGPT je v **CHATGPT.md**; denný plán pre ChatGPT (Legends + Stickman o 5:12) je v **DAILY_CHATGPT.md**: povedz mu „prečítaj CHATGPT.md a sprav video o …“.
2. Hneď ako sa súbory uložia do vetvy `main`, GitHub sám spustí **Make video** a video vyrobí (zadarmo, pár minút).
3. Video stiahneš: repozitár → **Actions** → posledný beh „Make video“ → dole **Artifacts** → `videos-…` (zip s MP4).
4. Jednorazovo: v **Settings → Secrets and variables → Actions** pridaj secret `GOOGLE_TTS_KEY` s Google kľúčom na hlas.

Engine je v priečinku `kreslene/` (rovnaký ako v repozitári kreslene-videa). Ukážkový projekt: `projects/example_tickle_en/`.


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

## Technical foundation and next steps

- Imported AI Content Studio engine: FastAPI, persistent job queue, selected Next.js UI, WaveSpeed image generation and Gemini TTS client.
- FFmpeg: scene assembly and gentle pan/zoom motion for the current cartoon pilot.
- Character bible + scene manifest: repeat exact designs in each prompt; persistent reference-image conditioning is still needed for reliable identity.
- Next production stages: character/dialogue voices, music and sound effects, subtitle timing, vertical Short export, and stronger character-reference control.
- Optional offline TTS (Kokoro/Piper) and Whisper subtitle alignment remain planned.

## Current cartoon production pilot

The repository now also contains a connected cartoon production route for the approved `The Umbrella Mix-Up` story. It creates one illustrated scene image per storyboard scene through WaveSpeed, applies subtle camera movement with FFmpeg, optionally generates narration with Gemini TTS, and assembles a 16:9 episode and a center-cropped 45-second 9:16 Short. Start the backend from `engine/` with `python server/main.py`, run the frontend from `engine/web/`, then open `/cartoon`. WaveSpeed and FFmpeg are required; Gemini TTS is optional. See `engine/INTEGRATION_STATUS.md` for setup and exact limitations.

This is a first working-path implementation, not a verified production deployment: no live API render or frontend build has been run here. Independently generated images can vary between scenes; character-reference conditioning, character animation, dialogue voices, music and subtitles remain future work. The Short is currently a center-cropped extract, not a custom vertical edit. Cloud image generation may incur provider charges.

## Project map

- `docs/PRODUCT_SPEC.md` — product and UX requirements.
- `docs/PIPELINE.md` — production pipeline and integration plan.
- `stories/IDEA_BACKLOG.md` — original story concepts.
- `stories/001_the_umbrella_mixup/` — first pilot story package.

## Approval rule

The interface must keep separate actions for **Suggest stories**, **Prepare script**, **Approve script**, and **Create video**. Never start paid or cloud generation implicitly.
