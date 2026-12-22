"use client";
// Chain 985 (session 33011), Queues direction B: the median wait of the plants that opened in each year. The years come one by one and each
// column is as tall as its wait.
import { useRef, useState } from "react";
import { Choose, Note, Say, Slide, useRun } from "../_lib/stage";
import { GRIDS, TECHS, n0, type Queue } from "../_lib/infra";

const YEARS = Array.from({ length: 18 }, (_, i) => String(2008 + i));

export function Wait({ q }: { q: Queue }) {
  const box = useRef<HTMLDivElement>(null);
  const [g, setG] = useState<string>("us"), [t, setT] = useState<string>("all"), run = useRun(box, YEARS.length - 1, 8400), on = q.views[`${g}|${t}`]?.on ?? {};
  const read = (y: string) => { const v = on[y]; return v && v[0] != null && v[1] >= q.min[1] ? { w: v[0], n: v[1] } : null; };
  const max = Math.max(1, ...YEARS.map((y) => read(y)?.w ?? 0)), y = YEARS[run.at], v = read(y), what = t === "all" ? "power project" : { solar: "solar project", solar_battery: "solar project with a battery", battery: "battery", wind: "wind project", gas: "gas project" }[t], where = g === "us" ? "" : ` in ${GRIDS.find((x) => x[0] === g)![1].replace(/^The /, "the ")}`;
  const pick = (f: (x: string) => void) => (x: string) => { f(x); run.restart(); };
  return (
    <div ref={box}>
      <Say wide={46}>{v ? <>The typical {what} that opened{where} in {y} had waited <span className="whitespace-nowrap tabular-nums text-accent">{v.w.toFixed(1)} years</span> since asking to connect.</> : <>{y}: fewer than {q.min[1]} dated openings of this kind{where}, so there is no typical wait to give.</>}</Say>
      <div className="mt-4 flex flex-wrap items-center gap-x-6 gap-y-3"><Choose label="Where" value={g} onPick={pick(setG)} of={GRIDS} /><Choose label="What" value={t} onPick={pick(setT)} of={TECHS} /></div>
      <figure className="m-0 mt-5">
        <div role="img" aria-label={`Median years from request to operation, by the year a plant opened: ${YEARS.map((k) => `${k}, ${read(k)?.w.toFixed(1) ?? "not enough"}`).join("; ")}`} className="flex items-end gap-[3px] border-b border-ink sm:gap-2" style={{ height: 300 }}>
          {YEARS.map((k, i) => { const r = read(k), grow = Math.min(1, Math.max(0, run.x - i + 1)); return (
            <span key={k} className="flex h-full min-w-0 flex-col justify-end" style={{ flex: "1 1 0" }}>
              <span className={`hidden text-center text-xs tabular-nums sm:block ${i === run.at ? "font-semibold text-accent" : "text-muted"}`}>{r && i <= run.at ? r.w.toFixed(1) : ""}</span>
              <span className="block" style={{ height: r ? `${(90 * r.w * grow) / max}%` : 0, background: i === run.at ? "var(--color-accent)" : "var(--color-ink)" }} />
            </span>
          ); })}
        </div>
        <div aria-hidden="true" className="mt-1 flex gap-[3px] text-center text-xs text-muted sm:gap-2">{YEARS.map((k) => <span key={k} className="min-w-0" style={{ flex: "1 1 0" }}><span className="hidden sm:inline">{k}</span><span className="sm:hidden">{k.slice(2)}</span></span>)}</div>
      </figure>
      <Slide run={run} now={y}>Opened in <strong>{y}</strong>{v ? `: ${n0(v.n)} with both dates` : ""}</Slide>
      <Note>The median, over the plants that opened in the year and give both dates, of the years from the request to operation. It counts only those that were built, and a year with fewer than {q.min[1]} is left blank. Source: Lawrence Berkeley National Laboratory, Queued Up, {q.vintage}; table interconnection_queue_summary.</Note>
    </div>
  );
}
