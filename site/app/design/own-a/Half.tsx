"use client";
// Chain 985 (session 33038), Storage owners direction A: the owners in line, the largest first, each adding its share; the line marks where half is reached.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { g1, n0, type Own } from "../_lib/more";

export function Half({ own }: { own: Own }) {
  const U = own.us, half = U.run.findIndex((v) => v >= 50) + 1, STOPS = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, half, 80, 100, 130, 160, 200, 250, 300, 400, 500, U.n].sort((a, b) => a - b), N = STOPS.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8800), k = STOPS[run.at], share = U.run[k - 1], x = (q: number) => (1000 * q) / U.n, pts = [`0,300`, ...U.run.map((v, q) => `${x(q + 1).toFixed(1)},${(300 - 3 * v).toFixed(1)}`)], lit = pts.slice(0, k + 1);
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{k === 1 ? <>The largest owner, {U.top[0][0]}, has <span className="whitespace-nowrap tabular-nums text-accent">{share.toFixed(1)} percent</span> of the country&apos;s batteries.</> : k === U.n ? <>All {n0(U.n)} owners have {g1(U.mw)} GW. The first <span className="text-accent">{half}</span> have half of it.</> : <>The {k} largest owners have <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(share)} percent</span> of the country&apos;s batteries.</>}</Say></div>
      <div className="mt-3 flex flex-wrap items-start gap-x-10 gap-y-4"><div className="min-w-0 flex-1" style={{ flexBasis: 330 }}>
        <div className="flex gap-2"><div aria-hidden="true" className="relative text-right text-xs tabular-nums text-muted" style={{ flex: "0 0 34px" }}>{[0, 50, 100].map((q) => <span key={q} className="absolute right-0" style={{ top: `${100 - q}%`, transform: "translateY(-60%)" }}>{q}%</span>)}</div>
          <div className="relative min-w-0 flex-1" style={{ height: "clamp(210px, 24vw, 280px)" }}><svg viewBox="0 0 1000 300" preserveAspectRatio="none" role="img" aria-label={`Share of the batteries held by the largest owners: 10 have ${Math.round(U.run[9])} percent, ${half} have half, ${U.n} have all`} className="absolute inset-0 h-full w-full"><line x1="0" x2="1000" y1="150" y2="150" stroke="#CFC5B4" strokeDasharray="4 4" vectorEffect="non-scaling-stroke" /><path d={`M${lit.join("L")}L${x(k)},300Z`} fill="var(--color-accent)" /><path d={`M${pts.join("L")}`} fill="none" stroke="#CFC5B4" strokeWidth={2} vectorEffect="non-scaling-stroke" /><line x1="0" x2="1000" y1="299.5" y2="299.5" stroke="var(--color-ink)" vectorEffect="non-scaling-stroke" /></svg>{k >= half && <span aria-hidden="true" className="absolute text-sm" style={{ left: `calc(${x(half) / 10}% + 10px)`, top: "52%", background: "#FFFFFF", padding: "0 4px" }}>half, at {half} owners</span>}</div></div>
        <div aria-hidden="true" className="mt-1 flex justify-between text-xs" style={{ marginLeft: 42 }}><span>the largest owner</span><span>all {U.n}</span></div></div>
        <ol className="m-0 list-none p-0 text-sm" style={{ width: 290 }}>{U.top.slice(0, 8).map(([n, mw], q) => <li key={n} className="grid grid-cols-[minmax(0,1fr)_60px] border-b border-rule py-1.5" style={{ color: q < k ? undefined : "var(--color-muted)" }}><span className="truncate">{n}</span><span className="text-right font-mono tabular-nums">{n0(mw)}</span></li>)}<li className="pt-1.5 text-xs text-muted">MW, the eight largest</li></ol></div>
      <Slide run={run} now={`${k} owners`}><span className="inline-block w-[92px]"><strong className="tabular-nums">{k}</strong> {k === 1 ? "owner" : "owners"}</span></Slide>
      <Note>The owners are the names on EIA&apos;s form. A company that puts each project in a company of its own appears many times, so the true count of owners is lower and their shares larger. Where a battery has several owners, each has its part. Batteries running in September 2026. Source: EIA, Form 860M.</Note>
    </div>
  );
}
