"use client";
// Chain 1001 (session 43000): the two features under the board. YearStrips: a year of hourly prices at three hubs, one cell an hour, 365 days
// across and 24 hours down. OneDay: a day's generation by source, stacked, beside its table. Both answer the pointer, the finger and the keyboard.
import { useCallback, useEffect, useMemo, useRef, useState, type KeyboardEvent, type PointerEvent } from "react";
import type { Mix, Year } from "./facts";

const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** The price steps, low to high: the color, and the least price (USD per MWh) of the step above it. */
export const STEPS: { to: number; color: string; words: string }[] = [
  { to: 0, color: "#175E54", words: "below zero" }, { to: 20, color: "#F1EADB", words: "$0 to 20" }, { to: 40, color: "#DDC79B", words: "20 to 40" },
  { to: 80, color: "#E98300", words: "40 to 80" }, { to: 200, color: "#8C1515", words: "80 to 200" }, { to: Infinity, color: "#2E2D29", words: "$200 and up" },
];
const NONE = -32768;
const unpack = (b64: string) => { const s = atob(b64), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i += 1) u[i] = s.charCodeAt(i); return new Int16Array(u.buffer); };
const hourWords = (h: number) => `${h % 12 === 0 ? 12 : h % 12} ${h < 12 ? "am" : "pm"}`;
const usd = (v: number) => `${v < 0 ? "\u2212" : ""}$${Math.abs(Math.round(v)).toLocaleString("en-US")}`;

export function YearStrips({ years }: { years: Year[] }) {
  const data = useMemo(() => years.map((y) => unpack(y.data)), [years]);
  const [y0, m0] = [Number(years[0].from.slice(0, 4)), Number(years[0].from.slice(5, 7)) - 1];
  const dateOf = useCallback((d: number) => new Date(Date.UTC(y0, m0, 1 + d)), [y0, m0]);
  const [at, setAt] = useState<{ s: number; k: number }>({ s: 0, k: years[0].lowAt }), [touched, setTouched] = useState(false);
  const refs = useRef<(HTMLCanvasElement | null)[]>([]);
  useEffect(() => { data.forEach((p, s) => {
    const c = refs.current[s], g = c?.getContext("2d"); if (!c || !g) return;
    // one picture point a cell; the browser enlarges it with its edges kept
    const img = g.createImageData(365, 24), rgb = STEPS.map((x) => [1, 3, 5].map((i) => parseInt(x.color.slice(i, i + 2), 16)));
    for (let k = 0; k < p.length; k += 1) { const o = 4 * ((k % 24) * 365 + Math.floor(k / 24)), v = p[k]; if (v === NONE) { const ink = (k % 24) % 2 ? 160 : 235; img.data[o] = ink; img.data[o + 1] = ink; img.data[o + 2] = ink; img.data[o + 3] = 255; continue; } const q = rgb[STEPS.findIndex((x) => v / 10 < x.to)]; img.data[o] = q[0]; img.data[o + 1] = q[1]; img.data[o + 2] = q[2]; img.data[o + 3] = 255; }
    g.putImageData(img, 0, 0);
  }); }, [data]);
  const read = (s: number) => (e: PointerEvent<HTMLElement>) => { const b = e.currentTarget.getBoundingClientRect(); const d = Math.max(0, Math.min(364, Math.floor(((e.clientX - b.left) / b.width) * 365))), h = Math.max(0, Math.min(23, Math.floor(((e.clientY - b.top) / b.height) * 24))); setAt({ s, k: d * 24 + h }); setTouched(true); };
  const keys = (s: number) => (e: KeyboardEvent) => { const step: Record<string, number> = { ArrowRight: 24, ArrowLeft: -24, ArrowDown: 1, ArrowUp: -1 }; if (!(e.key in step)) return; e.preventDefault(); setTouched(true); setAt((a) => ({ s, k: Math.max(0, Math.min(8759, (a.s === s ? a.k : years[s].topAt) + step[e.key])) })); };
  const months = Array.from({ length: 12 }, (_, i) => { const d = new Date(Date.UTC(y0, m0 + i, 1)); return { at: Math.round((d.getTime() - Date.UTC(y0, m0, 1)) / 864e5), name: MON[d.getUTCMonth()] }; });
  const v = data[at.s][at.k], d = dateOf(Math.floor(at.k / 24)), h = at.k % 24, y = years[at.s];
  return (
    <div className="f-year">
      <ul className="f-steps" aria-label="Price of a MWh">{STEPS.map((x) => <li key={x.words}><i style={{ background: x.color }} />{x.words}</li>)}</ul>
      <p className="f-read" aria-live="polite">
        <b>{v === NONE ? "not held" : usd(v / 10)}</b> a MWh in {y.place === "The northern Plains" ? "the northern Plains" : y.place}, {d.getUTCDate()} {MON[d.getUTCMonth()]} {d.getUTCFullYear()}, {hourWords(h)} to {hourWords((h + 1) % 24)}{touched ? "." : ": the cheapest hour of its year."}
      </p>
      {years.map((q, s) => (
        <div key={q.id} className="f-strip">
          <h4>{q.place} <span>{q.grid}</span><em><b>{q.below.toLocaleString("en-US")}</b> hours below zero. Dearest hour {usd(q.top)}, {dateOf(Math.floor(q.topAt / 24)).getUTCDate()} {MON[dateOf(Math.floor(q.topAt / 24)).getUTCMonth()]}</em></h4>
          <div className="f-cells" role="application" tabIndex={0} aria-label={`${q.place}: ${365} days by 24 hours. Arrow keys move the hour. ${q.below} hours below zero, ${q.over} at 200 dollars or more.`} onPointerMove={read(s)} onPointerDown={read(s)} onKeyDown={keys(s)}>
            <canvas ref={(e) => { refs.current[s] = e; }} width={365} height={24} aria-hidden="true" />
            {at.s === s && <i style={{ left: `${(100 * Math.floor(at.k / 24)) / 365}%`, top: `${(100 * h) / 24}%` }}><u className={at.k > 5500 ? "u-l" : undefined}>{v === NONE ? "not held" : usd(v / 10)}</u></i>}
          </div>
          <p className="f-hrs" aria-hidden="true"><span>midnight</span><span>noon</span></p>
          <div className="f-months" aria-hidden="true">{months.map((m) => <span key={m.at} style={{ left: `${(100 * m.at) / 365}%` }}>{m.name.slice(0, 3)}</span>)}</div>
        </div>
      ))}
    </div>
  );
}

