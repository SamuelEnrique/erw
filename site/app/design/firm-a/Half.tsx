"use client";
// Chain 985 (session 33014), Companies direction A: the whole of the country's operating capacity as twenty rows of five percent each. The companies are
// laid in from the largest until half of it is covered; every block is to scale.
import { useMemo, useRef } from "react";
import { Note, Say, Slide, useRun } from "../_lib/stage";
import { n0, ym } from "../_lib/infra";
import type { Firms } from "../_lib/who";

const ROWS = 20;
export function Half({ c }: { c: Firms }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, c.half, 8600), k = run.at, upTo = c.top.slice(0, k).reduce((s, t) => s + t[1], 0), now = c.top[Math.max(0, k - 1)];
  const parts = useMemo(() => { const row = c.mw / ROWS, out: { row: number; left: number; width: number; i: number }[] = []; let at = 0; c.top.forEach(([, mw], i) => { let left = mw; while (left > 1e-6) { const r = Math.min(ROWS - 1, Math.floor(at / row + 1e-9)), room = (r + 1) * row - at, w = Math.min(left, room); out.push({ row: r, left: (100 * (at - r * row)) / row, width: (100 * w) / row, i }); at += w; left -= w; } }); return out; }, [c]);
  return (
    <div ref={box}>
      <Say wide={46}>{k >= c.half ? <><span className="text-accent">{c.half} companies</span> run half of America&apos;s generating capacity. The other {n0(c.runs - c.half)} run the rest.</> : <><span className="tabular-nums text-accent">{k} {k === 1 ? "company runs" : "companies run"}</span> {((100 * upTo) / c.mw).toFixed(0)} percent of America&apos;s generating capacity.</>}</Say>
      <p className="m-0 mt-2 min-h-[48px] text-base sm:min-h-[24px]">Number {Math.max(1, k)}: <strong>{now[0]}</strong>, {n0(now[1])} MW</p>
      <div role="img" aria-label={`All ${n0(c.mw)} MW of operating capacity; the ${k} largest companies cover ${((100 * upTo) / c.mw).toFixed(1)} percent`} className="relative mt-4" style={{ height: 380, background: "#EFE9DC" }}>
        {parts.map((p, n) => p.i < k && <span key={n} className="absolute" style={{ top: `${(100 * p.row) / ROWS}%`, height: `calc(${100 / ROWS}% - 2px)`, left: `${p.left}%`, width: `max(1px, calc(${p.width}% - 2px))`, background: p.i === k - 1 ? "var(--color-accent)" : "var(--color-ink)" }} />)}
      </div>
      <Slide run={run} now={`${k} companies`}>The largest <strong>{k}</strong></Slide>
      <Note>The whole field is {n0(c.mw)} MW, all the capacity the EIA lists as operating in October 2026; each row is five percent of it and each block is one company, to scale. A company is an operator as EIA names it, so sister companies count apart: the holding companies behind them are fewer still. MW is nameplate. Directory as built in {ym(c.built)}, from EIA-860M; tables company_directory and eia860m_operating_generators.</Note>
    </div>
  );
}
