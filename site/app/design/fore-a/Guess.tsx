"use client";
// Chain 985 (session 33031), Forecast direction A: one region, the percent error of three guesses of tomorrow's demand, month by month over 24 months.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { monthOf } from "../_lib/money";
import { lower, type Score } from "../_lib/next";
import { REGION } from "../_lib/where";

const LINE: [string, string][] = [["Ours", "var(--color-accent)"], ["The grid's own", "var(--color-ink)"], ["Yesterday again", "#A39C8D"]];
export function Guess({ score }: { score: Score }) {
  const [r, setR] = useState("TEX"), S = score[r], N = S.months.length, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), k = Math.min(N - 1, run.at), done = run.at >= N, v = done ? S.two : S.month.map((q) => q[k]), top = Math.max(...S.month.flat().filter((q): q is number => q !== null)) * 1.08, x = (i: number) => (1000 * i) / (N - 1), y = (q: number) => 300 - (300 * q) / top, pc = (q: number | null) => (q === null ? "not held" : q.toFixed(1)), name = lower(REGION[r]);
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={60}>{done ? "Over two years" : `In ${monthOf(S.months[k])}`}, our forecast for {name} missed by <span className="whitespace-nowrap tabular-nums text-accent">{pc(v[0])} percent</span>; the grid&apos;s own, by <span className="whitespace-nowrap tabular-nums">{pc(v[1])}</span>.</Say></div>
      <div className="mt-3 flex gap-2"><div aria-hidden="true" className="relative text-right text-xs tabular-nums text-muted" style={{ flex: "0 0 26px" }}>{[0, 5, 10, 15, 20, 30, 40].filter((q) => q < top).map((q) => <span key={q} className="absolute right-0" style={{ top: `${y(q) / 3}%`, transform: "translateY(-60%)" }}>{q}%</span>)}</div>
        <div className="relative min-w-0 flex-1" style={{ height: "clamp(220px, 25vw, 290px)" }}><svg viewBox="0 0 1000 300" preserveAspectRatio="none" role="img" aria-label={`Error over two years, ${REGION[r]}: ours ${pc(S.two[0])} percent, the grid's own ${pc(S.two[1])}, yesterday again ${pc(S.two[2])}`} className="absolute inset-0 h-full w-full"><line x1="0" x2="1000" y1="299.5" y2="299.5" stroke="var(--color-ink)" vectorEffect="non-scaling-stroke" />{[2, 1, 0].map((w) => <path key={w} d={`M${S.month[w].slice(0, k + 1).map((q, i) => `${x(i)},${y(q ?? 0)}`).join("L")}`} fill="none" stroke={LINE[w][1]} strokeWidth={w === 0 ? 4.5 : 3} vectorEffect="non-scaling-stroke" />)}</svg>
          {[2, 1, 0].map((w) => { const q = S.month[w][k]; return q === null ? null : <span key={w} className="absolute block rounded-full" style={{ left: `calc(${x(k) / 10}% - 6px)`, top: `calc(${y(q) / 3}% - 6px)`, width: 12, height: 12, background: LINE[w][1] }} />; })}</div></div>
      <div aria-hidden="true" className="mt-1 flex justify-between text-xs" style={{ marginLeft: 34 }}><span>{monthOf(S.months[0])}</span><span>{monthOf(S.months[N - 1])}</span></div>
      <ul className="m-0 mt-1 flex list-none flex-wrap gap-x-8 gap-y-1 p-0 text-sm">{LINE.map(([n, c], w) => <li key={n} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 18, height: 4, background: c }} />{n} <strong className="tabular-nums">{pc(v[w])}%</strong></li>)}</ul>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Where" value={r} onPick={(q) => { setR(q); run.restart(); }} of={Object.keys(score).map((q) => [q, REGION[q]] as const).sort((a, b) => a[1].localeCompare(b[1]))} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={done ? "Two years" : monthOf(S.months[k])}><strong>{done ? "Two years" : monthOf(S.months[k])}</strong></Slide></div></div>
      <Note>The mean error of an hour of tomorrow&apos;s demand, in percent of that hour. Ours is made at 20:00 UTC the day before. &quot;Yesterday again&quot; says tomorrow will be the same as the last day known. The two-year figures leave out months in which the operator&apos;s own filing was broken; the lines do not, so a tall spike in the grid&apos;s own can be a bad filing. An ERW forecast, tested on days it had not seen. Source: EIA, Form 930.</Note>
    </div>
  );
}
