# AI Content Studio engine integration

This directory contains the upstream AI Content Studio backend modules imported from:
https://github.com/naqashafzal/AI-Content-Studio

The user's cartoon-video project remains the top-level product and story source. Existing story packages were preserved.

## Current integration state

Imported:
- pipeline.py, pipeline_shorts.py, agents.py, api_clients.py, config.py
- FastAPI server, generation router, queue, scheduler, database, security
- autonomous director/orchestrator, QA agent system, model gateway
- additional routers and media-processing engines
- upstream dependency lock and deployment configuration

Not yet integrated or validated:
- Next.js web application and its assets
- full upstream asset set (including the YuNet ONNX model)
- cartoon-specific storyboard-to-image generation and character-consistency adapter
- runtime installation, API connectivity, end-to-end MP4 render, and deployment

## Running the imported backend (after installing prerequisites)

From this directory:
```bash
python -m pip install -r requirements.lock
python server/main.py
```

The upstream app requires Python 3.12, FFmpeg and provider credentials. The backend expects `GEMINI_API_KEY` and, for WaveSpeed-backed media generation, `WAVESPEED_API_KEY`. The existing GitHub Actions secret `GOOGLE_API_KEY` is not automatically mapped to those application settings.

## Important source/license note

The upstream README states MIT, but the GitHub repository metadata reports `NOASSERTION` and the root tree did not contain a standard LICENSE file. The source has been kept attributed; license confirmation is still required before redistribution as a finished product.
