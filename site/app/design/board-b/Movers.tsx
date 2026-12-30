"use client";
// Chain 985 (session 33008), price board direction B: the change since the first day held, day by day; once a week the rows trade places.
// Power is read as the mean of its last seven days, because one day of power says little; every other row is the price itself.
import { useId, useRef, useState } from "react";
import { useCalm, useFrames } from "../_lib/clock";
import { day, gap, late, shift, show, upTo, type Row } from "../_lib/board";

const BACK = 82, RUN = 8600, ROW = 40;

export function Movers({ rows, built }: { rows: Row[]; built: string }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null), id = useId(), [k, setK] = useState(0), [play, setPlay] = useState(true);
  const list = rows.filter((r) => r.unit !== "percent"), end = list.map((r) => r.last.t).reduce((a, b) => (a > b ? a : b)), start = shift(end, -BACK), power = (r: Row) => r.unit === "USD/MWh";
  const value = (r: Row, iso: string) => { const i = upTo(r, iso); if (i < 0) return null; if (!power(r)) return r.v[i]; const w = r.v.slice(Math.max(0, i - 6), i + 1); return w.reduce((s, x) => s + x, 0) / w.length; };
  const rank = (iso: string) => { const xs = list.map((r) => { const a = value(r, start), b = value(r, iso); return { id: r.id, pct: a && b !== null ? (100 * (b - a)) / a : 0 }; }).sort((a, b) => b.pct - a.pct); return new Map(xs.map((x, i) => [x.id, { i, pct: x.pct }])); };
  const running = play && !calm && k < BACK, x = calm && play ? BACK : k, at = Math.floor(x), today = shift(start, at), now = rank(today);
  // the bars move every day; the rows change places once a week, so that a reader can follow a name
  const week = x >= BACK ? BACK : 7 * Math.floor(x / 7), order = rank(shift(start, week)), was = rank(shift(start, Math.max(0, week === BACK ? 7 * Math.floor((BACK - 1) / 7) : week - 7))), f = week === 0 || x >= BACK || !running ? 1 : Math.min(1, (x - week) / 1.8);
  useFrames(running, box, (dt) => setK((v) => Math.min(BACK, v + (dt / RUN) * BACK)));
  const span = Math.max(...[...rank(end).values()].map((v) => Math.abs(v.pct)), ...Array.from({ length: 12 }, (_, i) => [...rank(shift(start, i * 7)).values()].map((v) => Math.abs(v.pct))).flat());
  const by = [...list].sort((a, b) => order.get(a.id)!.i - order.get(b.id)!.i), tops = [...list].sort((a, b) => now.get(a.id)!.i - now.get(b.id)!.i), first = tops[0], last = tops[tops.length - 1], pct = (r: Row) => now.get(r.id)!.pct, say = (v: number) => `${v >= 0 ? "up" : "down"} ${Math.abs(Math.round(v))} percent`, low = (s: string) => s[0].toLowerCase() + s.slice(1), name = (r: Row) => (r.name.startsWith("California") ? r.name : r.name.startsWith("Power, ") ? `${r.name.slice(7)} power` : low(r.name));
  return (
    <div ref={box}>
      <div className="flex flex-wrap items-end justify-between gap-x-10 gap-y-4">
        <p className="m-0 min-h-[5.6em] max-w-[56ch] font-serif font-semibold leading-snug sm:min-h-[2.8em]" style={{ fontSize: "clamp(22px, 2.6vw, 32px)", flex: "1 1 320px" }}>{at === 0 ? <>{day(start)}: everything starts from the same line.</> : <>By {day(today)}. Top: {name(first)}, <span className="text-accent">{say(pct(first))}</span>. Bottom: {name(last)}, <span className="text-accent">{say(pct(last))}</span>.</>}</p>
        <button type="button" disabled={calm} onClick={() => { if (k >= BACK) { setK(0); setPlay(true); } else setPlay((v) => !v); }} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{calm ? "Still" : running ? "Pause" : k >= BACK ? "Again" : "Play"}</button>
      </div>
      <div className="relative mt-5 border-y border-ink" style={{ height: ROW * list.length }}>
        <ul className="m-0 list-none p-0">
          {by.map((r) => { const p = pct(r), a = was.get(r.id)!.i, b = order.get(r.id)!.i, y = ROW * (a + (b - a) * f), w = (50 * Math.abs(p)) / span, g = late(r, built), v = value(r, today); return (
            <li key={r.id} className="absolute inset-x-0 flex items-center gap-3 bg-white" style={{ height: ROW, transform: `translateY(${y}px)`, zIndex: b < a && f < 1 ? 2 : 1 }}>
              <span className="text-xs leading-tight sm:text-sm" style={{ flex: "0 0 34%" }}><strong className="font-semibold">{r.name}</strong>{g && today > r.last.t ? <span className="text-xs text-accent"> to {day(r.last.t)}</span> : null}</span>
              <span className="relative h-full min-w-0" style={{ flex: "1 1 0" }}><span className="absolute" style={{ top: 7, bottom: 7, left: p >= 0 ? "50%" : `${50 - w}%`, width: `${w}%`, background: p >= 0 ? "var(--color-ink)" : "var(--color-accent)" }} /><span className="absolute inset-y-0 bg-muted" style={{ left: "50%", width: 1 }} /></span>
              <span className="text-right font-mono text-sm tabular-nums" style={{ flex: "0 0 52px" }}>{Math.round(p) === 0 ? "" : p > 0 ? "+" : "−"}{Math.abs(Math.round(p))}%</span>
              <span className="hidden text-right text-xs text-muted sm:block" style={{ flex: "0 0 140px" }}><span className="font-mono text-sm text-ink">{v === null ? "" : show(v, r.unit)}</span> {r.unit}</span>
            </li>
          ); })}
        </ul>
      </div>
      <div className="mt-3 flex flex-wrap items-center gap-x-6 gap-y-2">
        <label htmlFor={`${id}d`} className="text-sm">From {day(start)} to <strong>{day(today)}</strong></label>
        <input id={`${id}d`} type="range" min="0" max={BACK} step="1" value={at} aria-valuetext={day(today)} onChange={(e) => { setPlay(false); setK(Number(e.target.value)); }} className="h-[44px] min-w-[200px] max-w-[420px] flex-1" style={{ accentColor: "var(--color-accent)" }} />
      </div>
      <p className="m-0 mt-2 max-w-[92ch] text-xs text-muted">Change since {day(start)}. Power is the mean of its last seven days held, day-ahead; the rest are the price of the day, or of the week for storage and fuel credits. A row that stops early keeps its last value and says the day: {list.filter((r) => late(r, built)).map((r) => `${name(r)}, ${gap(r.last.t, built)} days behind`).join("; ") || "none does"}. Sources: ERCOT, CAISO, SPP, the EIA and the California Air Resources Board, from the price board&apos;s own file.</p>
    </div>
  );
}
