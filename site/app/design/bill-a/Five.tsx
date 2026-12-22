"use client";
// Chain 985 (session 33045), The bill direction A: five homes, one meter turning from 0 to 1,000 kWh; each bar is the bill, the red part what the same power cost at
// wholesale. The bills are the lesson's own function (lib/bill.ts).
import { useRef } from "react";
import rulesJson from "@/data/bill_rules.json";
import { BILL_KEYS, billCA, billTDSP, billTOU, billTX, defaultsCA, defaultsTDSP, defaultsTOU, defaultsTX, type BillKey } from "@/lib/bill";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { Whole } from "../_lib/learn";

const rules = rulesJson as unknown as Parameters<typeof billCA>[0], HOME: Record<BillKey, [string, string]> = { SDGE: ["San Diego", "SDG&E"], CA: ["Northern California", "PG&E"], SCE: ["Los Angeles suburbs", "SCE"], TX: ["Dallas", "Oncor's wires"], TXC: ["Houston", "CenterPoint's wires"] };
export const billAt = (k: BillKey, kwh: number) => (k === "CA" ? billCA(rules, { ...defaultsCA(rules), kwh }) : k === "TX" ? billTX(rules, { ...defaultsTX(rules), kwh }) : k === "TXC" ? billTDSP(rules, k, { ...defaultsTDSP(rules, k), kwh }) : billTOU(rules, k, { ...defaultsTOU(rules, k), kwh }));
const LAST = 600;
export function Five({ whole }: { whole: Whole }) {
  const N = 30, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), kwh = (LAST * (run.calm || run.ended ? run.at : run.x)) / N, step = (LAST * run.at) / N, price = (k: BillKey) => whole[(rules.bills[k] as { wholesale_entity: string }).wholesale_entity] / 1000, keys = [...BILL_KEYS].sort((a, b) => billAt(b, LAST).total - billAt(a, LAST).total), max = billAt(keys[0], LAST).total, T = (k: BillKey) => billAt(k, step).total, W = (k: BillKey) => step * price(k), sh = (k: BillKey) => (100 * W(k)) / T(k), lo = Math.min(...keys.map(sh)), hi = Math.max(...keys.map(sh));
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{step === 0 ? <>Before a light goes on, a month&apos;s bill is already ${T("TX").toFixed(0)} in Dallas and ${T("CA").toFixed(0)} in Northern California.</> : <>At {step} kWh, the power itself cost between <span className="whitespace-nowrap tabular-nums text-accent">{Math.round(lo)} and {Math.round(hi)} percent</span> of the bill. The rest is wires, programs and the seller.</>}</Say></div>
      <div className="mt-3 border-t border-ink">{keys.map((k) => { const t = billAt(k, kwh).total, w = kwh * price(k); return (
        <div key={k} role="group" aria-label={`${HOME[k][0]}, ${step} kWh: ${T(k).toFixed(2)} dollars, of which the power at wholesale ${W(k).toFixed(2)}`} className="grid grid-cols-[minmax(0,1fr)_82px] items-center gap-x-4 border-b border-rule py-2.5 sm:grid-cols-[250px_minmax(0,1fr)_82px_150px]"><span className="text-base leading-tight">{HOME[k][0]} <span className="text-xs text-muted">{HOME[k][1]}</span></span><span aria-hidden="true" className="order-last col-span-2 mt-1.5 flex sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 28 }}><span className="block h-full bg-accent" style={{ width: `${(100 * w) / max}%` }} /><span className="block h-full bg-ink" style={{ width: `${(100 * (t - w)) / max}%` }} /></span><span className="text-right font-mono text-lg tabular-nums">${T(k).toFixed(0)}</span><span className="hidden text-right text-sm tabular-nums text-muted sm:block">${W(k).toFixed(0)} is the power</span></div>); })}</div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-7 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 12, height: 12 }} />the power, at wholesale</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 12, height: 12 }} />everything else: wires, programs, the seller</span></p>
      <Slide run={run} now={`${step} kWh`}><strong className="inline-block w-[76px] tabular-nums">{step} kWh</strong></Slide>
      <Note>One home&apos;s month on five published tariffs, before local taxes, with the tariffs&apos; own fixed charges. The two Texas energy charges are the lesson&apos;s starting rates, since each household picks its seller. The California homes pay the full rate, with no discount for income, and San Diego&apos;s has no baseline credit, because its allowance depends on the home. Wholesale is the grid&apos;s real-time price in September 2026, weighted by demand, the same month for all five. Sources: the utilities&apos; tariffs; CAISO; ERCOT.</Note>
    </div>
  );
}
