"use client";
// Chain 985 (session 33027), Where and when direction A: twelve months across, 24 hours down, darker the more often the price fell below zero. The months
// fill one by one.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { hour } from "../_lib/infra";
import { FULL, type Spare } from "../_lib/where";

const tone = (p: number | null) => (p === null ? "#FFFFFF" : p <= 0 ? "#F3EEE3" : p < 10 ? "#EBD6CF" : p < 25 ? "#D9A9A0" : p < 50 ? "#B5534F" : "var(--color-accent)"), KEY: [string, string][] = [["never", "#F3EEE3"], ["under 10%", "#EBD6CF"], ["to 25%", "#D9A9A0"], ["to 50%", "#B5534F"], ["half the time or more", "var(--color-accent)"]];
// the data runs January to November 2026, with December 2025 in December's place: drawn in the order they happened
const ORDER = [11, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], name = (n: string) => n.replace(/^The /, "the ");
export function Calendar({ spare }: { spare: Spare[] }) {
  const [id, setId] = useState("caiso:TH_SP15_GEN-APND"), P = spare.find((s) => s[0] === id)!, box = useRef<HTMLDivElement>(null), run = useRun(box, 12, 8400), k = run.at, sh = (m: number, h: number) => (P[4][m][h] ? (100 * P[3][m][h]) / P[4][m][h] : null), neg = (m: number) => P[3][m].reduce((s, v) => s + v, 0), tot = ORDER.reduce((s, m) => s + neg(m), 0), heldAll = P[4].flat().reduce((s, v) => s + v, 0), seen = ORDER.slice(0, k).reduce((s, m) => s + neg(m), 0), best = ORDER.reduce((a, m) => (neg(m) > neg(a) ? m : a), ORDER[0]), hrs = Array.from({ length: 24 }, (_, h) => P[3].reduce((s, m) => s + m[h], 0)), peak = hrs.indexOf(Math.max(...hrs));
  return (
    <div ref={box}>
      <div className="min-h-[152px] sm:min-h-[90px]"><Say wide={58}>{k >= 12 ? <>In {name(P[1])}, power was below zero for <span className="whitespace-nowrap tabular-nums text-accent">{tot.toLocaleString("en-US")} hours</span> in a year, most of all in {FULL[best]} and at {hour(peak)}{hour(peak).endsWith(".") ? "" : "."}</> : <>By the end of {FULL[ORDER[Math.max(0, k - 1)]]}, power in {name(P[1])} had been below zero for <span className="whitespace-nowrap tabular-nums text-accent">{seen.toLocaleString("en-US")} hours</span>.</>}</Say></div>
      <div className="mt-3 flex gap-2"><div aria-hidden="true" className="relative text-right text-xs text-muted" style={{ flex: "0 0 48px" }}>{[0, 6, 12, 18].map((h) => <span key={h} className="absolute right-0" style={{ top: `${(100 * h) / 24}%` }}>{hour(h)}</span>)}</div>
        <div role="img" aria-label={`${P[1]}: hours below zero by month: ${ORDER.map((m) => `${FULL[m]} ${neg(m)}`).join(", ")}`} className="grid min-w-0 flex-1" style={{ gridTemplateColumns: "repeat(12, minmax(0, 1fr))", columnGap: 3, height: "clamp(260px, 29vw, 340px)" }}>{ORDER.map((m, q) => <span key={m} className="flex flex-col" style={{ gap: 1 }}>{Array.from({ length: 24 }, (_, h) => <span key={h} className="block flex-1" style={{ background: q < k ? tone(sh(m, h)) : "#FAF7F1" }} />)}</span>)}</div></div>
      <div aria-hidden="true" className="mt-1 grid text-center text-xs" style={{ gridTemplateColumns: "repeat(12, minmax(0, 1fr))", marginLeft: 56 }}>{ORDER.map((m) => <span key={m}>{FULL[m].slice(0, 3)}</span>)}</div>
      <ul className="m-0 mt-2 flex list-none flex-wrap gap-x-6 gap-y-1 p-0 text-sm"><li>Below zero:</li>{KEY.map(([w, c]) => <li key={w} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: c, border: "1px solid #DDD3C2" }} />{w}</li>)}</ul>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Where" value={id} onPick={(v) => { setId(v); run.restart(); }} of={spare.map((s) => [s[0], s[1]] as const)} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={k >= 12 ? "The whole year" : FULL[ORDER[Math.max(0, k - 1)]]}><strong>{k >= 12 ? "The whole year" : FULL[ORDER[Math.max(0, k - 1)]]}</strong></Slide></div></div>
      <Note>December 2025 to November 2026, {heldAll.toLocaleString("en-US")} hours held. The wholesale price at the grid&apos;s hub, not a bill: few customers can buy at it. Real-time prices; for the Plains, day-ahead prices since January. The place&apos;s own clock{P[2] === "ERCOT" ? ", without summer time" : ""}. New York, New England, PJM and the Midwest are not here: their prices need a license to show. Sources: ERCOT, CAISO, SPP.</Note>
    </div>
  );
}