const FILL: Record<string, string> = { nuclear: "#620059", coal: "#2E2D29", gas: "#C9B48A", hydro: "#3F7C93", wind: "#6FB1C9", solar: "#E98300", other: "#D9D3C5" };
export function OneDay({ mix }: { mix: Mix }) {
  const [at, setAt] = useState<number | null>(null);
  const n = mix.hours.length, tot = mix.hours.map((_, h) => mix.sources.reduce((a, s) => a + s.mw[h], 0)), top = Math.ceil(Math.max(...tot) / 2e4) * 2e4;
  const marks = [1, 2, 3, 4, 5].map((k) => k * 1e5).filter((v) => v < top);
  const X = (h: number) => (h / (n - 1)) * 400, Y = (v: number) => 260 - (v / top) * 260;
  const base = tot.map(() => 0);
  const bands = mix.sources.map((s) => { const under = [...base]; s.mw.forEach((v, h) => { base[h] += v; }); return { s, d: `M${under.map((v, h) => `${X(h).toFixed(1)},${Y(v).toFixed(1)}`).join("L")}L${[...base].map((v, h) => `${X(h).toFixed(1)},${Y(v).toFixed(1)}`).reverse().join("L")}Z` }; });
  const pick = (e: PointerEvent<HTMLElement>) => { const b = e.currentTarget.getBoundingClientRect(); setAt(Math.max(0, Math.min(n - 1, Math.round(((e.clientX - b.left) / b.width) * (n - 1))))); };
  const keys = (e: KeyboardEvent) => { const d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0; if (!d) return; e.preventDefault(); setAt((a) => Math.max(0, Math.min(n - 1, (a ?? 12) + d))); };
  const all = at === null ? mix.gwh : tot[at] / 1000;
  return (
    <div className="f-day">
      <div className="f-stack" role="application" tabIndex={0} aria-label="Generation by source through the day. Left and right arrows move the hour; the table beside it gives the figures." onPointerMove={pick} onPointerDown={pick} onPointerLeave={(e) => { if (e.pointerType !== "touch") setAt(null); }} onKeyDown={keys} onBlur={() => setAt(null)}>
        <svg viewBox="0 0 400 260" preserveAspectRatio="none" aria-hidden="true">
          {bands.map((b) => <path key={b.s.id} d={b.d} fill={FILL[b.s.id]} />)}
          {marks.map((v) => <line key={v} x1="0" x2="400" y1={Y(v)} y2={Y(v)} className="s-grid" />)}
          {at !== null && <line x1={X(at)} x2={X(at)} y1="0" y2="260" className="s-at" />}
        </svg>
        <ul aria-hidden="true">{marks.map((v, i) => <li key={v} style={{ top: `${(100 * Y(v)) / 260}%` }}>{v / 1000}{i === marks.length - 1 && <><br />GW</>}</li>)}</ul>
        <p aria-hidden="true"><span>midnight</span><span>noon</span><span>11 pm</span></p>
      </div>
      <table>
        <caption>{at === null ? "The whole day" : `${hourWords(at)} to ${hourWords((at + 1) % 24)}`}</caption>
        <thead><tr><th scope="col">Source</th><th scope="col">{at === null ? "GWh" : "GW"}</th><th scope="col">Share</th></tr></thead>
        <tbody>{[...mix.sources].reverse().map((s) => { const v = at === null ? s.gwh : s.mw[at] / 1000; return <tr key={s.id}><th scope="row"><i style={{ background: FILL[s.id] }} />{s.name}</th><td>{Math.round(v).toLocaleString("en-US")}</td><td>{((100 * v) / all).toFixed(0)}%</td></tr>; })}</tbody>
        <tfoot><tr><th scope="row">All</th><td>{Math.round(all).toLocaleString("en-US")}</td><td>100%</td></tr></tfoot>
      </table>
    </div>
  );
}
