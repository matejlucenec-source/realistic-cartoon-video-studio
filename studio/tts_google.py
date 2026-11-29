"""Google Cloud Text-to-Speech REST adapter using a key from the environment."""
from __future__ import annotations

import argparse
import base64
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
TTS_URL = "https://texttospeech.googleapis.com/v1/text:synthesize"


def synthesize(manifest: Path, output_dir: Path) -> None:
    load_dotenv(ROOT / ".env")
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise SystemExit(
            "Missing GOOGLE_API_KEY. Set it in the environment or local .env; "
            "never commit the key."
        )

    config = json.loads((ROOT / "config/voices.json").read_text(encoding="utf-8"))
    data = json.loads(manifest.read_text(encoding="utf-8"))
    output_dir.mkdir(parents=True, exist_ok=True)

    for item in data["segments"]:
        voice_name = config["voices"].get(item["speaker"])
        if not voice_name:
            raise ValueError(f"No configured voice for speaker: {item['speaker']}")

        payload = {
            "input": {"text": item["text"]},
            "voice": {
                "languageCode": data.get("language_code", config["language_code"]),
                "name": voice_name,
            },
            "audioConfig": {
                "audioEncoding": "MP3",
                "speakingRate": float(config.get("speaking_rate", 1.0)),
                "pitch": float(config.get("pitch", 0.0)),
            },
        }
        request = urllib.request.Request(
            TTS_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json; charset=utf-8",
                "X-goog-api-key": api_key,
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=90) as response:
                result = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            # Do not print request headers or the API key.
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(
                f"Google TTS request failed (HTTP {exc.code}): {detail}"
            ) from None

        audio = result.get("audioContent")
        if not audio:
            raise RuntimeError("Google TTS response did not contain audioContent.")
        target = output_dir / f'{item["id"]}.mp3'
        target.write_bytes(base64.b64decode(audio))
        print(f"Wrote {target}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--manifest",
        type=Path,
        default=ROOT / "stories/001_the_umbrella_mixup/VOICE_SEGMENTS.json",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "work/001_the_umbrella_mixup/voice",
    )
    args = parser.parse_args()
    synthesize(args.manifest, args.output)
