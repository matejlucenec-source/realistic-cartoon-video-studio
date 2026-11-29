# AI Content Studio engine integration

This directory contains selected backend and frontend modules imported from:
https://github.com/naqashafzal/AI-Content-Studio

The cartoon-video project remains the top-level product and story source. Existing story packages were preserved.

## Imported

- Backend: pipeline.py, pipeline_shorts.py, agents.py, api_clients.py, config.py
- FastAPI server, generation router, queue, scheduler, database, security
- Autonomous director/orchestrator, QA agent system, model gateway
- Additional routers and media-processing engines
- Selected Next.js frontend: app shell, home/studio/settings pages, shared components, config context and API helpers
- Upstream dependency lock and deployment configuration
- `cartoon_story_adapter.py`: validates this project's scene package and maps the 11-scene story to the upstream storyboard field names while retaining character/umbrella continuity prompts

## Still incomplete / not verified

- Remaining upstream frontend routes, public assets and full upstream asset set (including the YuNet ONNX model)
- A true cartoon image-generation adapter with persistent character references; the current story adapter only creates prompts/schema data
- Wiring the adapter into the FastAPI job/approval/render endpoints
- Runtime dependency installation, provider connectivity, end-to-end MP4 rendering and deployment
- The imported upstream renderer's fallback is a storyboard text card, not a finished character-animated cartoon

## Adapter test

A small standard-library unittest suite is at `tests/test_cartoon_story_adapter.py`. Run from the repository root after installing Python:
```bash
python -m unittest discover -s engine/tests -v
```
These tests have been added but have not been executed in this environment.

## Running the imported backend (after installing prerequisites)

From this directory:
```bash
python -m pip install -r requirements.lock
python server/main.py
```

The upstream app requires Python 3.12, FFmpeg and provider credentials. The backend expects `GEMINI_API_KEY` and, for WaveSpeed-backed media generation, `WAVESPEED_API_KEY`. The existing GitHub Actions secret `GOOGLE_API_KEY` is not automatically mapped to those application settings.

## Important source/license note

The upstream README states MIT, but the GitHub repository metadata reports `NOASSERTION` and the root tree did not contain a standard LICENSE file. License confirmation is still required before redistribution as a finished product.
