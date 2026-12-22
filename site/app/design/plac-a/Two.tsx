"use client";
// Chain 985 (session 33058), Batteries in every place direction A: two states back to back, a bar a year, what runs and then what is planned.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { STATE, nf, type Place } from "../_lib/rest";

const Y0 = 2017, YS = Array.from({ length: 13 }, (_, i) => Y0 + i), PER = 6, INK = "#2E2D29", RED = "#8C1515", at = (p: Place, y: number) => (y <= 2026 ? p.run[y - 2015] : p.plan[y - 2026]);
export function Two({ states }: { states: Record<string, Place> }) {
  const [a, setA] = useState("CA"), [b, setB] = useState("TX"), A = states[a], B = states[b], N = (YS.length + 4) * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9500), k = Math.min(YS.length - 1, Math.floor(run.at / PER)), y = YS[k], end = run.at >= YS.length * PER, max = Math.max(...YS.flatMap((q) => [at(A, q), at(B, q)]), 1);
  const list = Object.keys(states).sort((p, q) => STATE[p].localeCompare(STATE[q])).map((s) => [s, STATE[s]] as const), va = at(A, y), vb = at(B, y), first = YS.find((q) => at(B, q) > at(A, q)), more = va >= vb ? a : b, times = Math.max(va, vb) / Math.max(1, Math.min(va, vb));
  const pick = (f: (s: string) => void) => (s: string) => { f(s); run.restart(); };
  const bar = (p: Place, q: number, c: string, right: boolean) => { const v = at(p, q), solid = q <= 2026; return <span className={`flex items-center gap-x-2 ${right ? "" : "flex-row-reverse"}`}><span className="block h-[22px]" style={{ width: `${(v / max) * 74}%`, background: solid ? c : `repeating-linear-gradient(90deg, ${c} 0 3px, #FFFFFF 3px 7px)`, border: v && !solid ? `1px solid ${c}` : "none" }} /><span className="whitespace-nowrap text-xs tabular-nums sm:text-sm">{v < 1 ? (v > 0 ? "under 1" : "none") : nf(v)}</span></span>; };
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{end && a === "CA" && b === "TX" && first ? <>Texas {first <= 2026 ? "passed" : "would pass"} California in <span className="text-accent">{first}</span>. If every plan is built, it will have {nf(vb)} MW by the end of {y}.</> : <>By {y === 2026 ? "October 2026" : `the end of ${y}`}, {STATE[more]} {y > 2026 ? "would have" : "had"} <span className="text-accent">{nf(Math.max(va, vb))} MW</span>{Math.min(va, vb) >= 1 && times >= 1.1 ? <>, {times >= 10 ? nf(times) : times.toFixed(1)} times {STATE[more === a ? b : a]}&apos;s</> : null}.</>}</Say></div>
      <div className="mt-3 flex flex-wrap items-center justify-between gap-x-8 gap-y-2 border-t border-ink pt-4"><Choose label="Left" value={a} of={list} onPick={pick(setA)} /><Choose label="Right" value={b} of={list} onPick={pick(setB)} /></div>
      <div role="img" aria-label={`Battery power in ${STATE[a]} and ${STATE[b]}, ${Y0} to 2029`} className="mt-3 grid gap-y-[3px]">{YS.map((q, i) => <div key={q} className="grid items-center" style={{ gridTemplateColumns: "minmax(0,1fr) 56px minmax(0,1fr)", visibility: i <= k ? "visible" : "hidden" }}>{bar(A, q, INK, false)}<span className="text-center text-sm tabular-nums" style={{ fontWeight: i === k ? 700 : 400 }}>{q}</span>{bar(B, q, RED, true)}</div>)}</div>
      <p className="m-0 mt-3 flex flex-wrap gap-x-6 gap-y-1 text-sm" style={{ maxWidth: "none" }}><span><span aria-hidden="true" className="mr-2 inline-block h-3 w-6 align-middle" style={{ background: INK }} />running, MW</span><span><span aria-hidden="true" className="mr-2 inline-block h-3 w-6 border border-ink align-middle" style={{ background: `repeating-linear-gradient(90deg, ${INK} 0 3px, #FFFFFF 3px 7px)` }} />with every plan built</span></p>
      <Slide run={run} now={String(y)}><span className="inline-block w-[56px] tabular-nums">{y}</span></Slide>
      <Note>Batteries of 1 MW and more in total at the year&apos;s end; 2026 is to October. Units that have since shut are not in the earlier years. A plan is a plan: some will slip and some will not be built. EIA, Form 860M, October 2026.</Note>
    </div>
  );
}
