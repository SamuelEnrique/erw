"use client";
// Chain 985 (session 33029), How clean direction A: twelve regions, the carbon-free share of each at the hour of the day, the newest month held; the day passes.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { hour } from "../_lib/infra";
import { FULL, REGION, type Clean } from "../_lib/where";

export function Dayclean({ clean }: { clean: Clean }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, 23, 8600), h = run.at, f = run.calm || run.ended ? 0 : run.x - Math.floor(run.x), a = Math.min(23, Math.floor(run.x)), M = Object.keys(clean.TEX.months).sort().at(-1)!, rows = Object.entries(clean).filter(([, v]) => v.months[M]).map(([k, v]) => ({ k, day: v.months[M] })).sort((p, q) => q.day.reduce((s, v) => s + v, 0) - p.day.reduce((s, v) => s + v, 0)), at = (d: number[]) => (run.calm || run.ended ? d[h] : d[a] + (d[Math.min(23, a + 1)] - d[a]) * f), top = rows.reduce((p, r) => (r.day[h] > p.day[h] ? r : p), rows[0]), low = rows.reduce((p, r) => (r.day[h] < p.day[h] ? r : p), rows[0]), n = (k: string) => REGION[k].replace(/^The /, "the ");
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={60}>At {hour(h)}, <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(top.day[h])} percent</span> of the power in {n(top.k)} was made without carbon; in {n(low.k)}, <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(low.day[h])}</span>.</Say></div>
      <div className="mt-3 border-t border-ink">{rows.map(({ k, day }) => { const lo = Math.min(...day), hi = Math.max(...day); return (
        <div key={k} className="grid grid-cols-[minmax(0,1fr)_56px] items-center gap-x-4 border-b border-rule py-1 sm:grid-cols-[170px_minmax(0,1fr)_56px_110px]"><span className="text-base">{REGION[k]}</span><span aria-hidden="true" className="relative order-last col-span-2 mt-2 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 17, background: "#F3EEE3" }}><span className="absolute inset-y-0 left-0 block" style={{ width: `${at(day)}%`, background: k === top.k ? "var(--color-accent)" : "var(--color-ink)" }} />{[lo, hi].map((v, q) => <span key={q} className="absolute block" style={{ left: `calc(${v}% - 1px)`, top: -4, bottom: -4, width: 2, background: "#A39C8D" }} />)}</span><span className="text-right font-mono text-base font-semibold tabular-nums">{Math.round(day[h])}%</span><span className="hidden text-right text-sm text-muted sm:block">{clean[k].then === null || clean[k].now === null ? "not held" : `${Math.round(clean[k].then)} to ${Math.round(clean[k].now)}`}</span></div>); })}</div>
      <p className="m-0 mt-2 text-sm text-muted">The two thin marks are each region&apos;s worst and best hour.<span className="hidden sm:inline"> At the right, the whole month: percent in November 2019, then in {FULL[Number(M.slice(5)) - 1]} {M.slice(0, 4)}.</span></p>
      <Slide run={run} now={hour(h)}><strong>{hour(h)}</strong></Slide>
      <Note>The mean of each clock hour in {FULL[Number(M.slice(5)) - 1]} {M.slice(0, 4)}, on each region&apos;s own clock: the share of the power made there that came from nuclear, wind, sun and water. Power bought from neighbors is not counted, and California buys a great deal. Batteries make no power and are left out; panels on roofs are not metered. Florida is left out: its month has gaps. An ERW estimate. Source: EIA, Form 930; table eia930_region_fuel_hourly.</Note>
    </div>
  );
}
