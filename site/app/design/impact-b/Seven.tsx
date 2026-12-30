"use client";
// Chain 985 (session 33024), Local impact direction B: seven plants of one size, their years of work adding up from the building through 30 years of running.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { PLACES, TECH, type Jobs } from "../_lib/money";

const n0 = (v: number) => Math.round(v).toLocaleString("en-US"), add = (v: number[]) => v.reduce((s, q) => s + q, 0), MW = 100, YEARS = 30;
export function Seven({ jobs }: { jobs: Jobs }) {
  const [st, setSt] = useState("tx"), box = useRef<HTMLDivElement>(null), run = useRun(box, YEARS, 8800), y = run.at, yy = run.calm || run.ended ? y : run.x, where = PLACES.find((p) => p[0] === st)![1].replace(/^The /, "the ");
  const rows = Object.keys(TECH).filter((t) => jobs[t]?.[st]).map((t) => ({ t, b: (MW / 100) * add(jobs[t][st].slice(0, 3)), o: (MW / 100) * add(jobs[t][st].slice(3)) })), tot = (r: { b: number; o: number }, k: number) => r.b + r.o * k, order = [...rows].sort((a, b) => tot(b, y) - tot(a, y)), max = Math.max(...rows.map((r) => tot(r, YEARS))), first = order[0], H = 52, low = order[order.length - 1];
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={58}>{y === 0 ? <>To build 100 MW in {where}, <span className="text-accent">{TECH[first.t].toLowerCase()}</span> takes the most work: {n0(first.b)} years of it.</> : <>After {y} {y === 1 ? "year" : "years"} of running, <span className="text-accent">{TECH[first.t].toLowerCase()}</span> has given {n0(tot(first, y))} years of work; {TECH[low.t].toLowerCase()}, {n0(tot(low, y))}.</>}</Say></div>
      <ul className="relative m-0 mt-4 list-none border-t border-ink p-0" style={{ height: rows.length * H }}>{rows.map((r) => { const k = order.indexOf(r); return (
        <li key={r.t} aria-label={`${TECH[r.t]}: ${n0(tot(r, y))} years of work`} className="absolute inset-x-0 top-0 grid grid-cols-[104px_minmax(0,1fr)_56px] items-center gap-x-3 border-b border-rule sm:grid-cols-[170px_minmax(0,1fr)_80px]" style={{ height: H, transform: `translateY(${k * H}px)`, transition: run.calm ? undefined : "transform 420ms ease" }}><span className="text-base leading-tight" style={{ fontWeight: r === first ? 700 : 400 }}>{TECH[r.t]}</span><span aria-hidden="true" className="flex" style={{ height: 22 }}><span className="block bg-ink" style={{ width: `${(100 * r.b) / max}%` }} /><span className="block bg-accent" style={{ width: `${(100 * r.o * yy) / max}%` }} /></span><span className="text-right font-mono text-base tabular-nums">{n0(tot(r, y))}</span></li>); })}</ul>
      <p className="m-0 mt-3 flex flex-wrap gap-x-6 gap-y-1 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 12, height: 12 }} />Building it</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 12, height: 12 }} />Running it</span></p>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={y === 0 ? "Built" : `${y} years`}><strong>{y === 0 ? "The day it opens" : `${y} ${y === 1 ? "year" : "years"} on`}</strong></Slide></div><Choose label="Where" value={st} onPick={(v) => { setSt(v); run.restart(); }} of={PLACES} /></div>
      <Note>Years of work for a plant of 100 MW: one person for one year. On the site, at suppliers, and where wages are spent, together. A MW of wind or solar makes less power over a year than a MW of the others, so this compares plants, not power. The models are the National Laboratory of the Rockies&apos; JEDI, the building scaled to what such a plant costs in the state today; more work also means a dearer plant. No model of a battery is published. Sources: NLR, JEDI; EIA, capital costs for AEO2025; table nlr_jedi_multipliers.</Note>
    </div>
  );
}
