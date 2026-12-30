"use client";
// Chain 985 (session 33006), Batteries direction A: the owners' cash, year by year. Building digs a hole; every year's income fills some of
// it. The arithmetic is the page's own (lib/battery/finance.ts): the same costs, debt, fade, tax and 12 percent hurdle.
import { useRef, useState } from "react";
import { crf, defaultsOf, resultOf, flows } from "@/lib/battery/finance";
import { useCalm, useFrames } from "../_lib/clock";
import { on100, sum, usd2, ym, type BatCase } from "../_lib/earn";

const PACE = 340, YEARS = 20;             // milliseconds a year; the life the page's own case has
const GRIDS = [["ercot", "Texas"], ["caiso", "California"]] as const, HOURS = [2, 4, 8] as const;

/** the income that sets the net present value to zero, USD per kW a year: found by halving, on the page's own function */
function needed(c: BatCase) {
  const a = defaultsOf({ capex: c.capex, fom: c.fom });
  let lo = 0, hi = 5000;
  for (let i = 0; i < 50; i += 1) { const m = (lo + hi) / 2; if (resultOf(a, m).npv > 0) hi = m; else lo = m; }
  return hi;
}

export function Hole({ cases }: { cases: Record<string, BatCase> }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), t = useRef(0);
  const [g, setG] = useState<string>("ercot"), [h, setH] = useState(4), [like, setLike] = useState("last"), [y, setY] = useState(0), [play, setPlay] = useState(true);
  const c = cases[`${g}_${h}`], place = GRIDS.find((x) => x[0] === g)![1], running = play && !calm && y < YEARS, at = calm && play ? YEARS : y;
  useFrames(running, box, (dt) => { t.current += dt; if (t.current >= PACE) { t.current = 0; setY(y + 1); } });
  const full = [...new Set(c.months.map((m) => m[0].slice(0, 4)))].filter((v) => c.months.filter((m) => m[0].startsWith(v)).length === 12);
  const from = like !== "last" && full.includes(like) ? c.months.filter((m) => m[0].startsWith(like)) : c.months.slice(-12), last = from[0][0].slice(0, 4) !== from[11][0].slice(0, 4);
  const income = sum(from.map((m) => m[1] + m[2])), a = defaultsOf({ capex: c.capex, fom: c.fom }), r = resultOf(a, income), fl = flows(a, income);
  const cash = fl.map((_, i) => sum(fl.slice(0, i + 1))), top = Math.max(0, ...cash), low = Math.min(...cash), span = top - low, zero = (100 * top) / span, end = cash[YEARS], need = needed(c);
  const over = cash.findIndex((v, i) => i > 0 && v >= 0), pays = r.npv >= 0;
  const again = () => { t.current = 0; setY(0); setPlay(true); };
  const btn = (on: boolean) => `min-h-[44px] border px-4 text-sm ${on ? "border-accent bg-accent text-white" : "border-muted bg-white text-ink hover:border-accent"}`;
  return (
    <div ref={box}>
      <p className="m-0 max-w-[46ch] font-serif font-semibold leading-snug" style={{ fontSize: "clamp(22px, 2.6vw, 32px)" }}>
        <span className="text-accent">{pays ? "Yes" : "No"}.</span> {last ? "A" : `In ${like}, a`} {h}-hour battery in {place} earned USD {usd2(income)} a kilowatt{last ? " in the last twelve months" : ""}. It would need <span className="whitespace-nowrap text-accent">USD {usd2(need)}</span> to be worth building.
      </p>
      <div className="mt-4 flex flex-wrap items-end gap-x-6 gap-y-3">
        <div role="group" aria-label="Grid" className="flex">{GRIDS.map(([id, say]) => <button key={id} type="button" aria-pressed={g === id} onClick={() => { setG(id); setLike("last"); again(); }} className={btn(g === id)}>{say}</button>)}</div>
        <div role="group" aria-label="Hours of storage" className="flex">{HOURS.map((x) => <button key={x} type="button" aria-pressed={h === x} onClick={() => { setH(x); again(); }} className={btn(h === x)}>{x} hours</button>)}</div>
        <label className="text-sm">Every year pays like <select value={last ? "last" : like} onChange={(e) => { setLike(e.target.value); again(); }} className="ml-1 min-h-[44px] border border-muted bg-white px-2 text-sm"><option value="last">the last twelve months</option>{full.map((v) => <option key={v} value={v}>{v}{v === "2021" ? ", the winter storm" : ""}</option>)}</select></label>
      </div>
      <figure className="m-0 mt-5">
        <p className="m-0 mb-2 flex flex-wrap items-baseline justify-between gap-x-6 text-sm"><span>What the owners of 100 MW have back, less what they put in</span><span className="tabular-nums">{at === 0 ? "The day it opens" : `After year ${at}`}: <strong className={cash[at] < 0 ? "text-accent" : "text-ink"}>USD {on100(cash[at])} {cash[at] < 0 ? "short" : "ahead"}</strong></span></p>
        <div role="img" aria-label={`The owners' cash after tax, added up over ${YEARS} years: USD ${on100(cash[0])} short on the first day, USD ${on100(end)} ${end < 0 ? "short" : "ahead"} after year ${YEARS}.`} className="relative" style={{ height: 260 }}>
          <span className="absolute left-0 right-0 bg-ink" style={{ top: `${zero}%`, height: 1 }} />
          {cash.map((v, i) => (
            <span key={i} className="absolute" style={{ left: `${(100 * i) / (YEARS + 1)}%`, width: `calc(${100 / (YEARS + 1)}% - 3px)`, top: `${v < 0 ? zero : zero - (100 * v) / span}%`, height: `${(100 * Math.abs(v)) / span}%`, background: i > at ? "#E4DED0" : v < 0 ? "var(--color-accent)" : "var(--color-ink)" }} />
          ))}
        </div>
        <div aria-hidden="true" className="mt-1 flex justify-between text-xs text-muted"><span>opens</span><span>year 5</span><span>year 10</span><span>year 15</span><span>year 20</span></div>
        <div className="mt-3 flex flex-wrap items-start justify-between gap-x-10 gap-y-3">
          <dl className="m-0 flex flex-wrap gap-x-10 gap-y-3 text-sm">
            <div><dt className="text-xs text-muted">Covers its debt</dt><dd className="m-0 font-mono">{usd2(r.coverage ?? 0)} times</dd></div>
            <div><dt className="text-xs text-muted">Pays the owners back</dt><dd className="m-0 font-mono">{over > 0 ? `in year ${over}` : "never, in 20 years"}</dd></div>
            <div><dt className="text-xs text-muted">Against a 12 percent return</dt><dd className="m-0 font-mono">USD {on100(r.npv)} {r.npv < 0 ? "short" : "ahead"}</dd></div>
          </dl>
          <button type="button" disabled={calm} onClick={() => { if (at >= YEARS) again(); else setPlay((x) => !x); }} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Still" : at >= YEARS ? "Again" : running ? "Pause" : "Play"}</button>
        </div>
        <figcaption className="mt-3 max-w-[92ch] text-xs text-muted">Income: {ym(from[0][0])} to {ym(from[11][0])}, repeated for 20 years and falling {a.deg} percent a year, for a battery that knew every price in advance, which is optimistic: from January to August 2026 this model took 5.71 times the reserve income ERCOT&apos;s storage was really awarded. Costs: USD {c.capex.toLocaleString("en-US")} a kW to build, {a.share} percent of it borrowed at {a.rate} percent (USD {usd2(a.capex * (a.share / 100) * crf(a.rate / 100, a.term))} a kW a year), USD {c.fom} a kW a year to run, federal tax at {a.tax} percent, no credit or contract. {h === 8 ? "Costs from NREL's Annual Technology Baseline 2025." : "Costs from Lazard, June 2025, midpoints."}</figcaption>
      </figure>
    </div>
  );
}
