"use client";
// Chain 985 (session 33036), Map of queues direction B: one queue, a column an entry year as tall as its requests, parted into run, wait and gave up.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { QUEUE, lower, type Built } from "../_lib/next";

export function Years({ built }: { built: Built }) {
  const [q, setQ] = useState("ercot"), ys = Array.from({ length: 21 }, (_, i) => String(2005 + i)), N = 20, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8800), i = run.at, at = (y: string) => built[q][y] ?? [0, 0, 0], max = Math.max(...ys.map((y) => at(y)[0])), v = at(ys[i]), sum = ys.slice(0, i + 1).reduce((s, y) => [s[0] + at(y)[0], s[1] + at(y)[1], s[2] + at(y)[2]], [0, 0, 0]), n = (k: number) => k.toLocaleString("en-US"), done = i === N, name = q === "us" ? "the whole country" : lower(QUEUE[q]);
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{done ? <>Since 2005, {n(sum[0])} projects have asked to connect in {name}. <span className="whitespace-nowrap tabular-nums text-accent">{n(sum[1])} run</span>, {n(sum[2])} gave up and {n(sum[0] - sum[1] - sum[2])} wait.</> : <>In {ys[i]}, {n(v[0])} projects asked to connect in {name}. <span className="whitespace-nowrap tabular-nums text-accent">{n(v[1])} {v[1] === 1 ? "runs" : "run"}</span> today and {n(v[2])} gave up.</>}</Say></div>
      <div role="img" aria-label={`Requests by year: ${ys.map((y) => `${y} ${at(y)[0]}, ${at(y)[1]} running`).join("; ")}`} className="mt-3 flex items-end border-b border-ink" style={{ height: "clamp(230px, 26vw, 300px)", gap: 4 }}>{ys.map((y, k) => { const [a, b, c] = at(y); return <span key={y} className="flex min-w-0 flex-1 flex-col-reverse" style={{ height: `${(100 * a) / max}%`, opacity: k <= i ? 1 : 0.12, transition: run.calm ? undefined : "opacity 200ms" }}>{([[b, "var(--color-accent)"], [a - b - c, "#A39C8D"], [c, "#E8E0D0"]] as const).map(([w, col]) => <span key={col} className="block" style={{ flex: `${w} 0 0`, background: col }} />)}</span>; })}</div>
      <div aria-hidden="true" className="mt-1 flex text-xs" style={{ gap: 4 }}>{ys.map((y, k) => <span key={y} className="min-w-0 flex-1 text-center" style={{ fontWeight: k === i ? 700 : 400, visibility: Number(y) % 5 === 0 || k === i ? undefined : "hidden" }}>{k === i || Number(y) % 5 === 0 ? <><span className="hidden sm:inline">{y}</span><span className="sm:hidden">{y.slice(2)}</span></> : ""}</span>)}</div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-6 text-sm">{[["runs today", "var(--color-accent)"], ["still waiting", "#A39C8D"], ["gave up", "#E8E0D0"]].map(([w, c]) => <span key={w} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: c, border: "1px solid #CFC5B4" }} />{w}</span>)}</p>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Queue" value={q} onPick={(k) => { setQ(k); run.restart(); }} of={[...Object.entries(QUEUE), ["us", "The whole country"]]} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={done ? "All years" : ys[i]}><strong>{done ? "2005 to 2025" : ys[i]}</strong></Slide></div></div>
      <Note>Requests to connect a power plant or a battery, by the year they asked, as they stood at the end of 2025. A queue can close its door for a while, and a year then looks small. Requests with no date are left out. Suspended requests count as waiting. Source: Lawrence Berkeley National Laboratory, Queued Up, 2026 edition; table interconnection_queue_summary.</Note>
    </div>
  );
}
