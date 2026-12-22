"use client";
// Chain 985 (session 33039), Queues outside the grids direction A: twelve owners by name, each a bar of what waits, built up by the year it asked.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { WHO, g1, n0, type Outq } from "../_lib/more";

const YS = Array.from({ length: 11 }, (_, i) => String(2015 + i));
export function Twelve({ outq }: { outq: Outq }) {
  const N = YS.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), i = run.at, upTo = (y: Record<string, number>, k: number) => Object.entries(y).filter(([q]) => q <= YS[k]).reduce((s, [, v]) => s + v, 0), rows = outq.owners, max = rows[0][1], first = rows[0], all = rows.reduce((s, r) => s + upTo(r[4], i), 0), done = i === N;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{done ? <>{WHO[first[0]]}&apos;s line is the longest outside the seven grids: <span className="whitespace-nowrap tabular-nums text-accent">{g1(first[1])} GW</span> waiting to connect.</> : <>Of all that waits in these twelve lines, <span className="whitespace-nowrap tabular-nums text-accent">{g1(all)} GW</span> asked in {YS[i]} or before.</>}</Say></div>
      <div className="mt-3 border-t border-ink">{rows.map((r) => { const v = upTo(r[4], i); return (
        <div key={r[0]} className="grid grid-cols-[minmax(0,1fr)_64px] items-center gap-x-4 border-b border-rule py-1.5 sm:grid-cols-[290px_minmax(0,1fr)_64px_170px]"><span className="text-base leading-tight" style={{ fontWeight: r === first ? 700 : 400 }}>{WHO[r[0]] ?? r[0]} <span className="text-xs font-normal text-muted">{r[5].slice(0, 4).join(", ")}</span></span><span aria-hidden="true" className="order-last col-span-2 mt-1.5 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 20 }}><span className="block h-full" style={{ width: `${(100 * v) / max}%`, background: r === first ? "var(--color-accent)" : "var(--color-ink)", transition: run.calm ? undefined : "width 500ms ease" }} /></span><span className="text-right font-mono text-base tabular-nums">{g1(v)}</span><span className="hidden text-right text-sm tabular-nums text-muted sm:block">{n0((r[3].withdrawn ?? 0) / 1000)} GW gave up</span></div>); })}</div>
      <p className="m-0 mt-2 text-sm text-muted">GW still waiting, by the year of the request.</p>
      <Slide run={run} now={`Asked by ${YS[i]}`}>Asked by <strong>{YS[i]}</strong></Slide>
      <Note>Power plants and batteries that have asked to connect and are still being studied, at the end of 2025: the twelve longest of {outq.n} queues outside the seven grids. A request is a plan, not a plant, and one project can ask twice. The file gives initials; the names are written out here. Source: Lawrence Berkeley National Laboratory, Queued Up, 2026 edition.</Note>
    </div>
  );
}
