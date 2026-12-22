"use client";
// Chain 985 (session 33027), Where and when direction B: nine rows, 24 hours; a hand sweeps the day and each row's hours light by how often they were below
// zero. The best place at the hand's hour is named.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { hour } from "../_lib/infra";
import type { Spare } from "../_lib/where";

export function Hours24({ spare }: { spare: Spare[] }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, 23, 8600), h = run.at, rows = spare.map((s) => { const at = (q: number) => { const n = s[3].reduce((a, m) => a + m[q], 0), d = s[4].reduce((a, m) => a + m[q], 0); return d ? (100 * n) / d : 0; }, day = Array.from({ length: 24 }, (_, q) => at(q)); return { id: s[0], name: s[1], grid: s[2], day, all: day.reduce((a, v) => a + v, 0) / 24 }; }).sort((a, b) => b.all - a.all), max = Math.max(...rows.flatMap((r) => r.day)), best = rows.reduce((a, r) => (r.day[h] > a.day[h] ? r : a), rows[0]);
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={58}>At {hour(h)}, spare power is most often in <span className="text-accent">{best.name.replace(/^The /, "the ")}</span>: below zero on <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(best.day[h])} days in 100</span>.</Say></div>
      <div className="mt-3 border-t border-ink">{rows.map((r) => (
        <div key={r.id} className="grid grid-cols-[minmax(0,1fr)_60px] items-end gap-x-4 border-b border-rule py-1.5 sm:grid-cols-[210px_minmax(0,1fr)_60px]"><span className="self-center text-base leading-tight" style={{ fontWeight: r === best ? 700 : 400 }}>{r.name} <span className="text-xs text-muted">{r.grid}</span></span>
          <span role="img" aria-label={`${r.name}: below zero most often at ${hour(r.day.indexOf(Math.max(...r.day)))}, ${Math.round(Math.max(...r.day))} percent of days`} className="order-last col-span-2 grid items-end sm:order-none sm:col-span-1" style={{ gridTemplateColumns: "repeat(24, minmax(0, 1fr))", columnGap: 2, height: 34 }}>{r.day.map((v, q) => <span key={q} className="block" style={{ height: `max(1px, ${(100 * v) / max}%)`, background: q === h ? "var(--color-accent)" : q < h ? "var(--color-ink)" : "#D9D0BF" }} />)}</span>
          <span className="self-center text-right font-mono text-base tabular-nums">{Math.round(r.day[h])}%</span></div>))}</div>
      <div aria-hidden="true" className="hidden sm:grid sm:grid-cols-[210px_minmax(0,1fr)_60px] sm:gap-x-4"><span /><span className="relative block text-xs" style={{ height: 18 }}>{[0, 6, 12, 18].map((q) => <span key={q} className="absolute" style={{ left: `${(100 * q) / 24}%` }}>{hour(q)}</span>)}</span></div>
      <Slide run={run} now={hour(h)}><strong>{hour(h)}</strong></Slide>
      <Note>The share of days on which the wholesale price was below zero at each hour, December 2025 to November 2026. Each place on its own clock; Texas without summer time. The price at the grid&apos;s hub, not a bill. Real-time prices; for the Plains, day-ahead prices since January. New York, New England, PJM and the Midwest are not here: their prices need a license to show. Sources: ERCOT, CAISO, SPP.</Note>
    </div>
  );
}
