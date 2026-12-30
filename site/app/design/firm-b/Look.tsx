"use client";
// Chain 985 (session 33014), Companies direction B: one company, four numbers. It turns through the first few by itself until the reader types a name.
import { useId, useRef, useState } from "react";
import { Note, PlayButton, Say, useRun } from "../_lib/stage";
import { n0, ym } from "../_lib/infra";
import type { Firms } from "../_lib/who";

const SHOW = 5, KIND: Record<string, string> = { utility: "a utility", IPP: "an independent power producer", developer: "a developer", other: "a company", "power marketer": "a power marketer", operator: "an operator" };
export function Look({ c }: { c: Firms }) {
  const box = useRef<HTMLDivElement>(null), id = useId(), run = useRun(box, SHOW, 9000), [typed, setTyped] = useState(""), hit = c.cards.find((r) => r[0].toLowerCase() === typed.trim().toLowerCase());
  const r = hit ?? c.cards[Math.min(run.at, SHOW - 1)], grow = hit ? 1 : 1 - (1 - Math.min(1, (run.x - Math.min(run.at, SHOW - 1)) / 0.4)) ** 3, [name, kind, , states, plants, runs, owns, plans, asks] = r;
  const bars = [["Runs", runs, `${n0(plants)} ${plants === 1 ? "plant" : "plants"}`], ["Owns in plants others run", owns, "its share"], ["Is building or planning", plans, "as told to the EIA"], ["Has asked Texas to connect", asks, "requests, not promises"]] as const, max = Math.max(1, ...bars.map((b) => b[1]));
  const start = c.cards.filter((x) => typed.trim().length > 1 && x[0].toLowerCase().includes(typed.trim().toLowerCase())).slice(0, 4);
  return (
    <div ref={box}>
      <div className="flex flex-wrap items-center gap-x-4 gap-y-2"><label htmlFor={id} className="text-sm">Company</label><input id={id} list={`${id}l`} value={typed} placeholder={name} autoComplete="off" onChange={(e) => setTyped(e.target.value)} className="min-h-[44px] min-w-0 flex-1 border border-ink bg-white px-3 text-base placeholder:text-muted placeholder:opacity-100" style={{ maxWidth: 460 }} /><datalist id={`${id}l`}>{c.cards.map((x) => <option key={x[0]} value={x[0]} />)}</datalist>{!hit && <PlayButton run={run} />}</div>
      <div className="mt-2 flex min-h-[44px] flex-wrap items-center gap-2" aria-live="polite">{typed && !hit && (start.length ? start.map((x) => <button key={x[0]} type="button" onClick={() => setTyped(x[0])} className="min-h-[44px] border border-muted bg-white px-3 text-sm hover:border-accent">{x[0]}</button>) : <span className="text-sm">Not among the {c.cards.length} largest held here. The full directory has {n0(c.listed)}.</span>)}</div>
      <Say wide={46}>{name} {runs > 0 ? <>runs <span className="whitespace-nowrap tabular-nums text-accent">{n0(runs)} MW</span></> : <>runs no plant yet</>}{plans > 0 ? <> and is building or planning {n0(plans)} more</> : null}.</Say>
      <p className="m-0 mt-2 min-h-[48px] text-base sm:min-h-[24px]">It is {KIND[kind] ?? "a company"}{states[0] ? `, named in records from ${states.join(", ")}` : ""}.</p>
      <dl className="m-0 mt-5 border-t border-ink">
        {bars.map(([label, v, sub]) => <div key={label} className="border-b border-rule py-3"><dt className="flex justify-between gap-4 text-base"><span><strong className="font-semibold">{label}</strong> <span className="text-sm text-muted">{v > 0 ? sub : ""}</span></span><span className="whitespace-nowrap font-mono tabular-nums">{v > 0 ? `${n0(v)} MW` : "none held"}</span></dt><dd className="m-0 mt-2" style={{ height: 22, background: "#EFE9DC" }}><span className="block h-full" style={{ width: `${(100 * v * grow) / max}%`, background: label === "Runs" ? "var(--color-accent)" : "var(--color-ink)" }} /></dd></div>)}
      </dl>
      <Note>The bars share one scale, this company&apos;s largest number. A company is one name in EIA&apos;s list, so sister companies count apart. A planned plant can also be a request in Texas, so the four are not added. Texas is the only queue whose company names we may show. The {c.cards.length} companies are those with the most capacity, plans or requests, of {n0(c.listed)}. Directory as built in {ym(c.built)}, from EIA-860, EIA-860M and ERCOT; table company_directory.</Note>
    </div>
  );
}
