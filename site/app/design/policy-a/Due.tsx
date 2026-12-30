"use client";
// Chain 985 (session 33012), Policy direction A: the next sixty days as a wall calendar in one row. Every square is a date some agency has set; the
// list shows the next ones, or the day the reader picks.
import { useId, useRef, useState } from "react";
import { Choose, Note, PlayButton, Say, useRun } from "../_lib/stage";
import { addDays, sayDay, type Policy } from "../_lib/who";

const DAYS = 60, KIND: Record<string, string> = { comments_due: "Comments due", decision_due: "Decision due", filing_due: "Filing due", expires: "Ends", intervention_due: "Requests to intervene due", review_due: "Environmental document due", effective: "Takes effect", review_petition_due: "Petitions for review due", meeting: "Meeting" };
export function Due({ p }: { p: Policy }) {
  const box = useRef<HTMLDivElement>(null), id = useId(), run = useRun(box, DAYS, 7000), [who, setWho] = useState("all"), [what, setWhat] = useState("all"), [day, setDay] = useState<number | null>(null);
  const rows = p.ahead.filter((a) => (who === "all" || a[2] === who) && (what === "all" || a[1] === what)), days = Array.from({ length: DAYS }, (_, i) => rows.filter((a) => a[0] === addDays(p.built, i)));
  const max = Math.max(4, ...Array.from({ length: DAYS }, (_, i) => p.ahead.filter((a) => a[0] === addDays(p.built, i)).length)), seen = days.slice(0, run.at).reduce((s, d) => s + d.length, 0), list = day === null ? rows.slice(0, 3) : days[day].slice(0, 3), agencies = [...new Set(p.ahead.map((a) => a[2]))].sort(), more = day === null ? 0 : days[day].length - list.length;
  return (
    <div ref={box}>
      <Say wide={46}>{who === "all" ? "Government agencies have" : `${who} has`} set <span className="tabular-nums text-accent">{seen} {seen === 1 ? "date" : "dates"}</span> for the {run.at >= DAYS ? "next sixty days" : `next ${run.at} days`}.</Say>
      <div className="mt-4 flex flex-wrap items-center gap-x-6 gap-y-3"><Choose label="Who" value={who} onPick={(v) => { setWho(v); setDay(null); }} of={[["all", "every agency"], ...agencies.map((a) => [a, a] as const)]} /><Choose label="What" value={what} onPick={(v) => { setWhat(v); setDay(null); }} of={[["all", "every kind of date"], ...Object.entries(KIND).map(([k, v]) => [k, v] as const)]} /><PlayButton run={run} /></div>
      <div role="img" aria-label={`Dates set for each of the sixty days from ${sayDay(p.built)}: ${rows.filter((a) => a[0] < addDays(p.built, DAYS)).length} in all`} className="mt-6 flex items-end gap-[2px] border-b border-ink sm:gap-1" style={{ height: 190 }}>
        {days.map((d, i) => <span key={i} className="flex h-full min-w-0 flex-col justify-end gap-[2px]" style={{ flex: "1 1 0", background: i === day ? "#EFE9DC" : "transparent" }}>{d.map((_, k) => <span key={k} className="block" style={{ height: `calc(${100 / max}% - 2px)`, background: i === day ? "var(--color-accent)" : "var(--color-ink)", opacity: i < run.at ? 1 : 0 }} />)}</span>)}
      </div>
      <div aria-hidden="true" className="relative mt-1 h-4 text-xs text-muted">{[0, 20, 40].map((i) => <span key={i} className="absolute whitespace-nowrap" style={{ left: `${(100 * i) / DAYS}%` }}>{sayDay(addDays(p.built, i)).replace(/^\w+ /, "")}</span>)}</div>
      <div className="mt-3 flex flex-wrap items-center gap-x-6 gap-y-1"><label htmlFor={id} className="text-sm">{day === null ? "Pick a day" : <strong>{sayDay(addDays(p.built, day))}</strong>}</label><input id={id} type="range" min="0" max={DAYS - 1} step="1" value={day ?? 0} aria-valuetext={sayDay(addDays(p.built, day ?? 0))} onChange={(e) => setDay(Number(e.target.value))} className="h-[44px] min-w-[200px] max-w-[420px] flex-1" style={{ accentColor: "var(--color-accent)" }} /></div>
      <h2 className="m-0 mt-5 text-lg">{day === null ? "Next up" : list.length ? `Due on ${sayDay(addDays(p.built, day))}` : "Nothing due that day"}</h2>
      <ol className="m-0 mt-2 grid list-none gap-x-10 gap-y-4 p-0 md:grid-cols-3" style={{ minHeight: 150 }}>
        {list.map((a) => <li key={a[0] + a[3]} className="border-t border-ink pt-2 text-sm"><strong className="block font-semibold">{KIND[a[1]]}, {sayDay(a[0])}</strong><a href={a[5]} className="mt-1 block">{a[2]}: {a[3]}</a><span className="mt-1 block text-muted">&ldquo;{a[4]}&rdquo;</span></li>)}
      </ol>
      {more > 0 && <p className="m-0 mt-2 text-sm">And {more} more that day, on the full page.</p>}
      <Note>Dates from {p.records.toLocaleString("en-US")} records with a government address as their source, as read by {sayDay(p.built)} {p.built.slice(0, 4)}. A date is here only when the document&apos;s own sentence names the day; one record can set several. This is a reading aid, not legal advice: open the document before you rely on it. Source: Federal Register, FERC, NRC, DOE, CPUC and others; the site&apos;s policy monitor.</Note>
    </div>
  );
}
