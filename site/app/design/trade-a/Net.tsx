"use client";
// Chain 985 (session 33030), Exchange direction A: fifteen regions on one line, what each sold less what it bought; the years slide.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { YEARS, slide } from "../_lib/use";
import { REGION, type Trade } from "../_lib/where";

const n1 = (v: number) => (Math.abs(v) >= 9.95 ? Math.round(Math.abs(v)).toString() : Math.abs(v).toFixed(1));
export function Net({ trade }: { trade: Trade }) {
  const N = YEARS.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), s = run.calm || run.ended ? { i: run.at, next: run.at, e: 0, near: run.at } : slide(run.x, N), net = (r: string, i: number) => trade.filter((t) => t[2] === YEARS[i]).reduce((q, [a, b, , v]) => q + (a === r ? v : b === r ? -v : 0), 0), all = Object.keys(REGION).flatMap((r) => YEARS.map((_, i) => net(r, i))), hi = Math.max(...all), lo = Math.min(...all), pos = (v: number) => (100 * (v - lo)) / (hi - lo), rows = Object.keys(REGION).sort((a, b) => net(b, N) - net(a, N)), y = YEARS[s.near], now = (r: string) => net(r, s.near), top = rows.reduce((a, r) => (now(r) > now(a) ? r : a), rows[0]), low = rows.reduce((a, r) => (now(r) < now(a) ? r : a), rows[0]);
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={60}>In {y}, <span className="text-accent">{REGION[top].replace(/^The /, "the ")}</span> sold the most power to its neighbors, <span className="whitespace-nowrap">{n1(now(top))} TWh</span>, and <span className="text-accent">{REGION[low].replace(/^The /, "the ")}</span> bought the most, {n1(now(low))}.</Say></div>
      <div className="mt-3 border-t border-ink">{rows.map((r) => { const v = net(r, s.i) + (net(r, s.next) - net(r, s.i)) * s.e, w = now(r); return (
        <div key={r} className="grid grid-cols-[112px_minmax(0,1fr)_44px] items-center gap-x-3 border-b border-rule sm:grid-cols-[180px_minmax(0,1fr)_60px]" style={{ height: 27 }}><span className="text-sm leading-tight" style={{ fontWeight: r === top || r === low ? 700 : 400 }}>{REGION[r]}</span><span aria-hidden="true" className="relative block" style={{ height: 15 }}><span className="absolute inset-y-0 block" style={{ left: `${pos(Math.min(0, v))}%`, width: `${Math.abs(pos(v) - pos(0))}%`, background: v >= 0 ? "var(--color-accent)" : "var(--color-ink)" }} /><span className="absolute block bg-ink" style={{ left: `${pos(0)}%`, top: -6, bottom: -6, width: 1 }} /></span><span className="text-right font-mono text-sm tabular-nums">{w > 0 ? "+" : w < 0 ? "-" : ""}{n1(w)}</span></div>); })}</div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-6 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 12, height: 12 }} />sold more than it bought</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 12, height: 12 }} />bought more than it sold</span><span className="text-muted">TWh in the year</span></p>
      <Slide run={run} now={String(y)}><strong>{y}</strong></Slide>
      <Note>Power that crossed each region&apos;s border, what went out less what came in: EIA&apos;s thirteen regions of the Lower 48, with Canada and Mexico as the US side sees them. Where the two sides of a border report different numbers, their mean. Metered flow, not contracts. Source: EIA, Form 930; table interchange_pair_monthly.</Note>
    </div>
  );
}
