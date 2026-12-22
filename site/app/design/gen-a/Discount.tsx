"use client";
// Chain 985 (session 33007), Generators direction A: cents a plant was paid for every dollar of the average price, over the twelve months to
// each month. Above the line the plant's hours were worth more than the average hour; below it, less.
import { useId, useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { sum, usd2, ym, type GenCase } from "../_lib/earn";

const RUN = 8600, TOP = 200;              // cents: the scale's top, above every value held
const GRIDS = [["ercot", "Texas"], ["caiso", "Southern California"], ["spp", "the northern Plains"]] as const, KINDS = [["solar", "solar"], ["wind", "wind"]] as const;

export function Discount({ cases }: { cases: Record<string, GenCase> }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), id = useId(), [g, setG] = useState("ercot"), [a, setA] = useState("solar"), [k, setK] = useState(0), [play, setPlay] = useState(true);
  const read = (c: GenCase) => Array.from({ length: c.months.length - 11 }, (_, i) => { const t = c.months.slice(i, i + 12), got = sum(t.map((m) => m[1])) / sum(t.map((m) => m[2])), flat = sum(t.map((m) => m[3])) / 12; return { m: t[11][0], got, flat, cents: (100 * got) / flat }; });
  const c = cases[`${g}_${a}`], pts = read(c), n = pts.length, place = GRIDS.find((x) => x[0] === g)![1], running = play && !calm && k < n - 1, at = calm && play ? n - 1 : Math.min(n - 1, Math.floor(k)), p = pts[at];
  useFrames(running, box, (dt) => setK((x) => Math.min(n - 1, x + (dt / RUN) * (n - 1))));
  const reset = () => { setK(0); setPlay(true); };
  const btn = (on: boolean) => `min-h-[44px] border px-4 text-sm ${on ? "border-accent bg-accent text-white" : "border-muted bg-white text-ink hover:border-accent"}`;
  const y = (v: number) => 100 - (100 * v) / TOP;
  return (
    <div ref={box}>
      <p className="m-0 max-w-[44ch] font-serif font-semibold leading-snug" style={{ fontSize: "clamp(22px, 2.6vw, 32px)", minHeight: "4.125em" }}>In the year to {ym(p.m)}, {a} in {place} was paid <span className="tabular-nums text-accent">{Math.round(p.cents)} cents</span> for every dollar of the average price.</p>
      <div className="mt-4 flex flex-wrap gap-x-6 gap-y-3">
        <div role="group" aria-label="Plant" className="flex">{KINDS.map(([x, say]) => <button key={x} type="button" aria-pressed={a === x} onClick={() => { setA(x); reset(); }} className={btn(a === x)}>{say[0].toUpperCase() + say.slice(1)}</button>)}</div>
        <div role="group" aria-label="Grid" className="flex flex-wrap">{GRIDS.map(([x, say]) => <button key={x} type="button" aria-pressed={g === x} onClick={() => { setG(x); reset(); }} className={btn(g === x)}>{say[0].toUpperCase() + say.slice(1)}</button>)}</div>
      </div>
      <figure className="m-0 mt-5">
        <div role="img" aria-label={`Cents paid for each dollar of the average price, twelve months to each month: ${Math.round(pts[0].cents)} to ${ym(pts[0].m)}, ${Math.round(pts[n - 1].cents)} to ${ym(pts[n - 1].m)}.`} className="relative" style={{ height: 270 }}>
          <div className="absolute inset-0 flex">
            {pts.map((q, i) => { const above = q.cents >= 100; return <span key={q.m} className="relative h-full" style={{ flex: "1 1 0" }}><span className="absolute inset-x-0" style={{ top: `${above ? y(q.cents) : 50}%`, height: `${Math.abs(q.cents - 100) / (TOP / 100)}%`, background: above ? "var(--color-ink)" : "var(--color-accent)", opacity: i > at ? 0.12 : 1 }} /></span>; })}
          </div>
          <span className="absolute inset-x-0 bg-ink" style={{ top: "50%", height: 1 }} />
          {g === "ercot" && <span aria-hidden="true" className="absolute hidden text-xs text-muted sm:block" style={{ left: `calc(${(100 * pts.findIndex((q) => q.m === "2021-02")) / n}% + 6px)`, top: "76%", opacity: at >= pts.findIndex((q) => q.m === "2021-06") ? 1 : 0 }}>2021: one storm</span>}
          <span className="absolute left-0 top-0 text-xs text-muted">worth more than the average hour</span><span className="absolute bottom-0 left-0 text-xs text-muted">worth less</span>
          <span className="absolute right-0 text-xs" style={pts[n - 1].cents < 100 ? { bottom: "calc(50% + 4px)" } : { top: "calc(50% + 4px)" }}>100 cents: the average price</span>
        </div>
        <div aria-hidden="true" className="mt-1 flex justify-between text-xs text-muted"><span>year to {ym(pts[0].m)}</span><span>year to {ym(pts[n - 1].m)}</span></div>
        <div className="mt-2 flex flex-wrap items-center gap-x-6 gap-y-2">
          <label htmlFor={`${id}m`} className="text-sm">Year to <strong>{ym(p.m)}</strong>: the plant got USD {usd2(p.got)} a MWh, the average hour was USD {usd2(p.flat)}</label>
          <input id={`${id}m`} type="range" min="0" max={n - 1} step="1" value={at} aria-valuetext={ym(p.m)} onChange={(e) => { setPlay(false); setK(Number(e.target.value)); }} className="h-[44px] min-w-[200px] flex-1" style={{ accentColor: "var(--color-accent)" }} />
          <button type="button" disabled={calm} onClick={() => { if (k >= n - 1) reset(); else setPlay((x) => !x); }} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Still" : running ? "Pause" : k >= n - 1 ? "Again" : "Play"}</button>
        </div>
        <figcaption className="mt-3 max-w-[92ch] text-xs text-muted">The price a plant received is its revenue over the MWh it made; the average price is the mean of the twelve months&apos; own averages, every hour counted, {c.at}, real time. The plant runs as its grid&apos;s whole {a} fleet ran. {g === "ercot" ? "The dip of 2021 is the February storm, when prices stood at the cap day and night. " : `Only ${n + 11} months are held here. `}Sources: {g === "ercot" ? "ERCOT" : g === "caiso" ? "CAISO" : "SPP"} for prices, the EIA&apos;s hourly grid monitor for generation; table merchant_revenue_monthly.</figcaption>
      </figure>
    </div>
  );
}
