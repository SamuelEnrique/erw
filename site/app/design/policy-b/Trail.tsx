"use client";
// Chain 985 (session 33012), Policy direction B: who wrote how much, month by month; the choice of paper moves the drawing, the sentence and the
// list together, which today's page does not do.
import { useRef, useState } from "react";
import { Note, Pick, Say, Slide, useRun } from "../_lib/stage";
import { ym } from "../_lib/infra";
import { sayDay, type Policy } from "../_lib/who";

const KINDS = [["all", "Everything"], ["rule", "Rules and orders"], ["ask", "Applications"], ["review", "Reviews"], ["notice", "Notices"]] as const, WORD: Record<string, string> = { all: "records", rule: "rules, orders and approvals", ask: "applications and complaints", review: "environmental reviews", notice: "notices and announcements" };
export function Trail({ p }: { p: Policy }) {
  const box = useRef<HTMLDivElement>(null), run = useRun(box, p.months.length - 1, 8600), [k, setK] = useState<(typeof KINDS)[number][0]>("all"), m = p.months[run.at], c = p.cells[k], n = (mo: string, l: string) => c[`${mo}|${l}`] ?? 0;
  const max = Math.max(...Object.values(c)), sum = p.lanes.reduce((s, l) => s + n(m, l), 0), top = [...p.lanes.filter((l) => l !== "other")].sort((a, b) => n(m, b) - n(m, a))[0], list = p.last[`${k}|${m}`] ?? [];
  return (
    <div ref={box}>
      <Say wide={48}>{ym(m)}: <span className="tabular-nums text-accent">{sum}</span> {WORD[k]} on energy{n(m, top) ? <>, {n(m, top)} of them from {top}</> : null}.</Say>
      <div className="mt-4"><Pick label="Kind of paper" value={k} onPick={setK} of={KINDS} /></div>
      <div role="img" aria-label={`Records by agency and month, ${ym(p.months[0])} to ${ym(p.months[p.months.length - 1])}; in ${ym(m)}: ${p.lanes.map((l) => `${l} ${n(m, l)}`).join(", ")}`} className="mt-5">
        {p.lanes.map((l) => (
          <div key={l} className="flex items-center border-b border-rule" style={{ height: 42 }}><strong className="text-sm font-semibold" style={{ flex: "0 0 58px" }}>{l === "other" ? "Others" : l}</strong>
            {p.months.map((mo, i) => { const v = n(mo, l), on = i <= run.at; return <span key={mo} className="flex h-full min-w-0 items-center justify-center gap-1" style={{ flex: "1 1 0", background: i === run.at ? "#EFE9DC" : "transparent" }}>{v > 0 && <span className="block shrink-0" style={{ width: `max(2px, calc(min(34px, 92%) * ${Math.sqrt(v / max).toFixed(3)}))`, aspectRatio: "1", background: i === run.at ? "var(--color-accent)" : "var(--color-ink)", opacity: on ? 1 : 0 }} />}<span className="hidden text-xs tabular-nums lg:inline" style={{ minWidth: 16 }}>{on && v > 0 ? v : ""}</span></span>; })}
          </div>
        ))}
        <div className="mt-1 flex text-xs text-muted"><span style={{ flex: "0 0 58px" }} />{p.months.map((mo, i) => <span key={mo} className="min-w-0 text-center" style={{ flex: "1 1 0" }}><span className="hidden sm:inline">{ym(mo).slice(0, 3)}</span>{(i === 0 || mo.endsWith("-01")) && <span className="block whitespace-nowrap">{mo.slice(0, 4)}</span>}</span>)}</div>
      </div>
      <Slide run={run} now={ym(m)}>Up to <strong>{ym(m)}</strong></Slide>
      <h2 className="m-0 mt-4 text-lg">The newest that month</h2>
      <ol className="m-0 mt-2 grid list-none gap-x-10 gap-y-4 p-0 md:grid-cols-3" style={{ minHeight: 130 }}>{list.map((a) => <li key={a[3] + a[2]} className="border-t border-ink pt-2 text-sm"><strong className="block font-semibold">{a[1]}, {sayDay(a[0])}</strong><a href={a[3]} className="mt-1 block">{a[2]}</a></li>)}</ol>
      <Note>{p.records.toLocaleString("en-US")} records with a government address as their source, from {sayDay(p.first)} {p.first.slice(0, 4)} to {sayDay(p.built)} {p.built.slice(0, 4)}. A record is one proceeding, counted once, in the month of its latest document; so an open case moves forward, and an old month holds what has gone quiet since. The first month is part of a month. A square&apos;s area is the count. Source: Federal Register, FERC, NRC, DOE, CPUC and others; the site&apos;s policy monitor.</Note>
    </div>
  );
}
