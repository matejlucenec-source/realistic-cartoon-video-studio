"""Render the approved cartoon story with WaveSpeed motion video and Gemini speech.

The production path deliberately uses the providers configured in the Studio runtime:
WaveSpeed text-to-video for moving scenes and Google's Gemini TTS for dialogue.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

from config import load_config
from api_clients import GoogleClient, WaveSpeedClient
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
# Scene dialogue is paired with the story's established character designs.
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
    "Narrator": "CARTOON_NARRATOR_VOICE",
    "Maya": "CARTOON_MAYA_VOICE",
    "Ben": "CARTOON_BEN_VOICE",
    "CafeOwner": "CARTOON_OWNER_VOICE",
}
DEFAULT_VOICES = {
    "Narrator": "Kore",
    "Maya": "Aoede",
    "Ben": "Puck",
    "CafeOwner": "Autonoe",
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


def _scene_prompt(scene: dict[str, Any], story_title: str) -> str:
    names = scene.get("characters", [])
    characters = [CHARACTER_DESIGNS[n] for n in names if n in CHARACTER_DESIGNS]
    umbrellas = [UMBRELLA_DESIGNS[n] for n in names if n in UMBRELLA_DESIGNS]
    continuity = "; ".join(characters + umbrellas)
    return (
        "Create a moving 2D animated cartoon shot, not a still image. "
        "Warm cinematic family animation, hand-drawn storybook look, fluid natural body motion, "
        "expressive faces, blinking, head turns, hand gestures, walking and umbrella movement "
        "where appropriate. Camera movement is gentle and cinematic. "
        f"Story: {story_title}. Location: {scene.get('location', 'cafe')}. "
        f"Shot: {scene.get('shot', 'medium shot')}. Action: {scene.get('action', '')}. "
        f"Visual anchor: {scene.get('visual_anchor', '')}. Character continuity: {continuity}. "
        "Keep character appearance consistent. Keep Maya's umbrella navy with a white star "
        "and Ben's umbrella navy with a silver moon. Rain should visibly fall in outdoor scenes. "
        "No text, captions, logos or watermarks."
    )


def _caption_png(path: Path, speaker: str, text: str) -> None:
    image = Image.new("RGBA", (1920, 180), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((72, 16, 1848, 164), radius=28,
                           fill=(8, 14, 24, 220), outline=(255, 255, 255, 110), width=2)
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    bold_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    name_font = ImageFont.truetype(bold_path, 28)
    text_font = ImageFont.truetype(font_path, 38)
    draw.text((118, 32), speaker.upper(), font=name_font, fill=(255, 211, 112, 255))
    words, rows, current = text.split(), [], ""
    for word in words:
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
    story_dir = STORY_ROOT / story_id
    scenes_path = story_dir / "SCENES.json"
    if not scenes_path.is_file():
        raise FileNotFoundError(f"Story package not found: {story_id}")
    story = load_story(scenes_path)
    scenes = story.get("scenes", [])
    if not scenes:
        raise ValueError("Story has no scenes.")

    config = load_config()
    wave_key = config.get("WAVESPEED_API_KEY") or config.get("WAVESPEED_AI_KEY")
    google_key = config.get("GEMINI_API_KEY")
    if not wave_key:
        raise RuntimeError("WaveSpeed API key missing at backend runtime. Configure WAVESPEED_API_KEY in the private Studio settings or server environment.")
    if not google_key:
        raise RuntimeError("Google Gemini API key missing at backend runtime. Configure GOOGLE_API_KEY or GEMINI_API_KEY in private Studio settings or server environment.")

    wave = WaveSpeedClient(wave_key)
    google = GoogleClient(config)
    video_model = config.get("WAVESPEED_VIDEO_MODEL", "wavespeed-ai/ltx-2.3-text-to-video")
    output = ROOT / "workspace" / f"cartoon_{job_id}"
    output.mkdir(parents=True, exist_ok=True)
    segments: list[Path] = []

    for index, scene in enumerate(scenes):
        number = index + 1
        scene_video = output / f"scene_{number:02d}_motion.mp4"
        voice_path = output / f"scene_{number:02d}_voice.wav"
        caption_path = output / f"scene_{number:02d}_caption.png"
        final_scene = output / f"scene_{number:02d}.mp4"
        speaker, line = DIALOGUE[min(index, len(DIALOGUE) - 1)]
        if progress:
            progress(f"WaveSpeed animation + Gemini voice + subtitles: scene {number}/{len(scenes)}",
                     0.05 + 0.88 * index / len(scenes))

        # Real text-to-video generation: no still-image fallback.
        wave.text_to_video(video_model, _scene_prompt(scene, story.get("title", story_id)),
                           str(scene_video), "16:9")
        if not scene_video.is_file() or scene_video.stat().st_size == 0:
            raise RuntimeError(f"WaveSpeed returned no moving video for scene {number}.")

        voice_name = config.get(VOICE_CONFIG[speaker], DEFAULT_VOICES[speaker])
        google.generate_tts(
            line, str(voice_path),
            {"SPEAKER1": voice_name, "CONTENT_STYLE": "Story"},
        )
        if not voice_path.is_file() or voice_path.stat().st_size == 0:
            raise RuntimeError(f"Gemini TTS returned no speech audio for scene {number}.")

        _caption_png(caption_path, speaker, line)
        clip_duration = max(_duration(scene_video), _duration(voice_path) + 1.2)
        # Loop only to cover a longer spoken line; video remains genuinely generated motion.
        _run([
            "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(scene_video),
            "-i", str(voice_path), "-loop", "1", "-i", str(caption_path),
            "-filter_complex",
            "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080[v0];"
            "[v0][2:v]overlay=0:900:shortest=1,format=yuv420p[v]",
            "-map", "[v]", "-map", "1:a", "-t", f"{clip_duration:.2f}",
            "-r", "24", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(final_scene),
        ])
        if not final_scene.is_file() or final_scene.stat().st_size == 0:
            raise RuntimeError(f"Could not assemble animated scene {number}.")
        segments.append(final_scene)

    concat_file = output / "concat.txt"
    concat_file.write_text("".join(f"file '{p.as_posix()}'\n" for p in segments), encoding="utf-8")
    final_path = output / "The_Umbrella_Mix-Up.mp4"
    _run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(final_path),
    ])
    if not final_path.is_file() or final_path.stat().st_size == 0:
        raise RuntimeError("FFmpeg did not produce the final MP4.")

    short_path = output / "The_Umbrella_Mix-Up_Short.mp4"
    _run([
        "ffmpeg", "-y", "-i", str(final_path), "-t", "45",
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(short_path),
    ])
    if not short_path.is_file() or short_path.stat().st_size == 0:
        raise RuntimeError("FFmpeg did not produce the vertical Short.")
    return {
        "master": str(final_path.relative_to(ROOT)).replace("\\", "/"),
        "short": str(short_path.relative_to(ROOT)).replace("\\", "/"),
    }
