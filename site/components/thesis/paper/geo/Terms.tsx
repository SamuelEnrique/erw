"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44035): the terms of the return, for a reader to change. The sum is
// lib/thesis/kilowatt.ts, which a test holds to the thesis's own 24 cases; nothing set here is kept or sent.
import { useState, type CSSProperties } from "react";
import { useWidth } from "@/components/svgchart";
import { HOURS, REVENUE, back, costFor, flows, running, yearly, type Terms } from "@/lib/thesis/kilowatt";

const INK = "var(--ink)", RED = "var(--cardinal)", HAIR = "var(--hair)", MINUS = String.fromCharCode(8722);
const HALO = { paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 } as const;
const START: Terms = { cost: 7000, revenue: REVENUE, run: 160, fall: 0, years: 15, credit: "none", again: 0 };
const n0 = (v: number) => `${v < 0 ? MINUS : ""}${Math.round(Math.abs(v)).toLocaleString("en-US")}`, pct = (v: number) => `${v <= -0.05 ? MINUS : ""}${Math.abs(v).toFixed(1)}%`;
export type TermsWords = { price: string; own: string; cost: string; run: string; fall: string; again: string; years: string; credit: string; credits: [string, string, string]; answer: string; never: string; back: string; notBack: string; loan: string; noCost: string; reset: string; start: string; axis: string; spent: string; mark: string };

function Slide({ name, value, say, min, max, step, set, mark }: { mark?: { at: number; say: string } | null; name: string; value: number; say: string; min: number; max: number; step: number; set: (v: number) => void }) {
  return <label className="slide"><span>{name}</span><output className="n">{say}</output><input type="range" min={min} max={max} step={step} value={value} aria-valuetext={say} onChange={(e) => set(Number(e.target.value))} style={{ "--at": `${(100 * (value - min)) / (max - min)}%` } as CSSProperties} />{mark && mark.at >= min && mark.at <= max ? <span className="slide-mark" data-left={mark.at > (min + max) / 2 ? 1 : undefined} style={{ "--at": (mark.at - min) / (max - min) } as CSSProperties}><i />{mark.say}</span> : null}</label>;
}
function Choice<V extends string | number>({ name, of, value, set }: { name: string; of: [V, string][]; value: V; set: (v: V) => void }) {
  return <fieldset className="choice"><legend>{name}</legend><div>{of.map(([v, say]) => <label key={v}><input type="radio" name={`terms-${name}`} checked={v === value} onChange={() => set(v)} /><span>{say}</span></label>)}</div></fieldset>;
}

/** the cash of one kilowatt, year on year from the day it is paid for, and what is left at the contract's end */
function Curve({ q, words, slim }: { q: Terms; words: TermsWords; slim?: boolean }) {
  const [box, W] = useWidth<HTMLDivElement>(716), small = W < 520, L = small ? 58 : 62, R = small ? 12 : 20, T = 16, H = slim ? 240 : small ? 270 : 330, B = 30, span = slim ? 15 : 30;
  const s = running(flows(q)), hi = Math.max(5000, Math.ceil(Math.max(...s) / 5000) * 5000), lo = -10000, X = (t: number) => L + ((W - L - R) * t) / span, Y = (v: number) => T + ((H - T - B) * (hi - v)) / (hi - lo);
  const paid = back(flows(q)), end = s[s.length - 1], ticks = Array.from({ length: (hi - lo) / 5000 + 1 }, (_, i) => lo + i * 5000).filter((v) => hi <= 10000 || v % 10000 === 0), right = X(q.years) + 90 > W;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`${words.axis}. ${words.spent} ${n0(-s[0])}. ${paid === null ? words.notBack : `${words.back} ${paid.toFixed(1)}`}. ${q.years}: ${n0(end)}.`}>
      {ticks.map((v) => <g key={v}><line x1={L} x2={W - R} y1={Y(v)} y2={Y(v)} stroke={v ? HAIR : INK} /><text x={L - 8} y={Y(v) + 4} textAnchor="end" className="n g" style={{ fontSize: 12 }}>{n0(v)}</text></g>)}
      {[0, 5, 10, 15, 20, 25, 30].filter((t) => t <= span).map((t) => <text key={t} x={X(t)} y={H - 6} textAnchor="middle" className="n g" style={{ fontSize: 12 }}>{t}</text>)}
      <path d={s.map((v, i) => `${i ? "L" : "M"}${X(i)},${Y(v)}`).join("")} fill="none" stroke={RED} strokeWidth="3" />
      <circle cx={X(0)} cy={Y(s[0])} r="5" fill={RED} /><text x={X(0) + 12} y={Y(s[0]) + 14} style={{ ...HALO, fill: RED }}>{words.spent} <tspan className="n">{n0(-s[0])}</tspan></text>
      {paid === null ? null : <><circle cx={X(paid)} cy={Y(0)} r="6" fill="#fff" stroke={INK} strokeWidth="1.8" /><text x={X(paid) < 160 ? X(paid) + 8 : X(paid) - 10} y={X(paid) < 160 ? Y(0) + 21 : Y(0) - 12} textAnchor={X(paid) < 160 ? "start" : "end"} className="b" style={HALO}>{words.back} <tspan className="n">{paid.toFixed(1)}</tspan></text></>}
      <circle cx={X(q.years)} cy={Y(end)} r="5" fill={RED} /><text x={X(q.years) + (right ? -10 : 12)} y={Y(end) + (right ? -8 : 5)} textAnchor={right ? "end" : "start"} className="n" style={{ ...HALO, fill: RED, fontSize: 17 }}>{end > 0 ? "+" : ""}{n0(end)}</text>
    </svg></div>
  );
}

