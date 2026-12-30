"use client";
// Chain 985 (session 33025), Every state direction B: a square a state in the colour of its first fuel, 2001 to 2025, with the count of states a fuel.
import { useRef, useState } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { Tiles } from "../_lib/tiles";
import { FUELS, TILE, type States } from "../_lib/where";

const COUNT = (n: number) => ["No state", "One state", "Two states", "Three states", "Four states", "Five states", "Six states", "Seven states", "Eight states", "Nine states"][n] ?? `${n} states`;
export function Fifty({ states }: { states: States }) {
  const ys = Object.keys(states.us.years).sort(), N = ys.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), y = ys[run.at], [on, setOn] = useState("ia"), all = Object.keys(TILE).filter((s) => s !== "dc");
  const top = (s: string, yy = y) => { const v = states[s].years[yy]?.slice(0, 7); return v ? v.indexOf(Math.max(...v)) : -1; }, n = FUELS.map((_, f) => all.filter((s) => top(s) === f).length), v = states[on].years[y], t = top(on), dark = [0, 2, 3, 6];
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={58}>In {y}, coal was the first fuel of <span className="text-accent">{COUNT(n[0]).toLowerCase()}</span>, and gas of <span className="text-accent">{COUNT(n[1]).toLowerCase()}</span>.</Say></div>
      <div className="mt-3 grid items-start gap-x-14 gap-y-6 border-t border-ink pt-5 lg:grid-cols-[minmax(0,700px)_minmax(0,1fr)]">
        <Tiles label={`The first fuel of each state in ${y}`} fill={(s) => (top(s) < 0 ? "#EFE9DD" : FUELS[top(s)][1])} ink={(s) => (dark.includes(top(s)) ? "#FFFFFF" : "#1A1917")} sub={(s) => (top(s) < 0 ? "" : `${Math.round(states[s].years[y][top(s)])}%`)} say={(s) => `${states[s].name}: ${top(s) < 0 ? "not held" : `${FUELS[top(s)][0]}, ${Math.round(states[s].years[y][top(s)])} percent`}`} on={on} pick={setOn} />
        <div><ul className="m-0 list-none p-0">{FUELS.map(([f, c], k) => <li key={f} className="grid grid-cols-[14px_minmax(0,1fr)_36px] items-center gap-x-3 py-1 text-base"><span aria-hidden="true" className="block" style={{ width: 14, height: 14, background: c }} />{f}<strong className="text-right tabular-nums">{n[k]}</strong></li>)}</ul>
          <p className="m-0 mt-4 border-t border-rule pt-3 text-base">{t < 0 || !v ? `${states[on].name}: not held.` : <><strong>{states[on].name}</strong>, {y}: {FUELS[t][0].toLowerCase()} {Math.round(v[t])} percent, of {v[7].toLocaleString("en-US")} TWh made there.</>}</p></div>
      </div>
      <Slide run={run} now={y}><strong>{y}</strong></Slide>
      <Note>The fuel that made the most power in each state that year, and its share. Power made in the state, not used there. The count is of the fifty states; the District of Columbia is drawn and not counted. Panels on roofs are left out. Source: EIA, Electric Power Monthly; table state_generation_mix_monthly.</Note>
    </div>
  );
}
