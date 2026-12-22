"use client";
// Chain 985 (session 33016), About direction B: everything the warehouse keeps over time, one thin line a table from its first year to its last, in
// the subjects a reader would name. The years pass and the lines grow.
import { useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import type { About } from "../_lib/about";

const END = 2026;
export function Since({ about }: { about: About }) {
  const from = about.first[0], N = END - from, box = useRef<HTMLDivElement>(null), run = useRun(box, N, 8400), y = from + run.at, all = about.subjects.flatMap((s) => s[1]), begun = all.filter((r) => r[0] <= y).length, fresh = all.filter((r) => r[1] >= END - 1).length, subjects = [...about.subjects].sort((a, b) => b[1].length - a[1].length), x = (v: number) => (100 * (v - from)) / (N + 1);
  return (
    <div ref={box}>
      <div className="min-h-[92px] sm:min-h-[48px]"><Say wide={58}>{run.at >= N ? <>{all.length} records, the oldest from {from}; <span className="whitespace-nowrap text-accent">{fresh} reach 2025 or later</span>.</> : <>By {y}, <span className="whitespace-nowrap tabular-nums text-accent">{begun} of {all.length}</span> records had begun.</>}</Say></div>
      <div className="mt-3 border-t border-ink" role="img" aria-label={`${all.length} tables by subject, each a line from its first year to its last: ${subjects.map((s) => `${s[0]} ${s[1].length}, from ${s[1][0][0]}`).join("; ")}`}>
        <div className="grid gap-x-4 sm:grid-cols-[250px_minmax(0,1fr)]"><span className="hidden sm:block" /><span className="relative mt-1.5 block text-xs" style={{ height: 18 }}>{[1920, 1940, 1960, 1980, 2000, 2020].map((d) => <span key={d} className="absolute" style={{ left: `${x(d)}%`, transform: d === 1920 ? undefined : "translateX(-50%)" }}>{d}</span>)}</span></div>
        {subjects.map(([name, v]) => (
          <div key={name} className="grid items-center gap-x-4 border-b border-rule py-0.5 sm:grid-cols-[250px_minmax(0,1fr)]">
            <span className="flex justify-between gap-3 text-sm"><span>{name}</span><span className="font-mono tabular-nums text-muted">{v.length}</span></span>
            <svg viewBox={`0 0 100 ${v.length}`} preserveAspectRatio="none" aria-hidden="true" className="block w-full" style={{ height: Math.max(8, Math.round(v.length * 0.46)) }}>{v.map(([a, b], i) => a <= y ? <rect key={i} x={x(a)} y={i} width={Math.max(0.3, x(Math.min(b, y) + 1) - x(a))} height={1.6} fill={b >= END - 1 ? "var(--color-accent)" : "var(--color-ink)"} /> : null)}</svg>
          </div>
        ))}
      </div>
      <p className="m-0 mt-2 flex flex-wrap gap-x-6 gap-y-1 text-sm"><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-accent" style={{ width: 18, height: 6 }} />Reaches 2025 or later</span><span className="flex items-center gap-2"><span aria-hidden="true" className="inline-block bg-ink" style={{ width: 18, height: 6 }} />Ends before that</span></p>
      <Slide run={run} now={String(y)}>To <strong>{y}</strong></Slide>
      <Note>One line a table, from the first year it holds to the last; a forecast is cut at {END}. Tables of single events, of plants and companies, and of one day&apos;s state have no span and are not drawn: {about.listed} tables in all may be shown. A table is filed under the subjects the catalogue gives it, power by the words in its name, so the parts are a guide and not a count to quote. Counted from the catalogue of {about.newest.slice(0, 10)}.</Note>
    </div>
  );
}