/** slim: the front page's three terms, the rest left as the thesis has them */
export function TermsOf({ words, loan, slim }: { words: TermsWords; loan: number; slim?: boolean }) {
  const [q, setQ] = useState<Terms>(START), put = (v: Partial<Terms>) => setQ((o) => ({ ...o, ...v }));
  const f = flows(q), r = yearly(f), most = costFor(loan, q), moved = JSON.stringify(q) !== JSON.stringify(START);
  return (
    <div className="cols c-57 terms" data-slim={slim ? 1 : undefined}>
      <div>
        <Slide name={words.cost} value={q.cost} say={`USD ${n0(q.cost)}`} min={3000} max={9000} step={100} set={(cost) => put({ cost })} mark={most === null ? null : { at: most, say: words.mark.replace("{c}", n0(Math.round(most / 10) * 10)).replace("{r}", pct(loan)) }} />
        <Slide name={words.price} value={Math.round((10 * q.revenue) / HOURS) / 10} say={`USD ${(q.revenue / HOURS).toFixed(1)}`} min={60} max={130} step={0.2} set={(v) => put({ revenue: Math.abs(v * HOURS - REVENUE) < 0.5 ? REVENUE : v * HOURS })} />
        {slim ? null : <Slide name={words.run} value={q.run} say={`USD ${n0(q.run)}`} min={100} max={450} step={5} set={(run) => put({ run })} />}
        <Slide name={words.fall} value={q.fall * 100} say={`${(q.fall * 100).toFixed(1)}%`} min={0} max={5} step={0.5} set={(v) => put({ fall: v / 100 })} />
        {slim ? null : <><Slide name={words.again} value={q.again * 100} say={`${Math.round(q.again * 100)}%`} min={0} max={50} step={5} set={(v) => put({ again: v / 100 })} />
        <Choice name={words.years} of={[[15, "15"], [20, "20"], [25, "25"], [30, "30"]]} value={q.years} set={(years) => put({ years })} /></>}
        <Choice name={words.credit} of={[["none", words.credits[0]], ["production", words.credits[1]], ["investment", words.credits[2]]]} value={q.credit} set={(credit) => put({ credit })} />
      </div>
      <div>
        <p className="answer" aria-live="polite"><b className="n">{r === null ? words.never : pct(r)}</b><span>{words.answer.replace("{n}", String(q.years))} {most === null ? words.noCost : words.loan.replace("{r}", pct(loan)).replace("{c}", n0(Math.round(most / 10) * 10))}</span></p>
        <p className="note" style={{ marginBottom: 6 }}>{words.axis}</p>
        <Curve q={q} words={words} slim={slim} />
        <p className="reset">{moved ? <><span className="note">{words.own.replace("{r}", pct(yearly(flows(START))!))} </span><button type="button" onClick={() => setQ(START)}>{words.reset}</button></> : <span className="note">{words.start}</span>}</p>
      </div>
    </div>
  );
}
