"use client";
// Chain 985 (session 33057), Grid conditions direction A: California's last five weeks, a day at a time: three measures, each ranked against every day of the same month since 2018.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { dayOf, monthOf, nf, type Cond } from "../_lib/rest";

const PER = 5, M: [number, string, (v: number) => string][] = [[1, "Demand at its peak", (v) => `${nf(v)} MW`], [3, "Power plants out of service", (v) => `${nf(v)} MW`], [5, "Line limits reached", (v) => `${nf(v)} hours`]];
const shade = (r: number | null) => (r === null ? "#FFFFFF" : r >= 90 ? "#8C1515" : r >= 75 ? "#B8574F" : r >= 50 ? "#D9A79B" : r >= 25 ? "#EADBC9" : "#F3ECE0");
export function Tight({ cond }: { cond: Cond }) {
  const D = cond.recent, N = (D.length + 4) * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9700), full = D.map((d) => d[2] !== null && d[4] !== null).lastIndexOf(true), k = run.at >= D.length * PER ? full : Math.min(D.length - 1, Math.floor(run.at / PER)), d = D[k], day = String(d[0]);
  const ranks = M.map(([c]) => d[c + 1] as number | null), top = ranks.reduce<number>((b, r, i) => ((r ?? -1) > (ranks[b] ?? -1) ? i : b), 0), r = ranks[top], say = ["demand peaked higher", "more plants were out", "lines filled up more often"][top];
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{r === null ? <>{dayOf(day)}: not reported yet.</> : r >= 50 ? <>On {dayOf(day)}, {say} than on <span className="text-accent">{r} of 100</span> {monthOf(day).split(" ")[0]} days.</> : <>On {dayOf(day)}, <span className="text-accent">nothing was out of the ordinary</span>.</>}</Say></div>
      <div className="mt-3 border-t border-ink">{M.map(([c, s, f], i) => { const v = d[c] as number | null, q = ranks[i]; return (
        <div key={s} className="grid items-center gap-x-8 gap-y-2 border-b border-rule py-4 lg:grid-cols-[250px_minmax(0,1fr)_170px]">
          <p className="m-0 text-base font-semibold leading-tight">{s}<span className="block text-sm font-normal tabular-nums text-muted">{v === null ? "not reported yet" : f(v)}</span></p>
          <div className="flex h-[52px] gap-px" role="img" aria-label={`${s}, ${D.length} days, ranked`}>{D.map((x, j) => <span key={String(x[0])} className="block flex-1" style={{ background: j <= k || run.at >= D.length * PER ? shade(x[c + 1] as number | null) : "#FFFFFF", outline: j === k ? "3px solid #2E2D29" : x[c + 1] === null ? "1px dashed #B8AD99" : "none", outlineOffset: -1, zIndex: j === k ? 1 : 0 }} />)}</div>
          <p className="m-0 text-sm"><span className="font-mono tabular-nums" style={{ fontSize: "clamp(26px, 2.6vw, 34px)" }}>{q === null ? "none" : q}</span>{q !== null && <span className="text-muted"> of 100 days were lower</span>}</p>
        </div>); })}</div>
      <p className="m-0 mt-3 flex flex-wrap items-center gap-x-5 gap-y-1 text-sm" style={{ maxWidth: "none" }}>{([["an easy day", 10], ["ordinary", 40], ["above ordinary", 60], ["high", 80], ["among the ten highest in 100", 95]] as const).map(([s, v]) => <span key={s}><span aria-hidden="true" className="mr-2 inline-block h-3 w-5 border border-rule align-middle" style={{ background: shade(v) }} />{s}</span>)}</p>
      <Slide run={run} now={dayOf(day, true)}><span className="inline-block w-[118px]">{dayOf(day)}</span></Slide>
      <Note>California&apos;s grid, {dayOf(String(D[0][0]), true)} to {dayOf(cond.last, true)}. Each day is ranked against the days of the same calendar month the ERW holds, from July 2018 at the earliest. A line that is full for an hour counts one hour, and many lines can be full at once. EIA (demand); California ISO (plants, lines). High is not the same as short: how much power was in reserve is not published in a form we may show.</Note>
    </div>
  );
}
