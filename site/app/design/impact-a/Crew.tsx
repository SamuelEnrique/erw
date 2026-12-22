"use client";
// Chain 985 (session 33024), Local impact direction A: a plant's jobs as marks, a hundred to a full crowd: first the building, then, as the film moves on, the
// few who stay to run it. Red are those on the site.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { PLACES, TECH, type Jobs } from "../_lib/money";

const n0 = (v: number) => (v < 10 ? v.toFixed(1) : Math.round(v).toLocaleString("en-US")), TONE = ["var(--color-accent)", "var(--color-ink)", "#A39C8D"], KIND = ["On the site", "At suppliers", "Where they spend their pay"];
export function Crew({ jobs }: { jobs: Jobs }) {
  const [tech, setTech] = useState("land_based_wind"), [st, setSt] = useState("tx"), [mw, setMw] = useState(200), box = useRef<HTMLDivElement>(null), run = useRun(box, 100, 8000), v = jobs[tech][st] ?? jobs[tech].tx, b = v.slice(0, 3).map((q) => (q * mw) / 100), o = v.slice(3).map((q) => (q * mw) / 100), B = b.reduce((s, q) => s + q, 0), O = o.reduce((s, q) => s + q, 0), each = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000].find((q) => Math.max(B, O) / q <= 400) ?? 2000;
  // the crowd: marks in three groups; those above the running crew leave between 45 and 85 on the slide
  const gone = Math.max(0, Math.min(1, ((run.calm || run.ended ? run.at : run.x) - 45) / 40)), stage = gone >= 1 ? 2 : gone > 0 ? 1 : 0, where = PLACES.find((p) => p[0] === st)![1], held = Object.keys(TECH).filter((t) => jobs[t]?.[st]);
  const dots = [0, 1, 2].map((k) => { const from = Math.round(b[k] / each), to = Math.round(o[k] / each); return { n: Math.max(from, to), stay: to, now: Math.round(from + (to - from) * gone) }; });
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={58}>{stage === 0 ? <>Building {mw} MW of {TECH[tech].toLowerCase()} in {where.replace(/^The /, "the ")} takes <span className="whitespace-nowrap tabular-nums text-accent">{n0(B)} years</span> of work, {n0(b[0])} of them on the site.</> : stage === 1 ? <>Then the plant is finished, and most of the crew goes home.</> : <>Running it keeps <span className="whitespace-nowrap tabular-nums text-accent">{n0(O)} people</span> in work, {Math.round(o[0])} of them on the site.</>}</Say></div>
      <div role="img" aria-label={`Building: ${n0(B)} years of work. Running: ${n0(O)} jobs a year.`} className="mt-4 grid gap-5 border-t border-ink pt-5 sm:grid-cols-3">{dots.map((d, k) => <div key={k}><div className="flex flex-wrap content-start" style={{ gap: 4, minHeight: "clamp(70px, 14vw, 170px)" }}>{Array.from({ length: d.n }, (_, i) => <span key={i} className="block rounded-full" style={{ width: 10, height: 10, background: i < d.now ? TONE[k] : "transparent", border: i < d.now ? "none" : "1px solid #DDD3C2", transition: "background 200ms" }} />)}</div><p className="m-0 mt-2 text-base font-semibold">{KIND[k]}</p><p className="m-0 text-sm tabular-nums">{n0(b[k])} to build, {n0(o[k])} to run</p></div>)}</div>
      <p className="m-0 mt-3 text-xs text-muted">Each mark is {each === 1 ? "one year of work or one job" : `${each} years of work or ${each} jobs`}.</p>
      <Slide run={run} now={stage === 0 ? "Building" : stage === 1 ? "Finishing" : "Running"}><strong>{stage === 0 ? "Building" : stage === 1 ? "Finishing" : "Running"}</strong></Slide>
      <div className="mt-2 flex flex-wrap items-center gap-x-8 gap-y-3"><Choose label="Plant" value={tech} onPick={(q) => { setTech(q); run.restart(); }} of={held.map((t) => [t, TECH[t]] as const)} /><Choose label="Where" value={st} onPick={(q) => { setSt(q); if (!jobs[tech][q]) setTech("land_based_wind"); run.restart(); }} of={PLACES} /><label className="flex items-center gap-3 text-sm">MW<input type="range" min={50} max={1000} step={50} value={mw} onChange={(e) => setMw(Number(e.target.value))} className="h-[44px]" style={{ width: 160, accentColor: "var(--color-accent)" }} /><strong className="w-12 tabular-nums">{mw}</strong></label></div>
      <Note>A year of work is one person for one year: 100 people for six months are 50. An estimate by the models of the National Laboratory of the Rockies (JEDI), the building scaled to what EIA says such a plant costs in the state today. It counts work gained, not work lost elsewhere. Taxes are not here: the property tax a plant would pay is not held for any state. The same figures as the full page at its own settings. Sources: NLR, JEDI; EIA, capital costs for AEO2025; table nlr_jedi_multipliers.</Note>
    </div>
  );
}
