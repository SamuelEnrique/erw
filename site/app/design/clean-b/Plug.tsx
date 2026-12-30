"use client";
// Chain 985 (session 33029), How clean direction B: twelve months of one region, 24 hours each, the four cleanest hours in red; the months arrive in turn.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { hour } from "../_lib/infra";
import { FULL, REGION, type Clean } from "../_lib/where";

const PLACES = Object.entries(REGION).filter(([k]) => k !== "CAN" && k !== "MEX");
export function Plug({ clean }: { clean: Clean }) {
  const [g, setG] = useState("TEX"), ms = Object.keys(clean[g].months).sort(), N = ms.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = Math.min(N, run.at), d = clean[g].months[ms[i]], four = (v: number[]) => { let b = 0, s = -1; for (let h = 0; h < 24; h += 1) { const t = [0, 1, 2, 3].reduce((q, k) => q + v[(h + k) % 24], 0); if (t > s) { s = t; b = h; } } return b; }, b = four(d), mean = (v: number[]) => v.reduce((s, q) => s + q, 0) / v.length, best = mean([0, 1, 2, 3].map((k) => d[(b + k) % 24])), worst = Math.min(...d), all = ms.flatMap((m) => clean[g].months[m]), hi = Math.max(...all), when = `${FULL[Number(ms[i].slice(5)) - 1]} ${ms[i].slice(0, 4)}`, hot = (v: number, h: number) => (h - v + 24) % 24 < 4;
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={60}>In {when}, the clean hours in {REGION[g].replace(/^The /, "the ")} were <span className="whitespace-nowrap text-accent">{hour(b)} to {hour((b + 4) % 24)}</span>: {Math.round(best)} percent without carbon. At {hour(d.indexOf(worst))}, {Math.round(worst)}.</Say></div>
      <div role="img" aria-label={`Carbon-free share by hour, ${when}: from ${Math.round(worst)} to ${Math.round(Math.max(...d))} percent`} className="mt-3 flex items-end border-b border-ink" style={{ height: "clamp(150px, 18vw, 210px)", gap: 3 }}>{d.map((v, h) => <span key={h} className="block flex-1" style={{ height: `${(100 * v) / hi}%`, background: hot(b, h) ? "var(--color-accent)" : "var(--color-ink)", transition: run.calm ? undefined : "height 300ms ease, background 200ms" }} />)}</div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18 }}>{[0, 6, 12, 18].map((h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%` }}>{hour(h)}</span>)}</div>
      <p className="m-0 mt-3 text-sm font-semibold">The four cleanest hours, month by month</p>
      <ol className="m-0 mt-1 grid list-none grid-cols-2 gap-x-8 border-t border-rule p-0 sm:grid-cols-3 lg:grid-cols-4">{ms.map((m, k) => { const q = four(clean[g].months[m]); return <li key={m} className="border-b border-rule py-1.5" style={{ color: k <= i ? undefined : "var(--color-muted)" }}><span className="flex justify-between text-sm"><span style={{ fontWeight: k === i ? 700 : 400 }}>{FULL[Number(m.slice(5)) - 1].slice(0, 3)} {m.slice(0, 4)}</span><span className="tabular-nums">{hour(q)}</span></span><span aria-hidden="true" className="mt-1 flex" style={{ height: 6, gap: 1 }}>{Array.from({ length: 24 }, (_, h) => <span key={h} className="block flex-1" style={{ background: k <= i && hot(q, h) ? "var(--color-accent)" : "#E8E0D0" }} />)}</span></li>; })}</ol>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Where" value={g} onPick={(v) => { setG(v); run.restart(); }} of={PLACES} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={when}><strong>{when}</strong></Slide></div></div>
      <Note>The share of power made in the region from nuclear, wind, sun and water, the mean of each clock hour of the month, on its own clock. Four hours in a row, about what a car needs overnight at home. Months with gaps in the record are left out. Power bought from neighbors is not counted, batteries make no power and are left out, and panels on roofs are not metered. An ERW estimate. Source: EIA, Form 930; table eia930_region_fuel_hourly.</Note>
    </div>
  );
}
