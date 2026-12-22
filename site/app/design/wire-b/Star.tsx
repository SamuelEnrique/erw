"use client";
// Chain 985 (session 33032), Grid network direction B: one grid in the middle, its neighbors around it by name; each line is as thick as the power on it and
// its marks run the way the power runs, hour by hour through one week.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { GRID, NEAR, gw, lower, when, type NetW } from "../_lib/next";

export function Star({ net, from }: { net: NetW; from: string }) {
  const [g, setG] = useState("PJM"), N = 167, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9400), i = run.at, T = net[g].with, w = when(from, i), size = (k: string) => T[k].reduce<number>((s, v) => s + Math.abs(v ?? 0), 0) / 168, ks = Object.keys(T).filter((k) => size(k) >= 5), max = Math.max(...Object.values(net).flatMap((n) => Object.values(n.with).flatMap((v) => v.map((q) => Math.abs(q ?? 0))))), v = (k: string) => T[k][i] ?? 0, total = ks.reduce((s, k) => s + v(k), 0), big = ks.reduce((a, k) => (Math.abs(v(k)) > Math.abs(v(a)) ? k : a), ks[0]), me = lower(GRID[g]);
  // the neighbors in a ring, the largest trades set apart from each other
  const order = [...ks].sort((a, b) => size(b) - size(a)).reduce<string[]>((r, k, j) => (j % 2 ? [...r, k] : [k, ...r]), []), at = (k: string) => { const a = (2 * Math.PI * (order.indexOf(k) + 0.5)) / order.length - Math.PI / 2; return { x: 50 + 35 * Math.cos(a), y: 50 + 41 * Math.sin(a) }; };
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={60}>{w.day} at {w.hour}, {me} {total >= 0 ? "sent out" : "took in"} <span className="whitespace-nowrap tabular-nums text-accent">{gw(total)} GW</span> net. Its busiest border was with {lower(NEAR[big])}: {gw(v(big))} {v(big) >= 0 ? "out" : "in"}.</Say></div>
      <div className="relative mt-3 border-y border-rule" style={{ height: "clamp(360px, 34vw, 420px)" }}>
        <svg role="img" aria-label={`${GRID[g]}, ${w.day} ${w.hour}: ${ks.map((k) => `${gw(v(k))} GW ${v(k) >= 0 ? "to" : "from"} ${lower(NEAR[k])}`).join(", ")}`} className="absolute inset-0 h-full w-full">{ks.map((k) => { const p = at(k), q = v(k), t = Math.max(1.5, (46 * Math.abs(q)) / max), out = q >= 0; return <g key={k}><line x1="50%" y1="50%" x2={`${p.x}%`} y2={`${p.y}%`} stroke={out ? "var(--color-accent)" : "var(--color-ink)"} strokeWidth={t} opacity={0.28} /><line x1="50%" y1="50%" x2={`${p.x}%`} y2={`${p.y}%`} stroke={out ? "var(--color-accent)" : "var(--color-ink)"} strokeWidth={t} strokeDasharray="7 15" strokeDashoffset={run.calm || run.ended ? 0 : (out ? -1 : 1) * run.x * 9} /></g>; })}</svg>
        <span className="absolute flex items-center justify-center rounded-full text-center text-sm font-semibold leading-tight" style={{ left: "50%", top: "50%", width: 104, height: 104, transform: "translate(-50%, -50%)", background: "#FFFFFF", border: "2px solid var(--color-ink)", padding: 6 }}>{GRID[g]}</span>
        {ks.map((k) => { const p = at(k), q = v(k); return <span key={k} className="absolute block whitespace-nowrap px-1.5 py-0.5 text-center text-xs leading-tight sm:text-sm" style={{ left: `${p.x}%`, top: `${p.y}%`, transform: "translate(-50%, -50%)", background: "#FFFFFF", border: `1px solid ${k === big ? "var(--color-ink)" : "#DDD3C2"}` }}>{NEAR[k].replace(/^The /, "")} <strong className="whitespace-nowrap tabular-nums" style={{ color: q >= 0 ? "var(--color-accent)" : undefined }}>{gw(q)}</strong></span>; })}</div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-6 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 12, height: 12 }} />out</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 12, height: 12 }} />in</span><span className="text-muted">GW</span></p>
      <div className="flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Grid" value={g} onPick={(q) => { setG(q); run.restart(); }} of={Object.entries(GRID)} /><div className="min-w-0 flex-1" style={{ flexBasis: 420 }}><Slide run={run} now={`${w.day} ${w.date}, ${w.hour}`}><span className="inline-block w-[196px]"><strong>{w.day}</strong> {w.date}, {w.hour}</span></Slide></div></div>
      <Note>Metered power over each border, 12 to 19 December 2026, the newest whole week held. Eastern time. The names are short ones for the neighboring grid operators; borders that averaged under 5 MW are left out. Around the ring, not a map. Metered flow, not contracts. Source: EIA, Form 930; table eia930_all_interchange.</Note>
    </div>
  );
}
