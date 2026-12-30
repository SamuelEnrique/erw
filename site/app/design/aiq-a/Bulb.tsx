"use client";
// Chain 985 (session 33042), Energy per AI query direction A: a stopwatch under a ten-watt bulb. Each published figure for one question goes out when its energy
// is spent. The arithmetic is energy over ten watts.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { Ai } from "../_lib/more";

const KEEP: [string, string, string][] = [["google_2025_3", "Google, narrower count", "the same question, counted by a narrower method"], ["google_2025_1", "Google, full count", "Gemini's median text question, with cooling and idle machines"], ["openai_2025_1", "OpenAI", "the average ChatGPT question; its chief's blog, no method given"]], TOP = 130, N = 26;
export function Bulb({ ai }: { ai: Ai[] }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9000), t = ((run.calm || run.ended ? run.at : run.x) / N) * TOP, sec = Math.floor(t), rows = KEEP.map(([id, n, w]) => { const r = ai.find((q) => q[0] === id)!; return { n, w, wh: r[4], s: r[4] * 360, url: r[9] }; }), out = rows.filter((r) => r.s <= t), last = out[out.length - 1], lit = 1 - out.length / rows.length, clock = (s: number) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{last ? <>{last === rows[2] ? "By OpenAI's figure" : last === rows[1] ? "By Google's full count" : "By Google's narrower count"}, one question is a ten-watt bulb for <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(last.s)} seconds</span>.</> : <>One question to an AI, as time under a ten-watt bulb. The clock is running.</>}</Say></div>
      <div className="mt-3 grid items-center gap-x-10 gap-y-4 border-t border-ink pt-5 sm:grid-cols-[230px_minmax(0,1fr)]">
        <div className="text-center"><svg viewBox="0 0 120 150" role="img" aria-label={`A bulb, lit for ${sec} seconds`} style={{ width: 150, height: 188, margin: "0 auto", display: "block" }}><circle cx="60" cy="55" r="52" fill="#F2B632" opacity={0.28 * lit} /><path d="M60 14a40 40 0 0 0-24 72c5 4 7 9 7 15h34c0-6 2-11 7-15a40 40 0 0 0-24-72z" fill={lit > 0.05 ? "#F7D27A" : "#EFE9DD"} fillOpacity={0.35 + 0.65 * lit} stroke="var(--color-ink)" strokeWidth="2.5" /><path d="M50 62l6 10 8-16 6 12M56 72v29M66 66v35" fill="none" stroke="var(--color-ink)" strokeWidth="1.8" /><path d="M45 107h30M46 115h28M50 123h20" stroke="var(--color-ink)" strokeWidth="4" strokeLinecap="round" /></svg><p className="m-0 mt-1 font-mono text-3xl tabular-nums" style={{ maxWidth: "none" }}>{clock(sec)}</p></div>
        <div>{rows.map((r) => { const gone = r.s <= t; return <div key={r.n} className="border-b border-rule py-3"><p className="m-0 flex flex-wrap items-baseline justify-between gap-x-4 text-base" style={{ maxWidth: "none" }}><span><a href={r.url} className="link-body" style={{ fontWeight: 700 }}>{r.n}</a> <span className="text-sm text-muted">{r.w}</span></span><span className="whitespace-nowrap font-mono tabular-nums">{r.wh.toFixed(2)} Wh</span></p><span aria-hidden="true" className="mt-1.5 block" style={{ height: 14, width: `${(100 * r.s) / TOP}%`, background: "#F3EEE3" }}><span className="block h-full" style={{ width: `${Math.min(100, (100 * t) / r.s)}%`, background: gone ? "var(--color-accent)" : "#D9A441" }} /></span></div>; })}</div></div>
      <Slide run={run} now={`${sec} seconds`}><strong className="inline-block w-[44px] tabular-nums">{clock(sec)}</strong></Slide>
      <Note>Watt-hours for one question of text, as each company published them in 2025; nobody outside has checked them. Google prints both of its counts in one paper. Long answers, pictures and video take more. The seconds are our arithmetic: the energy, divided by ten watts, which is a common LED bulb.</Note>
    </div>
  );
}
