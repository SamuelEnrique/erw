"use client";
// Chain 985 (session 33037), Storage direction A: the batteries still running at the end of each year, a column a year, then the ones planned, drawn open.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { g1, type Store } from "../_lib/more";

export function Pile({ store }: { store: Store }) {
  const Y = store.years, P = store.planned.filter((p) => Number(p[0]) <= 2029), N = Y.length + P.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8600), i = run.at, now = store.us[store.us.length - 1], pile = P.map((_, k) => P.slice(0, k + 1).reduce((s, q) => s + q[1], 0)), build = P.map((_, k) => P.slice(0, k + 1).reduce((s, q) => s + q[2], 0)), max = now + pile[pile.length - 1], past = i < Y.length, k = i - Y.length, last = Y.length - 1;
  const cols = [...Y.map((y, q) => ({ y: q === last ? "Oct 2026" : y, a: store.us[q], b: 0, c: 0 })), ...P.map((p, q) => ({ y: p[0] === "2026" ? "by Dec" : p[0], a: now, b: build[q], c: pile[q] - build[q] }))];
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{past ? <>{i === last ? "In October 2026" : `At the end of ${Y[i]}`}, the country&apos;s batteries could give <span className="whitespace-nowrap tabular-nums text-accent">{g1(store.us[i])} GW</span>{i > 0 ? `, ${(store.us[i] / store.us[i - 1]).toFixed(1)} times the year before.` : "."}</> : <>By the end of {P[k][0]}, owners plan <span className="whitespace-nowrap tabular-nums text-accent">{g1(pile[k])} GW</span> more. Of that, {g1(build[k])} is being built.</>}</Say></div>
      <div role="img" aria-label={`Batteries running: ${Y.map((y, q) => `${y} ${g1(store.us[q])}`).join(", ")} GW; planned by 2029: ${g1(pile[pile.length - 1])} GW more`} className="mt-3 flex items-end border-b border-ink" style={{ height: "clamp(230px, 26vw, 300px)", gap: 5 }}>{cols.map((c, q) => <span key={c.y} className="flex min-w-0 flex-1 flex-col-reverse" style={{ height: "100%", opacity: q <= i ? 1 : 0, transition: run.calm ? undefined : "opacity 250ms" }}><span className="block" style={{ height: `${(100 * c.a) / max}%`, background: q > last ? "#A39C8D" : "var(--color-ink)" }} /><span className="block" style={{ height: `${(100 * c.b) / max}%`, background: "var(--color-accent)" }} /><span className="block" style={{ height: `${(100 * c.c) / max}%`, background: "repeating-linear-gradient(135deg, #D9A9A2 0 4px, #FFFFFF 4px 8px)" }} /></span>)}</div>
      <div aria-hidden="true" className="mt-1 flex text-xs" style={{ gap: 5 }}>{cols.map((c, q) => <span key={c.y} className="min-w-0 flex-1 text-center" style={{ fontWeight: q === i ? 700 : 400 }}><span className="hidden sm:inline">{c.y}</span><span className="sm:hidden">{q === last ? "now" : q === last + 1 ? "" : c.y.slice(2)}</span></span>)}</div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-6 text-sm">{[["running", "var(--color-ink)"], ["being built", "var(--color-accent)"], ["planned", "repeating-linear-gradient(135deg, #D9A9A2 0 3px, #FFFFFF 3px 6px)"]].map(([w, c]) => <span key={w} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 12, height: 12, background: c }} />{w}</span>)}</p>
      <Slide run={run} now={past ? Y[i] : `Planned, ${P[k][0]}`}><span className="inline-block w-[130px]"><strong>{past ? (i === last ? "October 2026" : Y[i]) : P[k][0]}</strong>{past ? "" : ", planned"}</span></Slide>
      <Note>Nameplate power of every battery of 1 MW or more that EIA lists as running in October 2026, by the year it began; a battery since retired is not counted. They hold {g1(store.mwh)} GWh, {(store.mwh / now).toFixed(1)} hours at full power. A plan is the owner&apos;s own date, and dates slip. Source: EIA, Form 860M, October 2026.</Note>
    </div>
  );
}
