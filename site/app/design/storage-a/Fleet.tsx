"use client";
// Chain 985 (session 33009), Storage direction A: every grid's batteries at each month's end since 2015, by power or by the energy they
// hold. The two measures have two winners, and the switch between them is the point.
import { useRef, useState } from "react";
import { Note, Pick, Say, Slide, useRun } from "../_lib/stage";
import { n0, ym, type Fleet as F } from "../_lib/infra";

export function Fleet({ f }: { f: F }) {
  const box = useRef<HTMLDivElement>(null);
  const run = useRun(box, f.months.length - 1, 8800), [by, setBy] = useState<"mw" | "mwh">("mw"), i = run.at, m = f.months[i];
  const us = f.grids.find((g) => g.id === "total")!, end = f.months.length - 1, parts = f.grids.filter((g) => g.id !== "total").sort((a, b) => (b.mw[end] ?? 0) - (a.mw[end] ?? 0)), max = Math.max(...parts.flatMap((g) => g[by]).map((v) => v ?? 0));
  const at = (g: F["grids"][number]) => { const a = g[by][i] ?? 0, b = g[by][Math.min(i + 1, f.months.length - 1)] ?? a; return a + (b - a) * (run.x - i); };
  const total = us[by][i] ?? 0, top = [...parts].sort((a, b) => (b[by][i] ?? 0) - (a[by][i] ?? 0))[0], unit = by === "mw" ? "MW" : "MWh";
  const where = (s: string) => (s.startsWith("Outside") ? "the land outside the grid operators" : s);
  const lasts = (id: string) => { const g = f.grids.find((x) => x.id === id)!, p = g.mw[i] ?? 0; return p >= 100 ? (g.mwh[i] ?? 0) / p : null; }, tx = lasts("ercot"), ca = lasts("caiso");
  return (
    <div ref={box}>
      <Say wide={46}>At the end of {ym(m)} the US had <span className="tabular-nums text-accent">{n0(total)} {unit}</span> of batteries, and {where(top.name)} had the most.</Say>
      <p className="m-0 mt-2 min-h-[40px] text-base sm:min-h-[24px]">{tx && ca ? <>Flat out from full, those in Texas would last about <strong>{tx.toFixed(1)} hours</strong> and those in California about <strong>{ca.toFixed(1)}</strong>.</> : "Texas and California had not both reached 100 MW yet."}</p>
      <div className="mt-4"><Pick label="Measure" value={by} onPick={setBy} of={[["mw", "How much at once, MW"], ["mwh", "How much they hold, MWh"]]} /></div>
      <ul className="m-0 mt-5 list-none border-t border-ink p-0">
        {parts.map((g) => { const v = at(g), lead = g === top; return (
          <li key={g.id} className="flex items-center gap-3 border-b border-rule text-sm" style={{ height: 44 }}>
            <strong className="font-semibold leading-tight" style={{ flex: "0 0 30%", maxWidth: 210 }}>{g.name}</strong>
            <span className="min-w-0" style={{ flex: "1 1 0" }}><span className="block" style={{ height: 24, width: `${(100 * v) / max}%`, minWidth: v > 0 ? 1 : 0, background: lead ? "var(--color-accent)" : "var(--color-ink)" }} /></span>
            <span className="text-right font-mono tabular-nums" style={{ flex: "0 0 62px" }}>{n0(v)}</span>
          </li>
        ); })}
      </ul>
      <Slide run={run} now={ym(m)}>From {ym(f.months[0])} to <strong>{ym(m)}</strong></Slide>
      <Note>Batteries operating at each month&apos;s end, by the power they can give at once ({n0(us.mw[f.months.length - 1] ?? 0)} MW at the latest) or the energy they hold when full ({n0(us.mwh[f.months.length - 1] ?? 0)} MWh). A few plants do not report the energy. Built from the EIA&apos;s list of generators of October 2026, EIA-860M; a battery that has since closed is not in the older months. Table storage_buildout_monthly.</Note>
    </div>
  );
}
