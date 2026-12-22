"use client";
// Chain 985 (session 33034): the example a visitor starts from, and the boxes to type over it. No figure of ours: the arithmetic is the full page's own
// (lib/customerbattery.ts), and every number is the reader's.
import { useState } from "react";
import { saving, type Inputs } from "@/lib/customerbattery";
export const EXAMPLE: Inputs = { peakKw: 500, demandCharge: 20, peakRate: 0.2, offPeakRate: 0.1, batteryKw: 125, batteryKwh: 500, peakHours: 4, days: 21, roundTrip: 86 };
export const dollars = (v: number) => `${v < 0 ? "-" : ""}$${Math.abs(Math.round(v)).toLocaleString("en-US")}`;
export const year = (x: Inputs) => { const r = saving(x); return { all: r.yearSaved, peak: 12 * r.demandSaved, shift: 12 * r.energySaved, kw: r.shavedKw }; };
const BOX: [keyof Inputs, string, string, number, number, number][] = [["peakKw", "Your highest demand", "kW", 10, 100000, 1], ["demandCharge", "Demand charge", "USD a kW a month", 0, 200, 0.01], ["peakRate", "Energy, peak hours", "USD a kWh", 0, 1, 0.001], ["offPeakRate", "Energy, other hours", "USD a kWh", 0, 1, 0.001]];
export function useBill() { const [x, setX] = useState<Inputs>(EXAMPLE), same = BOX.every(([k]) => x[k] === EXAMPLE[k]); return { x, same, set: (k: keyof Inputs, v: number) => setX((q) => ({ ...q, [k]: v })), back: () => setX(EXAMPLE) }; }
export function Boxes({ bill }: { bill: ReturnType<typeof useBill> }) {
  return (
    <div className="mt-3 border border-rule px-4 py-3"><p className="m-0 text-sm" style={{ maxWidth: "none" }}><strong>{bill.same ? "An example, not anyone\u2019s bill." : "Your numbers."}</strong> {bill.same ? "Type yours over it." : "They stay in your browser."}</p>
      <div className="mt-2 flex flex-wrap items-end gap-x-6 gap-y-3">{BOX.map(([k, n, u, lo, hi, step]) => <label key={k} className="block text-sm">{n}<span className="flex items-center gap-2"><input type="number" min={lo} max={hi} step={step} value={bill.x[k]} onChange={(e) => bill.set(k, Math.max(0, Math.min(hi, Number(e.target.value) || 0)))} className="h-[44px] w-[92px] border border-ink bg-white px-2 text-right font-mono text-base tabular-nums" /><span className="text-xs text-muted">{u}</span></span></label>)}{!bill.same && <button type="button" onClick={bill.back} className="h-[44px] border border-ink px-4 text-sm" style={{ background: "#FFFFFF", color: "var(--color-ink)" }}>The example</button>}</div></div>);
}
