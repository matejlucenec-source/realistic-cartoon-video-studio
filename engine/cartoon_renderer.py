"""Render the approved cartoon with Google's Gemini Omni video and Gemini TTS."""
from __future__ import annotations

import json
import os
import re
import subprocess
import time
import urllib.request
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont
from google import genai

from config import load_config
from api_clients import GoogleClient
from cartoon_story_adapter import load_story

ROOT = Path(__file__).resolve().parent
STORY_ROOT = ROOT.parent / "stories"
CHARACTER_DESIGNS = {
    "Maya": "Maya, late-20s, short dark curly hair, mustard yellow raincoat, teal scarf",
    "Ben": "Ben, early-30s, wavy brown hair, round glasses, forest green jacket",
    "CafeOwner": "middle-aged woman, cream cardigan, dark apron",
}
UMBRELLA_DESIGNS = {
    "Maya": "navy umbrella with a clearly visible white star sticker",
    "Ben": "navy umbrella with a clearly visible silver moon sticker",
}
DIALOGUE = [
    ("Narrator", "It was one of those mornings when the rain seemed to have a personal problem with everyone."),
    ("Maya", "Coffee first. Everything else later."),
    ("Ben", "Thanks. Have a good one!"),
    ("Maya", "A moon? Mine has a star."),
    ("Ben", "That's not my moon."),
    ("Maya", "Oh, come on!"),
    ("Ben", "Sorry about the umbrella mix-up. I think I owe you a coffee."),
    ("Narrator", "They missed each other by less than ten seconds."),
    ("Maya", "I was only trying to return it."),
    ("Ben", "I think we owe each other an apology."),
    ("CafeOwner", "Coffee's on the house. You two look like a story."),
]
VOICE_CONFIG = {
    "Narrator": ("CARTOON_NARRATOR_VOICE", "Kore"),
    "Maya": ("CARTOON_MAYA_VOICE", "Aoede"),
    "Ben": ("CARTOON_BEN_VOICE", "Puck"),
    "CafeOwner": ("CARTOON_OWNER_VOICE", "Autonoe"),
}


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, capture_output=True, text=True)


def _duration(path: Path) -> float:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        check=True, capture_output=True, text=True,
    )
    return max(1.0, float(result.stdout.strip()))


def _download_gemini_video(uri: str, api_key: str, output_path: Path) -> None:
    separator = "&" if "?" in uri else "?"
    request = urllib.request.Request(f"{uri}{separator}alt=media")
    request.add_header("x-goog-api-key", api_key)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(request, timeout=480) as response, output_path.open("wb") as handle:
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            handle.write(chunk)


def _generate_motion_video(client, model: str, prompt: str, api_key: str, path: Path) -> None:
    # Gemini Omni returns an actual generated video asset; never substitute a still image.
    interaction = client.interactions.create(
        model=model,
        input=[{"type": "text", "text": prompt}],
        response_format={
            "type": "video",
            "aspect_ratio": "16:9",
            "duration": "8s",
            "delivery": "uri",
        },
    )
    video = getattr(interaction, "output_video", None)
    uri = getattr(video, "uri", None) if video else None
    if not uri:
        raise RuntimeError(f"Gemini video generation returned no video asset: {interaction}")
    _download_gemini_video(uri, api_key, path)
    if not path.is_file() or path.stat().st_size == 0:
        raise RuntimeError("Gemini video asset download was empty.")


def _scene_prompt(scene: dict[str, Any], story_title: str) -> str:
    names = scene.get("characters", [])
    characters = [CHARACTER_DESIGNS[n] for n in names if n in CHARACTER_DESIGNS]
    umbrellas = [UMBRELLA_DESIGNS[n] for n in names if n in UMBRELLA_DESIGNS]
    continuity = "; ".join(characters + umbrellas)
    outdoor = "Visible natural rain falling and splashing." if "street" in scene.get("location", "").lower() or "exterior" in scene.get("location", "").lower() or "bus" in scene.get("location", "").lower() else "Warm cafe ambience."
    return (
        "Create an actual moving 2D storybook cartoon animation, not a still image or slideshow. "
        "High-quality cinematic family animation with fluid character movement, blinking, expressive "
        "facial changes, head turns, hand gestures, walking, umbrella handling and natural body motion. "
        "Use a continuous 8-second shot with gentle camera movement. "
        f"Story: {story_title}. Location: {scene.get('location', 'cafe')}. "
        f"Shot: {scene.get('shot', 'medium shot')}. Action: {scene.get('action', '')}. "
        f"Visual anchor: {scene.get('visual_anchor', '')}. Character designs: {continuity}. "
        "Keep faces, hair, clothing and proportions consistent. Maya's umbrella is navy with a white star; "
        "Ben's is navy with a silver moon. " + outdoor +
        " Add synchronized natural environmental sound: rain, footsteps, cafe room tone as appropriate. "
        "No text, captions, logos or watermarks."
    )


