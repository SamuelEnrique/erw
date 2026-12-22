"use client";
// Chain 985 (session 33028), Congestion direction A: what congestion adds to the price (right) or takes from it (left) at eight places, over the twelve
// months to a month that moves.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { FULL, type Jam } from "../_lib/where";

const usd = (v: number) => `$${Math.abs(v).toFixed(2)}`, sg = (v: number) => `${v > 0 ? "+" : v < 0 ? "-" : ""}${Math.abs(v).toFixed(2)}`;
export function Toll({ jam }: { jam: Jam[] }) {
  const ms = jam.find((j) => j[2] === "CAISO")![3].map((m) => m[0]).filter((m) => m >= "2023-09" && m <= "2026-11"), ends = ms.slice(11), N = ends.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = run.at, m = ends[i];
  // the mean of twelve months' means, each month weighed by its days
  const at = (j: Jam, k: number) => { const w = j[3].filter((q) => q[0] <= ends[k]).slice(-12), days = (s: string) => new Date(Date.UTC(Number(s.slice(0, 4)), Number(s.slice(5)), 0)).getUTCDate(), d = w.reduce((s, q) => s + days(q[0]), 0); return { c: w.reduce((s, q) => s + (q[2] ?? 0) * days(q[0]), 0) / d, p: w.reduce((s, q) => s + (q[1] ?? 0) * days(q[0]), 0) / d }; };
  const all = jam.flatMap((j) => ends.map((_, k) => at(j, k).c)), hi = Math.max(...all), lo = Math.min(...all), pos = (v: number) => (100 * (v - lo)) / (hi - lo), rows = [...jam].sort((a, b) => at(b, N).c - at(a, N).c), now = rows.map((j) => ({ j, ...at(j, i) })), up = now.reduce((a, r) => (r.c > a.c ? r : a), now[0]), dn = now.reduce((a, r) => (r.c < a.c ? r : a), now[0]), nm = (n: string) => n.replace(/^The /, "the "), title = `${FULL[Number(m.slice(5)) - 1]} ${m.slice(0, 4)}`;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={60}>In the year to {title}, crowded lines added <span className="whitespace-nowrap tabular-nums text-accent">{usd(up.c)}</span> to a MWh for {nm(up.j[1])} and took <span className="whitespace-nowrap tabular-nums text-accent">{usd(dn.c)}</span> off in {nm(dn.j[1])}.</Say></div>
      <div className="mt-3 border-t border-ink">{now.map(({ j, c, p }) => (
        <div key={j[0]} className="grid grid-cols-[minmax(0,1fr)_64px_72px] items-center gap-x-3 border-b border-rule py-2 sm:grid-cols-[320px_minmax(0,1fr)_72px_90px]"><span className="text-base leading-tight">{j[1]} <span className="text-xs text-muted">{j[2]}</span></span><span aria-hidden="true" className="relative order-last col-span-3 mt-2 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 24 }}><span className="absolute inset-y-0 block" style={{ left: `${pos(Math.min(0, c))}%`, width: `${Math.abs(pos(c) - pos(0))}%`, background: c >= 0 ? "var(--color-accent)" : "var(--color-ink)" }} /><span className="absolute block bg-ink" style={{ left: `${pos(0)}%`, top: -4, bottom: -4, width: 1 }} /></span><span className="text-right font-mono text-base font-semibold tabular-nums">{sg(c)}</span><span className="text-right font-mono text-sm tabular-nums text-muted">of {p.toFixed(2)}</span></div>))}</div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-6 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 12, height: 12 }} />adds to the price</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 12, height: 12 }} />takes from it</span><span className="text-muted">USD a MWh, of the average price</span></p>
      <Slide run={run} now={title}>To <strong>{title}</strong></Slide>
      <Note>The congestion part of the day-ahead price, averaged over twelve months. When a line is full, the power behind it is cheap and the power beyond it is dear. In April 2026 SPP&apos;s market grew to the west, so its two places are not quite like before. Texas publishes no such split; New York, New England, PJM and the Midwest need a license to show. Sources: SPP, California ISO; method, grid_congestion.</Note>
    </div>
  );
}
