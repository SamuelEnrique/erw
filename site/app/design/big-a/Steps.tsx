"use client";
// Chain 985 (session 33040), Large load direction A: one utility's own figures at each stage, drawn to one scale as squares; the stages pass from what was asked
// to what is in service. The figures are never added.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { SiteLink } from "@/components/SiteLink";
import { n0, type Load } from "../_lib/more";

const ORDER = ["asked", "in study", "under agreement", "in service"], SAY: Record<string, string> = { asked: "has been asked for", "in study": "has studied, or is studying,", "under agreement": "has under agreement", "in service": "has already connected" };
export function Steps({ load }: { load: Load[] }) {
  const by = new Map<string, Load[]>(); load.forEach((l) => by.set(l[0], [...(by.get(l[0]) ?? []), l]));
  const names = [...by.keys()].filter((c) => by.get(c)!.length >= 3).sort((a, b) => Math.max(...by.get(b)!.map((l) => l[2])) - Math.max(...by.get(a)!.map((l) => l[2]))), [c, setC] = useState(names[0]), L = [...by.get(c)!].sort((a, b) => ORDER.indexOf(a[1]) - ORDER.indexOf(b[1])), N = L.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 7600), i = Math.min(N, run.at), l = L[i], max = Math.max(...L.map((q) => q[2])), side = (mw: number) => 100 * Math.sqrt(mw / max), day = (d: string) => { const q = new Date(`${d}T00:00:00Z`); return `${q.getUTCDate()} ${["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][q.getUTCMonth()]} ${q.getUTCFullYear()}`; };
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{c} {SAY[l[1]]} <span className="whitespace-nowrap tabular-nums text-accent">{n0(l[2])} MW</span>{l[1] === "in service" ? "." : " of large load."}</Say></div>
      <div className="mt-3 grid gap-x-10 gap-y-4 border-t border-ink pt-4 sm:grid-cols-[320px_minmax(0,1fr)]">
        <div role="img" aria-label={`${c}, to one scale: ${L.map((q) => `${q[1]} ${n0(q[2])} MW`).join("; ")}`} className="relative" style={{ width: "min(100%, 320px)", aspectRatio: "1 / 1", background: "#F9F6F0" }}>{L.map((q, k) => <span key={q[1]} className="absolute bottom-0 left-0 block" style={{ width: `${side(q[2])}%`, height: `${side(q[2])}%`, opacity: k <= i ? 1 : 0, transition: run.calm ? undefined : "opacity 400ms", background: k === i ? "var(--color-accent)" : k < i ? "#EAD5CE" : "transparent", border: "1px solid #FFFFFF", zIndex: Math.round(1000 - side(q[2]) * 10) }} />)}</div>
        <ol className="m-0 list-none p-0">{L.map((q, k) => <li key={q[1]} className="border-b border-rule py-2.5" style={{ color: k <= i ? undefined : "var(--color-muted)" }}><p className="m-0 flex items-baseline justify-between gap-4 text-base" style={{ fontWeight: k === i ? 700 : 400, maxWidth: "none" }}><span>{q[1][0].toUpperCase() + q[1].slice(1)}</span><span className="font-mono tabular-nums">{n0(q[2])} MW</span></p><p className="m-0 text-sm text-muted" style={{ maxWidth: "none" }}>{q[4][0].toUpperCase() + q[4].slice(1)}{q[5] ? `. ${q[5][0].toUpperCase() + q[5].slice(1)}` : ""}. <SiteLink href={q[7]} className="link-body">Filed {day(q[3])}</SiteLink></p></li>)}</ol></div>
      <div className="mt-2 flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Utility" value={c} onPick={(q) => { setC(q); run.restart(); }} of={names.map((q) => [q, q] as const)} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={l[1]}><strong className="inline-block w-[130px]">{l[1][0].toUpperCase() + l[1].slice(1)}</strong></Slide></div></div>
      <Note>Each figure is the utility&apos;s own, from its filing with the Securities and Exchange Commission. The squares are to one scale. Never add two: the same project can stand at two stages, or in two companies&apos; figures. The utilities with three stages or more in their filings.</Note>
    </div>
  );
}
