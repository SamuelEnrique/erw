"use client";
// Chain 985 (session 33048), Data faults direction B: each dated fault is a bar from its first day to its last; a hand passes over the years and the page says what was wrong then.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { Fault } from "../_lib/learn";
import { answer, area, who } from "../_lib/faults";

const Y0 = 2018, Y1 = 2027, at = (d: string) => { const [y, m, q] = d.split("-").map(Number); return y + (m - 1) / 12 + (q - 1) / 365; };
export function When({ faults }: { faults: Fault[] }) {
  const D = faults.filter((f) => f[3]).sort((a, b) => (a[3] < b[3] ? 1 : -1)), none = faults.length - D.length, N = 35, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9000), t = Y0 + 0.25 * run.at + 0.125, y = Math.floor(t), end = (f: Fault) => (f[4] ? at(f[4]) + 1 / 365 : Y1), hit = (f: Fault) => at(f[3]) < Y0 + 0.25 * (run.at + 1) && end(f) > Y0 + 0.25 * run.at, on = D.filter(hit), pos = (v: number) => (100 * (v - Y0)) / (Y1 - Y0), q = ["January to March", "April to June", "July to September", "October to December"][run.at % 4], ca = on.filter((f) => area(f) === "California").length;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>A figure from {q} {y}? <span className="whitespace-nowrap tabular-nums text-accent">{on.length === 0 ? "No dated fault" : on.length === 1 ? "One fault" : `${on.length} faults`}</span> {on.length === 0 ? "covers it." : <>{on.length === 1 ? "covers" : "cover"} those months{ca > 0 && on.length > 1 ? <>, {ca === on.length ? "all" : ca} in California&apos;s data</> : null}.</>}</Say></div>
      <div className="relative mt-3 border-t border-ink pt-1"><span aria-hidden="true" className="absolute bottom-0 top-0 hidden sm:block" style={{ left: 0, right: 0, paddingLeft: 420 }}><span className="relative block h-full"><span className="absolute inset-y-0 block" style={{ left: `${pos(Y0 + 0.25 * run.at)}%`, width: `${25 / (Y1 - Y0)}%`, background: "#F3DAD6" }} /></span></span>
        <ol className="relative m-0 list-none p-0">{D.map((f) => { const h = hit(f), a = at(f[3]), z = end(f); return <li key={f[0]} aria-label={`${f[1]}. ${f[3]} to ${f[4] || "today"}.`} className="grid grid-cols-1 items-center py-1 sm:grid-cols-[400px_minmax(0,1fr)] sm:gap-x-5" style={{ minHeight: 25 }}><span className="text-xs leading-tight" style={{ fontWeight: h ? 700 : 400, color: h ? undefined : "var(--color-muted)" }}>{f[1]}</span><span aria-hidden="true" className="relative mt-1 block sm:mt-0" style={{ height: 10, background: "linear-gradient(#E8E0D0, #E8E0D0) center / 100% 1px no-repeat" }}><span className="absolute inset-y-0 block" style={{ left: `${pos(a)}%`, width: `max(5px, ${pos(z) - pos(a)}%)`, background: h ? (answer(f) === "care" ? "var(--color-accent)" : "var(--color-ink)") : "#CFC6B4" }} /></span></li>; })}</ol></div>
      <div aria-hidden="true" className="relative mt-1 text-xs sm:ml-[420px]" style={{ height: 18 }}>{[2018, 2020, 2022, 2024, 2026].map((v) => <span key={v} className="absolute" style={{ left: `${pos(v)}%` }}>{v}</span>)}</div>
      <p className="m-0 mt-1 flex flex-wrap gap-x-7 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 18, height: 10 }} />kept out of ERW&apos;s figures</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 18, height: 10 }} />stands as published: read the note</span></p>
      <Slide run={run} now={`${q} ${y}`}><strong className="inline-block w-[216px]">{q} {y}</strong></Slide>
      <Note>A bar runs from the first day a fault was seen to the last, so a bar of years can stand for a few bad hours; the full log gives them. A bar that reaches the edge has no last day. {none} more faults have no dates and are not drawn. The publishers here are {[...new Set(D.map(who))].join(", ")}. Source: ERW&apos;s register of data faults.</Note>
    </div>
  );
}
