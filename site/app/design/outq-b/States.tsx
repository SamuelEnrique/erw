"use client";
// Chain 985 (session 33039), Queues outside the grids direction B: the states with people outside the seven grids, lit one after another from the least to the
// most power waiting; a tap reads one.
import { useRef, useState } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { Tiles } from "../_lib/tiles";
import { g1, n0, type Outq } from "../_lib/more";

const STEP = [0, 5000, 10000, 20000, 40000, 80000], COLOR = ["#EAD5CE", "#D9A9A2", "#CF938C", "#A84A46", "#8C1515", "#4F0A0A"];
export function States({ outq }: { outq: Outq }) {
  const [tap, setTap] = useState(""), S = outq.states, order = Object.keys(S).sort((a, b) => S[a][1] - S[b][1]), N = order.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = run.at, s = tap || order[i], v = S[s], b = (mw: number) => STEP.filter((q) => mw >= q).length - 1, key = (q: string) => q.toUpperCase(), lit = (q: string) => S[key(q)] && order.indexOf(key(q)) <= i;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>In {v[0]}, <span className="whitespace-nowrap tabular-nums text-accent">{g1(v[1])} GW</span> {v[1] === 0 ? "is" : "are"} waiting to connect{s === order[N] ? ", more than anywhere else outside the seven grids" : ""}: {n0(v[2])} requests in {v[5]} {v[5] === 1 ? "queue" : "queues"}.</Say></div>
      <div className="mt-3 flex flex-wrap items-start gap-x-10 gap-y-4"><div className="min-w-0 flex-1" style={{ flexBasis: 320 }}><Tiles label="Power waiting, by state" on={s.toLowerCase()} pick={(q) => S[key(q)] && setTap(tap === key(q) ? "" : key(q))} fill={(q) => (lit(q) ? COLOR[b(S[key(q)][1])] : S[key(q)] ? "#F3EEE3" : "#FFFFFF")} ink={(q) => (lit(q) && b(S[key(q)][1]) >= 3 ? "#FFFFFF" : S[key(q)] ? "var(--color-ink)" : "#6B665C")} sub={(q) => (lit(q) ? (S[key(q)][1] < 50 ? "<0.1" : g1(S[key(q)][1])) : "")} none="No state picked" say={(q) => (S[key(q)] ? `${S[key(q)][0]}: ${g1(S[key(q)][1])} GW waiting` : `${q.toUpperCase()}: within the seven grids, not counted here`)} /></div>
        <ol className="m-0 list-none p-0 text-sm" style={{ width: 250 }}>{[...order].reverse().slice(0, 7).map((q) => <li key={q} className="grid grid-cols-[minmax(0,1fr)_60px] border-b border-rule py-1.5" style={{ fontWeight: q === s ? 700 : 400 }}><span>{S[q][0]}</span><span className="text-right font-mono tabular-nums">{g1(S[q][1])}</span></li>)}<li className="pt-1.5 text-xs text-muted">GW, the seven with the most</li></ol></div>
      <Slide run={run} now={v[0]}><strong className="inline-block w-[130px]">{v[0]}</strong></Slide>
      <Note>Power plants and batteries that have asked to connect and are still being studied, at the end of 2025, in the queues outside the seven grids. A state shown white has nearly all its people inside a grid; a state can be part in and part out, and only the part outside is counted. A request is a plan, not a plant. Source: Lawrence Berkeley National Laboratory, Queued Up, 2026 edition.</Note>
    </div>
  );
}
