"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";

export default function Login() {
  const router = useRouter();
  const [token, setToken] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function signIn(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setError("");
    try {
      const response = await fetch("/api/session", {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: new URLSearchParams({ token }),
      });
      if (!response.ok) {
        setError(response.status === 401 ? "Invalid Studio access token." : `Sign-in failed (${response.status}).`);
        return;
      }
      setToken("");
      router.replace("/");
      router.refresh();
    } catch {
      setError("Could not reach the Studio server. Check that the backend is running.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="max-w-md mx-auto mt-20 rounded-2xl border border-white/10 bg-white/[0.03] p-8 space-y-6">
      <div>
        <p className="text-xs uppercase tracking-[0.2em] text-cyan-300 font-bold">Private workspace</p>
        <h1 className="text-3xl font-black text-white mt-2">Sign in to Studio</h1>
        <p className="text-sm text-zinc-400 mt-2">Enter the Studio access token configured by the administrator.</p>
      </div>
      <form onSubmit={signIn} className="space-y-4">
        <label className="block text-sm font-semibold text-zinc-200" htmlFor="studio-token">Access token</label>
        <input
          id="studio-token"
          type="password"
          autoComplete="current-password"
          required
          value={token}
          onChange={(event) => setToken(event.target.value)}
          className="w-full rounded-xl border border-white/15 bg-black/30 px-4 py-3 text-white outline-none focus:border-cyan-300"
          placeholder="Studio access token"
        />
        {error && <p role="alert" className="text-sm text-red-300">{error}</p>}
        <button type="submit" disabled={busy || !token} className="w-full rounded-xl bg-cyan-300 px-5 py-3 font-extrabold text-slate-950 disabled:opacity-50">
          {busy ? "Signing in…" : "Sign in"}
        </button>
      </form>
    </main>
  );
}
