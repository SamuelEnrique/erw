"use client";
// Chain 985 (session 33026), Consumption direction B: a square a state, darker the more its businesses' power has grown since 2019.
import { useRef, useState } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { Tiles } from "../_lib/tiles";
import { FULL, TILE, type Sales, type States } from "../_lib/where";
import where from "@/data/design985/where.json";

const NAMES = where.states as unknown as States, STEP: [number, string, string][] = [[40, "var(--color-accent)", "40 or more"], [20, "#B5534F", "20 to 40"], [10, "#D39A90", "10 to 20"], [0, "#EBD6CF", "0 to 10"], [-999, "#C9C2B2", "fell"]];
export function Growth({ sales }: { sales: Sales }) {
  const ms = Object.keys(sales.us).filter((m) => m >= "2019-12").sort(), N = ms.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), m = ms[run.at], [on, setOn] = useState("va"), all = Object.keys(TILE).filter((s) => s !== "dc");
  const g = (s: string) => { const a = sales[s][ms[0]]?.[1], b = sales[s][m]?.[1]; return a && b ? 100 * (b / a - 1) : null; }, st = (v: number | null) => (v === null ? null : STEP.find(([q]) => v >= q)!), held = all.filter((s) => g(s) !== null), rank = [...held].sort((a, b) => g(b)! - g(a)!), beside = rank[0] === "va" ? rank[1] : "va", pct = (v: number) => (Math.round(v) === 0 ? "0%" : `${v > 0 ? "+" : ""}${Math.round(v)}%`), when = m.endsWith("12") ? m.slice(0, 4) : `the year to ${FULL[Number(m.slice(5)) - 1]} ${m.slice(0, 4)}`;
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={58}>{run.at === 0 ? <>What businesses in each state bought in 2019, set to zero.</> : <>By {when}, businesses in {NAMES[rank[0]].name} bought <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(g(rank[0])!)} percent more</span> power than in 2019; in {NAMES[beside].name}, {Math.round(Math.abs(g(beside)!))} percent {g(beside)! < 0 ? "less" : "more"}.</>}</Say></div>
      <div className="mt-3 grid items-start gap-x-14 gap-y-6 border-t border-ink pt-5 lg:grid-cols-[minmax(0,700px)_minmax(0,1fr)]">
        <Tiles label={`Businesses' power against 2019, ${when}`} fill={(s) => (run.at === 0 ? "#EFE9DD" : st(g(s))?.[1] ?? "#FFFFFF")} ink={(s) => { const v = g(s); return run.at > 0 && v !== null && v >= 20 ? "#FFFFFF" : "#1A1917"; }} sub={(s) => (g(s) === null ? "n/a" : pct(g(s)!))} say={(s) => `${NAMES[s].name}: ${g(s) === null ? "not held" : pct(g(s)!)}`} on={on} pick={setOn} />
        <div><p className="m-0 mb-1 text-sm font-semibold">Percent, against 2019</p><ul className="m-0 list-none p-0">{STEP.map(([, c, w]) => <li key={w} className="flex items-center gap-3 py-1 text-base"><span aria-hidden="true" className="block" style={{ width: 14, height: 14, background: c }} />{w}</li>)}</ul>
          <p className="m-0 mt-4 border-t border-rule pt-3 text-base"><strong>{NAMES[on].name}</strong>: {g(on) === null ? "not held for every month." : <>{pct(g(on)!)}, now {sales[on][m][1]!.toFixed(1)} TWh a year.</>}</p></div>
      </div>
      <Slide run={run} now={when}><strong>{m.endsWith("12") ? m.slice(0, 4) : `To ${FULL[Number(m.slice(5)) - 1]} ${m.slice(0, 4)}`}</strong></Slide>
      <Note>Power sold to commercial customers over twelve months, against 2019: offices, shops, schools and most datacenters. A state can also move because its utilities counted a customer in another class. States with a missing month say n/a. The newest months are estimates that EIA revises. Source: EIA, Form 861M; table eia_retail_sales_monthly.</Note>
    </div>
  );
}
