"use client";
// Chain 985 (session 33048), Data faults direction A: the thirty faults as thirty squares that sort themselves into two answers, then a short list for the region picked.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import type { Fault } from "../_lib/learn";
import { AREAS, WHAT, answer, area, who } from "../_lib/faults";

export function Usable({ faults }: { faults: Fault[] }) {
  const N = faults.length, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8200), [w, setW] = useState("all"), i = run.at, F = faults.map((f, k) => ({ f, k, a: answer(f) })), use = F.filter((q) => q.a === "use" && q.k < i), care = F.filter((q) => q.a === "care" && q.k < i), wait = F.filter((q) => q.k >= i), shown = F.filter((q) => w === "all" || area(q.f) === w), sq = (q: (typeof F)[number], c: string) => <span key={q.f[0]} className="block" style={{ width: 24, height: 24, background: c, outline: w !== "all" && area(q.f) === w ? "3px solid var(--color-ink)" : undefined, outlineOffset: 1 }} />;
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{i === 0 ? <>{N} faults in public energy data. Which figures can you still use?</> : i < N ? <>{faults[i - 1][1]}.</> : <>Of {N} faults, <span className="whitespace-nowrap tabular-nums text-accent">{use.length}</span> are kept out of ERW&apos;s figures. The other {care.length} stand as published, so read the note first.</>}</Say></div>
      <div className="mt-3 grid grid-cols-1 gap-x-10 gap-y-5 border-t border-ink pt-4 sm:grid-cols-3">{([["Not sorted yet", wait, "#E3DACA", "min-h-[56px]"], ["Use it: the fault is kept out", use, "var(--color-ink)", "min-h-[56px]"], ["Read the note first", care, "var(--color-accent)", "min-h-[56px]"]] as [string, typeof F, string, string][]).map(([t, L, c, h]) => <div key={t}><p className="m-0 flex justify-between text-base"><strong>{t}</strong><span className="font-mono tabular-nums">{L.length}</span></p><div role="img" aria-label={`${t}: ${L.length}`} className={`mt-2 flex flex-wrap content-start ${h}`} style={{ gap: 5, maxWidth: 290 }}>{L.map((q) => sq(q, c))}</div></div>)}</div>
      <div className="mt-2 flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="Where" value={w} onPick={setW} of={[["all", "Everywhere"], ...AREAS.map((q) => [q, q] as const)]} /><div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={`${i} of ${N} sorted`}><span className="inline-block w-[100px]"><strong className="tabular-nums">{i}</strong> of {N} sorted</span></Slide></div></div>
      <ol className="m-0 mt-4 list-none border-t border-ink p-0" aria-label="The faults">{shown.slice(0, w === "all" ? 6 : 12).map(({ f, a }) => <li key={f[0]} className="grid grid-cols-1 gap-x-6 border-b border-rule py-2 sm:grid-cols-[minmax(0,1fr)_170px_190px]"><span className="text-base leading-snug">{f[1]}</span><span className="text-sm text-muted">{who(f)}{f[3] ? `, ${f[3].slice(0, 4)}${f[4].slice(0, 4) === f[3].slice(0, 4) ? "" : f[4] ? ` to ${f[4].slice(0, 4)}` : " on"}` : ""}</span><span className="text-sm font-semibold" style={{ color: a === "care" ? "var(--color-accent)" : undefined }}>{WHAT[f[5]]}</span></li>)}</ol>
      {w === "all" && <p className="m-0 mt-2 text-sm text-muted">Six of {N}. Pick a region to see its own.</p>}
      <Note>A fault is kept out when the wrong values are left out, corrected, or read from another source. A table that is not rebuilt since a rule was written can still hold such a value, and the full log says which. The register holds the faults ERW has found; it is not a list of every fault there is. Source: ERW&apos;s register of data faults.</Note>
    </div>
  );
}
