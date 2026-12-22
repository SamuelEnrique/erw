"use client";
// Chain 985 (session 33009), Storage direction B: the average day of a grid's batteries, month by month. Below the line they fill, above it
// they give back.
import { useRef, useState } from "react";
import { Note, Pick, Say, Slide, useRun } from "../_lib/stage";
import { hour, n0, ym } from "../_lib/infra";

type Days = Record<string, number[]>;
export function Shift({ day }: { day: { ercot: Days; caiso?: Days } }) {
  const box = useRef<HTMLDivElement>(null);
  const [g, setG] = useState<"ercot" | "caiso">("ercot"), d = (g === "caiso" && day.caiso) || day.ercot, months = Object.keys(d), run = useRun(box, months.length - 1, 8600);
  const i = Math.min(run.at, months.length - 1), a = d[months[i]], b = d[months[Math.min(i + 1, months.length - 1)]], t = run.at < months.length - 1 ? run.x - run.at : 0, now = a.map((v, h) => v + (b[h] - v) * t);
  const max = Math.max(...Object.values(d).flat()), min = Math.min(...Object.values(d).flat()), span = max - min, zero = (100 * max) / span, hi = a.indexOf(Math.max(...a)), lo = a.indexOf(Math.min(...a)), place = g === "ercot" ? "Texas" : "California";
  return (
    <div ref={box}>
      <div style={{ minHeight: "clamp(88px, 11vw, 132px)" }}><Say wide={48}>In {ym(months[i])}, {place}&apos;s batteries filled hardest at {hour(lo)} and gave most back at {hour(hi)}{hour(hi).endsWith(".") ? "" : "."} At the peak: <span className="whitespace-nowrap tabular-nums text-accent">{n0(a[hi])} MW</span>.</Say></div>
      {day.caiso && <div className="mt-4"><Pick label="Grid" value={g} onPick={(v) => { setG(v); run.restart(); }} of={[["ercot", "Texas"], ["caiso", "California"]]} /></div>}
      <figure className="m-0 mt-5">
        <div role="img" aria-label={`The average day of ${place}'s batteries in ${ym(months[i])}: they take up to ${n0(-a[lo])} MW at ${hour(lo)} and give up to ${n0(a[hi])} MW at ${hour(hi)}`} className="relative" style={{ height: 320 }}>
          {now.map((v, h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%`, width: `calc(${100 / 24}% - 3px)`, top: `${v >= 0 ? zero - (100 * v) / span : zero}%`, height: `${(100 * Math.abs(v)) / span}%`, background: v >= 0 ? "var(--color-accent)" : "var(--color-ink)" }} />)}
          <span className="absolute inset-x-0 bg-ink" style={{ top: `${zero}%`, height: 1 }} />
          <span className="absolute left-0 top-0 text-sm font-semibold text-accent">Giving back</span><span className="absolute bottom-0 left-0 text-sm font-semibold">Filling up</span>
        </div>
        <div aria-hidden="true" className="relative mt-1 h-4 text-xs text-muted">{[0, 6, 12, 18].map((h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%` }}>{hour(h)}</span>)}</div>
      </figure>
      <Slide run={run} now={ym(months[i])}>From {ym(months[0])} to <strong>{ym(months[i])}</strong></Slide>
      <Note>Each bar is the mean of that hour over the days of the month, in standard time, in MW; the scale holds still, so the bars grow as the fleet does. A month short of 95 percent of its hours is left out{g === "ercot" ? ", and so is every month before January 2026, when the series did not yet carry the charging" : ""}. Source: {g === "ercot" ? "the EIA's hourly grid monitor, Form EIA-930, table eia930_all_storage" : "CAISO's own five-minute figures, table caiso_battery_storage"}.</Note>
    </div>
  );
}
