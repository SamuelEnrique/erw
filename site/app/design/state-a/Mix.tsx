"use client";
// Chain 985 (session 33025), Every state direction A: one state's power by fuel, a column a year since 2001, the columns arriving one by one.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { FUELS, type States } from "../_lib/where";

export function Mix({ states }: { states: States }) {
  const [st, setSt] = useState("tx"), S = states[st], ys = Object.keys(S.years).sort(), N = ys.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = Math.min(N, run.at), v = S.years[ys[i]].slice(0, 7), first = S.years[ys[0]].slice(0, 7), a = first.indexOf(Math.max(...first)), b = v.indexOf(Math.max(...v)), name = st === "us" ? "the country" : S.name, up = (n: string) => n.toLowerCase();
  const order = [0, 1, 2, 3, 6, 4, 5], list = Object.entries(states).filter(([k]) => k !== "us").sort((p, q) => p[1].name.localeCompare(q[1].name)).map(([k, q]) => [k, q.name] as const);
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={58}>In {ys[i]}, <span className="whitespace-nowrap text-accent">{Math.round(v[b])} percent</span> of {name}&apos;s power came from {up(FUELS[b][0])}{i === 0 ? "" : a === b ? <>. In {ys[0]} it was {Math.round(first[b])}.</> : <>. In {ys[0]} the first was {up(FUELS[a][0])}, now {Math.round(v[a])} percent.</>}{i === 0 ? "." : ""}</Say></div>
      <div role="img" aria-label={`${S.name}, power by fuel, ${ys[0]} to ${ys[N]}. ${ys[N]}: ${FUELS.map((f, k) => `${f[0]} ${S.years[ys[N]][k]} percent`).join(", ")}`} className="mt-3 flex items-stretch" style={{ height: "clamp(230px, 27vw, 320px)", gap: 2, background: "#F7F3EA" }}>{ys.map((y, k) => <span key={y} className="flex min-w-0 flex-1 flex-col-reverse" style={{ opacity: k <= i ? 1 : 0 }}>{order.map((f) => <span key={f} className="block" style={{ flex: `0 0 ${Math.max(0, S.years[y][f])}%`, background: FUELS[f][1] }} />)}</span>)}</div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18 }}>{ys.map((y, k) => (Number(y) % 5 === 0 || k === 0 ? <span key={y} className="absolute" style={{ left: `${(100 * k) / (N + 1)}%`, display: k === 0 || k > 1 ? undefined : "none" }}>{y}</span> : null))}</div>
      <ul className="m-0 flex list-none flex-wrap gap-x-6 gap-y-1 p-0 text-sm">{order.map((f) => <li key={f} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: FUELS[f][1] }} />{FUELS[f][0]} <strong className="tabular-nums">{Math.max(0, v[f]).toFixed(v[f] < 9.95 ? 1 : 0)}%</strong></li>)}</ul>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Your state" value={st} onPick={(q) => { setSt(q); run.restart(); }} of={[["us", "The whole country"], ...list]} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={ys[i]}><strong>{ys[i]}</strong></Slide></div></div>
      <Note>Power made in the state, not power used there: some states send much of theirs away. Water is hydroelectric; panels on roofs are left out. Whole years only. Source: EIA, Electric Power Monthly; table state_generation_mix_monthly.</Note>
    </div>
  );
}
