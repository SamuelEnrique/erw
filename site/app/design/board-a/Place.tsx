"use client";
// Chain 985 (session 33008), price board direction A: every price on its own year, low at the left and high at the right. The marks walk
// the last ninety days and stop on the latest price held; a feed that is behind says so in words.
import { useId, useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { NUM, day, gap, late, shift, show, upTo, type Row } from "../_lib/board";

const BACK = 89, RUN = 8600;

export function Place({ rows, built }: { rows: Row[]; built: string }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), id = useId(), [k, setK] = useState(0), [play, setPlay] = useState(true);
  const end = rows.map((r) => r.last.t).reduce((a, b) => (a > b ? a : b)), start = shift(end, -BACK), running = play && !calm && k < BACK, at = calm && play ? BACK : Math.floor(k), today = shift(start, at);
  useFrames(running, box, (dt) => setK((x) => Math.min(BACK, x + (dt / RUN) * BACK)));
  const list = rows.map((r) => { const i = upTo(r, today), v = i < 0 ? null : r.v[i]; return { r, v, t: i < 0 ? null : r.days[i], pos: v === null ? null : Math.min(1, Math.max(0, (v - r.range.lo) / (r.range.hi - r.range.lo))) }; });
  const low = list.filter((x) => x.pos !== null && x.pos <= 0.25).length, high = list.filter((x) => x.pos !== null && x.pos >= 0.75).length, done = at === BACK, behind = rows.filter((r) => late(r, built));
  return (
    <div ref={box}>
      <div className="flex flex-wrap items-end justify-between gap-x-10 gap-y-4">
        <p className="m-0 max-w-[42ch] font-serif font-semibold leading-snug" style={{ fontSize: "clamp(22px, 2.6vw, 32px)" }}>{done ? "At the latest reading" : `On ${day(today)}`}, <span className="text-accent">{NUM[low].toLowerCase()} of {rows.length}</span> stood near the bottom of the year and <span className="text-accent">{NUM[high].toLowerCase()}</span> near the top.</p>
        <button type="button" disabled={calm} onClick={() => { if (k >= BACK) { setK(0); setPlay(true); } else setPlay((x) => !x); }} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Still" : running ? "Pause" : k >= BACK ? "Again" : "Play"}</button>
      </div>
      <div aria-hidden="true" className="mt-5 hidden justify-between pb-1 text-xs text-muted lg:flex" style={{ marginLeft: "48%" }}><span>the year&apos;s low</span><span>the year&apos;s high</span></div>
      <ul className="m-0 mt-4 list-none border-t border-ink p-0 lg:mt-0">
        {list.map(({ r, v, t, pos }) => { const g = done ? late(r, built) : null, end25 = pos !== null && (pos <= 0.25 || pos >= 0.75); return (
          <li key={r.id} className="flex flex-wrap items-center justify-between gap-x-6 gap-y-1 border-b border-rule py-2 lg:flex-nowrap lg:py-1.5">
            <div className="min-w-0 text-sm leading-tight" style={{ flex: "1 1 150px" }}><strong>{r.name}</strong><br /><span className="text-xs text-muted">{r.where}</span></div>
            <div className="whitespace-nowrap text-right leading-tight" style={{ flex: "0 0 165px" }}><span className="font-mono text-base">{v === null ? "" : show(v, r.unit)}</span> <span className="text-xs text-muted">{r.unit}</span><br /><span className={`text-xs ${g ? "font-semibold text-accent" : "text-muted"}`}>{t ? day(t) : ""}{g ? `, ${g} days late` : ""}</span></div>
            <div className="flex items-center gap-2 text-xs text-muted lg:shrink-0 lg:grow-0 lg:basis-[52%]" style={{ minWidth: 300, flexGrow: 1 }}>
              <span aria-hidden="true" className="text-right tabular-nums" style={{ width: 44 }}>{show(r.range.lo, r.unit)}</span>
              <div role="img" aria-label={pos === null ? `${r.name}: no price yet` : `${r.name}: ${Math.round(100 * pos)} percent of the way from the year's low, ${show(r.range.lo, r.unit)}, to its high, ${show(r.range.hi, r.unit)}`} className="relative" style={{ height: 24, flex: "1 1 0" }}>
                <span className="absolute inset-x-0" style={{ top: 11, height: 2, background: "#CFC8B8" }} />
                {pos !== null && <span className="absolute" style={{ left: `calc(${100 * pos}% - ${12 * pos}px)`, top: 1, width: 12, height: 22, background: end25 ? "var(--color-accent)" : "var(--color-ink)" }} />}
              </div>
              <span aria-hidden="true" className="tabular-nums" style={{ width: 44 }}>{show(r.range.hi, r.unit)}</span>
            </div>
          </li>
        ); })}
      </ul>
      <div className="mt-3 flex flex-wrap items-center gap-x-6 gap-y-2">
        <label htmlFor={`${id}d`} className="text-sm">Go back: <strong>{day(today)}</strong></label>
        <input id={`${id}d`} type="range" min="0" max={BACK} step="1" value={at} aria-valuetext={day(today)} onChange={(e) => { setPlay(false); setK(Number(e.target.value)); }} className="h-[44px] min-w-[200px] max-w-[420px] flex-1" style={{ accentColor: "var(--color-accent)" }} />
      </div>
      <p className="m-0 mt-2 max-w-[92ch] text-xs text-muted">The bar runs from the lowest to the highest value of the past year; red marks the bottom and the top quarter of that span. Power is a daily mean and has spikes, so its high can be one bad day. {behind.length ? `Behind on the day this board was built, ${day(built)}: ${behind.map((r) => `${r.name.toLowerCase().replace("texas", "Texas")} (${gap(r.last.t, built)} days)`).join(", ")}.` : ""} Sources: ERCOT, CAISO, SPP, the EIA, the California Air Resources Board and the Federal Reserve, from the price board&apos;s own file.</p>
    </div>
  );
}
