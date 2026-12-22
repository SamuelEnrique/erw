"use client";
// Chain 985 (session 33023), Battery awards direction B: each month's awards split into selling power and standing ready, the parts sliding from month to
// month.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { FULL, monthOf, type Award } from "../_lib/money";

const PART = ["Selling power", "Filling gaps second by second", "Soaking up surplus second by second", "Ready in seconds", "Ready in 10 minutes", "Ready in 30 minutes"], TONE = ["var(--color-ink)", "#D9A9A0", "#EBD6CF", "var(--color-accent)", "#A5403C", "#C4776F"];
export function Paid({ months }: { months: Award[] }) {
  const N = months.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), i = run.at, j = Math.min(N, Math.floor(run.x)), f = run.calm || run.ended ? 0 : Math.max(0, (run.x - j - 0.5) * 2), e = f * f * (3 - 2 * f), a = months[i], ready = Math.round((100 * (a.fleet - a.parts[0])) / a.fleet), top = Math.max(...months.map((m) => m.fleet));
  const mix = (k: number) => { const p = months[run.calm || run.ended ? i : j], q = months[Math.min(N, j + 1)], s = (m: Award) => (100 * m.parts[k]) / m.fleet; return run.calm || run.ended ? s(p) : s(p) + (s(q) - s(p)) * e; };
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={58}>In {monthOf(a.m)}, <span className="whitespace-nowrap tabular-nums text-accent">{ready} cents</span> of every dollar awarded to Texas&apos;s batteries {ready === 1 ? "was" : "were"} for standing ready.</Say></div>
      <div role="img" aria-label={`${monthOf(a.m)}: ${PART.map((p, k) => `${p} ${((100 * a.parts[k]) / a.fleet).toFixed(0)} percent`).join(", ")}`} className="mt-4 flex" style={{ height: "clamp(90px, 13vw, 150px)" }}>{PART.map((p, k) => <span key={p} className="block" style={{ width: `${mix(k)}%`, background: TONE[k], boxShadow: "inset -1px 0 0 #FFFFFF" }} />)}</div>
      <ul className="m-0 mt-4 grid list-none grid-cols-2 gap-x-6 gap-y-3 p-0 sm:grid-cols-3 lg:grid-cols-6">{PART.map((p, k) => <li key={p} className="text-sm leading-tight"><span className="mb-1 flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: TONE[k] }} /><strong className="font-mono text-base tabular-nums">{((100 * a.parts[k]) / a.fleet).toFixed(0)}%</strong></span>{p}</li>)}</ul>
      <p className="m-0 mt-7 text-sm font-semibold">Awarded each month, USD a kW</p>
      <div className="mt-1 grid" style={{ gridTemplateColumns: `repeat(${N + 1}, minmax(0, 1fr))`, columnGap: 8 }}>{months.map((m, k) => <div key={m.m} className="flex flex-col justify-end text-center"><div className="flex flex-col justify-end" style={{ height: 96 }}><span className="text-xs tabular-nums">{m.fleet.toFixed(2)}</span><span aria-hidden="true" className="block" style={{ height: `${(74 * m.fleet) / top}px`, background: k === i ? "var(--color-accent)" : "#A39C8D" }} /></div><span className="mt-1 text-xs" style={{ fontWeight: k === i ? 700 : 400 }}>{FULL[Number(m.m.slice(5)) - 1].slice(0, 3)}</span></div>)}</div>
      <Slide run={run} now={monthOf(a.m)}><strong>{monthOf(a.m)}</strong></Slide>
      <Note>Shares of what all of Texas&apos;s batteries were awarded in ERCOT&apos;s day-ahead market, {a.n} of them in this month. Selling power is the sale less what was paid to charge. Standing ready is the five services a grid buys to be safe: regulation up and down, responsive reserve, contingency reserve (ECRS) and non-spin. Real time and contracts are not here. ERCOT publishes these 60 days later. Source: ERCOT 60-day disclosure; table ercot_storage_dam_awards_monthly.</Note>
    </div>
  );
}
