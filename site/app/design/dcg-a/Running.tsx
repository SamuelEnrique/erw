"use client";
// Chain 985 (session 33033), Datacenters grid by grid direction A: 100 MW that never stop, in nine places; the months pile up on each bar, in dollars.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { monthOf } from "../_lib/money";
import { lower, type Bill } from "../_lib/next";

const MW = 100, hrs = (m: string) => 24 * new Date(Date.UTC(Number(m.slice(0, 4)), Number(m.slice(5)), 0)).getUTCDate(), mil = (v: number) => (v / 1e6).toFixed(1);
export function Running({ bill, months }: { bill: Bill[]; months: string[] }) {
  const N = months.length, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8800), x = run.calm || run.ended ? run.at : run.x, k = Math.min(N, Math.max(1, Math.ceil(x))), cost = bill.map((b) => months.map((m, i) => b[3][i] * hrs(m) * MW)), sum = (r: number, n: number) => cost[r].slice(0, n).reduce((s, v) => s + v, 0), rows = bill.map((_, r) => r).sort((a, b) => sum(a, N) - sum(b, N)), max = Math.max(...rows.map((r) => sum(r, N))), at = (r: number) => sum(r, k - 1) + cost[r][k - 1] * Math.min(1, Math.max(0, x - (k - 1))), lo = rows.reduce((a, r) => (sum(r, k) < sum(a, k) ? r : a), rows[0]), hi = rows.reduce((a, r) => (sum(r, k) > sum(a, k) ? r : a), rows[0]);
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{k === 1 ? `In ${monthOf(months[0])}` : `From December 2025 to ${monthOf(months[k - 1])}`}, 100 MW cost <span className="whitespace-nowrap tabular-nums text-accent">${mil(sum(lo, k))} million</span> in {lower(bill[lo][1])} and <span className="whitespace-nowrap tabular-nums text-accent">${mil(sum(hi, k))} million</span> in {lower(bill[hi][1])}.</Say></div>
      <div className="mt-3 border-t border-ink">{rows.map((r) => (
        <div key={bill[r][0]} className="grid grid-cols-[minmax(0,1fr)_64px] items-center gap-x-4 border-b border-rule py-1.5 sm:grid-cols-[230px_minmax(0,1fr)_64px]"><span className="text-base leading-tight" style={{ fontWeight: r === lo || r === hi ? 700 : 400 }}>{bill[r][1]} <span className="text-xs font-normal text-muted">{bill[r][2]}</span></span><span aria-hidden="true" className="order-last col-span-2 mt-1.5 flex sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 22 }}><span className="flex overflow-hidden" style={{ width: `${(100 * at(r)) / max}%` }}>{months.slice(0, k).map((m, i) => <span key={m} className="block shrink-0" style={{ width: `${(100 * cost[r][i]) / Math.max(1, at(r))}%`, background: r === lo || r === hi ? "var(--color-accent)" : "var(--color-ink)", boxShadow: "inset -1px 0 0 #FFFFFF" }} />)}</span></span><span className="text-right font-mono text-base tabular-nums">{mil(sum(r, k))}</span></div>))}</div>
      <p className="m-0 mt-2 text-sm text-muted">Million dollars, a slice a month. In Texas and on the Plains the widest slice is January; in California it is a summer or autumn month.</p>
      <Slide run={run} now={`To ${monthOf(months[k - 1])}`}>To <strong>{monthOf(months[k - 1])}</strong></Slide>
      <Note>100 MW drawn in every hour, at the day-ahead price of the place&apos;s hub: the power alone. Delivery, losses, taxes and any contract come on top, and a real bill is a good deal more. At most two days a month are missing from the record; a month&apos;s mean stands for them. New York, New England and the Mid-Atlantic are not here: their prices need a license to show. The Midwest&apos;s wait on a review of its terms. Sources: ERCOT, CAISO, SPP.</Note>
    </div>
  );
}
