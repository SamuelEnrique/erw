"use client";
// Chain 985 (session 33044), Research card direction B: a hundred squares stand for a year's hours; the red ones sold below a gas plant's fuel cost.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import type { Gas } from "../_lib/learn";

const NAME: Record<string, string> = { ERCOT: "Texas", CAISO: "Southern California", SPP: "The southern Plains" };
export function Hundred({ gas }: { gas: Gas }) {
  const [g, setG] = useState("SPP"), V = gas.of[g]["7"], ys = gas.years.map((y, k) => [y, V[k]] as const).filter((q): q is readonly [string, number] => q[1] !== null), N = ys.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, Math.max(1, N), 7600), i = Math.min(N, run.at), v = Math.round(ys[i][1]), was = i > 0 ? Math.round(ys[i - 1][1]) : v, low = g === "SPP" ? "on the southern Plains" : `in ${NAME[g]}`;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>In {ys[i][0]}{ys[i][0] === "2026" ? " so far" : ""}, <span className="whitespace-nowrap tabular-nums text-accent">{v} of every 100</span> hours {low} were too cheap for a good gas plant to pay for its fuel.</Say></div>
      <div className="mt-3 grid gap-x-12 gap-y-4 border-t border-ink pt-4 sm:grid-cols-[minmax(0,420px)_minmax(0,1fr)]">
        <div role="img" aria-label={`${v} of 100 squares red`} className="grid" style={{ gridTemplateColumns: "repeat(10, minmax(0, 1fr))", gap: 4, width: "min(100%, 400px)" }}>{Array.from({ length: 100 }, (_, k) => <span key={k} className="block" style={{ aspectRatio: "1 / 1", background: k < v ? "var(--color-accent)" : "#EDE6D8", outline: k >= Math.min(v, was) && k < Math.max(v, was) ? "2px solid var(--color-ink)" : undefined, outlineOffset: -2, transition: run.calm ? undefined : `background 300ms ${(k % 10) * 25}ms` }} />)}</div>
        <div><ol className="m-0 list-none p-0">{ys.map(([y, q], k) => <li key={y} className="grid grid-cols-[52px_minmax(0,1fr)_40px] items-center gap-x-3 border-b border-rule py-1.5 text-base" style={{ color: k <= i ? undefined : "var(--color-muted)", fontWeight: k === i ? 700 : 400 }}><span>{y}</span><span aria-hidden="true" className="block" style={{ height: 14 }}><span className="block h-full" style={{ width: k <= i ? `${q}%` : 0, background: k === i ? "var(--color-accent)" : "var(--color-ink)" }} /></span><span className="text-right font-mono tabular-nums">{Math.round(q)}</span></li>)}</ol>
          {i > 0 && v !== was && <p className="m-0 mt-3 text-base">{Math.abs(v - was)} {v > was ? "more" : "fewer"} than in {ys[i - 1][0]}, outlined.</p>}</div></div>
      <div className="mt-2 flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Where" value={g} onPick={(q) => { setG(q); run.restart(); }} of={Object.entries(NAME)} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={ys[i][0]}><strong>{ys[i][0]}</strong></Slide></div></div>
      <Note>An hour counts when its real-time price is under the fuel of a plant that burns 7 MMBtu of gas for each MWh, at the month&apos;s mean price of Henry Hub, the national benchmark. Local gas can be much cheaper, so gas may still have set some of these prices. 2026 runs to mid December. Computed {gas.computed} from ERCOT, CAISO and SPP prices and EIA&apos;s gas price.</Note>
    </div>
  );
}
