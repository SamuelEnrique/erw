"use client";
// Chain 985 (session 33036), Map of queues direction A: nine queues, each a full bar: of the requests of one year, how many run, how many gave up and how many
// still wait. The entry years pass from 2005 to 2020.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { QUEUE, lower, type Built } from "../_lib/next";
import { slide } from "../_lib/use";

const YS = Array.from({ length: 16 }, (_, i) => String(2005 + i));
export function Fate({ built }: { built: Built }) {
  const N = YS.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8800), s = run.calm || run.ended ? { i: run.at, next: run.at, e: 0, near: run.at } : slide(run.x, N), qs = Object.keys(QUEUE), sh = (q: string, i: number) => { const v = built[q][YS[i]]; return v && v[0] >= 20 ? [v[1] / v[0], v[2] / v[0], 1 - (v[1] + v[2]) / v[0]] : null; }, y = YS[s.near], us = built.us[y], run100 = Math.round((100 * us[1]) / us[0]), held = qs.filter((q) => sh(q, s.near)), best = held.reduce((a, q) => (sh(q, s.near)![0] > sh(a, s.near)![0] ? q : a), held[0]), mix = (q: string, k: number) => { const a = sh(q, s.i), b = sh(q, s.next); return a && b ? a[k] + (b[k] - a[k]) * s.e : a && s.e < 0.5 ? a[k] : b && s.e >= 0.5 ? b[k] : null; };
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>Of every 100 projects that asked to connect in {y}, <span className="whitespace-nowrap tabular-nums text-accent">{run100} run today</span>. {QUEUE[best]} did best: {Math.round(100 * sh(best, s.near)![0])}.</Say></div>
      <div className="mt-3 border-t border-ink">{qs.map((q) => { const v = sh(q, s.near), m = [0, 1, 2].map((k) => mix(q, k)), n = built[q][y]?.[0]; return (
        <div key={q} role="group" aria-label={v ? `${QUEUE[q]}, requests of ${y}: ${n}; ${Math.round(100 * v[0])} percent run, ${Math.round(100 * v[1])} gave up, ${Math.round(100 * v[2])} wait` : `${QUEUE[q]}, ${y}: fewer than 20 requests`} className="grid grid-cols-[minmax(0,1fr)_52px] items-center gap-x-4 border-b border-rule py-1.5 sm:grid-cols-[210px_minmax(0,1fr)_52px_110px]"><span className="text-base" style={{ fontWeight: q === best ? 700 : 400 }}>{QUEUE[q]}</span><span aria-hidden="true" className="order-last col-span-2 mt-1.5 flex sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 22, background: "#FAF7F1" }}>{m[0] === null ? null : [["var(--color-accent)", 0], ["#A39C8D", 2], ["#E8E0D0", 1]].map(([c, k]) => <span key={k} className="block h-full" style={{ width: `${100 * (m[k as number] ?? 0)}%`, background: c as string }} />)}</span><span className="text-right font-mono text-base tabular-nums">{v ? `${Math.round(100 * v[0])}%` : "few"}</span><span className="hidden text-right text-sm tabular-nums text-muted sm:block">{n ? `of ${n.toLocaleString("en-US")}` : "none"}</span></div>); })}</div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-6 text-sm">{[["runs today", "var(--color-accent)"], ["still waiting", "#A39C8D"], ["gave up", "#E8E0D0"]].map(([n, c]) => <span key={n} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: c, border: "1px solid #CFC5B4" }} />{n}</span>)}</p>
      <Slide run={run} now={`Asked in ${y}`}>Asked in <strong>{y}</strong></Slide>
      <Note>Requests to connect a power plant or a battery, counted, not weighed by size, as they stood at the end of 2025. A year with fewer than 20 requests says few. Years after 2020 are left out: most of their requests are still being studied. Suspended requests count as waiting. Source: Lawrence Berkeley National Laboratory, Queued Up, 2026 edition; table interconnection_queue_summary.</Note>
    </div>
  );
}
