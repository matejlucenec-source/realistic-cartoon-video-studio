"""Validate story manifest and required scene artwork before rendering."""
import argparse, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def validate(manifest: Path, assets: Path) -> list[str]:
    data = json.loads(manifest.read_text(encoding="utf-8"))
    errors = []
    scenes = data.get("scenes", [])
    ids = [s.get("scene_id") for s in scenes]
    if not scenes: errors.append("No scenes defined.")
    if len(ids) != len(set(ids)): errors.append("Duplicate scene_id values.")
    for scene in scenes:
        sid = scene.get("scene_id", "UNKNOWN")
        image = assets / f"{sid}.png"
        if not image.is_file(): errors.append(f"Missing scene artwork: {image}")
    if data.get("status") != "approved_for_production":
        errors.append("Story is not marked approved_for_production.")
    return errors

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", type=Path, default=ROOT/"stories/001_the_umbrella_mixup/SCENES.json")
    p.add_argument("--assets", type=Path, default=ROOT/"assets/generated/001_the_umbrella_mixup")
    a = p.parse_args()
    problems = validate(a.manifest, a.assets)
    if problems:
        print("\n".join(f"ERROR: {x}" for x in problems)); raise SystemExit(1)
    print("Story manifest valid; all scene images are present.")
