"use client";
// Chain 985 (session 33003), Ask direction A: a question this box answered on record, answered again in front of the reader
// from the table's own twelve rows. Each month's row is read, its bar joins the block, and the figure is the sum (or the
// average) of the rows read so far. The last figure is the stored answer's; the builder of the data refuses any other.
import { useRef, useState } from "react";
import { SiteLink as Link } from "@/components/SiteLink";
import { useCalm, useFrames } from "../_lib/clock";
import { QuestionBox } from "../_lib/askparts";

export type Asked = { id: string; question: string; answer: string; asked: string; table: string; entity: string; variable: string; year: number; how: "sum" | "mean"; total: number; unit: string; retrieved: string; months: string[]; values: number[] };
const ROW = 480, READ = 900, HOLD = 4200;             // milliseconds: a row, the question before the first, the answer after the last
const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], LONG = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const day = (d: string) => `${Number(d.slice(8, 10))} ${LONG[Number(d.slice(5, 7)) - 1]} ${d.slice(0, 4)}`;
const SHORT: Record<string, string> = { "s267:q13": "Curtailed solar, California 2024", "s302:q11": "Curtailed wind, California 2024", "s267:q21": "Curtailed wind, SPP 2023", "s302:q19": "US carbon intensity, 2024", "s267:q27": "US carbon intensity, 2025" };
const METHOD: Record<string, string> = { iso_curtailment_monthly: "curtailment", carbon_intensity_monthly: "emissions" };
// the publisher's own figure under the derived monthly table, as each table's header names it
const FROM: Record<string, string> = { "caiso:ISO": "CAISO's curtailment reports", "spp:SPP": "SPP's curtailment reports", "eia930:US48": "the EIA's hourly CO2 and generation, Form EIA-930" };

export function Adding({ asked }: { asked: Asked[] }) {
  const calm = useCalm(), box = useRef<HTMLDivElement>(null);
  const [at, setAt] = useState(0), [t, setT] = useState(0), [play, setPlay] = useState(true);
  const q = asked[at], end = READ + 12 * ROW, now = calm ? end : t, running = play && !calm;
  useFrames(running, box, (dt) => {
    if (t + dt >= end + HOLD) { setAt((x) => (x + 1) % asked.length); setT(0); } else setT(t + dt);
  });
  const k = Math.max(0, Math.min(12, Math.floor((now - READ) / ROW) + 1)) * (now < READ ? 0 : 1), done = k === 12;
  const dec = q.how === "sum" ? 0 : 1, big = (v: number) => v.toLocaleString("en-US", { maximumFractionDigits: dec, minimumFractionDigits: dec });
  const read = q.values.slice(0, k), sum = read.reduce((a, v) => a + v, 0), fig = k === 0 ? 0 : q.how === "sum" ? sum : sum / k, max = Math.max(...q.values);
  const pick = (i: number) => { setAt(i); setT(0); setPlay(true); };
  return (
    <div className="grid gap-x-12 gap-y-6 lg:grid-cols-[360px_minmax(0,1fr)]" ref={box}>
      <div className="order-2 flex flex-col gap-5 lg:order-1">
        <QuestionBox value={q.question} />
        <div>
          <p className="m-0 text-sm font-semibold" id="ask-a-five">Five it has answered</p>
          <ul className="m-0 mt-1.5 list-none border-t border-rule p-0" aria-labelledby="ask-a-five">
            {asked.map((a, i) => <li key={a.id} className="border-b border-rule"><button type="button" aria-pressed={i === at} onClick={() => pick(i)} className={`min-h-[44px] w-full py-2 text-left text-sm hover:text-accent ${i === at ? "font-semibold text-accent" : "text-ink"}`}>{SHORT[a.id]}</button></li>)}
          </ul>
        </div>
      </div>
      <section className="order-1 min-w-0 lg:order-2" aria-label="An answer and its working">
        <h2 className="m-0 min-h-[60px] font-serif text-[20px] font-semibold leading-snug sm:min-h-0 sm:text-[24px]">{q.question}</h2>
        <p className={`m-0 mt-3 font-serif text-[44px] font-semibold leading-none tabular-nums sm:text-[64px] ${done ? "text-accent" : "text-muted"}`}>{k === 0 ? "\u2026" : big(fig)}</p>
        <p className="m-0 mt-2 text-sm">{q.unit === "MWh" ? "MWh" : "kg of CO2 per MWh"}, {k === 0 ? "before the first row is read" : done ? `${q.how === "sum" ? "the twelve rows added" : "the plain average of the twelve rows"}` : `${q.how === "sum" ? "added" : "averaged"} to ${MON[k - 1]} ${q.year}`}</p>
        <div className="mt-5 flex items-end gap-x-1 border-b border-ink sm:gap-x-2" style={{ height: 170 }} role="img" aria-label={`Twelve rows of ${q.table}: ${q.months.map((m, i) => `${m} ${big(q.values[i])}`).join(", ")}.`}>
          {q.values.map((v, i) => <div key={q.months[i]} style={{ flex: "1 1 0", height: `${(100 * v) / max}%`, background: i >= k ? "#E3DDD0" : done || i === k - 1 ? "var(--color-accent)" : "var(--color-ink)" }} />)}
        </div>
        <div className="mt-1 flex gap-x-1 text-center text-xs text-muted sm:gap-x-2" aria-hidden="true">{MON.map((m) => <span key={m} style={{ flex: "1 1 0" }}><span className="sm:hidden">{m[0]}</span><span className="hidden sm:inline">{m}</span></span>)}</div>
        <div className="mt-4 flex flex-wrap items-start justify-between gap-x-8 gap-y-3">
          <p className="m-0 max-w-[62ch] text-xs text-muted">{done ? `The same figure Ask gave on ${day(q.asked)}. ` : ""}Table {q.table}, worked out by ERW from {FROM[q.entity]}. <Link href={`/data/methods/${METHOD[q.table]}`}>Method note</Link></p>
          <button type="button" onClick={() => (done && !running ? pick(at) : setPlay((x) => !x))} disabled={calm} className="min-h-[44px] min-w-[96px] border border-muted bg-white px-4 text-sm">{calm ? "Added up" : running ? "Pause" : "Play"}</button>
        </div>
        <details className="mt-3 border-t border-rule pt-2 text-sm"><summary className="min-h-[32px] cursor-pointer py-1">The answer in its own words, and the twelve rows</summary>
          <p className="m-0 mt-2 max-w-[68ch] whitespace-pre-line">{q.answer}</p>
          <table className="mt-3 w-full max-w-[360px] border-collapse text-sm"><thead><tr><th scope="col" className="py-1 text-left">Month</th><th scope="col" className="py-1 text-right">{q.unit}</th></tr></thead><tbody>{q.months.map((m, i) => <tr key={m} className="border-b border-rule"><td className="py-1 font-mono">{m}</td><td className="py-1 text-right font-mono">{q.values[i].toLocaleString("en-US")}</td></tr>)}</tbody></table>
        </details>
      </section>
    </div>
  );
}
