"use client";
// Chain 985 (session 33033), Datacenters grid by grid direction B: a place's average day, month by month; the four dearest hours are crossed out and the
// headline says what the other twenty cost.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { hour } from "../_lib/infra";
import { monthOf } from "../_lib/money";
import { lower, type Bill } from "../_lib/next";

export function Four({ bill, months }: { bill: Bill[]; months: string[] }) {
  const [id, setId] = useState("HB_NORTH"), B = bill.find((b) => b[0] === id)!, N = months.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = run.at, d = B[4][i], off = (v: number[]) => [...v.keys()].sort((a, b) => v[b] - v[a]).slice(0, 4), mean = (v: number[]) => v.reduce((s, q) => s + q, 0) / v.length, cut = (v: number[]) => { const o = off(v), m = mean(v), k = mean(v.filter((_, h) => !o.includes(h))); return { m, k, p: 100 * (1 - k / m) }; }, o = off(d), c = cut(d), hi = Math.max(...B[4].flat()), lo = Math.min(0, ...B[4].flat()), pos = (q: number) => (100 * (q - lo)) / (hi - lo), cuts = B[4].map((v) => cut(v).p), top = o[0];
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>In {monthOf(months[i])}, a load in {lower(B[1])} that skipped the four dearest hours would have paid <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(c.p)} percent less</span> for each MWh. The dearest was {hour(top)}{hour(top).endsWith(".") ? "" : "."}</Say></div>
      <div className="mt-3 flex gap-2"><div aria-hidden="true" className="relative text-right text-xs tabular-nums text-muted" style={{ flex: "0 0 34px" }}>{[0, 50, 100, 150, 200].filter((q) => q < hi).map((q) => <span key={q} className="absolute right-0" style={{ top: `${100 - pos(q)}%`, transform: "translateY(-60%)" }}>${q}</span>)}</div>
        <div role="img" aria-label={`${B[1]}, ${monthOf(months[i])}: from ${Math.min(...d)} to ${Math.max(...d)} dollars a MWh; without the four dearest hours ${c.k.toFixed(2)} instead of ${c.m.toFixed(2)}`} className="relative flex min-w-0 flex-1" style={{ height: "clamp(210px, 23vw, 270px)", gap: 3 }}>{d.map((q, h) => <span key={h} className="relative block flex-1"><span className="absolute inset-x-0 block" style={{ bottom: `${pos(Math.min(0, q))}%`, height: `${Math.abs(pos(q) - pos(0))}%`, transition: run.calm ? undefined : "height 300ms ease, bottom 300ms ease", background: o.includes(h) ? "repeating-linear-gradient(135deg, var(--color-accent) 0 4px, #EBD6CF 4px 8px)" : "var(--color-ink)" }} /></span>)}<span aria-hidden="true" className="absolute inset-x-0 block bg-ink" style={{ bottom: `${pos(0)}%`, height: 1 }} /></div></div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18, marginLeft: 42 }}>{[0, 6, 12, 18].map((h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%` }}>{hour(h)}</span>)}</div>
      <dl className="m-0 mt-2 flex flex-wrap gap-x-10 gap-y-2 text-sm">{([["All 24 hours", `$${c.m.toFixed(2)}`], ["Without the four", `$${c.k.toFixed(2)}`], ["Least and most in the year", `${Math.round(Math.min(...cuts))} to ${Math.round(Math.max(...cuts))}%`]] as const).map(([a, b]) => <div key={a}><dt>{a}</dt><dd className="m-0 font-mono text-xl tabular-nums">{b}</dd></div>)}</dl>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Where" value={id} onPick={(q) => { setId(q); run.restart(); }} of={bill.map((b) => [b[0], b[1]] as const)} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={monthOf(months[i])}><strong>{monthOf(months[i])}</strong></Slide></div></div>
      <Note>The mean day-ahead price of each clock hour in the month, USD a MWh, at the place&apos;s hub; the four dearest are struck out. The power alone: no delivery, tax or contract. The same four hours every day of the month. Standard time all year. New York, New England and the Mid-Atlantic are not here: their prices need a license to show. The Midwest&apos;s wait on a review of its terms. Sources: ERCOT, CAISO, SPP.</Note>
    </div>
  );
}
