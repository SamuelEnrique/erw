"use client";
// Chain 985 (session 33001), home direction C, "The year's bill": twelve months of real-time prices, one cell an hour,
// 8,760 cells. The year draws itself a day at a time and the bill of a flat load adds up beside it, hour by hour. The
// motion is the data: the figure moves by what each day cost, so a dear week jumps and a cheap one crawls.
import { useCallback, useEffect, useMemo, useRef, useState, type KeyboardEvent, type PointerEvent, type ReactNode } from "react";
import { useCalm, useFrames } from "../_lib/clock";

export type Year = { grid: string; place: string; words: string; clock: string; from: string; to: string; start_month: number; price: (number | null)[] };
type Props = { head: ReactNode; years: Record<string, Year>; source: ReactNode };

const SWEEP = 9000;                   // milliseconds the year takes to draw
const FULL = 120;                     // USD per MWh at which a cell is full strength
const DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
const n2 = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

function calendar(y: Year) {
  const months = Array.from({ length: 12 }, (_, i) => (y.start_month + i) % 12), y0 = Number(y.from.slice(0, 4));
  let d = 0;
  const starts = months.map((m) => { const s = d; d += DAYS[m]; return { m, at: s }; });
  const dateOf = (day: number) => { let i = 11; while (starts[i].at > day) i -= 1; const m = starts[i].m; return `${m >= y.start_month ? y0 : y0 + 1}-${String(m + 1).padStart(2, "0")}-${String(day - starts[i].at + 1).padStart(2, "0")}`; };
  return { starts, dateOf };
}

