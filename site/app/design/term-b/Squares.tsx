"use client";
// Chain 985 (session 33054), Terms direction B: every source a square, sorted into three heaps as the page says, in five plain sentences, what the terms are.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { Sources } from "../_lib/final";

const PER = 8, KIND: [string, string, string][] = [["public", "may be shown", "#2E2D29"], ["internal", "are kept to ourselves", "#8C1515"], ["license needed", "wait for permission", "#6B5E7A"]];
export function Squares({ sources }: { sources: Sources }) {
  const T: [string, string, string[]][] = [["", "Read this first", ["public", "internal", "license needed"]], ["These may be shown.", `${sources.by.public} of our ${sources.n} sources let us republish them, with credit.`, ["public"]], ["These may not.", `${sources.by.internal} allow our own use only. You will not find them on this site.`, ["internal"]], ["These are waiting.", `${sources.by["license needed"]} ask for written permission. Until we have it, their figures stay hidden.`, ["license needed"]], ["None of it is advice.", "The ERW is a Stanford student research project. It is not investment advice, and it may have errors or gaps.", []], ["Your questions carry no name.", "Ask records the question and the time, not who asked. An email address is used only for what you left it for.", []]];
  const N = T.length * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9400), k = run.at >= N ? 0 : Math.min(T.length - 1, Math.floor(run.at / PER)), lit = T[k][2];
  return (
    <div ref={box}>
      <div className="min-h-[164px] sm:min-h-[90px]"><Say wide={64}>{k === 0 ? <>The terms in <span className="text-accent">five sentences</span>, and {sources.n} sources you can count.</> : <><span className="text-accent">{T[k][0]}</span> {T[k][1]}</>}</Say></div>
      <div role="img" aria-label={KIND.map(([l, s]) => `${sources.by[l]} sources ${s}`).join("; ")} className="mt-3 grid items-end gap-x-10 gap-y-5 border-t border-ink pt-5 sm:grid-cols-[minmax(0,1fr)_170px_110px]">{KIND.map(([l, s, c]) => <div key={l}><div className="flex flex-wrap content-end" style={{ gap: 3 }}>{Array.from({ length: sources.by[l] }, (_, i) => <span key={i} className="block" style={{ width: "clamp(9px, 1.15vw, 15px)", height: "clamp(9px, 1.15vw, 15px)", background: lit.includes(l) ? c : "#E3DACA" }} />)}</div><p className="m-0 mt-2 text-sm leading-tight"><strong className="tabular-nums">{sources.by[l]}</strong> {s}</p></div>)}</div>
      <ol className="m-0 mt-5 grid list-none grid-cols-1 border-t border-ink p-0 sm:grid-cols-5 sm:gap-x-4">{T.slice(1).map((x, i) => <li key={x[0]}><button type="button" aria-pressed={i + 1 === k} onClick={() => run.to((i + 1) * PER)} className="min-h-[48px] w-full border-b border-rule bg-white px-0 py-1 text-left text-sm leading-tight sm:border-b-0" style={{ color: i + 1 === k ? "var(--color-accent)" : "var(--color-ink)", fontWeight: i + 1 === k ? 700 : 400 }}>{i + 1}. {x[0]}</button></li>)}</ol>
      <Slide run={run} now={k === 0 ? "the start" : T[k][0]}><span className="inline-block w-[104px]">{k === 0 ? "The start" : <>Sentence <strong className="tabular-nums">{k}</strong> of 5</>}</span></Slide>
      <Note>One square is one source: a report or a file of a publisher, or a table the ERW works out from others. News outlets are counted apart, since we link to their stories and do not copy them. The full terms and the full list stay as they are, below this.</Note>
    </div>
  );
}
