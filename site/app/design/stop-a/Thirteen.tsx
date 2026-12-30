"use client";
// Chain 985 (session 33062), one stop of the tour, direction A: the stop shows what it is about: thirteen regions, what makes their power, one named at a time.
import { useRef } from "react";
import { SiteLink } from "@/components/SiteLink";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { SOURCE, type Mix } from "../_lib/last";

const PER = 10;
export function Thirteen({ mix, names }: { mix: Mix; names: Record<string, string> }) {
  const top = (r: string) => Object.entries(mix[r].share).filter(([s]) => SOURCE.some((x) => x[0] === s)).sort((a, b) => b[1] - a[1])[0], word = (s: string) => SOURCE.find((x) => x[0] === s)![1];
  const R = Object.keys(mix).sort((a, b) => SOURCE.findIndex((x) => x[0] === top(a)[0]) - SOURCE.findIndex((x) => x[0] === top(b)[0]) || top(b)[1] - top(a)[1]), N = (R.length + 1.5) * PER, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 9600), k = Math.min(R.length - 1, Math.floor(run.at / PER)), end = run.at >= R.length * PER, r = R[k], [s, v] = top(r), gas = R.filter((q) => top(q)[0] === "natural_gas").length, cap = names[r][0].toUpperCase() + names[r].slice(1);
  return (
    <div ref={box}>
      <div className="min-h-[126px] sm:min-h-[90px]"><Say wide={62}>{end ? <>Gas leads in <span className="text-accent">{gas} of {R.length}</span> regions. Pick one of the others and see why.</> : <>{cap}: <span className="text-accent">{word(s)}</span> made {v.toFixed(0)} of every 100 MWh.</>}</Say></div>
      <ul className="m-0 mt-3 list-none border-t border-ink p-0 pt-3">{R.map((q, i) => <li key={q} className="grid items-center gap-x-3 sm:gap-x-4" style={{ gridTemplateColumns: "minmax(104px, 150px) minmax(0, 1fr)", height: 30 }}><span className="text-sm" style={{ fontWeight: i === k && !end ? 700 : 400 }}>{names[q].replace(/^the /, "")}</span><span className="flex h-[22px]" role="img" aria-label={SOURCE.map(([x, w]) => `${w} ${(mix[q].share[x] ?? 0).toFixed(0)} percent`).join(", ")} style={{ outline: i === k && !end ? "2px solid #2E2D29" : "none", outlineOffset: 2 }}>{SOURCE.map(([x, , c]) => { const main = top(q)[0] === x, on = end ? true : i < k ? main : i === k; return <span key={x} className="block" style={{ width: `${mix[q].share[x] ?? 0}%`, background: on || i <= k ? c : "#F4EEE3" }} />; })}</span></li>)}</ul>
      <p className="m-0 mt-3 flex flex-wrap gap-x-5 gap-y-1 text-sm" style={{ maxWidth: "none" }}>{SOURCE.map(([x, w, c]) => <span key={x}><span aria-hidden="true" className="mr-2 inline-block h-3 w-4 align-middle" style={{ background: c }} />{w}</span>)}</p>
      <div className="mt-4 flex flex-wrap items-center gap-x-6 gap-y-2"><SiteLink href="/grid" className="flex min-h-[48px] items-center no-underline"><span className="flex min-h-[48px] items-center px-6 text-base font-semibold" style={{ background: "var(--color-accent)", color: "#FFFFFF" }}>Open the regions</span></SiteLink><SiteLink href="/tour/9" className="link-body flex min-h-[48px] items-center text-base">Next: a storm across the country</SiteLink></div>
      <Slide run={run} now={names[r]}><span className="inline-block w-[130px]">{names[r].replace(/^the /, "")}</span></Slide>
      <Note>Shares of each region&apos;s net generation, January to December, each month the newest one held (some regions miss months, so a few are of 2024 or 2025). Net generation leaves out what batteries give back. EIA, Form EIA-930.</Note>
    </div>
  );
}
