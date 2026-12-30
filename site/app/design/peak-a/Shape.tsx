"use client";
// Chain 985 (session 33018), ERCOT peak premium direction A: the shape of a Texas day, year after year. Each year stands still for most of its turn, then
// becomes the next one; under it the premium of every year, the page's own figure.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { usd } from "../_lib/price";
import { hour, ym } from "../_lib/infra";

export function Shape({ years, hours, to }: { years: Record<string, number[]>; hours: Record<string, number[]>; to: string }) {
  const Y = Object.keys(years).sort(), N = Y.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = Math.min(N, Math.floor(run.x)), f = run.calm || run.ended ? 0 : Math.max(0, (run.x - i - 0.6) / 0.4), e = f * f * (3 - 2 * f), show = i + (f > 0.5 ? 1 : 0), y = Y[show], prem = years[y][3], a = hours[Y[i]], b = hours[Y[Math.min(N, i + 1)]];
  const max = Math.max(...Object.values(hours).flat()), top = Math.max(...Y.map((v) => years[v][3])), last = y === Y[N];
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={56}>In {y}{last ? " so far" : ""}, 4 to 9 p.m. in Texas cost {Math.abs(prem) < 1 ? <span className="text-accent">about the same as noon to 4</span> : <><span className="whitespace-nowrap tabular-nums text-accent">{usd(prem)} more</span> a MWh than noon to 4</>}.</Say></div>
      <div role="img" aria-label={`The middle price of each hour of the day in ${y}, from ${usd(Math.min(...hours[y]))} to ${usd(Math.max(...hours[y]))} a MWh`} className="relative mt-3" style={{ height: "clamp(170px, 20vw, 250px)" }}>
        {a.map((v, h) => { const p = v + (b[h] - v) * e, c = h >= 16 && h < 21 ? "var(--color-accent)" : h >= 12 && h < 16 ? "var(--color-ink)" : "#CFC5B2"; return <span key={h} className="absolute bottom-0 block" style={{ left: `${(100 * h) / 24}%`, width: `calc(${100 / 24}% - 3px)`, height: `${(100 * p) / max}%`, background: c }} />; })}
      </div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18 }}>{[0, 6, 12, 18].map((h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%` }}>{hour(h)}</span>)}</div>
      <p className="m-0 mt-1 flex flex-wrap gap-x-6 gap-y-1 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 12, height: 12 }} />Noon to 4: {usd(years[y][0])}</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 12, height: 12 }} />4 to 9 p.m.: {usd(years[y][1])}</span></p>
      <div className="mt-5" role="img" aria-label={`What the evening cost above midday, by year: ${Y.map((v) => `${v} ${usd(years[v][3])}`).join(", ")}`}><p className="m-0 text-sm font-semibold">The evening above midday, USD a MWh</p><div className="mt-2 grid" style={{ gridTemplateColumns: `repeat(${Y.length}, minmax(0, 1fr))`, columnGap: 3 }}>{Y.map((v, j) => { const p = Math.max(0, years[v][3]); return <span key={v} className="block text-center text-xs"><span className="flex flex-col justify-end" style={{ height: 78 }}><span className="tabular-nums" style={{ visibility: j <= show ? "visible" : "hidden" }}>{years[v][3].toFixed(1).replace("-0.0", "0.0")}</span><span className="mt-0.5 block" style={{ height: Math.max(1, (56 * p) / top), background: j === show ? "var(--color-accent)" : "#A39C8D", visibility: j <= show ? "visible" : "hidden" }} /></span><span className="mt-1 block" style={{ fontWeight: j === show ? 700 : 400 }}><span className="sm:hidden">{v.slice(2)}</span><span className="hidden sm:inline">{v}</span></span></span>; })}</div></div>
      <Slide run={run} now={y}><strong>{y}</strong></Slide>
      <Note>The middle price of all the quarter hours in each block, in USD a MWh: half cost more, half less, so one storm does not move it. ERCOT&apos;s hub average, real time, Texas clock. {Y[N]} runs to December in the figures and to the end of {ym(to)} in the hourly shape, less its last days. The premium is the published figure of ercot_peak_premium_annual; the hours are read from ercot_all_hub_prices_history. Source: ERCOT.</Note>
    </div>
  );
}
