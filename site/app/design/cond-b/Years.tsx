"use client";
// Chain 985 (session 33057), Grid conditions direction B: every week since July 2018, darker the higher its highest hour, with the weeks in which the operator raised a notice marked.
import { useMemo, useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { dayOf, type Cond } from "../_lib/rest";

const C = 53;
export function Years({ cond }: { cond: Cond }) {
  const cells = useMemo(() => { const m = new Map<string, { y: number; w: number; peak: number; on: string; notes: number; warm: boolean }>(); for (const [d, p, a] of cond.peaks) { const y = Number(d.slice(0, 4)), w = Math.min(C - 1, Math.floor((Date.parse(d) - Date.UTC(y, 0, 1)) / 604800000)), k = `${y}-${w}`, c = m.get(k) ?? { y, w, peak: 0, on: d, notes: 0, warm: false }; if ((p ?? 0) > c.peak) { c.peak = p ?? 0; c.on = d; } if (a) { c.notes++; if (Number(d.slice(5, 7)) >= 6 && Number(d.slice(5, 7)) <= 10) c.warm = true; } m.set(k, c); } return [...m.values()]; }, [cond]);
  const Y = [...new Set(cells.map((c) => c.y))], N = cells.length + 60, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), n = Math.min(cells.length, run.at), seen = cells.slice(0, Math.max(1, n)), best = seen.reduce((a, b) => (b.peak > a.peak ? b : a)), end = run.at >= cells.length, hi = Math.max(...cells.map((c) => c.peak)), lo = Math.min(...cells.filter((c) => c.peak).map((c) => c.peak));
  const t = (v: number) => Math.min(1, Math.max(0, (v - lo) / (hi - lo))), mix = (u: number) => `rgb(${[[243, 236, 224], [140, 21, 21]].reduce((a, b) => a.map((q, i) => Math.round(q + (b[i] - q) * u))).join(",")})`, noted = cells.filter((c) => c.notes).length, summer = cells.filter((c) => c.warm).length;
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{end ? <>Notices came in <span className="text-accent">{noted} weeks</span>, and {summer} of them between June and October.</> : <>The highest so far: <span className="text-accent">{best.peak.toFixed(1)} GW</span> on {dayOf(best.on, true)}.</>}</Say></div>
      <div className="mt-3 border-t border-ink pt-4">
        <div className="mb-1 grid text-xs text-muted" style={{ gridTemplateColumns: "44px repeat(4, minmax(0, 1fr))" }} aria-hidden="true"><span /><span>January</span><span>April</span><span>July</span><span>October</span></div>
        <div role="img" aria-label={`California's weekly peak demand, ${Y[0]} to ${Y[Y.length - 1]}`} className="grid gap-y-1">{Y.map((y) => { const row = cells.map((c, i) => ({ ...c, i })).filter((c) => c.y === y); return <div key={y} className="grid items-center" style={{ gridTemplateColumns: "44px minmax(0, 1fr)" }}><span className="text-sm tabular-nums">{y}</span><div className="grid" style={{ gridTemplateColumns: `repeat(${C}, minmax(0, 1fr))` }}>{Array.from({ length: C }, (_, w) => { const c = row.find((q) => q.w === w), on = c && c.i < n && c.peak > 0; return <span key={w} className="flex h-[26px] items-center justify-center sm:h-[32px]" style={{ background: on ? mix(t(c.peak)) : "transparent", boxShadow: on && c === row.find((q) => q.on === best.on) ? "inset 0 0 0 2px #2E2D29" : "none" }}>{on && c.notes > 0 && <span className="block rounded-full" style={{ width: "clamp(4px, 0.55vw, 8px)", height: "clamp(4px, 0.55vw, 8px)", background: "#FFFFFF", border: "1px solid #2E2D29" }} />}</span>; })}</div></div>; })}</div>
        <p className="m-0 mt-3 flex flex-wrap items-center gap-x-6 gap-y-1 text-sm" style={{ maxWidth: "none" }}><span className="flex items-center gap-2"><span className="tabular-nums">{lo.toFixed(0)} GW</span><span aria-hidden="true" className="block h-3 w-28" style={{ background: `linear-gradient(90deg, ${mix(0)}, ${mix(1)})` }} /><span className="tabular-nums">{hi.toFixed(0)} GW</span></span><span><span aria-hidden="true" className="mr-2 inline-block h-[9px] w-[9px] rounded-full border border-ink bg-white align-middle" />a notice from the grid operator</span></p>
      </div>
      <Slide run={run} now={`week of ${dayOf(cells[Math.min(cells.length - 1, n)].on, true)}`}><span className="inline-block w-[88px] tabular-nums">{cells[Math.min(cells.length - 1, n)].y}</span></Slide>
      <Note>One cell is one week of California&apos;s grid, by its highest hour of demand. A notice is any the California ISO lists in its history of grid emergencies, from a request to put off repairs to an order to cut power: most are the mild kind. EIA, Form EIA-930; California ISO. {dayOf(cond.first, true)} to {dayOf(cond.last, true)}; the newest days may not be in yet.</Note>
    </div>
  );
}
