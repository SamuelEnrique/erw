"use client";
// Chain 985 (session 33019), Where power is cheap direction B: a year of each place as a hundred squares, one for each hundredth of its hours: below
// zero, ordinary, or above USD 200. The squares are laid in; the places stand in the order of their average.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { usd, type Cheap } from "../_lib/price";

export function Hundred({ cheap }: { cheap: Cheap }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, 100, 8400), [id, setId] = useState(cheap.year[0][0]), p = cheap.year.find((x) => x[0] === id)!, cut = (x: typeof p) => [Math.round(x[3]), Math.round(x[4])] as const, [neg, high] = cut(p), low = (s: string) => s.replace(/^The /, "the "), tens = (n: number) => (n === 0 ? "none" : n);
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={60}>Of every 100 hours in {low(p[1])}, <span className="whitespace-nowrap text-accent">{tens(neg)} cost less than nothing</span> and {tens(high)} cost over $200.</Say></div>
      <ol className="m-0 mt-3 grid list-none grid-cols-3 gap-x-4 gap-y-5 border-t border-ink p-0 pt-4 sm:grid-cols-4 lg:grid-cols-7" aria-label="Thirteen places, cheapest first">
        {cheap.year.map((x) => { const [a, b] = cut(x); return (
          <li key={x[0]}><svg viewBox="0 0 100 100" role="img" aria-label={`${x[1]}: ${x[3]} percent of hours below zero, ${x[4]} percent above 200 dollars`} className="block w-full">{Array.from({ length: Math.min(100, run.at) }, (_, i) => <rect key={i} x={(i % 10) * 10} y={Math.floor(i / 10) * 10} width={8.6} height={8.6} fill={i < a ? "var(--color-accent)" : i >= 100 - b ? "var(--color-ink)" : "#DDD3BF"} />)}</svg>
            <p className="m-0 mt-1 text-sm leading-tight" style={{ minHeight: 54 }}><strong style={{ color: x[0] === id ? "var(--color-accent)" : undefined }}>{x[1]}</strong><br /><span className="tabular-nums">{usd(x[2])}</span> on average</p></li>); })}
        <li className="hidden self-start text-sm lg:block"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 13, height: 13 }} />Below zero</span><span className="mt-2 flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 13, height: 13, background: "#DDD3BF" }} />Up to $200</span><span className="mt-2 flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 13, height: 13 }} />Over $200</span></li>
      </ol>
      <p className="m-0 mt-3 flex flex-wrap gap-x-5 gap-y-1 text-sm lg:hidden"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 13, height: 13 }} />Below zero</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 13, height: 13, background: "#DDD3BF" }} />Up to $200</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 13, height: 13 }} />Over $200</span></p>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Your place" value={id} onPick={setId} of={cheap.year.map((x) => [x[0], x[1]] as const)} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={`${run.at} of 100 hours`}><strong className="tabular-nums">{run.at}</strong> of 100 hours</Slide></div></div>
      <Note>A square is one hundredth of the hours of the year to October 2026, rounded, so a place with a few such hours can show none. The squares are sorted, not in the order of the day. Day-ahead prices at the grid&apos;s hub or zone, USD a MWh, before wires and fees. PJM, the Midwest, New York and New England are not here: their prices need a license to show. Sources: ERCOT, CAISO, SPP; table hub_price_comparison.</Note>
    </div>
  );
}
