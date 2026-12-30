"use client";
// Chain 985 (session 33013), Map direction B: the plants not open yet, appearing in the year their owners say, with the states that get the most.
import { useMemo, useRef } from "react";
import { STATES } from "@/lib/regions";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { PlantMap } from "../_lib/plantmap";
import { n0, ym } from "../_lib/infra";
import type { Plants } from "../_lib/who";

export function Coming({ f, outline }: { f: Plants; outline: string }) {
  const box = useRef<HTMLDivElement>(null), next = useMemo(() => f.marks.filter((m) => m[3]), [f]), from = Number(f.vintage.slice(0, 4)), last = Math.max(...f.coming.map((c) => Number(c[1]))), run = useRun(box, last - from, 8400), y = from + run.at;
  const by = new Map<string, number>(); for (const [s, k, mw] of f.coming) if (Number(k) <= y) by.set(s, (by.get(s) ?? 0) + mw);
  const all = [...by.values()].reduce((a, b) => a + b, 0), top = [...by].sort((a, b) => b[1] - a[1]).slice(0, 6), max = Math.max(...Object.values(f.coming.reduce<Record<string, number>>((a, [s, , mw]) => ({ ...a, [s]: (a[s] ?? 0) + mw }), {})));
  const name = (s: string) => (STATES as Record<string, string>)[s] ?? s;
  return (
    <div ref={box}>
      <Say wide={48}>By the end of {y}, <span className="whitespace-nowrap tabular-nums text-accent">{n0(all)} MW</span> of new plants is due to open. {name(top[0][0])} gets the most.</Say>
      <div className="mt-5 grid items-center gap-x-12 gap-y-6 lg:grid-cols-[minmax(0,7fr)_minmax(0,4fr)]">
        <PlantMap marks={next} outline={outline} year={y} tech={-1} fresh={1} say={`Map of the US: ${n0(all)} MW of plants due to open by the end of ${y}`} />
        <ol className="m-0 list-none border-t border-ink p-0" aria-label={`The six states with the most due by the end of ${y}`}>
          {top.map(([s, mw]) => <li key={s} className="border-b border-rule py-2 text-sm"><span className="flex justify-between gap-3"><strong className="font-semibold">{name(s)}</strong><span className="font-mono tabular-nums">{n0(mw)}</span></span><span className="mt-1 block bg-ink" style={{ height: 10, width: `${(100 * mw) / max}%` }} /></li>)}
        </ol>
      </div>
      <Slide run={run} now={String(y)}>Due by the end of <strong>{y}</strong></Slide>
      <Note>{n0(f.tally[1].mw)} MW under construction and {n0(f.tally[2].mw)} MW planned, in the year the owner gives the EIA, as of {ym(f.vintage)}. Marks due in the year shown are in the accent. Owners move these dates, and some plans are dropped; plants not yet reported to the EIA are not here. MW is nameplate. Source: EIA-860M; table eia860m_planned_generators.</Note>
    </div>
  );
}
