"use client";
// Chain 985 (session 33050), Ask ERCOT direction A: five questions already asked and answered; each types itself, then its stored answer comes. No model is called.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { MON } from "../_lib/learn";
import { TOLD, type Told } from "../_lib/final";

const PER = 10;
export function Answered({ ask }: { ask: Told[] }) {
  const N = ask.length * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), k = Math.min(ask.length - 1, Math.floor(run.at / PER)), e = ask[k], part = run.at >= N ? 1 : (run.at % PER) / 5, typed = e.q.slice(0, Math.ceil(e.q.length * Math.min(1, part))), told = part >= 1, t = TOLD[e.id], date = `${Number(e.asked.slice(8))} ${MON[Number(e.asked.slice(5, 7)) - 1]} ${e.asked.slice(0, 4)}`;
  return (
    <div ref={box}>
      <div className="border-2 border-ink bg-white px-4 py-3" style={{ minHeight: 92 }}><p className="m-0 text-xs text-muted">The question</p><p className="m-0 mt-1 text-lg leading-snug" style={{ maxWidth: "none" }}>{typed}{!told && <span aria-hidden="true" className="inline-block bg-accent" style={{ width: 2, height: 20, marginLeft: 2, verticalAlign: "text-bottom" }} />}</p></div>
      <div className="mt-4 min-h-[212px] sm:min-h-[132px]">{told ? <><Say wide={62}>{e.refusal ? <>We hold what happened, <span className="text-accent">not what will</span>. So the answer to this one is no.</> : <>{t.line} <span className="whitespace-nowrap tabular-nums text-accent">{t.unit.startsWith("USD") ? `$${e.figure}` : e.figure}</span> {t.unit.startsWith("USD") ? "a MWh" : t.unit}.</>}</Say><p className="m-0 mt-3 text-sm text-muted" style={{ maxWidth: "88ch" }}>As it was answered on {date}: {e.a}</p></> : <p className="m-0 text-sm text-muted">Looking it up.</p>}</div>
      <div role="group" aria-label="Five questions" className="mt-4 grid grid-cols-1 border-t border-ink sm:grid-cols-5 sm:gap-x-4 sm:border-0">{ask.map((q, i) => <button key={q.id} type="button" aria-pressed={i === k} onClick={() => run.to(i * PER + 5)} className="min-h-[56px] border-b border-rule bg-white px-0 py-2 text-left text-sm sm:border-b-0 sm:border-t-2 sm:border-ink" style={{ color: i === k ? "var(--color-accent)" : "var(--color-ink)", fontWeight: i === k ? 700 : 400, borderColor: i === k ? "var(--color-accent)" : undefined }}>{TOLD[q.id].short}</button>)}</div>
      <Slide run={run} now={t.short}><span className="inline-block w-[110px]">Question <strong className="tabular-nums">{k + 1}</strong> of {ask.length}</span></Slide>
      <Note>Real answers from {date}, kept as they were given. Each was checked against its table and graded right, and all four figures were worked out again from the tables on 22 December 2026 and are the same. On the page itself the box takes your own question.</Note>
    </div>
  );
}
