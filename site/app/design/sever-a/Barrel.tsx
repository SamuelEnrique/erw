"use client";
// Chain 985 (session 33022), Severance direction A: the tax on one barrel in three states, at today's rates, as the price of oil walks through its last
// eleven years. The sums are lib/severance.ts's own, on the rules of data/severance_rules.json.
import { useRef } from "react";
import rules from "@/data/severance_rules.json";
import { compute, type Input, type Rules } from "@/lib/severance";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { monthOf, type Month } from "../_lib/money";

const R = rules as unknown as Rules, NM = R.states.NM.products.oil.base.find((b) => b.districts)!.districts!.list.map((d) => d.rate).sort((a, b) => a - b), MID = 100 * NM[Math.floor(NM.length / 2)];
const ROWS: [string, string, Partial<Input>][] = [["Louisiana", "well finished before July 2025", { state: "LA", variant: "la_oil_pre2025" }], ["New Mexico", "four taxes together", { state: "NM", adval: MID }], ["Louisiana", "well finished since", { state: "LA", variant: "la_oil_post2025" }], ["Texas", "any well", { state: "TX" }]];
const tax = (x: Partial<Input>, price: number) => compute(R, { product: "oil", volume: 1000, price, ...x } as Input).baseTotal / 1000, usd = (v: number) => `$${v.toFixed(2)}`;
export function Barrel({ oil }: { oil: Month[] }) {
  const N = oil.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8800), i = run.at, [m, p] = oil[i], top = Math.max(...oil.map((v) => v[1])), max = tax(ROWS[0][2], top), x = (k: number) => (1000 * k) / N, y = (v: number) => 110 - (100 * v) / top;
  return (
    <div ref={box}>
      <div className="min-h-[122px] sm:min-h-[90px]"><Say wide={56}>With oil at <span className="tabular-nums">{usd(p)}</span>, Texas takes <span className="whitespace-nowrap tabular-nums text-accent">{usd(tax(ROWS[3][2], p))}</span> of the barrel and New Mexico <span className="whitespace-nowrap tabular-nums text-accent">{usd(tax(ROWS[1][2], p))}</span>.</Say></div>
      <p className="m-0 mt-2 text-sm font-semibold">A barrel of oil, {monthOf(m)}</p>
      <div className="relative mt-1" style={{ height: 120 }}><svg viewBox="0 0 1000 112" preserveAspectRatio="none" role="img" aria-label={`Price of a barrel of oil by month, ${monthOf(oil[0][0])} to ${monthOf(oil[N][0])}: lowest $16.55 in April 2020, highest ${usd(top)} in June 2022`} className="absolute inset-0 h-full w-full"><path d={`M${oil.map((v, k) => `${x(k)},${y(v[1])}`).join("L")}`} fill="none" stroke="#CFC5B4" strokeWidth={3} vectorEffect="non-scaling-stroke" /><path d={`M${oil.slice(0, i + 1).map((v, k) => `${x(k)},${y(v[1])}`).join("L")}`} fill="none" stroke="var(--color-ink)" strokeWidth={3} vectorEffect="non-scaling-stroke" /></svg><span className="absolute block rounded-full bg-accent" style={{ left: `calc(${x(i) / 10}% - 7px)`, top: `calc(${(100 * y(p)) / 112}% - 7px)`, width: 14, height: 14 }} /></div>
      <div className="mt-4 border-t border-ink">{ROWS.map(([s, w, q], k) => { const v = tax(q, p); return (
        <div key={k} className="grid grid-cols-[minmax(0,1fr)_72px_64px] items-center gap-x-3 border-b border-rule py-2.5 sm:grid-cols-[290px_minmax(0,1fr)_80px_80px]"><span className="text-base leading-tight"><strong>{s}</strong> <span className="text-sm text-muted">{w}</span></span><span aria-hidden="true" className="relative order-last col-span-3 mt-1 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 22 }}><span className="absolute inset-y-0 left-0 block" style={{ width: `${(100 * v) / max}%`, background: k === 1 || k === 3 ? "var(--color-accent)" : "var(--color-ink)" }} /></span><span className="text-right font-mono text-base font-semibold tabular-nums">{usd(v)}</span><span className="text-right font-mono text-sm tabular-nums text-muted">{((100 * v) / p).toFixed(1)}%</span></div>); })}</div>
      <Slide run={run} now={monthOf(m)}><strong>{monthOf(m)}</strong></Slide>
      <Note>Today&apos;s rates at each month&apos;s price: what the state would take now, not what it took then. The price is WTI at Cushing, not what a well is paid. No exemption counted. New Mexico&apos;s fourth tax is set by district, from {(100 * NM[0]).toFixed(2)} to {(100 * NM[NM.length - 1]).toFixed(2)} percent; the middle one, {MID.toFixed(2)}, is used. An estimate, not tax advice. Sources: Texas Comptroller, Louisiana Legislature, New Mexico Taxation and Revenue; EIA for the price, table eia_fuel_spot_prices.</Note>
    </div>
  );
}
