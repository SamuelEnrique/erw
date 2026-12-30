"use client";
// Chain 985 (session 33046), One company direction B: the ten largest fleets, each a bar of its fuels; they come in one at a time, from the tenth to the first.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { BURN, CO, type Fleet } from "../_lib/learn";

export function Ten({ fleet }: { fleet: Fleet }) {
  const rows = Object.entries(fleet).sort((a, b) => b[1].mw - a[1].mw), N = rows.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), at = N - run.at, C = rows[at][1], max = rows[0][1].mw, first = [...BURN].sort((a, b) => (C.fuel[b[0]] ?? 0) - (C.fuel[a[0]] ?? 0)), pc = (k: string) => Math.round((100 * (C.fuel[k] ?? 0)) / C.mw), gw = (v: number) => (v / 1000).toFixed(1), name = CO[C.name] ?? C.name;
  const say = (k: string) => (k === "hydro" ? "water" : BURN.find((b) => b[0] === k)![1].toLowerCase());
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{name} runs {gw(C.mw)} GW: <span className="whitespace-nowrap tabular-nums text-accent">{pc(first[0][0])} percent {say(first[0][0])}</span>{pc(first[1][0]) > 0 ? <>, then {say(first[1][0])} at {pc(first[1][0])}.</> : "."}</Say></div>
      <div className="mt-3 border-t border-ink">{rows.map(([id, c], k) => { const on = k >= at; return (
        <div key={id} role="group" aria-label={`${CO[c.name] ?? c.name}, ${gw(c.mw)} GW: ${BURN.filter((b) => (c.fuel[b[0]] ?? 0) / c.mw >= 0.01).map((b) => `${b[1]} ${Math.round((100 * c.fuel[b[0]]) / c.mw)} percent`).join(", ")}`} className="grid grid-cols-[minmax(0,1fr)_52px] items-center gap-x-4 border-b border-rule py-1.5 sm:grid-cols-[250px_minmax(0,1fr)_52px]" style={{ color: on ? undefined : "var(--color-muted)" }}><span className="text-base leading-tight" style={{ fontWeight: k === at ? 700 : 400 }}>{CO[c.name] ?? c.name}</span><span aria-hidden="true" className="order-last col-span-2 mt-1.5 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 24 }}><span className="flex h-full" style={{ width: on ? `${(100 * c.mw) / max}%` : 0, transition: run.calm ? undefined : "width 600ms ease" }}>{BURN.filter((b) => c.fuel[b[0]]).map((b) => <span key={b[0]} className="block h-full" style={{ flex: `${c.fuel[b[0]]} 0 0`, background: b[2] }} />)}</span></span><span className="text-right font-mono text-base tabular-nums">{gw(c.mw)}</span></div>); })}</div>
      <ul className="m-0 mt-2 flex list-none flex-wrap gap-x-5 gap-y-1 p-0 text-sm">{BURN.map((b) => <li key={b[0]} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: b[2] }} />{b[1]}</li>)}<li className="text-muted">GW</li></ul>
      <Slide run={run} now={name}><span className="inline-block w-[230px]"><strong>{name}</strong></span></Slide>
      <Note>The generating units that EIA lists today under each company&apos;s own name, in full size even where another company owns a share. A group with many companies, such as Duke Energy or Southern Company, appears once for each of them. Source: EIA, Forms 860 and 860M.</Note>
    </div>
  );
}
