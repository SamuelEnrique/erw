"use client";
// Chain 985 (session 33060), one event (Elliott), direction A: a row a region in the order the cold reached them, a cell an hour, darker the further above usual.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { clock, hourOf, type Storms } from "../_lib/rest";

const A = 60, Z = 204, STEP = 3, shade = (v: number | null) => (v === null ? "#FFFFFF" : v < 5 ? "#F7F2E8" : v < 20 ? "#EAD9C6" : v < 40 ? "#D39C8E" : v < 60 ? "#AE4A44" : "#6F0F0F");
export function East({ storms }: { storms: Storms }) {
  const u = storms.elliott, ev = storms.events.find((e) => e.id === "elliott_2022")!, cells = (r: string) => Array.from({ length: (Z - A) / STEP }, (_, i) => { const w = u.pct[r].slice(A + i * STEP, A + i * STEP + STEP).filter((v): v is number => v !== null); return w.length ? w.reduce((s, v) => s + v, 0) / w.length : null; });
  const R = Object.keys(u.pct).filter((r) => ev.regions[r].day[1] >= 40).map((r) => ({ r, c: cells(r) })).map((q) => ({ ...q, hit: q.c.findIndex((v) => (v ?? 0) >= 40) })).filter((q) => q.hit >= 0).sort((a, b) => a.hit - b.hit || a.r.localeCompare(b.r));
  const C = (Z - A) / STEP, N = C + 9, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9500), k = Math.min(C - 1, run.at), end = run.at >= C, t = hourOf(u.t0, A + k * STEP, -5), hit = R.filter((q) => q.hit <= k), last = hit[hit.length - 1], lag = (R[R.length - 1].hit - R[0].hit) * STEP, name = (r: string) => storms.names[r], days = Array.from({ length: C }, (_, i) => ({ i, d: hourOf(u.t0, A + i * STEP, -5) })).filter((q) => q.d.h < STEP);
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{end ? <>From {name(R[0].r)} to {name(R[R.length - 1].r)} in <span className="text-accent">{lag} hours</span>: {R.length} regions, one storm.</> : last ? <>{t.week}, {clock(t.h)}: the cold is in <span className="text-accent">{name(last.r)}</span>{hit.length > 1 ? `, region ${hit.length} of ${R.length}` : ""}.</> : <>{t.week}, {t.day}, {clock(t.h)}. An ordinary week, so far.</>}</Say></div>
      <div className="mt-3 border-t border-ink pt-4" role="img" aria-label={`Demand above usual by region: ${R.map((q) => `${name(q.r)}, first 40 percent above usual on ${hourOf(u.t0, A + q.hit * STEP, -5).week}`).join("; ")}`}>
        <div className="ml-[104px] sm:ml-[150px]"><p className="relative m-0 h-5 text-xs text-muted" style={{ maxWidth: "none" }}>{days.map((q, j) => <span key={q.i} className={`absolute whitespace-nowrap ${j % 2 ? "hidden sm:inline" : ""}`} style={{ left: `${(q.i / C) * 100}%` }}>{q.d.week.slice(0, 3)} {q.d.day.split(" ")[0]}</span>)}</p></div>
        <div className="grid gap-y-1">{R.map((q) => <div key={q.r} className="flex items-center"><span className="w-[104px] shrink-0 pr-2 text-sm leading-tight sm:w-[150px]" style={{ fontWeight: q.hit <= k ? 700 : 400 }}>{name(q.r).replace(/^the /, "")}</span><span className="grid flex-1" style={{ gridTemplateColumns: `repeat(${C}, minmax(0, 1fr))` }}>{q.c.map((v, i) => <span key={i} className="block h-[34px]" style={{ background: i <= k ? shade(v) : "#FFFFFF", borderLeft: i === q.hit && i <= k ? "3px solid #2E2D29" : "none" }} />)}</span></div>)}</div>
      </div>
      <p className="m-0 mt-3 flex flex-wrap items-center gap-x-5 gap-y-1 text-sm" style={{ maxWidth: "none" }}>{([["usual", 0], ["5 to 20 percent more", 10], ["20 to 40", 30], ["40 to 60", 50], ["over 60", 70]] as const).map(([s, v]) => <span key={s}><span aria-hidden="true" className="mr-2 inline-block h-3 w-5 border border-rule align-middle" style={{ background: shade(v) }} />{s}</span>)}<span><span aria-hidden="true" className="mr-2 inline-block h-4 align-middle" style={{ borderLeft: "3px solid #2E2D29" }} />the first 40</span></p>
      <Slide run={run} now={`${t.week} ${t.day}, ${clock(t.h)}`}><span className="inline-block w-[172px] whitespace-nowrap">{t.week.slice(0, 3)} {t.day}, {clock(t.h)}</span></Slide>
      <Note>Winter Storm Elliott, December 2022: the {R.length} regions that ran 40 percent or more above usual. Three hours a cell, Eastern time. Usual is the mean of the same weekday one and two years earlier. We show demand, which follows the cold; the thermometer is not drawn here. EIA, Form EIA-930.</Note>
    </div>
  );
}
