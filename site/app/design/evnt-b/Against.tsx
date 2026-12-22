"use client";
// Chain 985 (session 33060), one event (Elliott), direction B: one region's demand hour by hour over the usual, with the gap filled in.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { clock, hourOf, nf, type Storms } from "../_lib/rest";

const W = 1000, H = 320, A = 48, Z = 228, RED = "#8C1515", INK = "#2E2D29";
/** each region's clock in December, hours from UTC: the one most of its people keep */
const CLOCK: Record<string, [number, string]> = { TEX: [-6, "Central"], TEN: [-6, "Central"], CENT: [-6, "Central"], MIDW: [-6, "Central"], SE: [-6, "Central"], CAR: [-5, "Eastern"], FLA: [-5, "Eastern"], MIDA: [-5, "Eastern"], NE: [-5, "Eastern"], NY: [-5, "Eastern"], CAL: [-8, "Pacific"], NW: [-8, "Pacific"], SW: [-7, "Mountain"] };
export function Against({ storms }: { storms: Storms }) {
  const u = storms.elliott, [r, setR] = useState("TEX"), a = u.mw[r], b = u.usual[r], n = Z - A, N = n + 34, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9500), k = Math.min(n - 1, run.at), i = A + k, [off, zone] = CLOCK[r], t = hourOf(u.t0, i, off), end = run.at >= n;
  const idx = Array.from({ length: n }, (_, j) => A + j).filter((j) => a[j] !== null && b[j] !== null), top = Math.max(...idx.map((j) => Math.max(a[j]!, b[j]!))) * 1.04, x = (j: number) => ((j - A) / (n - 1)) * W, y = (v: number) => H - (v / top) * H, upto = idx.filter((j) => j <= i), line = (s: (number | null)[], on: number[]) => on.map((j, q) => `${q ? "L" : "M"}${x(j).toFixed(1)},${y(s[j]!).toFixed(1)}`).join("");
  const best = idx.reduce((p, q) => (a[q]! > a[p]! ? q : p)), bt = hourOf(u.t0, best, off), ds = Array.from({ length: n }, (_, j) => ({ j, d: hourOf(u.t0, A + j, off) })).filter((q) => q.d.h === 0), area = upto.length > 1 ? `${line(a, upto)}${[...upto].reverse().map((j) => `L${x(j).toFixed(1)},${y(b[j]!).toFixed(1)}`).join("")}Z` : "", nm = storms.names[r], cap = nm[0].toUpperCase() + nm.slice(1);
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{end ? <>{cap} peaked at <span className="text-accent">{nf(a[best]!)} MW</span>, {bt.week} at {clock(bt.h)}. Usual for that hour: {nf(b[best]!)}.</> : a[i] === null || b[i] === null ? <>{t.week}, {clock(t.h)}: not reported.</> : <>{t.week}, {clock(t.h)}: {nm} uses <span className="text-accent">{nf(a[i]!)} MW</span>. Usual: {nf(b[i]!)}.</>}</Say></div>
      <div className="mt-3 border-t border-ink pt-4">
        <svg viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="none" className="block h-[260px] w-full sm:h-[320px]" role="img" aria-label={`Hourly demand of ${nm}, December 2022, against usual`}>
          {ds.map((q) => <line key={q.j} x1={x(A + q.j)} x2={x(A + q.j)} y1={0} y2={H} stroke="#E3DACA" strokeWidth={1} vectorEffect="non-scaling-stroke" />)}
          <path d={area} fill="#E9C9C1" /><path d={line(b, idx)} fill="none" stroke={INK} strokeWidth={2} strokeDasharray="6 4" vectorEffect="non-scaling-stroke" /><path d={line(a, upto)} fill="none" stroke={RED} strokeWidth={3.5} vectorEffect="non-scaling-stroke" /><line x1={0} x2={W} y1={H - 0.5} y2={H - 0.5} stroke={INK} vectorEffect="non-scaling-stroke" />
        </svg>
        <p className="relative m-0 mt-1 h-5 text-xs text-muted" style={{ maxWidth: "none" }}>{ds.map((q, j) => <span key={q.j} className={`absolute whitespace-nowrap ${j % 2 ? "hidden sm:inline" : ""} ${j === ds.length - 1 && q.j > n - 18 ? "hidden" : ""}`} style={{ left: `${(q.j / (n - 1)) * 100}%` }}>{q.d.week.slice(0, 3)} {q.d.day.split(" ")[0]}</span>)}</p>
      </div>
      <div className="mt-2 flex flex-wrap items-center gap-x-8 gap-y-2"><Choose label="Region" value={r} of={Object.keys(u.mw).sort((p, q) => storms.names[p].replace(/^the /, "").localeCompare(storms.names[q].replace(/^the /, ""))).map((q) => [q, storms.names[q].replace(/^the /, "")] as const)} onPick={(q) => { setR(q); run.restart(); }} /><p className="m-0 flex flex-wrap gap-x-6 text-sm"><span><span aria-hidden="true" className="mr-2 inline-block h-[4px] w-6 align-middle" style={{ background: RED }} />used</span><span><span aria-hidden="true" className="mr-2 inline-block w-6 border-t-2 border-dashed border-ink align-middle" />usual</span></p></div>
      <Slide run={run} now={`${t.week} ${t.day}, ${clock(t.h)}`}><span className="inline-block w-[172px] whitespace-nowrap">{t.week.slice(0, 3)} {t.day}, {clock(t.h)}</span></Slide>
      <Note>Winter Storm Elliott, December 2022, {zone} time. Usual is the mean of the same weekday one and two years earlier. This is power delivered: where homes were cut off, people wanted more than the line shows. EIA, Form EIA-930.</Note>
    </div>
  );
}
