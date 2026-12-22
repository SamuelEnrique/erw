"use client";
// Chain 985 (session 33043), One hub direction A: thirty days of ERCOT's Hub Average, the price of the day before in grey and the price that came in red, both
// ending at the same hour.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { hour } from "../_lib/infra";
import { dayOf, plus, usd, type Hub } from "../_lib/learn";

export function Promise({ hub }: { hub: Hub }) {
  const H = hub.da.length, N = H / 4, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9200), k = Math.min(H - 1, run.at * 4), done = run.at >= N, all = [...hub.da, ...hub.rt].filter((v): v is number => v !== null), hi = Math.max(...all) + 4, lo = Math.min(...all) - 4, x = (i: number) => (1000 * i) / (H - 1), y = (v: number) => (300 * (hi - v)) / (hi - lo), line = (a: (number | null)[], n: number) => a.slice(0, n + 1).map((v, i) => (v === null ? "" : `${i === 0 || a[i - 1] === null ? "M" : "L"}${x(i).toFixed(1)},${y(v).toFixed(1)}`)).join(""), mean = (a: (number | null)[]) => { const h = a.filter((v): v is number => v !== null); return h.reduce((s, v) => s + v, 0) / h.length; }, da = hub.da[k], rt = hub.rt[k], date = dayOf(plus(hub.first, Math.floor(k / 24)));
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{done ? <>Over thirty days, power came in at <span className="whitespace-nowrap tabular-nums text-accent">{usd(mean(hub.rt))}</span> a MWh on average. The day before had said {usd(mean(hub.da))}.</> : da === null || rt === null ? <>On {date}, one of the two prices is missing.</> : <>On {date} at {hour(k % 24)}, a MWh went for <span className="whitespace-nowrap tabular-nums text-accent">{usd(rt)}</span>. The day before had said {usd(da)}.</>}</Say></div>
      <div className="mt-3 flex gap-2"><div aria-hidden="true" className="relative text-right text-xs tabular-nums text-muted" style={{ flex: "0 0 30px" }}>{[0, 25, 50, 75, 100].filter((v) => v < hi).map((v) => <span key={v} className="absolute right-0" style={{ top: `${y(v) / 3}%`, transform: "translateY(-50%)" }}>${v}</span>)}</div>
        <div className="relative min-w-0 flex-1" style={{ height: "clamp(230px, 27vw, 310px)" }}><svg viewBox="0 0 1000 300" preserveAspectRatio="none" role="img" aria-label={`ERCOT Hub Average, ${dayOf(hub.first)} to ${dayOf(hub.last)}: real time averaged ${usd(mean(hub.rt))}, the day before ${usd(mean(hub.da))}`} className="absolute inset-0 h-full w-full"><line x1="0" x2="1000" y1={y(0)} y2={y(0)} stroke="var(--color-ink)" vectorEffect="non-scaling-stroke" /><path d={line(hub.da, k)} fill="none" stroke="#A39C8D" strokeWidth={3} vectorEffect="non-scaling-stroke" /><path d={line(hub.rt, k)} fill="none" stroke="var(--color-accent)" strokeWidth={1.8} vectorEffect="non-scaling-stroke" /></svg>{!done && rt !== null && <span aria-hidden="true" className="absolute block rounded-full bg-accent" style={{ left: `calc(${x(k) / 10}% - 6px)`, top: `calc(${y(rt) / 3}% - 6px)`, width: 12, height: 12 }} />}</div></div>
      <div aria-hidden="true" className="mt-1 flex justify-between text-xs" style={{ marginLeft: 38 }}><span>{dayOf(hub.first)}</span><span>{dayOf(plus(hub.first, 15))}</span><span>{dayOf(hub.last)}</span></div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-7 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 18, height: 4, background: "#A39C8D" }} />agreed the day before</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 18, height: 4 }} />the price that came</span><span className="text-muted">USD a MWh</span></p>
      <Slide run={run} now={done ? "Thirty days" : `${date}, ${hour(k % 24)}`}><strong className="inline-block w-[170px]">{done ? "Thirty days" : `${date}, ${hour(k % 24)}`}</strong></Slide>
      <Note>The Hub Average of ERCOT, the Texas grid: the middle of its four trading hubs&apos; prices, not a price anybody&apos;s home pays. Both lines stop at the last day both prices are held for, {dayOf(hub.last)} 2026. Central standard time. Hourly means; a five-minute price can go much higher. Source: ERCOT.</Note>
    </div>
  );
}
