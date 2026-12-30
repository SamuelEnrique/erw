"use client";
// Chain 985 (session 33013), Map direction A: every unit that runs today, in the order it opened; the last three years are in the accent.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { PlantMap } from "../_lib/plantmap";
import { n0, ym } from "../_lib/infra";
import type { Mark, Plants } from "../_lib/who";

const FROM = 1920;
/** the year by which half of the MW had opened; the marks come in order of year */
function middle(of: Mark[]) { const total = of.reduce((s, m) => s + m[5], 0); let a = 0; for (const m of of) { a += m[5]; if (a >= total / 2) return m[4]; } return null; }
export function Still({ f, outline }: { f: Plants; outline: string }) {
  const box = useRef<HTMLDivElement>(null), end = Number(f.vintage.slice(0, 4)), run = useRun(box, end - FROM, 8800), [tech, setTech] = useState("-1"), t = Number(tech), y = FROM + run.at;
  // the marks are fixed for the life of the page: read once, so the map is redrawn only when the year or the kind changes
  const [open] = useState(() => f.marks.filter((m) => !m[3])), [sums] = useState(() => { const a = f.techs.map(() => 0); for (const m of open) a[m[2]] += m[5]; return a; });
  const of = t < 0 ? open : open.filter((m) => m[2] === t), mid = middle(of) ?? end;
  const by = of.reduce((s, m) => (m[4] <= y ? s + m[5] : s), 0), what = t < 0 ? "" : ` ${f.techs[t].toLowerCase()}`;
  const most = Math.max(...sums), kinds = f.techs.map((_, g) => [g, open.reduce((s, m) => (m[2] === g && m[4] <= y ? s + m[5] : s), 0)] as const).sort((a, b) => sums[b[0]] - sums[a[0]]);
  return (
    <div ref={box}>
      <Say wide={48}>{y >= end ? <>Half of the{what} capacity running today opened in <span className="text-accent">{mid} or later</span>.</> : <>In {y}, <span className="whitespace-nowrap tabular-nums text-accent">{n0(by)} MW</span> of the{what} capacity that runs today was already open.</>}</Say>
      <div className="mt-4 flex flex-wrap items-center gap-x-6 gap-y-2"><Choose label="Show" value={tech} onPick={(v) => { setTech(v); run.restart(); }} of={[["-1", "every kind"], ...f.techs.map((x, i) => [String(i), x.toLowerCase()] as const)]} />
        <span className="flex items-center gap-2 text-sm"><span aria-hidden="true" className="inline-block rounded-full bg-accent" style={{ width: 12, height: 12 }} />Opened in the last three years shown</span></div>
      <div className="mt-4 grid items-center gap-x-12 gap-y-6 lg:grid-cols-[minmax(0,7fr)_minmax(0,4fr)]"><PlantMap marks={open} outline={outline} year={y} tech={t} fresh={3} say={`Map of the US: ${n0(by)} MW of${what} units that run today and had opened by ${y}`} />
        <ul className="m-0 list-none border-t border-ink p-0" aria-label={`Capacity running today that was open by ${y}, by kind`}>
          {kinds.map(([g, mw]) => <li key={g} className="border-b border-rule py-1.5 text-sm" style={{ opacity: t < 0 || t === g ? 1 : 0.55 }}><span className="flex justify-between gap-3"><strong className="font-semibold">{f.techs[g]}</strong><span className="font-mono tabular-nums">{n0(mw)}</span></span><span className="mt-1 block bg-ink" style={{ height: 8, width: `${(100 * mw) / most}%`, minWidth: mw > 0 ? 1 : 0 }} /></li>)}
        </ul>
      </div>
      <Slide run={run} now={String(y)}>From {FROM} to <strong>{y}</strong></Slide>
      <Note>{n0(f.tally[0].units)} generating units, {n0(f.tally[0].mw)} MW, that the EIA lists as operating in {ym(f.vintage)}. A plant that has closed is on no year of this map, so an early year shows what has lasted, not what there was. A mark&apos;s area grows with its MW. {f.notDrawn.units} units of the whole list, {n0(f.notDrawn.mw)} MW, planned ones included, lie where this projection does not reach. Source: EIA-860M; tables eia860m_operating_generators and eia860m_planned_generators.</Note>
    </div>
  );
}
