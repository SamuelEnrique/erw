"use client";
// Chain 985 (session 33058), Batteries in every place direction B: the ten leading states, a year at a time; the bars grow and change places, then the plans are added.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { STATE, nf, type Place } from "../_lib/rest";

const Y0 = 2016, Y1 = 2029, PER = 20, ROW = 38, RED = "#8C1515", INK = "#2E2D29", at = (p: Place, y: number) => (y <= 2026 ? p.run[y - 2015] : p.plan[y - 2026]);
const nth = (v: number) => `${v}${v % 100 > 10 && v % 100 < 14 ? "th" : (["th", "st", "nd", "rd"][v % 10] ?? "th")}`;
export function Race({ states }: { states: Record<string, Place> }) {
  const n = Y1 - Y0, N = n * PER + 40, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), f = Math.min(n, run.x / PER), i = Math.min(n - 1, Math.floor(f)), u = f - i, now = (p: Place) => at(p, Y0 + i) * (1 - u) + at(p, Y0 + i + 1) * u, y = Y0 + Math.round(f);
  const order = (q: number) => Object.keys(states).sort((a, b) => at(states[b], q) - at(states[a], q) || a.localeCompare(b)), A = order(Y0 + i), B = order(Y0 + i + 1), g = Math.min(1, Math.max(0, (u - 0.36) / 0.28)), pos = (s: string) => A.indexOf(s) * (1 - g) + B.indexOf(s) * g, max = Math.max(...Object.values(states).map(now)), show = Object.keys(states).filter((s) => pos(s) < 10.4), lead = order(y);
  const today = order(2026), last = order(Y1), climb = last.slice(0, 10).map((s) => [s, today.indexOf(s) - last.indexOf(s)] as const).sort((a, b) => b[1] - a[1])[0];
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{run.at >= n * PER ? <>If every plan is built, <span className="text-accent">{STATE[climb[0]]}</span> climbs from {nth(today.indexOf(climb[0]) + 1)} to {nth(last.indexOf(climb[0]) + 1)}.</> : <>{y}: <span className="text-accent">{STATE[lead[0]]}</span> leads with {nf(at(states[lead[0]], y))} MW{y > 2026 ? ", if every plan is built" : ""}.</>}</Say></div>
      <div className="relative mt-3 overflow-hidden border-t border-ink" style={{ height: ROW * 10 + 14 }} role="img" aria-label={`The ten states with the most battery power, ${y}: ${lead.slice(0, 10).map((s) => `${STATE[s]} ${nf(at(states[s], y))} MW`).join(", ")}`}>{show.map((s) => { const v = now(states[s]), p = states[s], done = Math.min(v, p.mw); return <div key={s} className="absolute left-0 right-0 grid items-center gap-x-3 bg-white" style={{ zIndex: B.indexOf(s) < A.indexOf(s) ? 1 : 0, top: 10 + pos(s) * ROW, height: ROW, gridTemplateColumns: "minmax(92px, 130px) minmax(0, 1fr)" }}><span className="truncate text-sm font-semibold">{STATE[s]}</span><span className="flex items-center gap-x-2"><span className="block h-[24px]" style={{ width: `${(done / max) * 78}%`, background: s === climb[0] ? RED : INK }} />{v > p.mw + 0.5 && <span className="-ml-2 block h-[24px]" style={{ width: `${((v - p.mw) / max) * 78}%`, border: `1px solid ${s === climb[0] ? RED : INK}`, background: `repeating-linear-gradient(90deg, ${s === climb[0] ? RED : INK} 0 3px, #FFFFFF 3px 7px)` }} />}<span className="whitespace-nowrap text-sm tabular-nums">{nf(v)}</span></span></div>; })}</div>
      <p className="m-0 mt-1 flex flex-wrap gap-x-6 gap-y-1 border-t border-ink pt-3 text-sm" style={{ maxWidth: "none" }}><span><span aria-hidden="true" className="mr-2 inline-block h-3 w-6 align-middle" style={{ background: INK }} />running, MW</span><span><span aria-hidden="true" className="mr-2 inline-block h-3 w-6 border border-ink align-middle" style={{ background: `repeating-linear-gradient(90deg, ${INK} 0 3px, #FFFFFF 3px 7px)` }} />planned</span></p>
      <Slide run={run} now={String(y)}><span className="inline-block w-[56px] font-semibold tabular-nums">{y}</span></Slide>
      <Note>Batteries of 1 MW and more. Between two years the bars slide from one total to the next; only the year&apos;s end is a figure, and 2026 is to October. Units that have since shut are not in the earlier years. A plan is a plan: some will slip and some will not be built. EIA, Form 860M, October 2026.</Note>
    </div>
  );
}
