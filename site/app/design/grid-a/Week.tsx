"use client";
// Chain 985 (session 33004), Lower 48 direction A: seven whole days of generation as one stack, a hand that walks through them, and
// the hour under the hand as a table. Storage is left out of the stack (drawn in it, its charging hours fall below zero, which
// is what the red blocks on today's seven-day chart are) and given a row of its own.
import { useMemo, useRef, useState } from "react";
import { useCalm, useFrames, useHand } from "../_lib/clock";
import { SOURCES, STORAGE, add, dayOf, hourOf, n0, type By } from "../_lib/gridparts";

const OFF = 5, PACE = 14;                 // Eastern standard time; hours of the week a second

export function Week({ hours, by, demand }: { hours: string[]; by: By; demand: (number | null)[] }) {
  const n = hours.length, calm = useCalm(), box = useRef<HTMLDivElement>(null), [play, setPlay] = useState(true);
  const { setT, i } = useHand(n, 0), k = calm && play ? n - 1 : i;
  const running = play && !calm;
  useFrames(running, box, (dt) => setT((x) => (x + (dt / 1000) * PACE >= n ? 0 : x + (dt / 1000) * PACE)));
  const S = useMemo(() => {
    const mw = SOURCES.map((s) => add(by, s.of, n)), made = hours.map((_, h) => mw.reduce((a, v) => a + Math.max(0, v[h]), 0)), top = Math.max(...made) * 1.04;
    const low = Array(n).fill(0) as number[];
    const paths = mw.map((v) => {
      const a = low.map((l, h) => l + Math.max(0, v[h])), y = (z: number) => (300 * (1 - z / top)).toFixed(1);
      const d = `M${a.map((z, h) => `${h} ${y(z)}`).join("L")}L${[...low].map((z, h) => `${h} ${y(z)}`).reverse().join("L")}Z`;
      a.forEach((z, h) => { low[h] = z; });
      return d;
    });
    return { mw, made, paths, store: add(by, STORAGE, n) };
  }, [by, hours, n]);
  const left = `${(100 * k) / (n - 1)}%`, st = S.store[k];
  return (
    <div className="grid gap-x-12 gap-y-6 lg:grid-cols-[300px_minmax(0,1fr)]" ref={box}>
      <section className="min-w-0" aria-label="The hour under the hand">
        <p className="m-0 text-sm text-muted">{dayOf(hours[k], OFF)}, the hour from {hourOf(hours[k], OFF)}</p>
        <p className="m-0 mt-1 font-serif text-[44px] font-semibold leading-none tabular-nums text-accent">{demand[k] === null ? "not held" : n0(demand[k]!)} <span className="text-base text-ink">MW used</span></p>
        <table className="mt-4 w-full border-collapse text-sm">
          <thead><tr><th scope="col" className="py-1.5 text-left text-xs">Made by</th><th scope="col" className="py-1.5 text-right text-xs">MW</th><th scope="col" className="w-[64px] py-1.5 text-right text-xs">Share</th></tr></thead>
          <tbody>
            {SOURCES.map((s, j) => ({ s, v: S.mw[j][k] })).reverse().map(({ s, v }) => (
              <tr key={s.id} className="border-b border-rule"><th scope="row" className="py-1.5 text-left font-normal"><span aria-hidden="true" className="mr-2 inline-block h-3 w-3 align-[-1px]" style={{ background: s.ink }} />{s.name}</th><td className="py-1.5 text-right font-mono">{n0(v)}</td><td className="py-1.5 text-right font-mono">{Math.round((100 * Math.max(0, v)) / S.made[k])}%</td></tr>
            ))}
            <tr className="border-b border-rule text-muted"><th scope="row" className="py-1.5 text-left font-normal">Storage, {st < 0 ? "filling up" : "giving back"}</th><td className="py-1.5 text-right font-mono">{n0(Math.abs(st))}</td><td /></tr>
          </tbody>
        </table>
      </section>
      <figure className="m-0 min-w-0">
        <div className="relative" style={{ height: 372 }}>
          <svg viewBox={`0 0 ${n - 1} 300`} preserveAspectRatio="none" className="block" style={{ width: "100%", height: 340 }} role="img" aria-label={`Net generation of the Lower 48 by source, hour by hour, ${dayOf(hours[0], OFF)} to ${dayOf(hours[n - 1], OFF)}. Highest ${n0(Math.max(...S.made))} MW, lowest ${n0(Math.min(...S.made))} MW.`}>
            {S.paths.map((d, j) => <path key={SOURCES[j].id} d={d} fill={SOURCES[j].ink} />)}
            {Array.from({ length: 6 }, (_, d) => <line key={d} x1={24 * (d + 1)} x2={24 * (d + 1)} y1="0" y2="300" stroke="#fff" strokeOpacity="0.6" vectorEffect="non-scaling-stroke" />)}
          </svg>
          <span aria-hidden="true" className="absolute top-0 w-[2px]" style={{ left, height: 340, background: "var(--color-ink)", outline: "1px solid #fff" }} />
          <div aria-hidden="true" className="relative mt-1.5 h-5 text-xs text-muted">{Array.from({ length: 7 }, (_, d) => <span key={d} className="absolute text-center" style={{ left: `${(100 * d) / 7}%`, width: `${100 / 7}%` }}><span className="hidden sm:inline">{dayOf(hours[24 * d], OFF, true)}</span><span className="sm:hidden">{dayOf(hours[24 * d], OFF, true).slice(0, 3)}</span></span>)}</div>
        </div>
        <div className="flex items-end gap-5">
          <label className="min-w-0 flex-1 text-sm">Move through the week<input type="range" min="0" max={n - 1} value={k} aria-valuetext={`${dayOf(hours[k], OFF)}, ${hourOf(hours[k], OFF)}`} onChange={(e) => { setPlay(false); setT(Number(e.target.value)); }} className="block h-[44px] w-full" style={{ accentColor: "var(--color-accent)" }} /></label>
          <button type="button" disabled={calm} onClick={() => setPlay((x) => !x)} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{running ? "Pause" : calm ? "Still" : "Play"}</button>
        </div>
        <figcaption className="mt-2 max-w-[72ch] text-xs text-muted">Eastern standard time, the newest seven whole days held. Source: EIA, Form EIA-930, tables eia930_all_generation and eia930_all_demand. Use and generation differ by trade with Canada and Mexico, storage, and what the EIA has yet to reconcile. A source reported below zero is drawn as none.</figcaption>
      </figure>
    </div>
  );
}
