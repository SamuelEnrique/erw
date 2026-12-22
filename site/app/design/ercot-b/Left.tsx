"use client";
// Chain 985 (session 33004), ERCOT direction B: a day's demand; the wind's megawatts come off the top, then the sun's; what stands is
// what every other source had to cover. The hour's price is under it. Three steps, which a reader can also press.
import { useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { add, clock, n0, stop, type By } from "../_lib/gridparts";

const STEP = 2700, END = 3 * STEP;
const ease = (x: number) => { const v = Math.min(1, Math.max(0, x)); return v * v * (3 - 2 * v); };

export function Left({ date, by, demand, price }: { date: string; by: By; demand: number[]; price: number[] }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), [t, setT] = useState(0), [play, setPlay] = useState(true);
  const n = demand.length, now = calm && play ? END : t, running = play && !calm && t < END;
  useFrames(running, box, (dt) => setT((x) => Math.min(END, x + dt)));
  const wind = add(by, ["wind", "wind_with_battery"], n), sun = add(by, ["solar", "solar_with_battery"], n);
  const a = ease((now - STEP * 0.7) / 1500), b = ease((now - STEP * 1.6) / 1500), c = ease((now - STEP * 2.4) / 900);
  const rest = demand.map((d, i) => d - wind[i] - sun[i]), top = Math.max(...demand) * 1.02, pMax = Math.max(...price);
  const lo = rest.indexOf(Math.min(...rest)), hi = rest.indexOf(Math.max(...rest));
  const step = now < STEP * 0.7 ? 0 : now < STEP * 1.6 ? 1 : 2, usd = (v: number) => v.toFixed(2);
  const go = (s: number) => { setPlay(false); setT([0, STEP * 1.55, END][s]); };
  const SAY = [`Texas used ${n0(Math.min(...demand))} to ${n0(Math.max(...demand))} MW.`, `The wind made ${n0(Math.min(...wind))} to ${n0(Math.max(...wind))} MW of it.`, `With the sun off too, ${n0(rest[hi])} MW was left at ${clock(hi)}, and ${n0(rest[lo])} at ${stop(clock(lo))}`];
  return (
    <div className="grid gap-x-12 gap-y-6 lg:grid-cols-[300px_minmax(0,1fr)]" ref={box}>
      <section aria-label="The three steps">
        <p className="m-0 text-sm text-muted">{date} 2026, Central standard time</p>
        <p className="m-0 mt-2 font-serif text-[22px] font-semibold leading-snug lg:min-h-[132px]" aria-live={running ? "off" : "polite"}>{SAY[step]}</p>
        <ol className="m-0 mt-4 list-none border-t border-ink p-0">
          {["What Texas used", "Less the wind", "Less the sun"].map((s, i) => <li key={s} className="border-b border-rule"><button type="button" aria-pressed={i === step} onClick={() => go(i)} className={`flex min-h-[44px] w-full items-center gap-3 text-left text-sm hover:text-accent ${i === step ? "font-semibold text-accent" : "text-ink"}`}><span className="font-mono">{i + 1}</span>{s}</button></li>)}
        </ol>
        <button type="button" disabled={calm} onClick={() => { if (t >= END) { setT(0); setPlay(true); } else setPlay((x) => !x); }} className="mt-4 min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Press a step" : running ? "Pause" : t >= END ? "Again" : "Play"}</button>
      </section>
      <figure className="m-0 min-w-0">
        <div className="flex items-end gap-[3px] border-b border-ink" style={{ height: 290 }} role="img" aria-label={`Hour by hour, MW: ${demand.map((d, i) => `${clock(i)} used ${n0(d)}, wind ${n0(wind[i])}, sun ${n0(sun[i])}, left ${n0(rest[i])}`).join("; ")}.`}>
          {demand.map((d, i) => {
            const pc = (v: number) => `${(100 * Math.max(0, v)) / top}%`;
            return (
              <span key={i} className="flex h-full flex-col justify-end" style={{ flex: "1 1 0" }}>
                <span className="block" style={{ height: pc(wind[i]), background: a > 0 ? "#D9A7A1" : "var(--color-ink)", opacity: 1 - 0.72 * a }} />
                <span className="block" style={{ height: pc(sun[i]), background: b > 0 ? "#C67A72" : "var(--color-ink)", opacity: 1 - 0.72 * b }} />
                <span className="block" style={{ height: pc(rest[i]), background: c > 0 && (i === lo || i === hi) ? "var(--color-accent)" : "var(--color-ink)" }} />
              </span>
            );
          })}
        </div>
        <div aria-hidden="true" className="mt-1 flex justify-between text-xs text-muted"><span>midnight</span><span>6 a.m.</span><span>noon</span><span>6 p.m.</span><span>midnight</span></div>
        <div>
          <p className="m-0 mt-4 text-sm">And the price: <strong className="text-accent">USD {usd(price[hi])}</strong> per MWh at {clock(hi)}, <strong className="text-accent">USD {usd(price[lo])}</strong> at {stop(clock(lo))}</p>
          <div className="mt-2 flex items-end gap-[3px] border-b border-ink" style={{ height: 84 }} role="img" aria-label={`Price, USD per MWh: ${price.map((p, i) => `${clock(i)} ${usd(p)}`).join(", ")}.`}>
            {price.map((p, i) => <span key={i} className="block" style={{ flex: "1 1 0", height: `${Math.max(0, (100 * p) / pMax)}%`, background: c > 0 && (i === lo || i === hi) ? "var(--color-accent)" : "#A39C8D" }} />)}
          </div>
        </div>
        <figcaption className="mt-3 max-w-[76ch] text-xs text-muted">Wind and sun stand faded where they came off. What is left was covered by gas, coal, nuclear and storage, less what storage took in. Use and generation: EIA, Form EIA-930. Price: ERCOT, real-time at the hub average, the plain mean of each hour&apos;s four quarters, table iso_rtm_hub_prices.</figcaption>
      </figure>
    </div>
  );
}
