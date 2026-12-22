"use client";
// Chain 985 (session 33023), Battery awards direction A: two piles of dollars a kW, month on month: what Texas's batteries were awarded day-ahead, and what
// the model's two-hour battery would have earned.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { FULL, monthOf, type Award } from "../_lib/money";

const usd = (v: number) => `$${v.toFixed(2)}`;
export function Paper({ months }: { months: Award[] }) {
  const N = months.length, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), at = Math.max(1, run.at), sum = (f: (a: Award) => number, k: number) => months.slice(0, k).reduce((s, a) => s + f(a), 0), fleet = sum((a) => a.fleet, at), model = sum((a) => a.model, at), top = sum((a) => a.model, N), last = months[at - 1], grow = run.calm || run.ended ? 1 : Math.min(1, Math.max(0, (run.x - (at - 1)) * 2));
  const pile = (name: string, sub: string, f: (a: Award) => number, total: number, red: boolean) => (
    <div className="grid items-center gap-x-6 gap-y-1 sm:grid-cols-[200px_minmax(0,1fr)_110px]"><p className="m-0 leading-tight"><strong className="block text-base">{name}</strong><span className="text-sm text-muted">{sub}</span></p>
      <div role="img" aria-label={`${name}: ${usd(total)} a kilowatt from January to ${monthOf(last.m)}`} className="flex" style={{ height: "clamp(64px, 9vw, 104px)", background: "#F5F1E8" }}>{months.slice(0, at).map((a, k) => <span key={a.m} className="relative block overflow-hidden" style={{ width: `${(100 * f(a) * (k === at - 1 ? grow : 1)) / top}%`, background: red ? "var(--color-accent)" : "var(--color-ink)", boxShadow: "inset -1px 0 0 #FFFFFF" }}>{f(a) / top > 0.05 ? <span className="absolute left-1.5 top-1 hidden text-xs text-white sm:block">{FULL[Number(a.m.slice(5)) - 1].slice(0, 3)}</span> : null}</span>)}</div>
      <p className="m-0 text-3xl font-semibold tabular-nums sm:text-right" style={{ color: red ? "var(--color-accent)" : undefined }}>{usd(total)}</p></div>);
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={58}>{at === 1 ? "In January 2026" : `From January to ${monthOf(last.m)}`}, Texas&apos;s batteries were awarded <span className="whitespace-nowrap tabular-nums text-accent">{usd(fleet)}</span> a kilowatt. A perfect plan on paper made {usd(model)}: {(model / fleet).toFixed(1)} times as much.</Say></div>
      <div className="mt-4 grid gap-6 border-t border-ink pt-6">{pile("Awarded", `${last.n} batteries, ${Math.round(last.mw / 1000)} GW`, (a) => a.fleet, fleet, true)}{pile("On paper", "a two-hour battery that knows the day's prices", (a) => a.model, model, false)}</div>
      <Slide run={run} now={monthOf(last.m)}><strong>{monthOf(last.m)}</strong></Slide>
      <Note>USD for each kW of power, all batteries together. Awards are those of ERCOT&apos;s day-ahead market only: what a battery earned in real time or under a contract is not in them, so they are not its income. The paper battery trades at the average Texas hub, sees each day&apos;s day-ahead prices before it acts and is never out of order. ERCOT publishes each battery&apos;s awards 60 days later; August is the newest whole month held. Sources: ERCOT 60-day disclosure; tables ercot_storage_dam_awards_monthly and battery_stack_monthly.</Note>
    </div>
  );
}
