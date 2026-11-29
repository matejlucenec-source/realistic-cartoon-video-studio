"""Render approved scene stills into an MP4 using FFmpeg zoom/pan motion."""
from __future__ import annotations
import argparse, json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)

def render(manifest: Path, assets: Path, output: Path, width: int, height: int, fps: int) -> None:
    data = json.loads(manifest.read_text(encoding="utf-8"))
    output.parent.mkdir(parents=True, exist_ok=True)
    clips = output.parent / "scene_clips"
    clips.mkdir(exist_ok=True)
    concat = output.parent / "concat.txt"
    rows = []
    for index, scene in enumerate(data["scenes"]):
        sid, duration = scene["scene_id"], float(scene["duration_seconds"])
        source = assets / f"{sid}.png"
        if not source.exists(): raise FileNotFoundError(f"Missing approved artwork: {source}")
        clip = clips / f"{sid}.mp4"
        frames = max(1, round(duration * fps))
        # Scale/crop to fill the canvas, then use a subtle Ken Burns push-in.
        vf = (f"scale={width*1.12}:{height*1.12}:force_original_aspect_ratio=increase,"
              f"crop={width*1.12}:{height*1.12},"
              f"zoompan=z='min(zoom+0.00035,1.06)':d={frames}:"
              f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
              f"s={width}x{height}:fps={fps},format=yuv420p")
        run(["ffmpeg","-y","-loop","1","-i",str(source),"-t",str(duration),
             "-vf",vf,"-r",str(fps),"-an","-c:v","libx264","-pix_fmt","yuv420p",str(clip)])
        rows.append(f"file '{clip.as_posix()}'")
    concat.write_text("\n".join(rows)+"\n", encoding="utf-8")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),
         "-c:v","libx264","-pix_fmt","yuv420p","-r",str(fps),str(output)])
    print(f"Rendered silent picture track: {output}")

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",type=Path,default=ROOT/"stories/001_the_umbrella_mixup/SCENES.json")
    p.add_argument("--assets",type=Path,default=ROOT/"assets/generated/001_the_umbrella_mixup")
    p.add_argument("--output",type=Path,default=ROOT/"work/001_the_umbrella_mixup/picture_16x9.mp4")
    p.add_argument("--width",type=int,default=1920); p.add_argument("--height",type=int,default=1080)
    p.add_argument("--fps",type=int,default=24)
    a=p.parse_args(); render(a.manifest,a.assets,a.output,a.width,a.height,a.fps)
