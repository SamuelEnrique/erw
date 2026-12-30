"use client";
// Chain 985 (session 33010), Curtailment direction A: California's unused wind and sun by the hour of the day, one year after another.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { hour, n0, type Waste } from "../_lib/infra";

export function Noon({ w }: { w: { years: Waste["years"] } }) {
  const box = useRef<HTMLDivElement>(null);
  const ys = Object.keys(w.years), run = useRun(box, ys.length - 1, 8200), i = run.at, y = ys[i], per = (k: string) => w.years[k].solar.map((s, h) => [s / w.years[k].days, w.years[k].wind[h] / w.years[k].days]);
  const a = per(y), b = per(ys[Math.min(i + 1, ys.length - 1)]), t = Math.max(0, (run.x - i - 0.45) / 0.55), now = a.map((v, h) => [v[0] + (b[h][0] - v[0]) * t, v[1] + (b[h][1] - v[1]) * t]);
  const max = Math.max(...ys.flatMap((k) => per(k).map((v) => v[0] + v[1]))), all = w.years[y].solar.reduce((s, v) => s + v, 0) + w.years[y].wind.reduce((s, v) => s + v, 0), top = a.map((v) => v[0] + v[1]), hi = top.indexOf(Math.max(...top)), part = w.years[y].months < 12;
  return (
    <div ref={box}>
      <Say wide={48}>In {y}{part ? " so far" : ""}, California turned away <span className="whitespace-nowrap tabular-nums text-accent">{(all / 1e6).toFixed(2)} million MWh</span> of wind and sun. At {hour(hi)} it was <span className="whitespace-nowrap tabular-nums">{n0(top[hi])} MW</span> on the average day.</Say>
      <figure className="m-0 mt-5">
        <p className="m-0 mb-2 flex flex-wrap gap-x-8 gap-y-1 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 14, height: 14 }} />Sun</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 14, height: 14 }} />Wind</span></p>
        <div role="img" aria-label={`Unused wind and solar power by hour of the average day of ${y}: ${n0(top[hi])} MW at ${hour(hi)}, ${n0(top[0])} MW at midnight`} className="flex items-end gap-[3px] border-b border-ink" style={{ height: 300 }}>
          {now.map(([s, v], h) => <span key={h} className="flex h-full min-w-0 flex-col justify-end" style={{ flex: "1 1 0" }}><span className="block bg-accent" style={{ height: `${(100 * s) / max}%` }} /><span className="block bg-ink" style={{ height: `${(100 * v) / max}%` }} /></span>)}
        </div>
        <div aria-hidden="true" className="relative mt-1 h-4 text-xs text-muted">{[0, 6, 12, 18].map((h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%` }}>{hour(h)}</span>)}</div>
      </figure>
      <Slide run={run} now={y}>From {ys[0]} to <strong>{y}</strong></Slide>
      <Note>MWh curtailed in each hour of the day over the days held, so a bar reads as average MW; the clock is California&apos;s own. {ys[ys.length - 1]} is January to October, {w.years[ys[ys.length - 1]].days} days, without the two quiet months at the year&apos;s end, so its average day looks somewhat higher than a whole year&apos;s would. CAISO&apos;s own five-minute figures, table caiso_curtailment_profile.</Note>
    </div>
  );
}
