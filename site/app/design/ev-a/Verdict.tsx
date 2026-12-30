"use client";
// Chain 985 (session 33015), EV game direction A: the answer in a sentence, first, and two bills racing year by year until the lines of what each car has
// cost cross. The arithmetic is lib/ev.ts, the page's own.
import { useId, useRef, useState } from "react";
import { DEFAULTS, cumulative, verdict } from "@/lib/ev";
import { Choose, Note, PlayButton, Say, useRun } from "../_lib/stage";
import { inputs, usd, type Ev } from "../_lib/play";
import { ym } from "../_lib/infra";

export function Verdict({ ev }: { ev: Ev }) {
  const id = useId(), box = useRef<HTMLDivElement>(null), [code, setCode] = useState("US"), [miles, setMiles] = useState(DEFAULTS.miles.value), [years, setYears] = useState(DEFAULTS.years.value), run = useRun(box, years, 8200);
  const s = code === "US" ? ev.us : ev.states.find((v) => v[0] === code)!, x = inputs(s, { miles, years }), place = code === "US" ? "a family paying average US prices" : `a family in ${s[1]}`;
  if (!x) return <Say>{s[1]} has no price held, so there is no answer to give.</Say>;
  const v = verdict(x), c = cumulative(x).rows, t = Math.min(run.x, years), gas = x.gasCar + v.gasYear * t, el = x.evCar + v.evYear * t, max = Math.max(c[years].gas, c[years].ev), ahead = c[years].gas - c[years].ev, yes = v.payback !== null && v.payback <= years;
  const paid = v.payback !== null && t >= v.payback, cars = [["The gasoline car", gas, x.gasCar, "var(--color-ink)", `$${s[3]!.toFixed(2)} a gallon`], ["The EV", el, x.evCar, "var(--color-accent)", `${(s[2]! / 10).toFixed(1)} cents a kWh`]] as const;
  return (
    <div ref={box}>
      <Say wide={48}><span className="text-accent">{yes ? "Yes." : v.payback === null ? "No." : `Not in ${years} years.`}</span> {v.payback === null ? <>For {place}, the EV never earns back its higher price.</> : <>For {place}, the EV earns back its higher price in {v.payback.toFixed(1)} years{yes ? <>, and after {years} it is {usd(ahead, 0)} ahead</> : null}.</>}</Say>
      <p className="m-0 mt-2 text-base">Counting two things only: the price of the car and what it runs on. Not repairs, insurance, a home charger or what it sells for.</p>
      <div className="mt-6 border-t border-ink">
        {cars.map(([name, now, price, color, rate]) => (
          <div key={name} className="border-b border-rule py-3"><p className="m-0 flex justify-between gap-x-4 text-base"><span className="min-w-0"><strong className="font-semibold">{name}</strong> <span className="text-sm text-muted">{usd(price, 0)}, then {rate}</span></span><span className="font-mono tabular-nums">{usd(now, 0)}</span></p>
            <div className="relative mt-2" style={{ height: 44, background: "#EFE9DC" }}><span className="absolute inset-y-0 left-0 block" style={{ width: `${(100 * now) / max}%`, background: color }} /><span className="absolute inset-y-0 block bg-white" style={{ left: `${(100 * price) / max}%`, width: 2 }} /></div></div>
        ))}
      </div>
      <p className="m-0 mt-3 text-base" style={{ minHeight: 26 }}><strong className="tabular-nums">Year {t >= years ? years : Math.floor(t)}:</strong> {Math.abs(gas - el) < 1 ? "level" : paid ? <>the EV has cost {usd(gas - el, 0)} less so far.</> : <>the EV has cost {usd(el - gas, 0)} more so far.</>}</p>
      <div className="mt-4 flex flex-wrap items-center gap-x-8 gap-y-3">
        <Choose label="Where you live" value={code} onPick={(q) => { setCode(q); run.restart(); }} of={[["US", "The US as a whole"], ...ev.states.map((q) => [q[0], q[1]] as const)]} /><PlayButton run={run} />
        <span className="flex flex-wrap items-center gap-x-4" style={{ flex: "1 1 340px", maxWidth: 460 }}><label htmlFor={`${id}m`} className="text-sm">Miles a year: <strong className="tabular-nums">{miles.toLocaleString("en-US")}</strong></label><input id={`${id}m`} type="range" min={DEFAULTS.miles.min} max={DEFAULTS.miles.max} step={1000} value={miles} onChange={(e) => setMiles(Number(e.target.value))} className="h-[44px] min-w-[180px] max-w-[260px] flex-1" style={{ accentColor: "var(--color-accent)" }} /></span>
        <span className="flex flex-wrap items-center gap-x-4" style={{ flex: "1 1 340px", maxWidth: 460 }}><label htmlFor={`${id}y`} className="text-sm">Years you keep it: <strong>{years}</strong></label><input id={`${id}y`} type="range" min="2" max={DEFAULTS.years.max} step="1" value={years} onChange={(e) => { setYears(Number(e.target.value)); run.to(Number(e.target.value)); }} className="h-[44px] min-w-[180px] max-w-[260px] flex-1" style={{ accentColor: "var(--color-accent)" }} /></span>
      </div>
      <Note>The white line in each bar is the price of the car. Two 2025 Chevrolet Equinoxes: gasoline at {usd(x.gasCar, 0)} and {x.mpg} miles a gallon, electric at {usd(x.evCar, 0)} and {x.kwhPerMile} kWh a mile, all charged at home. No tax credit: the federal one ended for cars bought after 30 September 2025. Prices stay as they are for all the years, and money later counts the same as money now. Home power of {ym(ev.power_month)}{code === "US" || s[4] === "state" ? "" : ", and the region's gasoline price, since EIA publishes none for this state"}; gasoline of the week of {Number(ev.gas_week.slice(8))} {ym(ev.gas_week)}. Source: EIA; tables eia_retail_electricity_prices and eia_regional_retail_fuel_prices.</Note>
    </div>
  );
}
