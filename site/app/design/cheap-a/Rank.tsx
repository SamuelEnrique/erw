"use client";
// Chain 985 (session 33019), Where power is cheap direction A: thirteen places ranked by a year's average, and then by one month's, sliding from the one
// order into the other. The figures are the page's own.
import { useRef } from "react";
import { Note, PlayButton, Say, useRun } from "../_lib/stage";
import { GRID, usd, type Cheap } from "../_lib/price";
import { ym } from "../_lib/infra";

const FILL = 38, HOLD = 58, SLIDE = 80, END = 100, ORD = ["", "cheapest", "second cheapest", "third cheapest", "fourth cheapest", "fifth cheapest"];
export function Rank({ cheap }: { cheap: Cheap }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, END, 8600), x = run.calm ? run.at : run.x, f = Math.max(0, Math.min(1, (x - HOLD) / (SLIDE - HOLD))), e = f * f * (3 - 2 * f), month = f > 0.5, now = month ? cheap.month : cheap.year, n = cheap.year.length, max = Math.max(...cheap.year.map((p) => p[2]), ...cheap.month.map((p) => p[2])), rank = new Map(cheap.month.map((p, i) => [p[0], [i, p[2]] as const])), end = cheap.month[n - 1], was = cheap.year.findIndex((p) => p[0] === end[0]) + 1, low = (s: string) => s.replace(/^The /, "the ");
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={60}>{month ? <>In {ym(cheap.end_month)}, {end[1]} was the dearest of all: <span className="whitespace-nowrap text-accent">{usd(end[2])}</span>. Over the year it was the {ORD[was] ?? `number ${was}`}.</> : <>Over a year, power is cheapest in {low(now[0][1])}: <span className="whitespace-nowrap text-accent">{usd(now[0][2])}</span> a MWh. {now[n - 1][1]} pays {usd(now[n - 1][2])}.</>}</Say></div>
      <div className="mt-3 flex flex-wrap items-center gap-3"><div role="group" aria-label="Which average" className="flex">{([["Year to " + ym(cheap.end_month), HOLD - 1, !month], [ym(cheap.end_month) + " alone", END, month]] as const).map(([s, t, on]) => <button key={s} type="button" aria-pressed={on} onClick={() => run.to(t)} className="min-h-[44px] px-4 text-sm" style={{ border: "1px solid var(--color-ink)", marginLeft: -1, color: on ? "#FFFFFF" : "var(--color-ink)", background: on ? "var(--color-accent)" : "#FFFFFF" }}>{s}</button>)}</div><PlayButton run={run} /></div>
      <ol className="relative m-0 mt-4 list-none border-t border-ink p-0" style={{ height: n * 34 }}>
        {cheap.year.map((p, i) => { const [j, v] = rank.get(p[0])!, price = p[2] + (v - p[2]) * e, grow = Math.max(0, Math.min(1, (x / FILL) * n - i)), at = i + (j - i) * e, hot = (month ? j : i) === 0 || p[0] === end[0]; return (
          <li key={p[0]} className="absolute inset-x-0 grid grid-cols-[132px_minmax(0,1fr)_54px] items-center gap-x-3 border-b border-rule sm:grid-cols-[230px_minmax(0,1fr)_64px]" style={{ top: at * 34, height: 34 }}><span className="overflow-hidden whitespace-nowrap text-sm" style={{ fontWeight: hot ? 700 : 400 }}>{p[1].replace(/, .*/, "")} <span className="hidden text-xs font-normal text-muted sm:inline">{GRID[p[0].split(":")[0]]}</span></span><span aria-hidden="true" className="block" style={{ height: 18, width: `${(100 * price * grow) / max}%`, background: hot ? "var(--color-accent)" : "var(--color-ink)" }} /><span className="text-right font-mono text-sm tabular-nums" style={{ visibility: grow > 0 ? "visible" : "hidden" }}>{(f > 0 && f < 1 ? price : now.find((q) => q[0] === p[0])![2]).toFixed(2)}</span></li>); })}
      </ol>
      <Note>Average day-ahead price, USD a MWh, every hour counted the same: the wholesale price at the grid&apos;s hub or zone, not a bill. Wires, fees and taxes come on top. The southern Plains have 8,736 of the year&apos;s 8,760 hours and the northern Plains 8,712. PJM, the Midwest, New York and New England are not here: their prices need a license to show, so the cheapest place in the country may be somewhere else. Sources: ERCOT, CAISO, SPP; table hub_price_comparison.</Note>
    </div>
  );
}
