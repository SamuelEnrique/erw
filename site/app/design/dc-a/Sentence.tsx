"use client";
// Chain 985 (session 33005), Datacenters direction A: the answer is a sentence, and the inputs are words in it. Every year held stands
// under it on one unbroken scale that fits a phone; a hand walks the years and the sentence says each, then rests on the
// last twelve months.
import { useId, useRef, useState, type CSSProperties } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { PLACES, mil, size, usd, ym, type Dc } from "../_lib/dc";

const PACE = 700, REST = -1;               // milliseconds a year; the last twelve months, not a year

export function Sentence({ grids }: { grids: Record<string, Dc> }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), id = useId();
  const [g, setG] = useState("ercot"), [mwText, setMw] = useState("100"), [y, setY] = useState(0), [play, setPlay] = useState(true), t = useRef(0);
  const d = grids[g], P = PLACES.find((p) => p.id === g)!, mw = size(mwText), n = d.years.length;
  const running = play && !calm, at = calm && play ? REST : y;
  useFrames(running, box, (dt) => { t.current += dt; if (t.current >= PACE) { t.current = 0; if (y + 1 >= n) { setY(REST); setPlay(false); } else setY(y + 1); } });
  const yr = at === REST ? null : d.years[at], price = yr ? yr.mean : d.mean, hours = yr ? yr.held : d.held, max = Math.max(...d.years.map((v) => v.mean), d.mean);
  const part = yr && (yr.months < 12 || yr.held < yr.of) ? yr.months < 12 ? `, ${yr.months} whole months` : `, ${yr.held.toLocaleString("en-US")} hours held` : "";
  const pick = (k: number) => { setPlay(false); setY(k); };
  const field = "mx-1.5 inline-block min-h-[44px] border-0 border-b-2 border-accent bg-paper px-2 align-baseline font-serif font-semibold text-accent";
  const big = { fontSize: "clamp(24px, 3vw, 38px)", lineHeight: 1.5 };
  // a field is as wide as its words where the browser can do that; elsewhere it is as wide as its longest choice
  const fit = { ...big, lineHeight: 1.2, fontFamily: "var(--font-serif)", fieldSizing: "content" } as CSSProperties;
  return (
    <div ref={box}>
      <p className="m-0 max-w-[1040px] font-serif font-semibold" style={big}>
        A <label className="sr-only" htmlFor={`${id}s`}>Size in megawatts</label><input id={`${id}s`} type="text" inputMode="decimal" value={mwText} onChange={(e) => setMw(e.target.value)} aria-invalid={mw === null} className={field} style={{ ...fit, minWidth: "2.6em", textAlign: "center" }} /> MW datacenter in
        <label className="sr-only" htmlFor={`${id}g`}>Place</label><select id={`${id}g`} value={g} onChange={(e) => { setG(e.target.value); setPlay(false); setY(REST); }} className={field} style={fit}>{PLACES.map((p) => <option key={p.id} value={p.id}>{p.say}</option>)}</select> paid
        <span className="whitespace-nowrap tabular-nums text-accent"> USD {usd(price)}</span> a megawatt-hour in
        <label className="sr-only" htmlFor={`${id}y`}>When</label><select id={`${id}y`} value={at} onChange={(e) => pick(Number(e.target.value))} className={field} style={{ ...fit, maxWidth: "100%" }}><option value={REST}>the last twelve months</option>{d.years.map((v, k) => <option key={v.year} value={k}>{v.year}</option>)}</select>
        {mw === null ? <span className="text-muted">. Type a size from 1 to 5,000 MW.</span> : <> and <span className="whitespace-nowrap tabular-nums">USD {mil(price * hours * mw)}</span> in all.</>}
      </p>
      <p className="m-0 mt-2 min-h-[40px] text-sm sm:min-h-[20px]">{yr ? <>In {yr.year}{part}, hours above USD 100 made up <strong>{Math.round(100 * yr.over100)} percent</strong> of the bill.</> : <>{ym(d.from)} to {ym(d.to)}. The dearest hour cost USD {usd(d.top)}.</>}</p>
      <figure className="m-0 mt-6">
        <div className="flex items-end gap-[3px] border-b border-ink sm:gap-2" style={{ height: 250 }}>
          {[...d.years.map((v, k) => ({ k, v: v.mean, name: String(v.year) })), { k: REST, v: d.mean, name: "last twelve months" }].map((b) => (
            <button key={b.k} type="button" onClick={() => pick(b.k)} aria-pressed={b.k === at} aria-label={`${b.name}: USD ${usd(b.v)} per MWh`} className="group flex h-full min-w-0 cursor-pointer flex-col justify-end" style={{ flex: b.k === REST ? "1.5 1 0" : "1 1 0" }}>
              <span className={`hidden w-full text-center text-xs tabular-nums sm:block ${b.k === at ? "font-semibold text-accent" : "text-muted"}`}>{usd(b.v)}</span>
              <span className="block w-full" style={{ height: `${(88 * b.v) / max}%`, background: b.k === at ? "var(--color-accent)" : b.k === REST ? "#A39C8D" : "var(--color-ink)" }} />
            </button>
          ))}
        </div>
        <div aria-hidden="true" className="mt-1 flex gap-[3px] text-center text-xs text-muted sm:gap-2">{d.years.map((v) => <span key={v.year} className="min-w-0" style={{ flex: "1 1 0" }}><span className="hidden sm:inline">{v.year}</span><span className="sm:hidden">{String(v.year).slice(2)}</span></span>)}<span className="min-w-0" style={{ flex: "1.5 1 0" }}><span className="hidden sm:inline">12 months</span><span className="sm:hidden">12 m</span></span></div>
        <div className="mt-3 flex flex-wrap items-start justify-between gap-x-8 gap-y-3">
          <figcaption className="max-w-[72ch] text-xs text-muted">USD per MWh, the plain mean of the real-time price at {P.long} over the hours held, one scale, nothing cut off. A load that draws the same in every hour pays this, before delivery and fees. Source: {d.grid}; tables {d.table.join(", ")}.{d.years.some((v) => v.held < v.of && v.months === 12) ? " A year this grid's prices start in, or have gaps in, is the mean of what is held." : ""}</figcaption>
          <button type="button" disabled={calm} onClick={() => { if (running) setPlay(false); else { t.current = 0; setY(0); setPlay(true); } }} className="min-h-[44px] min-w-[120px] border border-muted bg-white px-4 text-sm">{calm ? "Press a year" : running ? "Pause" : "Walk the years"}</button>
        </div>
      </figure>
    </div>
  );
}
