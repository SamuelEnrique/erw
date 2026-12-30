"use client";
// Chain 985 (session 33034), What a battery saves a customer, direction B: one battery, two ways to save. The demand charge climbs from nothing to 40 dollars and the
// two parts are drawn to one scale; where it passes the reader's own charge is marked.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { rate as perKw } from "@/lib/customerbattery";
import { Boxes, dollars, useBill, year } from "../_lib/battery";

const N = 20, TOP = 40;
export function Parts() {
  const bill = useBill(), k = Math.max(1, bill.x.peakKw / 4), X = { ...bill.x, batteryKw: k, batteryKwh: 4 * k }, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), x = run.calm || run.ended ? run.at : run.x, at = (q: number) => year({ ...X, demandCharge: (TOP * q) / N }), v = at(run.at), now = at(x), top = Math.max(1, at(N).all), mine = year(X), share = v.all > 0 ? Math.round((100 * v.peak) / v.all) : 0, rate = (TOP * run.at) / N;
  const bar = (n: string, w: number, c: string, s: number) => <div className="grid grid-cols-[minmax(0,1fr)_92px] items-center gap-x-4 border-b border-rule py-3 sm:grid-cols-[230px_minmax(0,1fr)_110px]"><span className="text-base">{n}</span><span aria-hidden="true" className="relative order-last col-span-2 mt-2 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 44, background: "#F3EEE3" }}><span className="absolute inset-y-0 left-0 block" style={{ width: `${Math.max(0, (100 * w) / top)}%`, background: c }} /></span><span className="text-right font-mono text-xl tabular-nums">{dollars(s)}</span></div>;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={60}>{run.at === 0 ? <>With no demand charge, a battery can only move energy to cheaper hours: <span className="whitespace-nowrap tabular-nums text-accent">{dollars(v.all)}</span> a year.</> : <>At {dollars(rate)} a kW a month, the battery saves <span className="whitespace-nowrap tabular-nums text-accent">{dollars(v.all)}</span> a year, <span className="whitespace-nowrap">{share} percent</span> of it by lowering the peak.</>}</Say></div>
      <div className="mt-3 border-t border-ink">{bar("A lower peak", now.peak, "var(--color-ink)", v.peak)}{bar("Cheaper hours", now.shift, "var(--color-accent)", v.shift)}</div>
      <p className="m-0 mt-3 text-base">At your {perKw(bill.x.demandCharge)}: <strong className="tabular-nums">{dollars(mine.all)}</strong> a year, from a battery of {Math.round(k).toLocaleString("en-US")} kW that lasts four hours.</p>
      <Boxes bill={bill} />
      <Slide run={run} now={`${dollars(rate)} a kW a month`}>Demand charge <strong className="inline-block w-[30px] tabular-nums">{dollars(rate)}</strong></Slide>
      <Note>What the battery saves, not what it costs. It is a quarter of your peak, holds four hours, runs once on 21 days a month and gives back 86 percent of what it takes. 85 percent of its power is counted off the peak, after a study of 98 buildings (NREL, 2015). A real tariff has seasons, ratchets and riders that this does not know. The arithmetic is that of the full calculator.</Note>
    </div>
  );
}
