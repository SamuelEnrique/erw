"use client";
// Chain 997 (session 41009): the chart of /design/labs. One bar a run, its whole length the questions asked, split into
// right (ink), wrong (cardinal, the part a buyer should look at first) and declined (the light chart grey). The words
// of each run stand beside its bar, so no legend is needed and no reader depends on color. Hover, touch or the arrow keys show
// the run's card; the table under the chart holds the same figures. Colors are tokens (docs/brand.md, section 6).
import { useState, type KeyboardEvent } from "react";

export type Run = { arm: string; run: string; of: number; right: number; sure: number; unsure: number; declined: number };
export const wrong = (r: Run) => r.sure + r.unsure;
export const PARTS = [
  { key: "right", name: "Right", fill: "var(--color-ink)", n: (r: Run) => r.right },
  { key: "wrong", name: "Wrong", fill: "var(--color-accent)", n: wrong },
  { key: "declined", name: "Declined", fill: "var(--chart-light)", n: (r: Run) => r.declined },
] as const;

export function ArmBars({ runs, label }: { runs: Run[]; label: string }) {
  const [on, setOn] = useState<number | null>(null);
  const key = (e: KeyboardEvent<HTMLDivElement>) => {
    const last = runs.length - 1;
    const next = e.key === "ArrowDown" ? Math.min(last, (on ?? -1) + 1) : e.key === "ArrowUp" ? Math.max(0, (on ?? runs.length) - 1)
      : e.key === "Home" ? 0 : e.key === "End" ? last : e.key === "Escape" ? null : undefined;
    if (next === undefined) return;
    e.preventDefault();
    setOn(next);
  };
  return (
    <div role="group" tabIndex={0} aria-label={`${label}. Up and down arrows read each run.`} onKeyDown={key} onMouseLeave={() => setOn(null)} onBlur={() => setOn(null)}>
      {runs.map((r, i) => (
        <div key={r.arm + r.run} data-run={r.arm} className={`relative ${i > 0 && runs[i - 1].arm !== r.arm ? "mt-5" : i > 0 ? "mt-1.5" : ""}`} onMouseEnter={() => setOn(i)} onClick={() => setOn(i)}>
          {i === 0 || runs[i - 1].arm !== r.arm ? <p className="mb-1 text-sm font-medium text-ink">{r.arm}</p> : null}
          <div className="flex items-center gap-3">
            <div className="flex h-5 min-w-0 flex-1 gap-[2px]" aria-hidden="true">
              {PARTS.map((p) => (p.n(r) > 0 ? <div key={p.key} data-part={p.key} style={{ flexGrow: p.n(r), flexBasis: 0, background: p.fill }} /> : null))}
            </div>
            <span className="w-[11ch] shrink-0 whitespace-nowrap font-mono text-sm text-ink">{r.right} of {r.of}</span>
          </div>
          {on === i ? (
            <div role="status" className="pointer-events-none absolute left-0 top-full z-10 mt-1 w-[260px] border border-rule bg-paper px-3 py-2 text-xs text-ink">
              <div>{r.arm}{r.run ? `, ${r.run}` : ""}</div>
              {PARTS.map((p) => <div key={p.key} className="flex justify-between gap-4"><span>{p.name}</span><span className="font-mono">{p.n(r)}</span></div>)}
            </div>
          ) : null}
        </div>
      ))}
    </div>
  );
}
