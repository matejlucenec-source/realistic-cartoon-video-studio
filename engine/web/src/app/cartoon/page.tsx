"use client";

import { useEffect, useState } from "react";
import { apiFetch, API_BASE_URL, getMediaUrl } from "@/lib/api";

type Job = { status?: string; step?: string; progress?: number; result?: string; error?: string };

export default function CartoonStudioPage() {
  const [jobId, setJobId] = useState("");
  const [job, setJob] = useState<Job>({});
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  async function start() {
    setBusy(true); setError(""); setJob({});
    try {
      const response = await apiFetch(`${API_BASE_URL}/api/cartoon/001_the_umbrella_mixup`, { method: "POST" });
      const data = await response.json();
      setJobId(data.job_id);
      setJob({ status: "queued", step: "Queued" });
    } catch (e) {
      setError(e instanceof Error ? e.message : "Could not start production.");
      setBusy(false);
    }
  }

  useEffect(() => {
    if (!jobId) return;
    let active = true;
    const poll = async () => {
      try {
        const response = await apiFetch(`${API_BASE_URL}/api/generate/status/${jobId}`);
        const data = await response.json();
        if (!active) return;
        setJob(data);
        if (["completed", "failed", "cancelled"].includes(data.status)) setBusy(false);
      } catch (e) {
        if (active) { setError(e instanceof Error ? e.message : "Status check failed."); setBusy(false); }
      }
    };
    void poll();
    const timer = window.setInterval(() => { if (active) void poll(); }, 3000);
    return () => { active = false; window.clearInterval(timer); };
  }, [jobId]);

  let outputs: { master?: string; short?: string } = {};
  if (job.result && job.status === "completed") {
    try { outputs = JSON.parse(job.result); } catch { outputs = { master: job.result }; }
  }
  const masterUrl = outputs.master ? getMediaUrl(outputs.master) : "";
  const shortUrl = outputs.short ? getMediaUrl(outputs.short) : "";

  return (
    <main className="max-w-4xl mx-auto space-y-6">
      <header>
        <p className="text-xs uppercase tracking-[0.2em] text-cyan-300 font-bold">Cartoon production</p>
        <h1 className="text-3xl font-black text-white mt-2">The Umbrella Mix-Up</h1>
        <p className="text-zinc-400 mt-2">Generate 11 illustrated scenes, add gentle camera motion, spoken Gemini narration, and assemble a 16:9 MP4.</p>
      </header>
      <section className="rounded-2xl border border-white/10 bg-white/[0.03] p-6 space-y-4">
        <div className="flex flex-wrap gap-3 items-center">
          <button onClick={start} disabled={busy} className="rounded-xl bg-cyan-300 text-slate-950 font-extrabold px-5 py-3 disabled:opacity-50">
            {busy ? "Production running…" : "Create cartoon video"}
          </button>
          {jobId && <span className="text-xs text-zinc-500">Job: {jobId}</span>}
        </div>
        {jobId && <div className="space-y-2">
          <div className="flex justify-between text-sm text-zinc-300"><span>{job.step || job.status || "Waiting"}</span><span>{Math.round((job.progress || 0) * 100)}%</span></div>
          <div className="h-2 rounded-full bg-white/10 overflow-hidden"><div className="h-full bg-cyan-300 transition-all" style={{width: `${Math.max(0,Math.min(100,(job.progress || 0)*100))}%`}} /></div>
          {job.status === "completed" && <div className="flex flex-wrap gap-3">
            {masterUrl && <a className="inline-flex rounded-lg bg-emerald-300 text-slate-950 font-bold px-4 py-2" href={masterUrl} target="_blank" rel="noreferrer">Open 16:9 master MP4</a>}
            {shortUrl && <a className="inline-flex rounded-lg bg-cyan-300 text-slate-950 font-bold px-4 py-2" href={shortUrl} target="_blank" rel="noreferrer">Open 9:16 Short MP4</a>}
          </div>}
          {job.status === "failed" && <p className="text-sm text-red-300">{job.error || "Production failed."}</p>}
          {job.status === "cancelled" && <p className="text-sm text-amber-300">Production cancelled.</p>}
        </div>}
        {error && <p role="alert" className="text-sm text-red-300">{error}</p>}
      </section>
      <section className="text-sm text-zinc-500 space-y-1">
        <p>Before starting, configure both WaveSpeed (scene images) and Google Gemini (spoken narration) keys in <a className="text-cyan-300 underline" href="/settings">Settings &amp; APIs</a>. Generating 11 images uses paid provider credits according to your WaveSpeed plan.</p>
        <p>Required: WaveSpeed API key, Google Gemini API key, and FFmpeg on the server. Rendering stops with a clear error if either provider key is missing.</p>
        <p>Gemini TTS generates the narrator voice for all 11 scenes. Silent exports are disabled.</p>
        <p>Character descriptions are repeated in every image prompt; generated images may still vary slightly between scenes.</p>
      </section>
    </main>
  );
}
