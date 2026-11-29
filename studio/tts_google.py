"""Google Cloud TTS adapter. Credentials are read only from the local environment."""
from __future__ import annotations
import argparse, json, os
from pathlib import Path
from google.cloud import texttospeech
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]

def synthesize(manifest: Path, output_dir: Path) -> None:
    load_dotenv(ROOT / ".env")
    config = json.loads((ROOT / "config/voices.json").read_text(encoding="utf-8"))
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if not os.getenv("GOOGLE_APPLICATION_CREDENTIALS"):
        raise SystemExit("Missing GOOGLE_APPLICATION_CREDENTIALS. Set it in a local .env; never commit the key.")
    client = texttospeech.TextToSpeechClient()
    output_dir.mkdir(parents=True, exist_ok=True)
    for item in data["segments"]:
        voice_name = config["voices"].get(item["speaker"])
        if not voice_name:
            raise ValueError(f"No configured voice for speaker: {item['speaker']}")
        synthesis_input = texttospeech.SynthesisInput(text=item["text"])
        voice = texttospeech.VoiceSelectionParams(
            language_code=data.get("language_code", config["language_code"]),
            name=voice_name,
        )
        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.MP3,
            speaking_rate=float(config.get("speaking_rate", 1.0)),
            pitch=float(config.get("pitch", 0.0)),
        )
        response = client.synthesize_speech(
            input=synthesis_input, voice=voice, audio_config=audio_config
        )
        target = output_dir / f'{item["id"]}.mp3'
        target.write_bytes(response.audio_content)
        print(f"Wrote {target}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=ROOT/"stories/001_the_umbrella_mixup/VOICE_SEGMENTS.json")
    parser.add_argument("--output", type=Path, default=ROOT/"work/001_the_umbrella_mixup/voice")
    args = parser.parse_args()
    synthesize(args.manifest, args.output)
