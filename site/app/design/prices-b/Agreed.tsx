"use client";
// Chain 985 (session 33017), Power prices direction B: one place, one day. The steps are what was agreed the day before; the bars are what the quarter
// hour cost when it came, red where it cost more.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { mean, usd, type Day } from "../_lib/price";
import { hour } from "../_lib/infra";
import { sayDay } from "../_lib/who";

export function Agreed({ hubs, days }: { hubs: string[][]; days: Day[] }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, 96, 8600), [k, setK] = useState(days.length - 1), [i, setI] = useState(6), [rt, da] = days[k].hubs[i], q = run.at, name = hubs[i][1].replace(/^The /, "the ");
  const all = [...rt, ...da], hi = Math.max(1, ...all), lo = Math.min(0, ...all), span = hi - lo, y = (v: number) => (100 * (hi - v)) / span, paid = q ? mean(rt.slice(0, q)) : 0, due = q ? mean(rt.slice(0, q).map((_, j) => da[Math.floor(j / 4)])) : 0, gap = (Math.round(100 * paid) - Math.round(100 * due)) / 100, over = q >= 96;
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={58}>{q === 0 ? <>What {name} agreed to pay, hour by hour.</> : <>{over ? "Over the day" : <>By {hour(Math.floor(q / 4) % 24)}</>}, power in {name} cost <span className="whitespace-nowrap tabular-nums text-accent">{usd(Math.abs(gap))} {gap < 0 ? "less" : "more"}</span> a MWh than agreed{over ? <>: {usd(paid)} against {usd(due)}</> : null}.</>}</Say></div>
      <div className="mt-3 flex gap-2"><div className="relative text-right text-xs text-muted" style={{ flex: "0 0 40px" }}>{[hi, 0, lo].filter((v, j, a) => a.indexOf(v) === j).map((v) => <span key={v} className="absolute right-0" style={{ top: `${y(v)}%`, transform: v === hi ? undefined : v === lo && lo < 0 ? "translateY(-100%)" : "translateY(-50%)" }}>{usd(v, 0)}</span>)}</div>
        <div role="img" aria-label={`${hubs[i][1]}, ${sayDay(days[k].day)}: agreed the day before from ${usd(Math.min(...da))} to ${usd(Math.max(...da))}, paid from ${usd(Math.min(...rt))} to ${usd(Math.max(...rt))} a MWh`} className="relative min-w-0 flex-1" style={{ height: "clamp(210px, 28vw, 320px)" }}>
          {rt.map((v, j) => j < q ? <span key={j} className="absolute block" style={{ left: `${(100 * j) / 96}%`, width: `calc(${100 / 96}% - 1px)`, top: `${y(Math.max(v, 0))}%`, height: `max(1px, ${(100 * Math.abs(v)) / span}%)`, background: v > da[Math.floor(j / 4)] ? "var(--color-accent)" : "#A39C8D" }} /> : null)}
          <span className="absolute inset-x-0 block bg-ink" style={{ top: `${y(0)}%`, height: 1 }} />
          {da.map((v, j) => <span key={j} className="absolute block bg-ink" style={{ left: `${(100 * j) / 24}%`, width: `${100 / 24}%`, top: `calc(${y(v)}% - 1.5px)`, height: 3 }} />)}
          {da.slice(1).map((v, j) => <span key={j} className="absolute block bg-ink" style={{ left: `calc(${(100 * (j + 1)) / 24}% - 0.5px)`, width: 1, top: `${y(Math.max(v, da[j]))}%`, height: `${(100 * Math.abs(v - da[j])) / span}%` }} />)}
        </div></div>
      <p aria-hidden="true" className="relative m-0 mt-1 text-xs" style={{ height: 18, marginLeft: 48, maxWidth: "none" }}>{[0, 6, 12, 18].map((h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%` }}>{hour(h)}</span>)}</p>
      <p className="m-0 mt-1 flex flex-wrap gap-x-6 gap-y-1 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 18, height: 3 }} />Agreed the day before</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 12, height: 12 }} />Cost more than that</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: "#A39C8D" }} />Cost less or the same</span></p>
      <div className="flex flex-wrap items-center gap-x-8 gap-y-2"><div className="min-w-0 flex-1" style={{ flexBasis: 340 }}><Slide run={run} now={`${Math.floor(q / 4)} hours`}>{q >= 96 ? "The whole day" : <>To <strong>{hour(Math.floor(q / 4) % 24)}</strong></>}</Slide></div><Choose label="Where" value={String(i)} onPick={(v) => { setI(Number(v)); run.restart(); }} of={hubs.map((h, j) => [String(j), h[1]] as const)} /><Choose label="The day" value={String(k)} onPick={(v) => { setK(Number(v)); run.restart(); }} of={days.map((x, j) => [String(j), sayDay(x.day)] as const)} /></div>
      <Note>The averages count every quarter hour the same, not by how much power was bought. The place&apos;s own clock. Day-ahead every hour, real time every 15 minutes, at the grids&apos; own hubs. Only whole days are offered. New York, New England, PJM and the Midwest are not here: their prices need a license to show. Sources: ERCOT, CAISO, SPP; tables iso_dam_hub_prices and iso_rtm_hub_prices.</Note>
    </div>
  );
}
