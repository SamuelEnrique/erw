"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): the terms of a contracted plant's return, for a reader to change. The sum is
// lib/thesis/plant.ts, which a test holds to the thesis's own cases; the labels and the words are the page's data, and nothing set here
// is kept or sent.
import { useState, type CSSProperties } from "react";
import { useWidth } from "@/components/svgchart";
import { backAt, monthly, running, yearly, type Deal } from "@/lib/thesis/plant";

const INK = "var(--ink)", RED = "var(--cardinal)", HAIR = "var(--hair)", MINUS = String.fromCharCode(8722);
const HALO = { paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 } as const;
const whole = (v: number) => `${Math.round(v) < 0 ? MINUS : ""}${Math.abs(Math.round(v)).toLocaleString("en-US")}`, pct = (v: number) => `${v <= -0.05 ? MINUS : ""}${Math.abs(v).toFixed(1)}%`;
type Input = { key: keyof Deal; label: string; unit: string; start: number; min: number; max: number; step: number };
export type TermsData = { inputs: Input[]; words: { answer: string; never: string; back: string; reset: string; start: string; axis: string } };
/** "USD 1,000 million", "10 percent" */
const told = (v: number, unit: string) => (/^USD\s/.test(unit) ? `USD ${whole(v)} ${unit.slice(4)}` : `${whole(v)} ${unit}`);

/** all the cash added up, month by month, from the first day of building to the end of the contract */
function Curve({ q, words, years }: { q: Deal; words: TermsData["words"]; years: string }) {
  const [box, W] = useWidth<HTMLDivElement>(700), small = W < 520, L = small ? 50 : 58, R = 16, TOP = 18, H = small ? 270 : 350, B = 30;
  const f = monthly(q), s = running(f), paid = backAt(f), last = s.length - 1, end = s[last], low = Math.min(...s), lowAt = s.indexOf(low);
  const step = [250, 500, 1000, 2000].find((v) => (Math.max(...s) - low) / v <= 6) ?? 2000, hi = Math.max(step, Math.ceil(Math.max(...s) / step) * step), lo = Math.floor(low / step) * step;
  const span = Math.max(15, Math.ceil(last / 60) * 5), X = (m: number) => L + ((W - L - R) * m) / (12 * span), Y = (v: number) => TOP + ((H - TOP - B) * (hi - v)) / (hi - lo);
  const right = X(last) + 80 > W, back = paid === null ? null : words.back.replace("{n}", Math.max(0, (paid - q.build - (s[paid] / f[paid] || 0)) / 12).toFixed(1)), wide = back !== null && X(paid!) - 10 - 7.2 * back.length > L, cut = back !== null && !wide && X(paid!) + 8 + 7.2 * back.length > W ? back.lastIndexOf(" ", 15) : 0;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={`${words.axis}. ${whole(low)}. ${back ?? words.never}. ${whole(end)}.`}>
      {Array.from({ length: Math.round((hi - lo) / step) + 1 }, (_, i) => lo + i * step).map((v) => <g key={v}><line x1={L} x2={W - R} y1={Y(v)} y2={Y(v)} stroke={v ? HAIR : INK} /><text x={L - 8} y={Y(v) + 4} textAnchor="end" className="n g" style={{ fontSize: 12 }}>{whole(v)}</text></g>)}
      {Array.from({ length: span / 5 + 1 }, (_, i) => i * 5).map((t) => <text key={t} x={t === span ? W - R : X(12 * t)} y={H - 6} textAnchor={t === span ? "end" : "middle"} className="n g" style={{ fontSize: 12 }}>{t}{t === span ? ` ${years}` : ""}</text>)}
      <path d={s.map((v, i) => `${i ? "L" : "M"}${X(i).toFixed(1)},${Y(v).toFixed(1)}`).join("")} fill="none" stroke={RED} strokeWidth="3" strokeLinejoin="round" />
      <circle cx={X(lowAt)} cy={Y(low)} r="5" fill={RED} /><text x={X(lowAt) + 12} y={Y(low) + (paid !== null && X(paid) - X(lowAt) < 60 ? 26 : 14)} className="n" style={{ ...HALO, fill: RED }}>{whole(low)}</text>
      {back === null ? null : <><circle cx={X(paid!)} cy={Y(0)} r="6" fill="#fff" stroke={INK} strokeWidth="1.8" /><text x={wide ? X(paid!) - 10 : X(paid!) + 8} y={wide ? Y(0) - 12 : Y(0) + 21} textAnchor={wide ? "end" : "start"} className="b" style={HALO}>{cut ? <>{back.slice(0, cut)}<tspan x={X(paid!) + 8} dy="17">{back.slice(cut + 1)}</tspan></> : back}</text></>}
      <circle cx={X(last)} cy={Y(end)} r="5" fill={RED} /><text x={X(last) + (right ? -10 : 12)} y={Y(end) + (right ? -8 : 5)} textAnchor={right ? "end" : "start"} className="n" style={{ ...HALO, fill: RED, fontSize: 17 }}>{end > 0 ? "+" : ""}{whole(end)}</text>
    </svg></div>
  );
}

export function TermsOf({ data }: { data: TermsData }) {
  const { inputs, words } = data, first = Object.fromEntries(inputs.map((i) => [i.key, i.start])) as Deal;
  const [q, setQ] = useState<Deal>(first), f = monthly(q), r = yearly(f), lost = backAt(f) === null, moved = inputs.some((i) => q[i.key] !== i.start);
  return (
    <div className="cols c-57 terms">
      <div>{inputs.map((i) => <label key={i.key} className="slide"><span>{i.label}</span><output className="n">{told(q[i.key], i.unit)}</output><input type="range" min={i.min} max={i.max} step={i.step} value={q[i.key]} aria-valuetext={told(q[i.key], i.unit)} onChange={(e) => { const v = Number(e.target.value); setQ((o) => ({ ...o, [i.key]: v })); }} style={{ "--at": `${(100 * (q[i.key] - i.min)) / (i.max - i.min)}%` } as CSSProperties} /></label>)}</div>
      <div>
        <p className="answer" aria-live="polite">{r === null ? null : <b className="n">{pct(r)}</b>}<span>{r === null ? null : `${words.answer.replace("{n}", String(q.years))} `}{lost ? `${words.never}.` : null}</span></p>
        <p className="note" style={{ marginBottom: 6 }}>{words.axis}</p>
        <Curve q={q} words={words} years={inputs.find((i) => i.key === "years")?.unit ?? ""} />
        <p className="reset">{moved ? <button type="button" onClick={() => setQ(first)}>{words.reset}</button> : <span className="note">{words.start}</span>}</p>
      </div>
    </div>
  );
}
