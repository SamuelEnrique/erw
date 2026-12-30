"use client";
// Chain 985 (session 33006), Batteries direction B: of every dollar a battery earned in the twelve months to each month, how much was paid for
// waiting (reserves held) and how much for working (charge low, sell high). A share, so the storm of 2021 breaks no scale.
import { useId, useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { sum, usd2, whole, ym, type BatCase } from "../_lib/earn";

const RUN = 8600;
const GRIDS = [["ercot", "Texas"], ["caiso", "California"]] as const;

export function TwoJobs({ cases }: { cases: Record<string, BatCase> }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), id = useId(), [g, setG] = useState("ercot"), [h, setH] = useState(4), [k, setK] = useState(0), [play, setPlay] = useState(true);
  const c = cases[`${g}_${h}`], ms = c.months, n = ms.length - 11, place = GRIDS.find((x) => x[0] === g)![1];
  const pts = Array.from({ length: n }, (_, i) => { const t = ms.slice(i, i + 12), wait = sum(t.map((m) => m[2])), work = sum(t.map((m) => m[1])); return { m: t[11][0], wait, work, all: wait + work, share: wait / (wait + work) }; });
  const running = play && !calm && k < n - 1, at = calm && play ? n - 1 : Math.min(n - 1, Math.floor(k)), p = pts[at], first = pts[0];
  useFrames(running, box, (dt) => setK((x) => Math.min(n - 1, x + (dt / RUN) * (n - 1))));
  const reset = () => { setK(0); setPlay(true); };
  const btn = (on: boolean) => `min-h-[44px] border px-4 text-sm ${on ? "border-accent bg-accent text-white" : "border-muted bg-white text-ink hover:border-accent"}`;
  const cents = (v: number) => Math.round(100 * v), ends = ms.filter((m) => m[0].endsWith("-12")).map((m) => m[0]).filter((m) => pts.some((q) => q.m === m)), rows = [...ends.map((m) => pts.find((q) => q.m === m)!), ...(pts[n - 1].m.endsWith("-12") ? [] : [pts[n - 1]])];
  return (
    <div ref={box}>
      <div className="flex flex-wrap items-end justify-between gap-x-10 gap-y-4">
        <p className="m-0 max-w-[40ch] font-serif font-semibold leading-snug" style={{ fontSize: "clamp(22px, 2.6vw, 32px)" }}>In the year to {ym(p.m)}, <span className="tabular-nums text-accent">{cents(p.share)} cents</span> of every dollar a {h}-hour battery earned in {place} was for waiting.</p>
        <div className="flex flex-wrap gap-4"><div role="group" aria-label="Grid" className="flex">{GRIDS.map(([x, say]) => <button key={x} type="button" aria-pressed={g === x} onClick={() => { setG(x); reset(); }} className={btn(g === x)}>{say}</button>)}</div>
        <div role="group" aria-label="Hours of storage" className="flex">{[2, 4, 8].map((x) => <button key={x} type="button" aria-pressed={h === x} onClick={() => { setH(x); reset(); }} className={btn(h === x)}>{x} hours</button>)}</div></div>
      </div>
      <figure className="m-0 mt-5">
        <p className="m-0 mb-2 flex flex-wrap gap-x-8 gap-y-1 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 14, height: 14, background: "var(--color-accent)" }} />Waiting: paid to hold reserves</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 14, height: 14, background: "var(--color-ink)" }} />Working: buy low, sell high</span></p>
        <div role="img" aria-label={`Share of income from waiting, by the twelve months ending each month: ${cents(first.share)} percent to ${ym(first.m)}, ${cents(pts[n - 1].share)} percent to ${ym(pts[n - 1].m)}.`} className="relative flex" style={{ height: 270, background: "#EFEADD" }}>
          {pts.map((q, i) => (
            <span key={q.m} className="flex h-full flex-col" style={{ flex: "1 1 0", opacity: i > at ? 0 : 1 }}>
              <span style={{ height: `${100 * q.share}%`, background: "var(--color-accent)" }} /><span style={{ flex: "1 1 0", background: "var(--color-ink)" }} />
            </span>
          ))}
          {g === "ercot" && <span aria-hidden="true" className="absolute hidden bg-accent text-xs text-white sm:block" style={{ left: `calc(${(100 * pts.findIndex((q) => q.m === "2021-02")) / n}% + 6px)`, bottom: 10, opacity: at >= pts.findIndex((q) => q.m === "2021-06") ? 1 : 0 }}>2021: one storm</span>}
        </div>
        <div className="mt-2 flex flex-wrap items-center gap-x-6 gap-y-2">
          <label htmlFor={`${id}m`} className="text-sm">Twelve months to <strong>{ym(p.m)}</strong>: USD {usd2(p.wait)} waiting, USD {usd2(p.work)} working</label>
          <input id={`${id}m`} type="range" min="0" max={n - 1} step="1" value={at} aria-valuetext={ym(p.m)} onChange={(e) => { setPlay(false); setK(Number(e.target.value)); }} className="h-[44px] min-w-[200px] flex-1" style={{ accentColor: "var(--color-accent)" }} />
          <button type="button" disabled={calm} onClick={() => { if (k >= n - 1) reset(); else setPlay((x) => !x); }} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Still" : running ? "Pause" : k >= n - 1 ? "Again" : "Play"}</button>
        </div>
      </figure>
      <div className="mt-6 grid items-start gap-x-14 gap-y-4 lg:grid-cols-[minmax(0,1.1fr)_minmax(0,1fr)]">
        <table className="w-full border-collapse text-sm">
          <thead><tr><th scope="col" className="py-2 text-left text-xs">USD per kW, twelve months to</th><th scope="col" className="py-2 text-right text-xs">Waiting</th><th scope="col" className="py-2 text-right text-xs">Working</th><th scope="col" className="py-2 text-right text-xs">Both</th></tr></thead>
          <tbody>{rows.map((q) => <tr key={q.m} className="border-b border-rule"><th scope="row" className="py-2 text-left font-normal">{ym(q.m)}</th><td className="py-2 text-right font-mono">{whole(q.wait)}</td><td className="py-2 text-right font-mono">{whole(q.work)}</td><td className="py-2 text-right font-mono">{whole(q.all)}</td></tr>)}</tbody>
        </table>
        <p className="m-0 max-w-[62ch] text-xs text-muted">Each column is the twelve whole months ending there, for a battery that knew every price in advance: optimistic, not a forecast. The model is paid for more reserve than real batteries were: from January to August 2026 it took 5.71 times what ERCOT awarded its storage, so the true share for waiting is likely smaller. 2021 is one winter storm, when reserve prices stood near the cap for days. Source: {g === "ercot" ? "ERCOT" : "CAISO"}&apos;s public prices; table battery_stack_monthly.</p>
      </div>
    </div>
  );
}
