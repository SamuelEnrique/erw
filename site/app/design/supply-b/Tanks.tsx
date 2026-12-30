"use client";
// Chain 985 (session 33021), Supply direction B: six stocks as six tanks, each drawn to its own record. A year of weeks passes; the bracket at the side of
// each tank is where the same week stood in the five years before.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { Tank } from "../_lib/use";
import { MONTHS } from "../_lib/infra";

const day = (s: string) => `${Number(s.slice(8))} ${MONTHS[Number(s.slice(5, 7)) - 1]}`, fmt = (v: number) => (v >= 1000 ? Math.round(v).toLocaleString("en-US") : v >= 100 ? v.toFixed(0) : v.toFixed(1)), COUNT = ["None", "One", "Two", "Three", "Four", "Five", "All six"];
export function Tanks({ tanks }: { tanks: Tank[] }) {
  const N = tanks[0].weeks.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = run.at, d = tanks[0].weeks[i][0], now = tanks.map((t) => t.weeks[i]), under = now.filter((w) => w[1] < w[3]).length, over = now.filter((w) => w[1] > w[4]).length;
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={58}>On {day(d)}, <span className="text-accent">{COUNT[under].toLowerCase()} of six</span> tanks {under === 1 ? "was" : "were"} lower than at this season in any of the last five years, and <span className="text-accent">{COUNT[over].toLowerCase()}</span> {over === 1 ? "was" : "were"} higher.</Say></div>
      <ol className="m-0 mt-3 grid list-none grid-cols-3 gap-x-4 gap-y-6 border-t border-ink p-0 pt-5 lg:grid-cols-6 lg:gap-x-8">{tanks.map((t, k) => { const [, v, avg, lo, hi] = now[k], top = t.record[1], odd = v < lo || v > hi, pc = Math.round((100 * (v - avg)) / avg); return (
        <li key={t.id}><div role="img" aria-label={`${t.name}: ${fmt(v)} ${t.unit}, usual ${fmt(avg)}`} className="flex gap-1.5" style={{ height: "clamp(150px, 20vw, 240px)" }}>
          <span className="relative block flex-1 overflow-hidden" style={{ border: "2px solid var(--color-ink)", borderTopLeftRadius: "50% 12px", borderTopRightRadius: "50% 12px" }}><span className="absolute inset-x-0 bottom-0 block" style={{ height: `${(100 * v) / top}%`, background: odd ? "var(--color-accent)" : "var(--color-ink)" }} /></span>
          <span className="relative block" style={{ width: 9 }}><span className="absolute inset-x-0 block" style={{ bottom: `${(100 * lo) / top}%`, height: `${(100 * (hi - lo)) / top}%`, borderTop: "2px solid #8A8375", borderBottom: "2px solid #8A8375", borderRight: "2px solid #8A8375" }} /></span></div>
          <p className="m-0 mt-2 text-sm font-semibold leading-tight" style={{ minHeight: 36 }}>{t.name}</p><p className="m-0 text-xl tabular-nums" style={{ color: odd ? "var(--color-accent)" : undefined }}>{fmt(v)}</p><p className="m-0 text-xs text-muted">{t.unit}</p><p className="m-0 mt-1 text-sm">{pc === 0 ? "as usual" : `${Math.abs(pc)}% ${pc > 0 ? "above" : "below"} usual`}</p></li>); })}</ol>
      <Slide run={run} now={day(d)}><strong>{day(d)}</strong> {d.slice(0, 4)}</Slide>
      <Note>A full tank is the most ever held since the count began: {tanks.map((t) => `${t.name.toLowerCase()} ${t.record[0].slice(0, 4)}`).join(", ")}. The bracket is the highest and lowest of the same week in the five years before; usual is their mean. Red is outside the bracket. The strategic reserve is the government&apos;s and does not follow the seasons: it held {fmt(tanks[5].weeks[0][1])} million barrels on {day(tanks[5].weeks[0][0])} {tanks[5].weeks[0][0].slice(0, 4)} and {fmt(tanks[5].weeks[N][1])} on {day(tanks[5].weeks[N][0])} {tanks[5].weeks[N][0].slice(0, 4)}. The newest week is {day(tanks[0].weeks[N][0])}. Bcf is billion cubic feet. Source: EIA; tables eia_gas_storage_weekly and eia_petroleum_stocks_weekly.</Note>
    </div>
  );
}
