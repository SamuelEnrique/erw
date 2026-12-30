"use client";
// Chain 985 (session 33043), One hub direction B: a day's 24 real-time prices as bars with the day before's as a mark on each; the thirty days pass.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { hour } from "../_lib/infra";
import { slide } from "../_lib/use";
import { dayOf, plus, usd, type Hub } from "../_lib/learn";

const WEEK = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
export function Day({ hub }: { hub: Hub }) {
  const D = hub.rt.length / 24, N = D - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9200), s = run.calm || run.ended ? { i: run.at, next: run.at, e: 0, near: run.at } : slide(run.x, N), of = (a: (number | null)[], d: number) => a.slice(d * 24, d * 24 + 24).map((v) => v ?? 0), A = of(hub.rt, s.i), B = of(hub.rt, s.next), P = of(hub.da, s.i), Q = of(hub.da, s.next), now = A.map((v, h) => v + (B[h] - v) * s.e), said = P.map((v, h) => v + (Q[h] - v) * s.e), day = of(hub.rt, s.near), low = day.indexOf(Math.min(...day)), high = day.indexOf(Math.max(...day)), all = [...hub.rt, ...hub.da].filter((v): v is number => v !== null), hi = Math.max(...all) + 3, lo = Math.min(...all) - 3, pos = (v: number) => (100 * (v - lo)) / (hi - lo), date = plus(hub.first, s.near), name = `${WEEK[new Date(`${date}T00:00:00Z`).getUTCDay()]} ${dayOf(date)}`;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>On {name}, the cheapest hour was {hour(low)} at <span className="whitespace-nowrap tabular-nums text-accent">{usd(day[low])}</span> and the dearest {hour(high)} at <span className="whitespace-nowrap tabular-nums text-accent">{usd(day[high])}</span>.</Say></div>
      <div className="mt-3 flex gap-2"><div aria-hidden="true" className="relative text-right text-xs tabular-nums text-muted" style={{ flex: "0 0 30px" }}>{[0, 25, 50, 75, 100].filter((v) => v < hi).map((v) => <span key={v} className="absolute right-0" style={{ top: `${100 - pos(v)}%`, transform: "translateY(-50%)" }}>${v}</span>)}</div>
        <div role="img" aria-label={`${name}, 24 prices from ${usd(day[low])} at ${hour(low)} to ${usd(day[high])} at ${hour(high)}`} className="relative flex min-w-0 flex-1" style={{ height: "clamp(230px, 26vw, 300px)", gap: 3 }}>{now.map((v, h) => <span key={h} className="relative block flex-1"><span className="absolute inset-x-0 block" style={{ bottom: `${pos(Math.min(0, v))}%`, height: `${Math.abs(pos(v) - pos(0))}%`, background: h === low || h === high ? "var(--color-accent)" : "var(--color-ink)" }} /><span className="absolute block" style={{ left: -1, right: -1, bottom: `calc(${pos(said[h])}% - 2px)`, height: 4, background: "#A39C8D", border: "1px solid #FFFFFF", boxSizing: "content-box", marginBottom: -1 }} /></span>)}<span aria-hidden="true" className="absolute inset-x-0 block bg-ink" style={{ bottom: `${pos(0)}%`, height: 1 }} /></div></div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18, marginLeft: 38 }}>{[0, 6, 12, 18].map((h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%` }}>{hour(h)}</span>)}</div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-7 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 12, height: 12 }} />the price that came</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 12, height: 12 }} />the cheapest and the dearest hour</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 14, height: 4, background: "#A39C8D" }} />agreed the day before</span><span className="text-muted">USD a MWh</span></p>
      <Slide run={run} now={name}><strong className="inline-block w-[200px]">{name}</strong></Slide>
      <Note>The Hub Average of ERCOT, the Texas grid: the middle of its four trading hubs&apos; prices, not a price anybody&apos;s home pays. {dayOf(hub.first)} to {dayOf(hub.last)} 2026, the last thirty days both prices are held for. Central standard time. Hourly means; a five-minute price can go much higher. Source: ERCOT.</Note>
    </div>
  );
}
