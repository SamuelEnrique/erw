"use client";
// Chain 985 (session 33017), Power prices direction A: nine places on one scale. A day of real-time prices passes; each dot is the price now and the
// band behind it is where the price has been since midnight. What was agreed the day before for the same hour stands beside it.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { GRID, usd, type Day } from "../_lib/price";
import { hour } from "../_lib/infra";
import { sayDay } from "../_lib/who";

export function Nine({ hubs, days }: { hubs: string[][]; days: Day[] }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, 95, 8800), [k, setK] = useState(days.length - 1), d = days[k], q = run.at, h = Math.floor(q / 4), now = d.hubs.map((x) => x[0][q]), all = d.hubs.flatMap((x) => x[0]), lo = Math.min(0, ...all), hi = Math.max(...all), at = (v: number) => (100 * (v - lo)) / (hi - lo);
  const top = now.indexOf(Math.max(...now)), low = now.indexOf(Math.min(...now)), name = (i: number) => hubs[i][1].replace(/^The /, "the "), clock = `${h % 12 || 12}:${String((q % 4) * 15).padStart(2, "0")} ${h < 12 ? "a.m." : "p.m."}`, ticks = [0, 25, 50, 75, 100, 200, 300, 400, 500].filter((t) => t <= hi && (hi < 130 || t % 100 === 0));
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={62}>At {clock}, power cost <span className="whitespace-nowrap tabular-nums text-accent">{usd(now[top])}</span> in {name(top)} and <span className="whitespace-nowrap tabular-nums text-accent">{usd(now[low])}</span> in {name(low)}.</Say></div>
      <div className="mt-3 border-t border-ink">
        <div className="grid grid-cols-[minmax(0,1fr)_84px_84px] items-end gap-x-3 border-b border-rule py-1.5 text-xs text-muted sm:grid-cols-[210px_minmax(0,1fr)_96px_96px] sm:gap-x-4"><span>USD a MWh</span><span className="relative hidden sm:block" style={{ height: 16 }}>{ticks.map((t) => <span key={t} className="absolute" style={{ left: `${at(t)}%`, transform: "translateX(-50%)" }}>{t}</span>)}</span><span className="text-right">Now</span><span className="text-right">Agreed the day before</span></div>
        {hubs.map(([id, place, grid], i) => { const past = d.hubs[i][0].slice(0, q + 1), a = Math.min(...past), b = Math.max(...past); return (
          <div key={id} className="grid grid-cols-[minmax(0,1fr)_84px_84px] items-center gap-x-3 border-b border-rule py-1.5 sm:grid-cols-[210px_minmax(0,1fr)_96px_96px] sm:gap-x-4">
            <span className="text-base leading-tight">{place} <span className="text-xs text-muted">{GRID[grid]}</span></span>
            <span aria-hidden="true" className="relative order-last col-span-3 block sm:order-none sm:col-span-1" style={{ height: 22 }}><span className="absolute inset-x-0 block" style={{ top: 10, height: 1, background: "#DDD6C7" }} /><span className="absolute block bg-ink" style={{ left: `${at(0)}%`, top: 3, height: 16, width: 1 }} /><span className="absolute block" style={{ left: `${at(a)}%`, width: `${at(b) - at(a)}%`, top: 6, height: 10, background: "#D9CDB6" }} /><span className="absolute block rounded-full" style={{ left: `calc(${at(now[i])}% - 7px)`, top: 4, width: 14, height: 14, background: i === top || i === low ? "var(--color-accent)" : "var(--color-ink)" }} /></span>
            <span className="text-right font-mono text-base font-semibold tabular-nums">{now[i].toFixed(2)}</span><span className="text-right font-mono text-base tabular-nums text-muted">{d.hubs[i][1][h].toFixed(2)}</span>
          </div>); })}
      </div>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><div className="min-w-0 flex-1" style={{ flexBasis: 420 }}><Slide run={run} now={clock}><strong className="tabular-nums">{clock}</strong></Slide></div><Choose label="The day" value={String(k)} onPick={(v) => { setK(Number(v)); run.restart(); }} of={days.map((x, i) => [String(i), sayDay(x.day)] as const)} /></div>
      <Note>Each place on its own clock, so {hour(18)} in California is two hours after {hour(18)} in Texas. The band is the day so far; the short upright line is zero. Real time every 15 minutes, day-ahead every hour, at the grids&apos; own hubs. Only whole days are offered. New York, New England, PJM and the Midwest are not here: their prices need a license to show. Sources: ERCOT, CAISO, SPP; tables iso_rtm_hub_prices and iso_dam_hub_prices.</Note>
    </div>
  );
}