export function YearBill({ head, years, source }: Props) {
  const calm = useCalm();
  const [grid, setGrid] = useState("ercot");
  const [size, setSize] = useState("100");
  const [day, setDay] = useState(0);            // whole days drawn
  const [play, setPlay] = useState(true);
  const [look, setLook] = useState<{ d: number; h: number } | null>(null);
  const [tall, setTall] = useState(false);      // a phone reads the year down the page, not across it
  const box = useRef<HTMLDivElement>(null), canvas = useRef<HTMLCanvasElement>(null), t = useRef(0);
  const Y = years[grid], cal = useMemo(() => calendar(Y), [Y]);
  const mw = Math.max(0, Number(size) || 0);
  const shown = calm ? 365 : day;

  const S = useMemo(() => {
    const cost: number[] = [], sums = [0];
    let held = 0;
    for (let d = 0; d < 365; d += 1) { let s = 0; for (let h = 0; h < 24; h += 1) { const v = Y.price[d * 24 + h]; if (v !== null) { s += v; held += 1; } } cost.push(s); sums.push(sums[d] + s); }
    const sorted = Y.price.filter((v): v is number => v !== null).sort((a, b) => b - a), total = sums[365];
    const top = sorted.slice(0, 88).reduce((a, v) => a + v, 0);
    const byHour = Array.from({ length: 24 }, (_, h) => { let s = 0, k = 0; for (let d = 0; d < 365; d += 1) { const v = Y.price[d * 24 + h]; if (v !== null) { s += v; k += 1; } } return s / k; });
    return { sums, held, mean: total / held, top: (100 * top) / total, below: sorted.filter((v) => v < 0).length, dear: byHour.indexOf(Math.max(...byHour)), cheap: byHour.indexOf(Math.min(...byHour)), byHour };
  }, [Y]);

  useEffect(() => { const m = matchMedia("(max-width: 639px)"), f = () => setTall(m.matches); f(); m.addEventListener("change", f); return () => m.removeEventListener("change", f); }, []);

  const paint = useCallback((upto: number) => {
    const c = canvas.current, g = c?.getContext("2d");
    if (!c || !g) return;
    // one canvas pixel a cell, enlarged by the browser with hard edges: 8,760 cells cost nothing to draw
    c.width = tall ? 24 : 365; c.height = tall ? 365 : 24;
    const img = g.createImageData(c.width, c.height);
    for (let d = 0; d < 365; d += 1) for (let h = 0; h < 24; h += 1) {
      const v = Y.price[d * 24 + h], i = 4 * (tall ? d * 24 + h : h * 365 + d);
      let rgb = [247, 243, 234];                               // not drawn yet: fog
      if (d < upto) {
        if (v === null) rgb = [143, 138, 128];                  // not held: the light grey
        else { const k = Math.min(1, Math.abs(v) / FULL) ** 0.62, [r0, g0, b0] = v >= 0 ? [140, 21, 21] : [60, 110, 158]; rgb = [255 + (r0 - 255) * k, 255 + (g0 - 255) * k, 255 + (b0 - 255) * k]; }
      }
      img.data[i] = rgb[0]; img.data[i + 1] = rgb[1]; img.data[i + 2] = rgb[2]; img.data[i + 3] = 255;
    }
    g.putImageData(img, 0, 0);
  }, [Y, tall]);
  useEffect(() => { paint(shown); }, [paint, shown]);

  const running = play && !calm && day < 365;
  useFrames(running, box, (dt) => { t.current += dt; setDay(Math.min(365, Math.floor((365 * t.current) / SWEEP))); });
  const again = () => { t.current = 0; setDay(0); setPlay(true); setLook(null); };

  const find = (e: PointerEvent<HTMLDivElement>) => {
    const r = e.currentTarget.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    const d = Math.min(364, Math.max(0, Math.floor(365 * (tall ? y : x)))), h = Math.min(23, Math.max(0, Math.floor(24 * (tall ? x : y))));
    setLook(d < shown ? { d, h } : null);
  };
  const keys = (e: KeyboardEvent) => {
    const m: Record<string, [number, number]> = tall ? { ArrowUp: [-1, 0], ArrowDown: [1, 0], ArrowLeft: [0, -1], ArrowRight: [0, 1] } : { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
    const k = m[e.key]; if (!k) return;
    e.preventDefault();
    setLook((v) => { const at = v ?? { d: Math.max(0, shown - 1), h: 12 }; return { d: Math.min(shown - 1, Math.max(0, at.d + k[0])), h: Math.min(23, Math.max(0, at.h + k[1])) }; });
  };
  const seen = look ? Y.price[look.d * 24 + look.h] : null;
  const bill = S.sums[shown] * mw, done = shown >= 365;
  const field = "min-h-[44px] border bg-white px-2 font-sans text-[16px] font-normal";
  return (
    <div className="flex flex-col gap-6" ref={box}>
      <div className="grid gap-x-14 gap-y-6 lg:grid-cols-[minmax(0,448px)_minmax(0,1fr)]">
        {head}
        <div className="flex flex-col gap-3 bg-paper p-5">
          <p className="m-0 flex flex-wrap items-center gap-x-2 gap-y-2 text-base">
            A <input aria-label="Size, MW" type="number" inputMode="decimal" min={1} max={10000} value={size} onChange={(e) => setSize(e.target.value)} className={`${field} w-[84px]`} /> MW datacenter on
            <select aria-label="Grid" value={grid} onChange={(e) => { setGrid(e.target.value); again(); }} className={field} style={{ fontFamily: "var(--font-sans)" }}>{Object.entries(years).map(([id, y]) => <option key={id} value={id}>{y.grid}</option>)}</select>
            that never switches off pays
          </p>
          <p className="m-0">
            <span className="font-serif text-[40px] font-semibold leading-none text-accent sm:text-[64px]" data-bill="1">{n0(bill)}</span>
            <span className="ml-2 font-serif text-[20px] font-semibold sm:text-[24px]">USD</span>
          </p>
          <p className="m-0 text-sm" aria-live={running ? "off" : "polite"}>
            {done ? <>for the year, <span className="tabular-nums">{Y.from}</span> to <span className="tabular-nums">{Y.to}</span>: <span className="font-mono">{n2(S.mean)}</span> USD per MWh on average, at {Y.words}, before delivery and fees.</>
              : shown === 0 ? <>before the first hour of <span className="tabular-nums">{cal.dateOf(0)}</span>, at {Y.words}, before delivery and fees.</>
              : <>so far, to the end of <span className="tabular-nums">{cal.dateOf(Math.max(0, shown - 1))}</span>, at {Y.words}, before delivery and fees.</>}
          </p>
        </div>
      </div>

      <figure className="m-0">
        <div className={`grid ${tall ? "grid-cols-[34px_minmax(0,1fr)] grid-rows-[18px_auto]" : "grid-cols-[34px_minmax(0,1fr)] grid-rows-[auto_18px]"} gap-x-2`}>
          <div className={`relative text-xs text-muted ${tall ? "col-start-1 row-start-2" : "col-start-1 row-start-1"}`} aria-hidden="true">
            {tall ? cal.starts.map((s) => <span key={s.m} className="absolute left-0 leading-none" style={{ top: `${(100 * s.at) / 365}%` }}>{NAMES[s.m]}</span>)
              : [0, 6, 12, 18].map((h) => <span key={h} className="absolute right-0 leading-none" style={{ top: `${(100 * h) / 24}%` }}>{String(h).padStart(2, "0")}h</span>)}
          </div>
          <div className={`relative ${tall ? "col-start-2 row-start-2 h-[500px]" : "col-start-2 row-start-1 h-[240px]"} cursor-crosshair touch-pan-y outline-offset-2`} tabIndex={0} role="img" onKeyDown={keys} onPointerMove={find} onPointerDown={find} onPointerLeave={() => setLook(null)}
            aria-label={`${Y.grid} real-time price at ${Y.place}, ${Y.from} to ${Y.to}, one cell an hour: average ${n2(S.mean)} USD per MWh, ${S.below} hours below zero. The arrow keys read a cell.`}>
            <canvas ref={canvas} className="absolute inset-0 h-full w-full" style={{ imageRendering: "pixelated" }} aria-hidden="true" />
            {look ? (
              <div className="pointer-events-none absolute z-10 whitespace-nowrap border border-rule bg-paper px-2.5 py-1.5 text-xs" style={tall ? { top: `${(100 * look.d) / 365}%`, left: look.h < 12 ? "52%" : 0 } : { left: look.d < 250 ? `${(100 * look.d) / 365 + 1}%` : undefined, right: look.d < 250 ? undefined : `${100 - (100 * look.d) / 365 + 0.6}%`, top: `${Math.min(62, (100 * look.h) / 24)}%` }}>
                <span className="tabular-nums">{cal.dateOf(look.d)}, {String(look.h).padStart(2, "0")}:00</span><br /><span className="font-mono text-sm">{seen === null ? "not held" : n2(seen)}</span>{seen === null ? null : " USD per MWh"}
              </div>
            ) : null}
          </div>
          <div className={`relative text-xs text-muted ${tall ? "col-start-2 row-start-1" : "col-start-2 row-start-2 pt-1"}`} aria-hidden="true">
            {tall ? [0, 6, 12, 18].map((h) => <span key={h} className="absolute" style={{ left: `${(100 * h) / 24}%` }}>{String(h).padStart(2, "0")}h</span>)
              : cal.starts.map((s) => <span key={s.m} className="absolute" style={{ left: `${(100 * s.at) / 365}%` }}>{NAMES[s.m]}</span>)}
          </div>
        </div>
        <figcaption className="mt-3 flex flex-wrap items-start justify-between gap-x-8 gap-y-3">
          <div className="max-w-[68ch] text-xs text-muted">
            <p className="m-0 flex flex-wrap items-center gap-x-3 gap-y-1 text-ink">
              <span className="inline-flex items-center gap-1.5"><span className="block h-3 w-3 bg-(--chart-blue)" />Below zero</span>
              <span className="inline-flex items-center gap-1.5"><span className="block h-3 w-20 border border-rule" style={{ background: "linear-gradient(to right, white, var(--color-accent))" }} />0 to {FULL} USD per MWh and over</span>
            </p>
            <p className="m-0 mt-1.5">One cell an hour, {Y.clock}. {source}</p>
          </div>
          <button type="button" onClick={done || calm ? again : () => setPlay((v) => !v)} className="min-h-[44px] min-w-[84px] border border-muted bg-white px-4 text-sm">{done || calm ? "Draw it again" : running ? "Pause" : "Play"}</button>
        </figcaption>
      </figure>

      <dl className="m-0 grid gap-x-10 gap-y-5 sm:grid-cols-3" data-facts="1">
        {[
          { v: `${S.top.toFixed(0)} percent`, k: `of the bill came from the 88 dearest hours. That is one percent of the year.` },
          { v: `${n0(S.below)} hours`, k: `were priced below zero, when the grid paid to have its power taken away.` },
          { v: `${String(S.dear).padStart(2, "0")}:00`, k: `was the dearest hour of the day on average, at ${n2(S.byHour[S.dear])} USD per MWh. The cheapest was ${String(S.cheap).padStart(2, "0")}:00, at ${n2(S.byHour[S.cheap])}.` },
        ].map((x) => (
          <div key={x.k} className="border-t border-rule pt-3"><dt className="font-serif text-2xl font-semibold tabular-nums">{x.v}</dt><dd className="m-0 mt-1 text-sm">{x.k}</dd></div>
        ))}
      </dl>
    </div>
  );
}
