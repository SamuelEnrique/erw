"use client";
// Chain 985 (session 33061), a problem set, direction A: the five questions of "Know your grid" as five short races, Texas against California, each with its answer.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { figs, figure, type Sheet } from "../_lib/last";

/** by the question's id on the sheet: the short form, and which of the answer's figures are Texas's and California's */
const SHORT: Record<string, [string, string, number, number]> = { a4: ["Whose power is cleaner?", "CO2 for each MWh made", 0, 1], a3: ["Whose batteries work harder?", "Power batteries gave back in a day", 0, 1], a1: ["Whose peak is higher?", "The highest hour of a day", 0, 1], a2: ["Who leans more on gas?", "Share of the day's power made from gas", 0, 1], a5: ["Do batteries carry Texas?", "Share of the day's demand that batteries gave back", 0, -1] };
const PER = 40;
export function Compare({ sheet }: { sheet: Sheet }) {
  const Q = sheet.questions, N = Q.length * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9700), k = Math.min(Q.length - 1, Math.floor(run.at / PER)), u = run.at >= N ? 1 : (run.x - k * PER) / PER, q = Q[k], f = figs(q.answer), [short, what, a, b] = SHORT[q.id], tx = f[a], ca = b >= 0 ? f[b] : null, grow = Math.min(1, Math.max(0, (u - 0.28) / 0.3)), told = u > 0.6, max = ca ? Math.max(tx[0], ca[0]) : 100;
  const verdict: Record<string, string> = { a4: `California, with ${figure(ca ?? tx)} against ${figure(tx)}.`, a3: `California's, by ${figure(f[2] ?? tx).replace(" times", "")} times.`, a1: `Texas's, by ${figure(f[2] ?? tx).replace(" times", "")} times.`, a2: `Nearly level: ${figure(tx)} in Texas, ${figure(ca ?? tx)} in California.`, a5: `Not yet: ${figure(tx)} of the day's demand.` };
  const bar = (name: string, v: [number, string], c: string) => <div className="grid items-center gap-x-4 gap-y-1 py-2 sm:grid-cols-[110px_minmax(0,1fr)]"><span className="text-base font-semibold">{name}</span><span className="flex items-center gap-x-3"><span className="block h-[44px]" style={{ width: `${Math.max(0.4, (v[0] / max) * 72 * grow)}%`, background: c }} /><span className="whitespace-nowrap text-base tabular-nums" style={{ visibility: grow >= 1 ? "visible" : "hidden" }}>{figure(v)}</span></span></div>;
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{short} {told && <span className="text-accent">{verdict[q.id]}</span>}</Say></div>
      <div className="mt-3 border-t border-ink pt-4" style={{ minHeight: 172 }}><p className="m-0 mb-1 text-sm text-muted">{what}</p>{bar("Texas", tx, "#8C1515")}{ca ? bar("California", ca, "#2E2D29") : <p className="m-0 text-sm text-muted">The whole day&apos;s demand would fill this line.</p>}</div>
      <p className="m-0 mt-2 min-h-[52px] text-base" style={{ maxWidth: "72ch", visibility: told ? "visible" : "hidden" }}><strong>Why it matters.</strong> {q.why}</p>
      <ol className="m-0 mt-3 grid list-none grid-cols-1 border-t border-ink p-0 sm:grid-cols-5 sm:gap-x-4">{Q.map((x, i) => <li key={x.id}><button type="button" aria-pressed={i === k} onClick={() => run.to(i * PER + PER - 1)} className="min-h-[52px] w-full border-b border-rule bg-white px-0 py-1 text-left text-sm leading-tight sm:border-b-0" style={{ color: i === k ? "var(--color-accent)" : "var(--color-ink)", fontWeight: i === k ? 700 : 400 }}>{i + 1}. {SHORT[x.id][0]}</button></li>)}</ol>
      <div className="mt-3 flex flex-wrap gap-x-8 gap-y-1"><SiteLink href={`/learn/problems/${sheet.slug}`} className="link-body flex min-h-[44px] items-center text-base">The student&apos;s sheet</SiteLink><SiteLink href={`/learn/problems/${sheet.slug}?teacher=1`} className="link-body flex min-h-[44px] items-center text-base">The teacher&apos;s copy, step by step</SiteLink></div>
      <Slide run={run} now={`question ${k + 1}: ${short}`}><span className="inline-block w-[112px]">Question <strong className="tabular-nums">{k + 1}</strong> of {Q.length}</span></Slide>
      <Note>&ldquo;{sheet.title}&rdquo;, the edition of 21 November 2026. The first two questions and the last are about 14 November 2026, the others about 19 November. The sheet asks each in full and says which table to open. EIA, Form EIA-930; California ISO for its batteries; the ERW&apos;s carbon intensity.</Note>
    </div>
  );
}
