"use client";
// Chain 985 (session 33040), Large load direction B: every figure a utility has filed as under agreement, one row each, coming in by the day it was filed.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { n0, type Load } from "../_lib/more";

const M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], AT: Record<string, string> = { ercot: "Texas", pjm: "PJM", miso: "MISO", spp: "SPP", caiso: "California", elsewhere: "outside the grids", across: "three grids" };
export function Signed({ load }: { load: Load[] }) {
  const all = load.filter((l) => l[1] === "under agreement"), rows = [...all].sort((a, b) => b[2] - a[2]).slice(0, 14), seen = [...rows].sort((a, b) => a[2] - b[2]), N = rows.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), i = run.at, l = seen[i], max = rows[0][2], day = (d: string) => `${Number(d.slice(8))} ${M[Number(d.slice(5, 7)) - 1]}${d.startsWith("2026") ? "" : ` ${d.slice(0, 4)}`}`;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{l[0].replace(/ \(.*\)/, "")} says it has <span className="whitespace-nowrap tabular-nums text-accent">{n0(l[2])} MW</span> under agreement{i === N ? ", the most of any utility here." : "."}</Say></div>
      <div className="mt-3 border-t border-ink">{rows.map((r) => { const on = seen.indexOf(r) <= i; return (
        <div key={r[0]} className="grid grid-cols-[minmax(0,1fr)_74px] items-center gap-x-4 border-b border-rule py-1 sm:grid-cols-[330px_minmax(0,1fr)_74px_130px]" style={{ color: on ? undefined : "var(--color-muted)" }}><span className="text-sm leading-tight sm:text-base" style={{ fontWeight: r === l ? 700 : 400 }}>{r[0].replace(/ \(.*\)/, "")} <span className="text-xs font-normal text-muted">{AT[r[6]] ?? r[6]}</span></span><span aria-hidden="true" className="order-last col-span-2 mt-1 block sm:order-none sm:col-span-1 sm:mt-0" style={{ height: 18 }}><span className="block h-full" style={{ width: on ? `${(100 * r[2]) / max}%` : 0, minWidth: on ? 2 : 0, background: r === l ? "var(--color-accent)" : "var(--color-ink)", transition: run.calm ? undefined : "width 500ms ease" }} /></span><span className="text-right font-mono text-sm tabular-nums sm:text-base">{n0(r[2])}</span><span className="hidden text-right text-sm text-muted sm:block">{day(r[3])}</span></div>); })}</div>
      <p className="m-0 mt-3 text-base" style={{ minHeight: 48 }}><strong>{l[0].replace(/ \(.*\)/, "")}:</strong> {l[4]}{l[5] ? `; ${l[5]}` : ""}.</p>
      <Slide run={run} now={l[0]}>From the smallest to the largest</Slide>
      <Note>MW, each utility&apos;s own figure from its filing with the Securities and Exchange Commission, and the day it was filed (2026 where no year is given). The {rows.length} largest of {all.length}. &quot;Under agreement&quot; is not one thing: some count signed service, others letters or the cost of a line. Never add two: American Electric Power&apos;s figure holds AEP Texas&apos;s, Kentucky Power&apos;s and more.</Note>
    </div>
  );
}
