"use client";
// Chain 985 (session 33011), Queues direction A: a hundred requests to connect, standing in line. They leave one by one, and what is left at the
// end is the answer. The squares are the shares of the whole count, rounded so that they add to a hundred.
import { useRef, useState } from "react";
import { Choose, Note, PlayButton, Say, useRun } from "../_lib/stage";
import { GRIDS, TECHS, n0, type Queue } from "../_lib/infra";

/** whole numbers that add to 100: the largest remainders get the odd ones */
function hundred(xs: number[]) { const f = xs.map(Math.floor), order = xs.map((x, i) => [x - f[i], i]).sort((a, b) => b[0] - a[0]); for (let k = 0, left = 100 - f.reduce((s, x) => s + x, 0); k < left; k += 1) f[order[k % 3][1]] += 1; return f; }

export function Hundred({ q }: { q: Queue }) {
  const box = useRef<HTMLDivElement>(null);
  const [g, setG] = useState<string>("us"), [t, setT] = useState<string>("all"), run = useRun(box, 100, 7600), v = q.views[`${g}|${t}`], p = v?.past ?? {}, n = p.past_requests ?? 0, ok = !!v && n >= q.min[0] && p.past_operating_share_pct != null;
  const [built, gone, open] = ok ? hundred([p.past_operating_share_pct!, p.past_withdrawn_share_pct!, p.past_open_share_pct!]) : [0, 0, 100];
  // the fate of each square, mixed by a fixed step so that the three kinds leave from all over the line, and the same way every time
  const fate = Array.from({ length: 100 }, (_, i) => { const k = (i * 37 + 11) % 100; return k < built ? "built" : k < built + gone ? "gone" : "open"; });
  const seen = fate.slice(0, run.at), b = seen.filter((x) => x === "built").length, w = seen.filter((x) => x === "gone").length, done = run.at >= 100, what = TECHS.find((x) => x[0] === t)![1], where = g === "us" ? "" : ` in ${GRIDS.find((x) => x[0] === g)![1].replace(/^The /, "the ")}`;
  const pick = (f: (x: string) => void) => (x: string) => { f(x); run.restart(); };
  return (
    <div ref={box}>
      {!ok ? <Say wide={46}>Too few requests to say: {n0(n)} for {what}{where}, and we draw none under {q.min[0]}.</Say>
        : <Say wide={46}>{done ? <>Of every hundred who asked{t === "all" ? "" : ` to connect ${what}`}{where}, <span className="text-accent">{built} were built</span>. {gone} gave up, and {open} {open === 1 ? "is" : "are"} still waiting.</> : <>A hundred ask to plug in{where}. So far <span className="text-accent">{b} {b === 1 ? "is" : "are"} built</span> and {w} {w === 1 ? "has" : "have"} given up.</>}</Say>}
      <div className="mt-4 flex flex-wrap items-center gap-x-6 gap-y-3"><Choose label="Where" value={g} onPick={pick(setG)} of={GRIDS} /><Choose label="What" value={t} onPick={pick(setT)} of={TECHS} /><PlayButton run={run} /></div>
      {ok && <div role="img" aria-label={`Of a hundred requests: ${built} built, ${gone} withdrawn, ${open} still open`} className="mt-6 grid gap-[5px]" style={{ gridTemplateColumns: "repeat(auto-fill, minmax(max(30px, calc((100% - 120px) / 25)), 1fr))" }}>
        {fate.map((x, i) => { const on = i < run.at; return <span key={i} className="flex items-center justify-center" style={{ height: 44, background: !on ? "#D9D2C3" : x === "built" ? "var(--color-accent)" : x === "open" ? "#8C8577" : "#FFFFFF", border: on && x === "gone" ? "1px solid #D9D2C3" : "1px solid transparent" }} />; })}
      </div>}
      {ok && <p className="m-0 mt-3 flex flex-wrap gap-x-8 gap-y-1 text-sm">{([["var(--color-accent)", `Built: ${built}`], ["#FFFFFF", `Withdrawn: ${gone}`], ["#8C8577", `Still waiting or on hold: ${open}`]] as const).map(([c, s]) => <span key={s} className="flex items-center gap-2"><span aria-hidden="true" className="inline-block" style={{ width: 14, height: 14, background: c, border: "1px solid #8C8577" }} />{s}</span>)}</p>}
      <Note>{ok ? `${n0(n)} requests` : "Requests"} to connect that entered from {q.past[0]} to {q.past[1]}, old enough to have had their chance, by what had become of them at the end of 2025. One square is one in a hundred, rounded; the order they leave in is only a drawing. By megawatts instead of requests, {p.past_mw_operating_share_pct == null ? "the share is not held" : `${p.past_mw_operating_share_pct.toFixed(1)} percent were built`}. {q.not_comparable[`${g}|${t}`] ?? ""} Source: Lawrence Berkeley National Laboratory, Queued Up, {q.vintage}; table interconnection_queue_summary.</Note>
    </div>
  );
}
