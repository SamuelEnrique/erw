"use client";
// Chain 985 (session 33047), Policy for one state direction B: one state's newest records on a line of days, newest last; each opens as the line reaches it.
import { useRef, useState } from "react";
import { SiteLink } from "@/components/SiteLink";
import where from "@/data/design985/where.json";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import type { States } from "../_lib/where";
import { BODY, dayOf, type Pol } from "../_lib/learn";

const NAMES = where.states as unknown as States, T = (d: string) => Date.parse(`${d}T00:00:00Z`);
export function Latest({ pol, to }: { pol: Pol; to: string }) {
  const [s, setS] = useState("TX"), R = [...pol[s].new].sort((a, b) => (a[0] < b[0] ? -1 : 1)), N = R.length - 1, box = useRef<HTMLDivElement>(null), run = useRun(box, Math.max(1, N), 8400), i = Math.min(N, run.at), r = R[i], a = T(R[0][0]), z = T(to), x = (d: string) => (z === a ? 100 : (100 * (T(d) - a)) / (z - a)), name = (k: string) => NAMES[k.toLowerCase()].name, cut = (t: string) => (t.length > 165 ? `${t.replace(/\s+\S*$/, "")} ...` : t), bodies = [...new Set(R.map((q) => q[1]))];
  return (
    <div ref={box}>
      <div className="min-h-[182px] sm:min-h-[90px]"><Say wide={62}>{name(s)}, <span className="whitespace-nowrap text-accent">{dayOf(r[0])}</span>: {/^[aeiou]/.test(r[2]) ? "an" : "a"} {r[2]} from the {BODY[r[1]] ?? r[1]}.</Say></div>
      <div role="img" aria-label={`${name(s)}: ${R.map((q) => `${dayOf(q[0])} ${q[0].slice(0, 4)}, ${q[2]}, ${BODY[q[1]] ?? q[1]}`).join("; ")}`} className="relative mt-4" style={{ height: 14 + bodies.length * 26 }}>{bodies.map((k, j) => <span key={k} className="absolute inset-x-0 block border-b border-rule" style={{ top: 14 + j * 26 }} />)}{R.map((q, k) => <span key={q[4] + k} className="absolute block rounded-full" style={{ left: `calc((100% - 16px) * ${x(q[0]) / 100})`, top: 6 + bodies.indexOf(q[1]) * 26, width: 16, height: 16, background: k === i ? "var(--color-accent)" : k < i ? "var(--color-ink)" : "#FFFFFF", border: `2px solid ${k <= i ? "transparent" : "#A39C8D"}` }} />)}</div>
      <div aria-hidden="true" className="flex justify-between text-xs"><span>{dayOf(R[0][0])} {R[0][0].slice(0, 4)}</span><span>{dayOf(to)} {to.slice(0, 4)}</span></div>
      <p className="m-0 mt-1 text-xs text-muted" style={{ maxWidth: "none" }}>One line for each: {bodies.map((k) => BODY[k] ?? k).join("; ")}.</p>
      <ol className="m-0 mt-4 list-none border-t border-ink p-0">{[...R].reverse().map((q) => { const k = R.indexOf(q), on = k <= i; return <li key={q[4] + k} className="grid grid-cols-1 gap-x-6 border-b border-rule py-2 sm:grid-cols-[130px_minmax(0,1fr)]" style={{ boxShadow: k === i ? "inset 4px 0 0 var(--color-accent)" : undefined, paddingLeft: 14 }}><span className="text-sm tabular-nums" style={{ color: on ? undefined : "var(--color-muted)", fontWeight: k === i ? 700 : 400 }}>{dayOf(q[0])}</span><span className="text-sm leading-snug sm:text-base"><SiteLink href={q[4]} className="link-body">{cut(q[3])}</SiteLink></span></li>; })}</ol>
      <div className="mt-2 flex flex-wrap items-center gap-x-10 gap-y-2"><Choose label="State" value={s} onPick={(q) => { setS(q); run.restart(); }} of={Object.keys(pol).map((k) => [k, name(k)] as const).sort((p, q) => p[1].localeCompare(q[1]))} />{N > 0 && <div className="min-w-0 flex-1" style={{ flexBasis: 380 }}><Slide run={run} now={dayOf(r[0])}><strong className="inline-block w-[116px]">{dayOf(r[0])}</strong></Slide></div>}</div>
      <Note>The newest records that name the state, up to six of {pol[s].n} held, each with the title its agency gave it; a title of more than 165 letters is cut. Most come from federal agencies, so a bill in the state&apos;s own legislature is usually not here. Source: the Federal Register and the agencies&apos; own pages, as the policy monitor holds them.</Note>
    </div>
  );
}