def _caption_png(path: Path, speaker: str, text: str) -> None:
    image = Image.new("RGBA", (1920, 180), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((72, 16, 1848, 164), radius=28,
                           fill=(8, 14, 24, 220), outline=(255, 255, 255, 110), width=2)
    name_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
    text_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 38)
    draw.text((118, 32), speaker.upper(), font=name_font, fill=(255, 211, 112, 255))
    rows, current = [], ""
    for word in text.split():
        candidate = (current + " " + word).strip()
        if draw.textbbox((0, 0), candidate, font=text_font)[2] > 1600 and current:
            rows.append(current)
            current = word
        else:
            current = candidate
    if current:
        rows.append(current)
    for index, row in enumerate(rows[:2]):
        draw.text((118, 76 + index * 43), row, font=text_font, fill=(255, 255, 255, 255))
    image.save(path)


def render_story(story_id: str, job_id: str, progress=None) -> dict[str, str]:
    if not re.fullmatch(r"[a-z0-9_]+", story_id):
        raise ValueError("Invalid story id.")
    scenes_path = STORY_ROOT / story_id / "SCENES.json"
    if not scenes_path.is_file():
        raise FileNotFoundError(f"Story package not found: {story_id}")
    story = load_story(scenes_path)
    scenes = story.get("scenes", [])
    if not scenes:
        raise ValueError("Story has no scenes.")

    config = load_config()
    api_key = config.get("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError("Google Gemini API key missing at backend runtime.")
    model = config.get("GEMINI_VIDEO_MODEL") or os.getenv("GEMINI_VIDEO_MODEL", "gemini-omni-1.2-flash")
    video_client = genai.Client(api_key=api_key)
    speech_client = GoogleClient({**config, "GEMINI_API_KEY": api_key})

    output = ROOT / "workspace" / f"cartoon_{job_id}"
    output.mkdir(parents=True, exist_ok=True)
    segments: list[Path] = []

    for index, scene in enumerate(scenes):
        number = index + 1
        raw_video = output / f"scene_{number:02d}_gemini.mp4"
        voice_path = output / f"scene_{number:02d}_voice.wav"
        caption_path = output / f"scene_{number:02d}_caption.png"
        final_scene = output / f"scene_{number:02d}.mp4"
        speaker, line = DIALOGUE[min(index, len(DIALOGUE) - 1)]
        if progress:
            progress(f"Gemini Omni animation + Gemini TTS voice + subtitles: scene {number}/{len(scenes)}",
                     0.05 + 0.88 * index / len(scenes))

        _generate_motion_video(video_client, model, _scene_prompt(scene, story.get("title", story_id)), api_key, raw_video)
        voice_key, default_voice = VOICE_CONFIG[speaker]
        voice_name = config.get(voice_key, default_voice)
        speech_client.generate_tts(line, str(voice_path), {"SPEAKER1": voice_name, "CONTENT_STYLE": "Story"})
        if not voice_path.is_file() or voice_path.stat().st_size == 0:
            raise RuntimeError(f"Gemini TTS returned no speech audio for scene {number}.")
        _caption_png(caption_path, speaker, line)

        duration = max(_duration(raw_video), _duration(voice_path) + 1.0)
        # Keep Gemini's generated scene audio and mix the dedicated Gemini character voice over it.
        _run([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(raw_video),
            "-i", str(voice_path), "-loop", "1", "-i", str(caption_path),
            "-filter_complex",
            "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080[v0];"
            "[v0][2:v]overlay=0:900:shortest=1,format=yuv420p[v];"
            "[0:a]volume=0.32[amb];[1:a]volume=1.0[voice];[amb][voice]amix=inputs=2:duration=longest:dropout_transition=2[a]",
            "-map", "[v]", "-map", "[a]", "-t", f"{duration:.2f}",
            "-r", "24", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(final_scene),
        ])
        segments.append(final_scene)

    concat_file = output / "concat.txt"
    concat_file.write_text("".join(f"file '{p.as_posix()}'\n" for p in segments), encoding="utf-8")
    final_path = output / "The_Umbrella_Mix-Up.mp4"
    _run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
          "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-c:a", "aac",
          "-b:a", "192k", "-movflags", "+faststart", str(final_path)])
    if not final_path.is_file() or final_path.stat().st_size == 0:
        raise RuntimeError("FFmpeg did not produce the final MP4.")

    short_path = output / "The_Umbrella_Mix-Up_Short.mp4"
    _run(["ffmpeg", "-y", "-i", str(final_path), "-t", "45",
          "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30",
          "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
          "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(short_path)])
    return {
        "master": str(final_path.relative_to(ROOT)).replace("\\", "/"),
        "short": str(short_path.relative_to(ROOT)).replace("\\", "/"),
    }
