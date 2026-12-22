"use client";
// Chain 985 (session 33041), Industry direction A: five sources of the energy American industry uses, 1973 to 2025, drawn year by year.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { Ind } from "../_lib/more";

const F: [string, string, string][] = [["natural_gas", "Natural gas", "var(--color-ink)"], ["petroleum", "Oil products", "#8A6A3B"], ["electricity_retail_sales", "Electricity bought", "var(--color-accent)"], ["renewables", "Wood, waste and other renewables", "#5E7F5A"], ["coal", "Coal", "#A39C8D"]];
export function Fifty({ ind }: { ind: Ind }) {
  const Y = ind.years, N = Y.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8800), i = run.at, top = Math.max(...F.flatMap(([k]) => ind.fuel[k])) * 1.05, x = (k: number) => (1000 * k) / N, y = (v: number) => 300 - (300 * v) / top, q = (v: number) => (v / 1000).toFixed(1), all = F.reduce((s, [k]) => s + ind.fuel[k][i], 0), coal = ind.fuel.coal, el = ind.fuel.electricity_retail_sales, pc = (v: number) => Math.round((100 * v) / all);
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{i === N ? <>Since 1973, industry has cut its coal by <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(100 - (100 * coal[N]) / coal[0])} percent</span> and buys {Math.round((100 * el[N]) / el[0] - 100)} percent more electricity.</> : <>In {Y[i]}, coal was <span className="whitespace-nowrap tabular-nums text-accent">{pc(coal[i])} percent</span> of the energy industry used, and bought electricity {pc(el[i])}.</>}</Say></div>
      <div className="mt-3 flex gap-2"><div aria-hidden="true" className="relative text-right text-xs tabular-nums text-muted" style={{ flex: "0 0 22px" }}>{[0, 3, 6, 9].map((v) => <span key={v} className="absolute right-0" style={{ top: `${y(v * 1000) / 3}%`, transform: "translateY(-60%)" }}>{v}</span>)}</div>
        <div className="relative min-w-0 flex-1" style={{ height: "clamp(230px, 27vw, 310px)" }}><svg viewBox="0 0 1000 300" preserveAspectRatio="none" role="img" aria-label={`Quadrillion Btu, 1973 and 2025: ${F.map(([k, n]) => `${n} ${q(ind.fuel[k][0])} and ${q(ind.fuel[k][N])}`).join("; ")}`} className="absolute inset-0 h-full w-full"><line x1="0" x2="1000" y1="299.5" y2="299.5" stroke="var(--color-ink)" vectorEffect="non-scaling-stroke" />{F.map(([k, , c]) => <path key={k} d={`M${ind.fuel[k].slice(0, i + 1).map((v, j) => `${x(j)},${y(v)}`).join("L")}`} fill="none" stroke={c} strokeWidth={k === "coal" || k === "electricity_retail_sales" ? 4.5 : 2.5} vectorEffect="non-scaling-stroke" />)}</svg>
          {F.map(([k, , c]) => <span key={k} className="absolute block rounded-full" style={{ left: `calc(${x(i) / 10}% - 5px)`, top: `calc(${y(ind.fuel[k][i]) / 3}% - 5px)`, width: 10, height: 10, background: c }} />)}</div></div>
      <div aria-hidden="true" className="relative mt-1 text-xs" style={{ height: 18, marginLeft: 30 }}>{["1973", "1990", "2008", "2025"].map((v) => { const k = Y.indexOf(v); return <span key={v} className="absolute" style={{ left: `${x(k) / 10}%`, transform: k === 0 ? undefined : k === N ? "translateX(-100%)" : "translateX(-50%)" }}>{v}</span>; })}</div>
      <ul className="m-0 mt-2 flex list-none flex-wrap gap-x-7 gap-y-1 p-0 text-sm">{F.map(([k, n, c]) => <li key={k} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 16, height: 4, background: c }} />{n} <strong className="tabular-nums">{q(ind.fuel[k][i])}</strong></li>)}</ul>
      <Slide run={run} now={Y[i]}><strong>{Y[i]}</strong></Slide>
      <Note>Quadrillion Btu a year, all of American industry: factories, mines, farms and building. Electricity is what was bought, counted at the meter: the heat lost in making it is not here. Gas and oil include what becomes a product, such as plastic or fertilizer. The five are added for the shares. Source: EIA, Monthly Energy Review, table 2.4.</Note>
    </div>
  );
}
