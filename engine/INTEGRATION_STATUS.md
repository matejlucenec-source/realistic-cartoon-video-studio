# AI Content Studio engine integration

Selected backend and frontend modules are imported from:
https://github.com/naqashafzal/AI-Content-Studio

The top-level story packages remain the source of truth. The separate `kreslene-videa` repository has not been changed.

## Implemented in this repository

- Imported selected upstream backend modules, FastAPI app, generation APIs, queue, database, security, orchestration, media engines and selected Next.js frontend.
- Added `cartoon_story_adapter.py` to validate and map story scene packages to the upstream storyboard schema.
- Added `cartoon_renderer.py`: generates one cartoon still per scene through WaveSpeed, adds slow Ken Burns-style camera movement with FFmpeg, synthesizes narrator audio through Gemini TTS for all 11 scenes; silent exports are rejected, and assembles a 16:9 MP4 and a center-cropped 45-second 9:16 Short.
- Added `server/routers/cartoon.py` and registered it at `POST /api/cartoon/{story_id}`; the persistent job queue accepts the cartoon worker.
- Added the `/cartoon` frontend page and sidebar navigation entry for the approved pilot story.
- Added `GOOGLE_API_KEY` as an environment fallback for `GEMINI_API_KEY`; the app never returns key values to the browser.

## Run locally

From `engine/`:
```bash
python -m pip install -r requirements.lock
python server/main.py
```
Run the Next.js frontend from `engine/web/` after installing its package dependencies.

Required for cartoon image generation:
- `WAVESPEED_API_KEY` (or `WAVESPEED_AI_KEY`) for scene illustrations
- `GEMINI_API_KEY` or `GOOGLE_API_KEY` for spoken narration on all 11 scenes
- FFmpeg available on the backend PATH

The Docker Compose backend forwards these four environment variable names from the host `.env` into the container. The keys must exist in the runtime environment (or be saved through the authenticated Settings page); GitHub Actions secrets do not automatically reach a separately hosted Docker server.

Open the frontend `/cartoon` route, sign in, and start the already-approved `001_the_umbrella_mixup` story. The API route is `POST /api/cartoon/001_the_umbrella_mixup`. Job status is read through the existing `/api/generate/status/{job_id}` endpoint. The generated files are placed in `engine/workspace/cartoon_<job_id>/` as `The_Umbrella_Mix-Up.mp4` and `The_Umbrella_Mix-Up_Short.mp4`.

## Known limitations — not production-certified

- Images are generated independently from repeated text descriptions. This encourages continuity but does **not** guarantee identical faces, clothing details or umbrella placement across scenes; persistent reference-image conditioning is still needed for strong character consistency.
- Motion is a slow pan/zoom over each generated still, not character animation or lip-sync.
- Narration currently uses the narrator lines from the story voice script; individual character dialogue, music, sound effects and subtitle timing are not yet wired into this route. The vertical Short is currently a center-cropped first 45 seconds of the master, not a separately edited vertical storyboard.
- Silent fallback is disabled: the renderer stops with a clear error when Gemini credentials are missing or TTS returns an empty audio file.
- GitHub Actions has verified the frontend build and Python compilation/story-adapter tests on earlier commits. The current commit also adds isolated tests for loading `GOOGLE_API_KEY` as Gemini TTS credentials and `WAVESPEED_API_KEY` into the backend config; its CI run is pending. No paid provider call, end-to-end MP4 render, or deployment to a live server has been performed.
- Decorative public web assets and the full upstream model asset set (including the YuNet ONNX model) are not imported. Selected upstream tests and support files are preserved under `engine/upstream_tests/` and `engine/upstream_*`.

## Adapter test

`engine/tests/test_cartoon_story_adapter.py` contains standard-library tests. Run from the `engine/` directory:
```bash
python -m unittest discover -s tests -v
```
The tests run in GitHub Actions on pushes and pull requests.

## Source/license note

The upstream README states MIT, but GitHub repository metadata reports `NOASSERTION` and the root tree did not contain a standard LICENSE file. Confirm licensing before redistributing the combined project.
