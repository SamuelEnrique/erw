"use client";
// Chain 985 (session 33046), One company direction A: the megawatts a company runs today, a column for each year a unit began; the pile grows and the middle is marked.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { CO, type Fleet } from "../_lib/learn";

export function Age({ fleet }: { fleet: Fleet }) {
  const [id, setId] = useState("eia-6452"), C = fleet[id], name = CO[C.name] ?? C.name, y0 = 1950, y1 = 2026, ys = Array.from({ length: y1 - y0 + 1 }, (_, i) => y0 + i), at = (y: number) => (y === y0 ? Object.entries(C.years).filter(([q]) => Number(q) <= y0).reduce((s, [, v]) => s + v, 0) : C.years[y] ?? 0), N = ys.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9000), i = run.at, sum = (k: number) => ys.slice(0, k + 1).reduce((s, y) => s + at(y), 0), all = sum(N), mid = ys.find((_, k) => sum(k) >= all / 2)!, max = Math.max(...ys.map(at)), first = Math.min(...Object.keys(C.years).map(Number)), gw = (v: number) => (v / 1000).toFixed(1), done = i === N;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{done ? <>Half of what {name} runs began in <span className="text-accent">{mid} or later</span>. The oldest unit still at work is from {first}.</> : <>Of the {gw(all)} GW {name} runs today, <span className="whitespace-nowrap tabular-nums text-accent">{gw(sum(i))} GW</span> was there by {ys[i]}.</>}</Say></div>
      <div role="img" aria-label={`${name}, megawatts by the year they began: ${ys.filter((y) => at(y) > 0).map((y) => `${y} ${Math.round(at(y))}`).join(", ")}`} className="relative mt-3 flex items-end border-b border-ink" style={{ height: "clamp(210px, 24vw, 280px)", gap: 2 }}>{ys.map((y, k) => <span key={y} className="block min-w-0 flex-1" style={{ height: `${(100 * at(y)) / max}%`, minHeight: at(y) > 0 ? 2 : 0, opacity: k <= i ? 1 : 0.1, background: y >= mid ? "var(--color-accent)" : "var(--color-ink)", transition: run.calm ? undefined : "opacity 200ms" }} />)}</div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18 }}>{[1950, 1975, 2000, 2026].map((y) => <span key={y} className="absolute" style={{ left: `${(100 * (y - y0)) / N}%`, transform: y === y0 ? undefined : y === y1 ? "translateX(-100%)" : "translateX(-50%)" }}>{y === y0 ? "1950 or before" : y}</span>)}</div>
      <dl className="m-0 mt-2 flex flex-wrap gap-x-10 gap-y-2 text-sm">{([["Runs today", `${gw(C.mw)} GW`], ["Plants", String(C.plants)], ["Planned", C.planned ? `${gw(C.planned)} GW` : "none listed"], ["Works in", C.states.slice(0, 4).join(", ") + (C.states.length > 4 ? ` and ${C.states.length - 4} more` : "")], ...(C.parent && !C.name.startsWith(C.parent.slice(0, 8)) ? [["Owned by", C.parent] as const] : [])] as [string, string][]).map(([a, b]) => <div key={a}><dt>{a}</dt><dd className="m-0 text-lg font-semibold">{b}</dd></div>)}</dl>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Company" value={id} onPick={(q) => { setId(q); run.restart(); }} of={Object.entries(fleet).map(([k, v]) => [k, CO[v.name] ?? v.name] as const)} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={String(ys[i])}><strong>{ys[i]}</strong></Slide></div></div>
      <Note>The generating units that EIA lists today under the company&apos;s own name, by the year each began, in full size even where another company owns a share. Red: the newer half. Plants held in other companies of the same group are not here, so this is one company and not its whole family. Source: EIA, Forms 860 and 860M.</Note>
    </div>
  );
}
