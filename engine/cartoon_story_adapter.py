"""Adapter from this repository's approved story package to the upstream storyboard schema.

This deliberately does not call an image/video provider. It preserves scene timing and
character continuity anchors so a renderer can consume a stable, provider-neutral plan.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

CHARACTER_DESIGNS = {
    "Maya": "Maya, late-20s, short dark curly hair, mustard yellow raincoat, teal scarf; navy umbrella with a white star sticker",
    "Ben": "Ben, early-30s, wavy brown hair, round glasses, forest green jacket; navy umbrella with a silver moon sticker",
    "CafeOwner": "middle-aged woman, cream cardigan, dark apron",
}

def load_story(path: str | Path) -> dict[str, Any]:
    with open(path, "r", encoding="utf-8") as handle:
        story = json.load(handle)
    validate_story(story)
    return story

def validate_story(story: dict[str, Any]) -> None:
    if not isinstance(story, dict) or not story.get("title"):
        raise ValueError("Story package must contain a title.")
    scenes = story.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        raise ValueError("Story package must contain a non-empty scenes array.")
    seen = set()
    for scene in scenes:
        sid = scene.get("scene_id")
        if not sid or sid in seen:
            raise ValueError(f"Missing or duplicate scene_id: {sid!r}")
        seen.add(sid)
        if not isinstance(scene.get("duration_seconds"), (int, float)) or scene["duration_seconds"] <= 0:
            raise ValueError(f"{sid}: duration_seconds must be positive.")
        unknown = set(scene.get("characters", [])) - set(CHARACTER_DESIGNS)
        if unknown:
            raise ValueError(f"{sid}: unknown characters: {', '.join(sorted(unknown))}")

def to_upstream_storyboard(story: dict[str, Any]) -> dict[str, Any]:
    """Return the schema consumed by AutonomousStudioOrchestrator's renderer."""
    validate_story(story)
    scenes = []
    for index, scene in enumerate(story["scenes"], start=1):
        names = scene.get("characters", [])
        designs = [CHARACTER_DESIGNS[name] for name in names]
        anchors = scene.get("visual_anchor", "")
        visual = (
            f"2D hand-drawn storybook cartoon, clean rounded shapes, warm expressive faces. "
            f"Location: {scene.get('location', 'unspecified')}. "
            f"Shot: {scene.get('shot', 'medium shot')}. "
            f"Action: {scene.get('action', '')}. "
            f"Character continuity: {'; '.join(designs) if designs else 'No visible characters'}. "
            f"Scene-specific visual anchor: {anchors}. "
            "Keep character proportions, clothing, hair and umbrella stickers identical between scenes."
        )
        scenes.append({
            "scene_number": index,
            "scene_id": scene["scene_id"],
            "duration_estimate_sec": float(scene["duration_seconds"]),
            "narration": scene.get("narration") or scene.get("action", ""),
            "visual_description": visual,
            "characters": names,
        })
    return {
        "topic": story["title"],
        "title": story["title"],
        "hook": "Two nearly identical umbrellas. One very confusing day.",
        "duration": sum(s["duration_estimate_sec"] for s in scenes),
        "style": "2D storybook cartoon",
        "scenes": scenes,
        "status": "awaiting_approval",
        "source_story_id": story.get("story_id"),
        "aspect_ratio": story.get("aspect_ratio_master", "16:9"),
    }
