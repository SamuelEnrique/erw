"use client";
// Chain 985 (session 33042), Energy per AI query direction B: published figures on one ladder whose every rung is ten times the last, from a question to a fleet.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { n0, type Ai } from "../_lib/more";

const KEEP: [string, string, string, string][] = [["openai_2025_1", "One question to ChatGPT", "OpenAI, 2025", "one question to ChatGPT"], ["luccioni_2024_2", "One picture made", "Hugging Face and Carnegie Mellon, 2024: 2.9 kWh for a thousand", "one picture made by a model"], ["bloom_2022_1", "Training BLOOM", "Hugging Face, 2022", "training the BLOOM model"], ["patterson_2021_5", "Training GPT-3", "Google and Berkeley's estimate, 2021", "training GPT-3"], ["meta_2025_1", "Meta's datacenters, a year", "Meta: 2024", "a year of Meta's datacenters"], ["microsoft_2026_1", "Microsoft, a year", "Microsoft: datacenters and offices, the year to June 2025", "a year of Microsoft"]];
const LO = -1, HI = 14, unit = (wh: number) => (wh >= 1e12 ? `${(wh / 1e12).toFixed(1)} TWh` : wh >= 1e6 ? `${n0(wh / 1e6)} MWh` : wh >= 1e3 ? `${n0(wh / 1e3)} kWh` : `${wh < 1 ? wh.toFixed(2) : wh.toFixed(1)} Wh`);
export function Ladder({ ai }: { ai: Ai[] }) {
  const rows = KEEP.map(([id, n, w, s]) => { const r = ai.find((q) => q[0] === id)!; return { n, w, s, wh: id === "luccioni_2024_2" ? r[4] / 1000 : r[4] }; }), N = 60, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9000), ten = LO + ((HI - LO) * (run.calm || run.ended ? run.at : run.x)) / N, pos = (wh: number) => (100 * (Math.log10(wh) - LO)) / (HI - LO), on = rows.filter((r) => Math.log10(r.wh) <= ten + 0.001), l = on[on.length - 1], q = rows[0], times = l ? l.wh / q.wh : 0, big = (v: number) => (v >= 1e12 ? `${n0(v / 1e12)} trillion` : v >= 1e9 ? `${(v / 1e9).toFixed(1)} billion` : v >= 1e6 ? `${n0(v / 1e6)} million` : n0(v));
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{!l ? "Start with one question, and go up the ladder ten times at a step." : l === q ? <>One question to ChatGPT takes <span className="whitespace-nowrap tabular-nums text-accent">0.34 Wh</span>, says OpenAI.</> : <>The energy of {l.s} would answer <span className="whitespace-nowrap tabular-nums text-accent">{big(times)}</span> questions.</>}</Say></div>
      <div role="img" aria-label={rows.map((r) => `${r.n}: ${unit(r.wh)}`).join("; ")} className="mt-3 border-t border-ink">{rows.map((r) => { const lit = on.includes(r), p = pos(r.wh); return (
        <div key={r.n} className="border-b border-rule py-2" style={{ color: lit ? undefined : "var(--color-muted)" }}><p className="m-0 flex flex-wrap items-baseline justify-between gap-x-4 text-base" style={{ maxWidth: "none" }}><span style={{ fontWeight: r === l ? 700 : 400 }}>{r.n} <span className="text-xs font-normal text-muted">{r.w}</span></span><span className="whitespace-nowrap font-mono tabular-nums">{unit(r.wh)}</span></p><span aria-hidden="true" className="relative mt-1 block" style={{ height: 14, background: "repeating-linear-gradient(90deg, #E8E0D0 0 1px, #FAF7F1 1px calc(100% / 15))" }}><span className="absolute inset-y-0 left-0 block" style={{ width: `${Math.max(0, Math.min(p, (100 * (ten - LO)) / (HI - LO)))}%`, background: r === l ? "var(--color-accent)" : "var(--color-ink)" }} /></span></div>); })}</div>
      <p className="m-0 mt-2 text-sm text-muted">Each step to the right is ten times the energy, so a bar twice as long is not twice as much.</p>
      <Slide run={run} now={l ? l.n : "Start"}><span className="inline-block w-[210px]"><strong>{l ? l.n : "Start"}</strong></span></Slide>
      <Note>Published figures, each counted in its own way: they give the size of things, not a fair race. Meta&apos;s and Microsoft&apos;s years hold all their work, not only AI. The number of questions is our arithmetic, at OpenAI&apos;s 0.34 Wh. Nobody outside has checked the companies&apos; figures. Sources: the papers and reports named, all linked on the full page.</Note>
    </div>
  );
}
