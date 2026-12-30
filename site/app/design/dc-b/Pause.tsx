"use client";
// Chain 985 (session 33005), Datacenters direction B: a year's hours as one bar and the year's bill as another, both to scale. The dearest
// hours leave the first bar from the left, and the money they cost leaves the second: a thread becomes a slab.
import { useId, useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { PLACES, mil, usd, ym, type Dc } from "../_lib/dc";

const LAST = 500, RUN = 8200, MW = 100;           // hours the run ends on, milliseconds it takes, the load drawn

export function Pause({ grids, step }: { grids: Record<string, Dc>; step: number }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), id = useId(), [g, setG] = useState("ercot"), [k, setK] = useState(0), [play, setPlay] = useState(true);
  const d = grids[g], P = PLACES.find((p) => p.id === g)!, running = play && !calm && k < LAST, hours = calm && play ? 100 : Math.round(k / step) * step;
  useFrames(running, box, (dt) => setK((x) => Math.min(LAST, x + (dt / RUN) * LAST)));
  const read = (e: Dc) => { const all = e.mean * e.held, i = hours / step, left = e.off[i] * (e.held - hours); return { avg: e.off[i], share: 1 - left / all, saved: (all - left) * MW }; };
  const r = read(d), hs = hours / d.held, pc = (v: number) => `${100 * v}%`, one = (v: number) => (100 * v).toFixed(1);
  return (
    <div ref={box}>
      <div className="grid items-end gap-x-12 gap-y-4 lg:grid-cols-[minmax(0,1fr)_340px]">
        <p className="m-0 max-w-[34ch] font-serif font-semibold leading-snug sm:max-w-none" style={{ fontSize: "clamp(22px, 2.6vw, 32px)" }}>
          {hours === 0 ? <>Run every hour in {P.say} and the average is <span className="text-accent">USD {usd(d.mean)}</span> a megawatt-hour.</> : <>Sit out the <span className="tabular-nums text-accent">{hours}</span> dearest hours in {P.say} and the average falls from {usd(d.mean)} to <span className="tabular-nums text-accent">USD {usd(r.avg)}</span>.</>}
        </p>
        <div>
          <label htmlFor={`${id}h`} className="block text-sm">Hours it can sit out in a year: <strong className="font-mono">{hours}</strong></label>
          <input id={`${id}h`} type="range" min="0" max={1000} step={step} value={hours} onChange={(e) => { setPlay(false); setK(Number(e.target.value)); }} className="block h-[44px] w-full" style={{ accentColor: "var(--color-accent)" }} />
        </div>
      </div>
      <figure className="m-0 mt-6">
        <p className="m-0 mb-1 flex justify-between gap-4 text-sm"><span>The year&apos;s hours</span><span className="tabular-nums"><strong className="text-accent">{one(hs)} percent</strong> sat out</span></p>
        <div className="relative" style={{ height: 64, background: "var(--color-ink)" }}><span className="absolute inset-y-0 left-0 block bg-accent" style={{ width: pc(hs) }} /></div>
        <svg viewBox="0 0 1000 70" preserveAspectRatio="none" className="block" style={{ width: "100%", height: 70 }} aria-hidden="true"><polygon points={`0,0 ${1000 * hs},0 ${1000 * r.share},70 0,70`} fill="#E8D3D0" /></svg>
        <div className="relative" style={{ height: 130, background: "var(--color-ink)" }}><span className="absolute inset-y-0 left-0 block bg-accent" style={{ width: pc(r.share) }} /></div>
        <p className="m-0 mt-1 flex justify-between gap-4 text-sm"><span>The year&apos;s bill, USD {mil(d.mean * d.held * MW)} for {MW} MW</span><span className="text-right tabular-nums"><strong className="text-accent">{one(r.share)} percent</strong>, USD {mil(r.saved)}, not spent</span></p>
      </figure>
      <div className="mt-6 grid items-start gap-x-12 gap-y-4 lg:grid-cols-[minmax(0,1fr)_340px]">
        <table className="w-full border-collapse text-sm">
          <thead><tr><th scope="col" className="py-2 text-left text-xs">{hours} hours off</th><th scope="col" className="py-2 text-right text-xs">Every hour</th><th scope="col" className="py-2 text-right text-xs">Without them</th><th scope="col" className="py-2 text-right text-xs">Off the bill</th></tr></thead>
          <tbody>{PLACES.map((p) => { const e = grids[p.id], q = read(e), on = p.id === g; return (
            <tr key={p.id} className="border-b border-rule"><th scope="row" className="p-0 text-left font-normal"><button type="button" aria-pressed={on} onClick={() => setG(p.id)} className={`min-h-[44px] w-full py-2 text-left hover:text-accent ${on ? "font-semibold text-accent" : "text-ink"}`}>{p.say[0].toUpperCase() + p.say.slice(1)}</button></th><td className="py-2 text-right font-mono">{usd(e.mean)}</td><td className="py-2 text-right font-mono">{usd(q.avg)}</td><td className="py-2 text-right font-mono">{one(q.share)}%</td></tr>
          ); })}</tbody>
        </table>
        <div className="flex flex-wrap items-start gap-4 lg:justify-end"><button type="button" disabled={calm} onClick={() => { if (k >= LAST) { setK(0); setPlay(true); } else setPlay((x) => !x); }} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Slide the hours" : running ? "Pause" : k >= LAST ? "Again" : "Play"}</button></div>
      </div>
      <p className="m-0 mt-3 max-w-[76ch] text-xs text-muted">{ym(d.from)} to {ym(d.to)}, USD per MWh, real-time price, energy only, before delivery and fees; both bars to scale. The computing not done in those hours has a cost too, and it is not here. Source: {PLACES.map((p) => p.long).join(", ")}, from the Datacenters page&apos;s own hourly files.</p>
    </div>
  );
}
