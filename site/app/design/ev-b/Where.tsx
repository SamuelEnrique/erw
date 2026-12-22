"use client";
// Chain 985 (session 33015), EV game direction B: the same two cars in every state. The years pass and a state fills in when its EV has earned back
// its higher price.
import { useMemo, useRef, useState } from "react";
import { verdict } from "@/lib/ev";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { inputs, usd, type Ev } from "../_lib/play";
import { ym } from "../_lib/infra";

const TOP = 8, STEPS = TOP * 4;
export function Where({ ev, shapes }: { ev: Ev; shapes: [string, string][] }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, STEPS, 8400), y = run.at / 4, [code, setCode] = useState("TX");
  const rows = useMemo(() => ev.states.flatMap((s) => { const x = inputs(s); return x ? [{ code: s[0], name: s[1], s, ...verdict(x) }] : []; }).sort((a, b) => (a.payback ?? 1e9) - (b.payback ?? 1e9)), [ev]);
  const by = new Map(rows.map((r) => [r.code, r])), done = rows.filter((r) => r.payback !== null && r.payback <= y).length, me = by.get(code)!, first = rows[0], last = rows[rows.length - 1], say = (p: number | null) => (p === null ? "never" : `${p.toFixed(1)} years`), list = [...rows.slice(0, 4), ...rows.slice(-4)];
  return (
    <div ref={box}>
      <div style={{ minHeight: "clamp(88px, 7vw, 92px)" }}><Say wide={58}>{run.at >= STEPS ? <>It takes <span className="text-accent">{say(first.payback)}</span> in {first.name} and <span className="text-accent">{last.payback === null ? "forever" : say(last.payback)}</span> in {last.name}.</> : <>After {y} {y === 1 ? "year" : "years"}, the EV has paid for itself in <span className="whitespace-nowrap tabular-nums text-accent">{done} of {rows.length}</span> places.</>}</Say></div>
      <div className="mt-3 grid items-center gap-x-12 gap-y-6 lg:grid-cols-[minmax(0,7fr)_minmax(0,4fr)]">
        <div><svg viewBox="0 0 975 610" role="img" aria-label={`Map of the US after ${y} years: the EV has paid for itself in ${done} of ${rows.length} places`} className="block w-full">{[...shapes].sort((a, b) => Number(a[0] === code) - Number(b[0] === code)).map(([k, p]) => { const r = by.get(k), on = r?.payback != null && r.payback <= y; return <path key={k} d={p} fill={on ? "var(--color-accent)" : "#E4DCCB"} stroke={k === code ? "var(--color-ink)" : "#FFFFFF"} strokeWidth={k === code ? 3.5 : 1.2} style={{ paintOrder: "stroke" }} />; })}</svg>
          <p className="m-0 mt-1 flex flex-wrap gap-x-6 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 14, height: 14 }} />Has paid for itself</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 14, height: 14, background: "#E4DCCB" }} />Not yet</span></p></div>
        <div>
          <Choose label="Your state" value={code} onPick={setCode} of={ev.states.map((s) => [s[0], s[1]] as const)} />
          <p className="m-0 mt-2 text-base" style={{ minHeight: 76 }}><strong>{me.name}: {say(me.payback)}.</strong> 100 miles cost {usd(me.gasPer100)} on gasoline and {usd(me.evPer100)} on electricity.</p>
          <ol className="m-0 mt-2 list-none border-t border-ink p-0" aria-label="The four quickest and the four slowest">{list.map((r, i) => <li key={r.code} className="flex justify-between gap-4 border-b border-rule py-1.5 text-sm" style={i === 4 ? { borderTop: "1px solid var(--color-ink)", marginTop: 8 } : undefined}><span>{i === 0 ? <strong>Quickest: </strong> : i === 4 ? <strong>Slowest: </strong> : null}{r.name}</span><span className="font-mono tabular-nums">{say(r.payback)}</span></li>)}</ol>
        </div>
      </div>
      <Slide run={run} now={`${y} years`}>After <strong>{y}</strong> years</Slide>
      <Note>The years until cheaper driving earns back the EV&apos;s higher price. Two 2025 Chevrolet Equinoxes, $28,600 on gasoline and $33,600 electric, 15,000 miles a year, all charged at home, no tax credit, today&apos;s prices for all the years. Not counted: repairs, insurance, a home charger, resale. Many states have no gasoline price of their own from the EIA, so their region&apos;s is used; states that share one differ only by their power price. Home power of {ym(ev.power_month)}, gasoline of the week of {Number(ev.gas_week.slice(8))} {ym(ev.gas_week)}. Source: EIA; tables eia_retail_electricity_prices and eia_regional_retail_fuel_prices.</Note>
    </div>
  );
}
