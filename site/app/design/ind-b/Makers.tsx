"use client";
// Chain 985 (session 33041), Industry direction B: the industries of the 2022 survey; the bars pass from all their energy to their electricity alone, each to its
// own scale, and the rows change places.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { n0, type Ind } from "../_lib/more";

const S: Record<string, string> = { "Petroleum and Coal Products": "Refineries", "Nonmetallic Mineral Products": "Cement, glass and brick", "Primary Metals": "Steel, aluminum and other metals", "Fabricated Metal Products": "Metal parts", "Plastics and Rubber Products": "Plastics and rubber", "Transportation Equipment": "Cars, planes and ships", "Beverage and Tobacco Products": "Drinks and tobacco", "Computer and Electronic Products": "Computers and electronics", "Wood Products": "Wood" };
export function Makers({ ind }: { ind: Ind }) {
  const R = ind.made.filter((r): r is [string, number, number] => r[2] !== null).slice(0, 13), N = 40, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 7800), raw = (run.calm || run.ended ? run.at : run.x) / N, e = Math.min(1, Math.max(0, (raw - 0.3) / 0.4)), t = e * e * (3 - 2 * e), side = t >= 0.5, maxA = Math.max(...R.map((r) => r[1])), maxE = Math.max(...R.map((r) => r[2])), rank = (k: 1 | 2) => [...R].sort((a, b) => b[k] - a[k]), A = rank(1), E = rank(2), H = 33, name = (r: [string, number, number]) => S[r[0]] ?? r[0], low = (n: string) => n[0].toLowerCase() + n.slice(1), top3 = (side ? E : A).slice(0, 3), sum = (r: typeof R, k: 1 | 2) => r.reduce((s, q) => s + q[k], 0), whole = ind.made.reduce((s, r) => s + (side ? r[2] ?? 0 : r[1]), 0), share = Math.round((100 * sum(top3, side ? 2 : 1)) / whole);
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{side ? "Count only electricity" : "Count all their energy"}, and {low(name(top3[0]))}, {low(name(top3[1]))} and {low(name(top3[2]))} use <span className="whitespace-nowrap tabular-nums text-accent">{share} percent</span> of what factories use.</Say></div>
      <ol className="relative m-0 mt-3 list-none border-t border-ink p-0" style={{ height: R.length * H }}>{R.map((r) => { const y = (A.indexOf(r) * (1 - t) + E.indexOf(r) * t) * H, w = (r[1] / maxA) * (1 - t) + (r[2] / maxE) * t; return (
        <li key={r[0]} aria-label={`${name(r)}: ${n0(r[1])} trillion Btu in all, ${n0(r[2])} as electricity`} className="absolute inset-x-0 grid grid-cols-[150px_minmax(0,1fr)_58px] items-center gap-x-3 border-b border-rule sm:grid-cols-[280px_minmax(0,1fr)_64px]" style={{ top: 0, height: H, transform: `translateY(${y}px)`, background: "#FFFFFF" }}><span className="text-xs leading-tight sm:truncate sm:text-base" style={{ fontWeight: top3.includes(r) ? 700 : 400 }}>{name(r)}</span><span aria-hidden="true" className="block" style={{ height: 18 }}><span className="block h-full" style={{ width: `${100 * w}%`, background: top3.includes(r) ? "var(--color-accent)" : "var(--color-ink)" }} /></span><span className="text-right font-mono text-sm tabular-nums sm:text-base">{n0(side ? r[2] : r[1])}</span></li>); })}</ol>
      <p className="m-0 mt-2 text-sm text-muted">Trillion Btu in 2022, {side ? "electricity only" : "all energy"}. The bars of each count have their own scale.</p>
      <Slide run={run} now={side ? "Electricity" : "All energy"}><strong className="inline-block w-[96px]">{side ? "Electricity" : "All energy"}</strong></Slide>
      <Note>Energy burned or plugged in by factories in 2022; what becomes a product, such as oil in plastic, is not counted. Electricity is net: bought, less what is sold back. The thirteen largest of 21 industries; furniture is left out of the electricity count, because EIA prints no figure. The survey is taken every four years, and this is the newest. Source: EIA, Manufacturing Energy Consumption Survey, tables 3.2 and 11.1.</Note>
    </div>
  );
}
