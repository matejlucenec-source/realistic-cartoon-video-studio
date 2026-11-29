"""Generate a 2D cartoon MP4 from a local approved story package.

Requires FFmpeg, WaveSpeed image generation and (optionally) Gemini TTS.
Images are generated independently with repeated character descriptions; exact visual
identity across generated frames is not guaranteed without a reference-image model.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path
from typing import Any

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

def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, capture_output=True, text=True)

def _narration_lines() -> list[str]:
    path = STORY_ROOT / "001_the_umbrella_mixup" / "VOICE_SCRIPT.md"
    text = path.read_text(encoding="utf-8")
    section = text.split("## Narrator", 1)[1].split("## Maya", 1)[0]
    return re.findall(r"^\d+\.\s*(.+)$", section, flags=re.MULTILINE)

def _scene_prompt(scene: dict[str, Any], story_title: str) -> str:
    names = scene.get("characters", [])
    characters = [CHARACTER_DESIGNS[n] for n in names if n in CHARACTER_DESIGNS]
    umbrellas = [UMBRELLA_DESIGNS[n] for n in names if n in UMBRELLA_DESIGNS]
    # Always restate the two signature umbrella designs whenever either character is visible.
    continuity = "; ".join(characters + umbrellas)
    return (
        "Single-frame 2D hand-drawn storybook cartoon illustration, polished TV animation "
        "background art, warm everyday-life comedy, clean linework, soft painterly shading, "
        "expressive readable poses, cinematic composition, consistent recurring character designs. "
        f"Story: {story_title}. Location: {scene.get('location','cafe')}. "
        f"Camera: {scene.get('shot','medium shot')}. Action: {scene.get('action','')}. "
        f"Scene-specific visual anchor: {scene.get('visual_anchor', '')}. "
        f"Character continuity: {continuity}. "
        "If both umbrellas are present, keep them both navy and distinguish the white star "
        "from the silver moon sticker. No captions, no lettering, no watermark."
    )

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
    gemini_key = config.get("GEMINI_API_KEY")
    if not wave_key:
        raise RuntimeError("Set WAVESPEED_API_KEY to generate cartoon scene images.")
    wave = WaveSpeedClient(wave_key)
    google = GoogleClient(config) if gemini_key else None
    image_model = config.get("WAVESPEED_IMAGE_MODEL", "black-forest-labs/flux-1.1-pro-ultra")

    output = ROOT / "workspace" / f"cartoon_{job_id}"
    output.mkdir(parents=True, exist_ok=True)
    narration = _narration_lines()
    segments = []
    for index, scene in enumerate(scenes):
        number = index + 1
        duration = float(scene.get("duration_seconds", 6))
        image_path = output / f"scene_{number:02d}.png"
        audio_path = output / f"scene_{number:02d}.wav"
        video_path = output / f"scene_{number:02d}.mp4"
        if progress:
            progress(f"Generating cartoon scene {number}/{len(scenes)}", 0.05 + 0.85 * index / len(scenes))
        prompt = _scene_prompt(scene, story.get("title", story_id))
        wave.text_to_image(image_model, prompt, str(image_path))
        if not image_path.is_file() or image_path.stat().st_size == 0:
            raise RuntimeError(f"Image provider returned no usable image for scene {number}.")

        line = narration[index] if index < len(narration) else "Sometimes, a little mix-up is the start of a good story."
        if google:
            google.generate_tts(line, str(audio_path), {"SPEAKER1": config.get("SPEAKER1", "Kore"), "CONTENT_STYLE": "Narration"})
            if not audio_path.is_file() or audio_path.stat().st_size == 0:
                raise RuntimeError(f"Gemini TTS returned no usable audio for scene {number}.")
        else:
            # No TTS key: create a silent bed so image-only preview remains a valid MP4.
            _run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=stereo", "-t", str(duration), str(audio_path)])

        _run([
            "ffmpeg", "-y", "-loop", "1", "-i", str(image_path), "-i", str(audio_path),
            "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,"
                   "zoompan=z='min(zoom+0.00035,1.08)':d=1:s=1920x1080:fps=24,format=yuv420p",
            "-af", "apad", "-t", str(duration), "-r", "24",
            "-c:v", "libx264", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", str(video_path)
        ])
        segments.append(video_path)

    concat_file = output / "concat.txt"
    concat_file.write_text("".join(f"file '{p.as_posix()}'\n" for p in segments), encoding="utf-8")
    final_path = output / "The_Umbrella_Mix-Up.mp4"
    _run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
          "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac",
          "-movflags", "+faststart", str(final_path)])
    if not final_path.is_file() or final_path.stat().st_size == 0:
        raise RuntimeError("FFmpeg did not produce the final MP4.")

    short_path = output / "The_Umbrella_Mix-Up_Short.mp4"
    _run([
        "ffmpeg", "-y", "-i", str(final_path), "-t", "45",
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30",
        "-c:v", "libx264", "-preset", "medium", "-crf", "21",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(short_path)
    ])
    if not short_path.is_file() or short_path.stat().st_size == 0:
        raise RuntimeError("FFmpeg did not produce the vertical Short.")
    return {
        "master": str(final_path.relative_to(ROOT)).replace("\\", "/"),
        "short": str(short_path.relative_to(ROOT)).replace("\\", "/"),
    }
