"use client";
// Chain 985 (session 33004), ERCOT direction A: four strips on one clock (use, wind, sun, price), a hand that crosses them, and the
// four figures of its hour. The day is the newest that all of its series hold whole, and it is named once, at the top.
import { useRef, useState } from "react";
import { useCalm, useFrames, useHand } from "../_lib/clock";
import { add, clock, n0, type By } from "../_lib/gridparts";

const PACE = 2.6;

export function OneDay({ hours, by, demand, price }: { hours: string[]; by: By; demand: number[]; price: number[] }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), [play, setPlay] = useState(true), n = hours.length;
  const { t, setT, i } = useHand(n, 0), h = calm && play ? n - 1 : i, running = play && !calm && t < n;
  useFrames(running, box, (dt) => setT((x) => Math.min(n, x + (dt / 1000) * PACE)));
  const wind = add(by, ["wind", "wind_with_battery"], n), sun = add(by, ["solar", "solar_with_battery"], n), gas = add(by, ["natural_gas"], n);
  const top = Math.max(...demand), usd = (v: number) => (v < 0 ? "\u2212" : "") + Math.abs(v).toFixed(2);
  const R = [
    { id: "use", name: "Texas used", unit: "MW", v: demand, max: top, say: n0 }, { id: "gas", name: "Gas made", unit: "MW", v: gas, max: top, say: n0 },
    { id: "sun", name: "The sun made", unit: "MW", v: sun, max: top, say: n0 }, { id: "wind", name: "The wind made", unit: "MW", v: wind, max: top, say: n0 },
    { id: "price", name: "Power cost", unit: "USD per MWh", v: price, max: Math.max(...price), say: usd },
  ];
  const cheap = price.indexOf(Math.min(...price)), dear = price.indexOf(Math.max(...price));
  return (
    <div ref={box}>
      <p className="m-0 max-w-[62ch] font-serif text-[20px] font-semibold leading-snug sm:text-[24px]">Power was cheapest at {clock(cheap)}, USD {usd(price[cheap])}, when the sun made {n0(sun[cheap])} MW, and dearest at {clock(dear)}, USD {usd(price[dear])}, when it made {sun[dear] < 1 ? "none" : `${n0(sun[dear])} MW`}.</p>
      <div className="mt-4 border-t border-ink">
        {R.map((r) => (
          <div key={r.id} className="grid items-center gap-x-8 gap-y-1 border-b border-rule py-2 md:grid-cols-[230px_minmax(0,1fr)]">
            <p className="m-0 flex items-baseline justify-between gap-3 md:block"><span className="text-sm">{r.name}</span><span className="block font-serif text-[26px] font-semibold leading-tight tabular-nums sm:text-[30px]" style={{ color: r.id === "price" ? "var(--color-accent)" : undefined }}>{r.say(r.v[h])} <span className="font-sans text-xs font-normal text-muted">{r.unit}</span></span></p>
            <div className="relative flex items-end gap-[2px]" style={{ height: 66 }} role="img" aria-label={`${r.name}, hour by hour, ${r.unit}: ${r.v.map((v, x) => `${clock(x)} ${r.say(v)}`).join(", ")}.`}>
              {r.v.map((v, x) => <span key={x} className="block" style={{ flex: "1 1 0", height: `${Math.max(0, (100 * v) / r.max)}%`, background: x === h ? "var(--color-accent)" : x < h ? "var(--color-ink)" : "#D5CFC2" }} />)}
            </div>
          </div>
        ))}
        <div aria-hidden="true" className="mt-1 md:pl-[262px]"><div className="flex justify-between text-xs text-muted"><span>midnight</span><span>6 a.m.</span><span>noon</span><span>6 p.m.</span><span>midnight</span></div></div>
      </div>
      <div className="mt-2 flex items-end gap-5 md:pl-[262px]">
        <label className="min-w-0 flex-1 text-sm">The hour from <strong className="tabular-nums">{clock(h)}</strong><input type="range" min="0" max={n - 1} value={h} aria-valuetext={clock(h)} onChange={(e) => { setPlay(false); setT(Number(e.target.value)); }} className="block h-[44px] w-full" style={{ accentColor: "var(--color-accent)" }} /></label>
        <button type="button" disabled={calm} onClick={() => { if (t >= n) { setT(0); setPlay(true); } else setPlay((x) => !x); }} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Still" : running ? "Pause" : t >= n ? "Again" : "Play"}</button>
      </div>
      <p className="m-0 mt-2 max-w-[76ch] text-xs text-muted">Central standard time. The first four strips share one scale. Use and generation: EIA, Form EIA-930, tables eia930_all_demand and eia930_all_generation. Price: ERCOT, real-time at the hub average (its mean over the trading hubs), the plain mean of each hour&apos;s four quarters, table iso_rtm_hub_prices. Coal, nuclear and storage are not drawn.</p>
    </div>
  );
}
