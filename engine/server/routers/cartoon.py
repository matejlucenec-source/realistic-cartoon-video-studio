"""Cartoon story production endpoints."""
import json
from fastapi import APIRouter, HTTPException
from server.core.queue import create_job, submit_to_queue, update_job, _JOBS
from cartoon_renderer import render_story

router = APIRouter()

def run_cartoon_task(job_id: str, story_id: str):
    update_job(job_id, status="running", step="Preparing cartoon production", progress=0.01)
    try:
        job = _JOBS[job_id]
        stop_event = job.get("stop_event")
        def progress(step, value):
            if stop_event and stop_event.is_set():
                raise InterruptedError("Cartoon render cancelled.")
            update_job(job_id, step=step, progress=value)
        paths = render_story(story_id, job_id, progress)
        update_job(job_id, status="completed", step="Cartoon MP4 and Short ready", progress=1.0, result=json.dumps(paths))
    except InterruptedError as exc:
        update_job(job_id, status="cancelled", error=str(exc))
    except Exception as exc:
        update_job(job_id, status="failed", error=str(exc))

@router.post("/{story_id}")
def create_cartoon_video(story_id: str):
    if story_id != "001_the_umbrella_mixup":
        raise HTTPException(status_code=404, detail="Unknown approved story.")
    job_id = create_job("Cartoon: The Umbrella Mix-Up")
    submit_to_queue(run_cartoon_task, job_id, story_id)
    return {"job_id": job_id, "status": "queued", "story_id": story_id}
