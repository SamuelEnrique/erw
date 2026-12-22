"use client";
// Chain 985 (session 33007), Generators direction B: six plants, one line. Every bar is a year's income added month by month, drawn as a share
// of what that plant must bring in to pay its debt and its upkeep. The line is the same place for all six.
import { useId, useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { sum, usd2, ym, type GenCase } from "../_lib/earn";

const RUN = 8000, FULL = 140;             // milliseconds for the twelve months; percent of what is needed that the row's width stands for
const PLANTS = [["spp_solar", "Solar", "the northern Plains"], ["ercot_solar", "Solar", "Texas"], ["spp_wind", "Wind", "the northern Plains"], ["ercot_wind", "Wind", "Texas"], ["caiso_wind", "Wind", "Southern California"], ["caiso_solar", "Solar", "Southern California"]] as const;
const WORD = ["None", "One", "Two", "Three", "Four", "Five", "All six"];

export function Race({ cases }: { cases: Record<string, GenCase> }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), id = useId(), [k, setK] = useState(0), [play, setPlay] = useState(true);
  const running = play && !calm && k < 12, at = calm && play ? 12 : k, done = Math.floor(at + 1e-9);
  useFrames(running, box, (dt) => setK((x) => Math.min(12, x + (dt / RUN) * 12)));
  const rows = PLANTS.map(([key, kind, place]) => { const c = cases[key], t = c.months.slice(-12), need = c.debt + c.fom, by = t.map((m) => m[1] / 1e5); const part = sum(by.slice(0, done)) + (done < 12 ? by[done] * (at - done) : 0); return { key, kind, place, need, year: sum(by), part, t }; });
  const paid = rows.filter((r) => r.part >= r.need).length, first = rows[0].t[0][0], last = rows[0].t[11][0], now = done === 0 ? null : rows[0].t[done - 1][0];
  return (
    <div ref={box}>
      <div className="flex flex-wrap items-end justify-between gap-x-10 gap-y-4">
        <p className="m-0 max-w-[40ch] font-serif font-semibold leading-snug" style={{ fontSize: "clamp(22px, 2.6vw, 32px)", minHeight: "2.75em" }}>{done === 12 ? <><span className="text-accent">{WORD[paid]} of six</span> made enough in a year of market prices to pay its debt and its upkeep.</> : <>{done === 0 ? "Six plants, one year, no contract." : <>{done} {done === 1 ? "month" : "months"} in: <span className="text-accent">{WORD[paid].toLowerCase()} of six</span> {paid <= 1 ? "has" : "have"} paid the year&apos;s bills.</>}</>}</p>
        <button type="button" disabled={calm} onClick={() => { if (k >= 12) { setK(0); setPlay(true); } else setPlay((x) => !x); }} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Still" : running ? "Pause" : k >= 12 ? "Again" : "Play"}</button>
      </div>
      <figure className="m-0 mt-5">
        <div className="relative">
          <ul className="m-0 list-none border-t border-ink p-0">
            {rows.map((r) => { const ok = r.part >= r.need; return (
              <li key={r.key} className="border-b border-rule py-2">
                <p className="m-0 flex flex-wrap justify-between gap-x-6 text-sm"><span><strong>{r.kind}</strong>, {r.place}</span><span className="tabular-nums"><strong className={ok ? "text-ink" : "text-accent"}>USD {usd2(r.part)}</strong> of the {usd2(r.need)} it needs</span></p>
                <div className="relative mt-1" style={{ height: 30, background: "#EFEADD" }}><span className="absolute inset-y-0 left-0 block" style={{ width: `${(100 * ((100 * r.part) / r.need)) / FULL}%`, background: ok ? "var(--color-ink)" : "var(--color-accent)" }} /><span className="absolute block" style={{ left: `${(100 * 100) / FULL}%`, top: -4, bottom: -4, width: 3, background: ok ? "#A39C8D" : "var(--color-ink)" }} /></div>
              </li>
            ); })}
          </ul>
        </div>
        <div className="relative mt-1 text-xs" style={{ height: 18 }}><span className="absolute whitespace-nowrap" style={{ left: `${(100 * 100) / FULL}%`, transform: "translateX(-50%)" }}>pays its way</span></div>
        <div className="mt-3 flex flex-wrap items-center gap-x-6 gap-y-2">
          <label htmlFor={`${id}m`} className="text-sm">{now ? <>Income to the end of <strong>{ym(now)}</strong></> : <>Before <strong>{ym(first)}</strong></>}</label>
          <input id={`${id}m`} type="range" min="0" max="12" step="1" value={done} aria-valuetext={now ? ym(now) : `before ${ym(first)}`} onChange={(e) => { setPlay(false); setK(Number(e.target.value)); }} className="h-[44px] min-w-[200px] max-w-[420px] flex-1" style={{ accentColor: "var(--color-accent)" }} />
        </div>
        <figcaption className="mt-3 max-w-[92ch] text-xs text-muted">USD per kW, {ym(first)} to {ym(last)}, sold in real time at the grid&apos;s main hub with no contract and no tax credit; each plant runs as its grid&apos;s whole fleet ran. Needs: a level payment on 60 percent of the cost at 8 percent, plus fixed upkeep, at Lazard&apos;s midpoints of June 2025 (solar USD 1,375 a kW over 35 years, wind 2,100 over 30). It leaves the owners nothing: a plant past the line pays the bank, not yet its builder. The northern Plains hold few solar farms and only 26 months of prices, so read that bar with care. Table merchant_revenue_monthly.</figcaption>
      </figure>
    </div>
  );
}
