"use client";
// Chain 985 (session 33037), Storage direction B: the states as squares that fill with batteries, year by year; a tap reads one state.
import { useRef, useState } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { Tiles } from "../_lib/tiles";
import { g1, n0, type Store } from "../_lib/more";

const STEP = [1, 100, 500, 1000, 5000, 15000], COLOR = ["#F3EEE3", "#EAD5CE", "#D9A9A2", "#CF938C", "#A84A46", "#8C1515", "#4F0A0A"];
export function Spread({ store }: { store: Store }) {
  const [s, setS] = useState(""), Y = store.years, N = Y.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), i = run.at, mw = (q: string) => store.states[q.toUpperCase()]?.[i] ?? 0, us = store.us[i], b = (v: number) => STEP.filter((q) => v >= q).length, top = [...Object.keys(store.states)].sort((x, y) => store.states[y][i] - store.states[x][i]), two = store.states[top[0]][i] + store.states[top[1]][i], when = i === N ? "In October 2026" : `At the end of ${Y[i]}`, name = (q: string) => store.names[q.toLowerCase()] ?? q.toUpperCase();
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{s ? <>{when}, {name(s)} had <span className="whitespace-nowrap tabular-nums text-accent">{n0(mw(s))} MW</span> of batteries, {mw(s) > 0 && (100 * mw(s)) / us < 1 ? "less than 1" : Math.round((100 * mw(s)) / us)} percent of the country&apos;s.</> : <>{when}, {name(top[0])} and {name(top[1])} had <span className="whitespace-nowrap tabular-nums text-accent">{Math.round((100 * two) / us)} percent</span> of the country&apos;s {g1(us)} GW of batteries.</>}</Say></div>
      <div className="mt-3 flex flex-wrap items-start gap-x-10 gap-y-4"><div className="min-w-0 flex-1" style={{ flexBasis: 320 }}><Tiles label="Batteries by state" on={s} pick={(q) => setS(q === s ? "" : q)} fill={(q) => COLOR[b(mw(q))]} ink={(q) => (b(mw(q)) >= 4 ? "#FFFFFF" : "var(--color-ink)")} sub={(q) => (mw(q) >= 1 ? n0(mw(q)) : "")} none="No state picked" say={(q) => `${name(q)}: ${n0(mw(q))} MW`} /></div>
        <ol className="m-0 list-none p-0 text-sm" style={{ width: 250 }}>{top.slice(0, 6).map((q) => <li key={q} className="grid grid-cols-[minmax(0,1fr)_70px] border-b border-rule py-1.5"><span>{name(q)}</span><span className="text-right font-mono tabular-nums">{n0(store.states[q][i])}</span></li>)}<li className="pt-1.5 text-xs text-muted">MW, the six with the most</li></ol></div>
      <p className="m-0 mt-2 flex flex-wrap items-center gap-x-4 gap-y-1 text-xs">{["none", "under 100 MW", "100", "500", "1,000", "5,000", "15,000 and more"].map((w, q) => <span key={w} className="flex items-center gap-1.5"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: COLOR[q], border: "1px solid #CFC5B4" }} />{w}</span>)}</p>
      <Slide run={run} now={i === N ? "October 2026" : Y[i]}><strong className="inline-block w-[104px]">{i === N ? "October 2026" : Y[i]}</strong></Slide>
      <Note>Nameplate power of every battery of 1 MW or more that EIA lists as running in October 2026, by state and by the year it began; a battery since retired is not counted. Tap a state to read it. Source: EIA, Form 860M, October 2026.</Note>
    </div>
  );
}
