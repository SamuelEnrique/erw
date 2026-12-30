// Chain 985 (session 33002): the box a niche is asked in, as every Thesis Builder direction draws it. The words are the
// page's own (lib/thesis/niche.ts, runwords.ts); Run stays off, as it is for a reviewer today.
"use client";
import { useId } from "react";
import { NICHE_LABEL } from "@/lib/thesis/niche";
import { runsOffWords } from "@/lib/thesis/runwords";
import type { Niche } from "./thesis";

export function AskBox({ niches, at, pick, wide = false, name = "Ask for a report" }: { niches: Niche[]; at: number; pick: (i: number) => void; wide?: boolean; name?: string }) {
  const id = useId();      // the box is drawn twice on direction A, one of the two hidden by the width
  return (
    <form className="bg-paper p-5" onSubmit={(e) => e.preventDefault()} aria-label={name}>
      <div className={wide ? "grid gap-x-10 gap-y-4 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.25fr)]" : "flex flex-col gap-4"}>
        <div>
          <label htmlFor={`${id}n`} className="block text-sm font-semibold">{NICHE_LABEL}</label>
          <input id={`${id}n`} key={at} type="text" maxLength={400} defaultValue={niches[at].niche} autoComplete="off" className="mt-1.5 min-h-[44px] w-full border bg-white px-3 text-[16px]" style={{ fontFamily: "var(--font-sans)" }} />
          <button type="submit" disabled className="mt-3 min-h-[44px] border border-muted bg-white px-5 text-sm text-muted">Write the report</button>
          <p className="m-0 mt-2 text-xs text-muted">{runsOffWords(0)}</p>
        </div>
        <div>
          <p className="m-0 text-sm font-semibold" id={`${id}t`}>Four niches to try</p>
          <ul className="m-0 mt-1.5 list-none border-t border-rule p-0" aria-labelledby={`${id}t`}>
            {niches.map((n, i) => (
              <li key={n.id} className="border-b border-rule">
                <button type="button" aria-pressed={i === at} onClick={() => pick(i)} className={`min-h-[44px] w-full py-2 text-left text-sm leading-snug hover:text-accent ${i === at ? "font-semibold text-accent" : "text-ink"}`}>{n.niche}</button>
              </li>
            ))}
          </ul>
        </div>
      </div>
    </form>
  );
}
