"use client";
// Chain 985 (session 33031), Forecast direction B: a row a region, three marks on one scale of percent error. A hand passes the 24 hours; it rests on the
// two years as a whole, with the count of who wins.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { hour } from "../_lib/infra";
import { slide } from "../_lib/use";
import { lower, type Score } from "../_lib/next";
import { REGION } from "../_lib/where";

const COUNT = ["none", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen"], INK = ["var(--color-accent)", "var(--color-ink)", "#A39C8D"];
export function Thirteen({ score }: { score: Score }) {
  const N = 24, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9000), s = run.calm || run.ended ? { i: run.at, next: run.at, e: 0, near: run.at } : slide(run.x, N), at = (r: string, w: number, i: number) => (i >= N ? score[r].two[w] : score[r].hour[w][i]) ?? 0, now = (r: string, w: number) => at(r, w, s.i) + (at(r, w, s.next) - at(r, w, s.i)) * s.e, rs = Object.keys(score).sort((a, b) => score[a].two[0]! - score[b].two[0]!), top = Math.max(...rs.flatMap((r) => [0, 1, 2].flatMap((w) => Array.from({ length: 25 }, (_, i) => at(r, w, i))))) * 1.03, wins = rs.filter((r) => at(r, 0, s.near) < at(r, 1, s.near)).length, y = rs.filter((r) => at(r, 0, s.near) < at(r, 2, s.near)).length, whole = s.near >= N, worst = rs.reduce((a, r) => (at(r, 0, s.near) > at(a, 0, s.near) ? r : a), rs[0]);
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{whole ? <>Over two years our forecast beat yesterday in <span className="text-accent">{y === 13 ? "all thirteen" : COUNT[y]}</span> regions, and the grid&apos;s own forecast in <span className="text-accent">{COUNT[wins]}</span>.</> : <>At {hour(s.near)}, our forecast misses by <span className="whitespace-nowrap tabular-nums text-accent">{at(worst, 0, s.near).toFixed(1)} percent</span> in {lower(REGION[worst])}, our worst region at that hour.</>}</Say></div>
      <div className="mt-3 border-t border-ink">{rs.map((r) => (
        <div key={r} role="group" aria-label={`${REGION[r]}, two years: ours ${at(r, 0, N)} percent, the grid's own ${at(r, 1, N)}, yesterday again ${at(r, 2, N)}`} className="grid grid-cols-[108px_minmax(0,1fr)_40px] items-center gap-x-3 border-b border-rule sm:grid-cols-[180px_minmax(0,1fr)_60px]" style={{ height: 30 }}><span className="text-sm leading-tight" style={{ fontWeight: at(r, 0, s.near) < at(r, 1, s.near) ? 700 : 400 }}>{REGION[r]}</span><span aria-hidden="true" className="relative block" style={{ height: 16 }}><span className="absolute block" style={{ left: 0, right: 0, top: 7.5, height: 1, background: "#E3DACA" }} />{[2, 1, 0].map((w) => <span key={w} className="absolute block" style={{ left: `calc(${(100 * now(r, w)) / top}% - 7px)`, top: 1, width: 14, height: 14, borderRadius: w === 1 ? 0 : 7, background: INK[w] }} />)}</span><span className="text-right font-mono text-sm tabular-nums">{at(r, 0, s.near).toFixed(1)}%</span></div>))}</div>
      <ul className="m-0 mt-2 flex list-none flex-wrap gap-x-8 gap-y-1 p-0 text-sm">{["Ours, with its figure at the right", "The grid's own", "Yesterday again"].map((n, w) => <li key={n} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, borderRadius: w === 1 ? 0 : 6, background: INK[w] }} />{n}</li>)}<li className="text-muted">further left is better</li></ul>
      <Slide run={run} now={whole ? "The whole day" : hour(s.near)}><strong>{whole ? "The whole day" : hour(s.near)}</strong></Slide>
      <Note>The mean error of a forecast of tomorrow&apos;s demand over the last two years, in percent, by the hour on each region&apos;s own clock and then over the whole day. In the last step, months in which the operator&apos;s own filing was broken are left out; in the hours they are not, which counts against the grid&apos;s own in a few regions. Bold: ours is nearer than the grid&apos;s own. An ERW forecast, tested on days it had not seen. Source: EIA, Form 930.</Note>
    </div>
  );
}
