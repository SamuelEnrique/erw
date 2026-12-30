"use client";
// Chain 985 (session 33020), Demand growth direction A: seven grids and the Lower 48 on one scale, percent above or below 2019. A year holds, then the
// bars slide to the next.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { YEARS, slide, type Area } from "../_lib/use";
import { caisoJoinDay } from "@/lib/caisoJoin";

const pct = (v: number) => `${v > 0 ? "+" : ""}${v.toFixed(1)}`;
export function Grew({ areas }: { areas: Area[] }) {
  const N = YEARS.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), s = run.calm || run.ended ? { i: run.at, next: run.at, e: 0, near: run.at } : slide(run.x, N), y = YEARS[s.near];
  const g = (a: Area, i: number) => 100 * (a[3][YEARS[i]][0] / a[3][2019][0] - 1), us = areas.find((a) => a[0] === "US48")!, rows = [...areas.filter((a) => a !== us)].sort((a, b) => g(b, N) - g(a, N)), all = areas.flatMap((a) => YEARS.map((_, i) => g(a, i))), hi = Math.max(...all), lo = Math.min(...all), at = (v: number) => (100 * (v - lo)) / (hi - lo), up = rows.filter((a) => g(a, s.near) > 0).length;
  const row = (a: Area, bold: boolean) => { const v = g(a, s.i) + (g(a, s.next) - g(a, s.i)) * s.e, add = a[3][y][0] - a[3][2019][0]; return (
    <div key={a[0]} className="grid grid-cols-[minmax(0,1fr)_64px_92px] items-center gap-x-3 border-b border-rule py-2 sm:grid-cols-[230px_minmax(0,1fr)_72px_120px]" style={bold ? { borderTop: "1px solid var(--color-ink)", marginTop: 6 } : undefined}>
      <span className="text-base leading-tight" style={{ fontWeight: bold ? 700 : 400 }}>{a[1]} {a[2] === "Lower 48" ? null : <span className="text-xs text-muted">{a[2]}</span>}</span>
      <span aria-hidden="true" className="relative order-last col-span-3 mt-2 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 24 }}><span className="absolute inset-y-0 block" style={{ left: `${at(Math.min(0, v))}%`, width: `${Math.abs(at(v) - at(0))}%`, background: v >= 0 ? "var(--color-accent)" : "var(--color-ink)" }} /><span className="absolute block bg-ink" style={{ left: `${at(0)}%`, top: -4, bottom: -4, width: 1 }} /></span>
      <span className="text-right font-mono text-base font-semibold tabular-nums">{pct(g(a, s.near))}%</span><span className="text-right font-mono text-sm tabular-nums text-muted">{add > 0 ? "+" : ""}{add.toLocaleString("en-US")} MW</span></div>); };
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={56}>{y === 2019 ? <>What seven grids used in 2019, set to zero.</> : <>In {y}, Texas used <span className="whitespace-nowrap tabular-nums text-accent">{Math.abs(g(rows[0], s.near)).toFixed(1)} percent {g(rows[0], s.near) >= 0 ? "more" : "less"}</span> power than in 2019. {["None", "One", "Two", "Three", "Four", "Five", "Six", "All"][up]} of the seven had grown.</>}</Say></div>
      <div className="mt-3 border-t border-ink">{rows.map((a) => row(a, false))}{row(us, true)}</div>
      <Slide run={run} now={String(y)}><strong>{y}</strong></Slide>
      <Note>Average demand over all hours of the year against 2019, in percent, and in MW at the right. What was metered: a hot summer counts, and power from panels on a roof does not, so a grid with many of them looks smaller than what its people use. Full years only; 2026 is not over. California&apos;s borders changed on {caisoJoinDay()}, which touches the last two weeks of its last year. Source: EIA, Form 930; table eia930_demand_growth.</Note>
    </div>
  );
}
