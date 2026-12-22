"use client";
// Chain 985 (session 33018), ERCOT peak premium direction B: every hour of three Texas years, a column a day, midnight at the top. The years are laid
// one after another, and the days whose evening cost more than midday are counted as they pass.
import { useEffect, useRef } from "react";
import { Note, PlayButton, Say, useRun } from "../_lib/stage";
import type { Rug } from "../_lib/price";

const STEP: [number, string, string][] = [[0, "#2E2D29", "zero or less"], [20, "#F1EADB", "to $20"], [35, "#E2BFA9", "to $35"], [60, "#C4625A", "to $60"], [Infinity, "#8C1515", "over $60"]], colour = (v: number | null) => (v === null ? "#FFFFFF" : STEP.find((s) => v <= s[0])![1]);
function Rugs({ rug, upto, year }: { rug: Rug; upto: number; year: string }) {
  const ref = useRef<HTMLCanvasElement>(null), n = rug.days.length;
  useEffect(() => { const c = ref.current?.getContext("2d"); if (!c) return; c.clearRect(0, 0, n, 24); for (let d = 0; d < Math.min(n, upto); d += 1) rug.days[d].forEach((v, h) => { c.fillStyle = colour(v); c.fillRect(d, h, 1, 1); }); }, [rug, upto, n]);
  const days = Math.min(n, upto), dear = [...rug.dearer.slice(0, days)].filter((x) => x === "1").length;
  return (
    <div className="grid items-center gap-x-5 gap-y-1 sm:grid-cols-[150px_minmax(0,1fr)]">
      <p className="m-0 text-sm"><strong className="text-lg">{year}</strong> <span className="tabular-nums sm:block" style={{ visibility: days ? "visible" : "hidden" }}>dearer evening on <strong>{dear}</strong> of {days} days</span></p>
      <div className="relative" style={{ height: "clamp(96px, 10.6vw, 136px)", background: "#FAF7F0" }}><canvas ref={ref} width={n} height={24} role="img" aria-label={`${year}: ${rug.days.length} days across, 24 hours down; the evening cost more than midday on ${[...rug.dearer].filter((x) => x === "1").length} days`} className="absolute inset-0 h-full w-full" style={{ imageRendering: "pixelated" }} />
        <span aria-hidden="true" className="absolute block" style={{ left: -7, width: 4, top: `${(100 * 16) / 24}%`, height: `${(100 * 5) / 24}%`, background: "var(--color-accent)" }} /></div>
    </div>
  );
}
export function Carpet({ rugs }: { rugs: Record<string, Rug> }) {
  const Y = Object.keys(rugs).sort(), box = useRef<HTMLDivElement>(null), total = Y.reduce((s, y) => s + rugs[y].days.length, 0), run = useRun(box, total, 8800), before = Y.map((_, i) => Y.slice(0, i).reduce((s, y) => s + rugs[y].days.length, 0)), k = Math.max(0, before.filter((b) => run.at > b).length - 1), rug = rugs[Y[k]], days = Math.min(rug.days.length, run.at - before[k]), dear = [...rug.dearer.slice(0, days)].filter((x) => x === "1").length;
  return (
    <div ref={box}>
      <div className="flex flex-wrap items-end justify-between gap-x-10 gap-y-3"><div className="min-h-[122px] sm:min-h-[90px]"><Say wide={50}>In {Y[k]}, the Texas evening cost more than midday on <span className="whitespace-nowrap tabular-nums text-accent">{dear} of {days}</span> days{days < rug.days.length ? " so far" : ""}.</Say></div><PlayButton run={run} /></div>
      <div className="mt-3 flex flex-col gap-3 border-t border-ink pt-3">{Y.map((y, i) => <Rugs key={y} rug={rugs[y]} year={y} upto={Math.max(0, run.at - before[i])} />)}</div>
      <div aria-hidden="true" className="mt-1 grid gap-x-5 text-xs sm:grid-cols-[150px_minmax(0,1fr)]"><span className="hidden sm:block" /><span className="flex justify-between"><span>January</span><span>April</span><span>July</span><span>October</span><span>December</span></span></div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-5 gap-y-1 text-sm">{STEP.map(([, c, s]) => <span key={s} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block border border-rule" style={{ width: 14, height: 14, background: c }} />{s}</span>)}<span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 4, height: 14 }} />4 to 9 p.m.</span></p>
      <Note>A column is a day, midnight at the top; a cell is the mean of the hour&apos;s four prices, USD a MWh. A day counts when the middle price from 4 to 9 p.m. is above the middle price from noon to 4. The one white hour each spring is the hour the clocks skip. ERCOT&apos;s hub average, real time, Texas clock. Source: ERCOT; table ercot_all_hub_prices_history.</Note>
    </div>
  );
}
