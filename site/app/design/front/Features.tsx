"use client";
// Chain 1001 (session 43000): the two features under the board. YearStrips: a year of hourly prices at three hubs, one cell an hour, 365 days
// across and 24 hours down. OneDay: a day's generation by source, stacked, beside its table. Both answer the pointer, the finger and the keyboard.
import { useCallback, useEffect, useMemo, useRef, useState, type CSSProperties, type KeyboardEvent, type PointerEvent, type ReactNode } from "react";
import type { Mix, Year } from "./facts";

const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** The price steps, low to high: the color, and the least price (USD per MWh) of the step above it. */
export const STEPS: { to: number; color: string; edge: string; words: string }[] = [
  { to: 0, color: "#1E9183", edge: "", words: "below zero" }, { to: 20, color: "#F1EADB", edge: "0", words: "0 to 20" }, { to: 40, color: "#DDC79B", edge: "20", words: "20 to 40" },
  { to: 80, color: "#E98300", edge: "40", words: "40 to 80" }, { to: 200, color: "#8C1515", edge: "80", words: "80 to 200" }, { to: Infinity, color: "#2E2D29", edge: "200", words: "200 and up" },
];
const NONE = -32768;
const unpack = (b64: string) => { const s = atob(b64), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i += 1) u[i] = s.charCodeAt(i); return new Int16Array(u.buffer); };
const hourWords = (h: number) => `${h % 12 === 0 ? 12 : h % 12}\u00a0${h < 12 ? "am" : "pm"}`;
const usd = (v: number) => `${v < 0 ? "\u2212" : ""}$${Math.abs(Math.round(v)).toLocaleString("en-US")}`;

/** A finger that moves down the page is scrolling it; only one that moves along the picture reads it. */
export const useAlong = () => { const from = useRef<[number, number] | null>(null), along = useRef(false); return {
  down: (e: PointerEvent) => { along.current = false; from.current = e.pointerType === "touch" ? [e.clientX, e.clientY] : null; },
  along: (e: PointerEvent) => { if (e.pointerType !== "touch") return true; const a = from.current; if (!a) return false; const dx = Math.abs(e.clientX - a[0]), dy = Math.abs(e.clientY - a[1]); if (dx > 8 && dx > dy) along.current = true; return along.current; } }; };   // once along, it may go up and down too

export function YearStrips({ years, cold }: { years: Year[]; cold: { from: string; to: string; on: string[] } }) {
  const finger = useAlong();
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
  const rest = () => { setAt({ s: 0, k: years[0].lowAt }); setTouched(false); };   // back to the cheapest hour, boxed
  const keys = (s: number) => (e: KeyboardEvent) => { if (e.altKey || e.ctrlKey || e.metaKey) return; if (e.key === "Escape") { rest(); return; } const step: Record<string, number> = { ArrowRight: 24, ArrowLeft: -24, ArrowDown: 1, ArrowUp: -1, PageDown: 720, PageUp: -720, Home: -8760, End: 8760 }; if (!(e.key in step)) return; e.preventDefault(); setTouched(true);
    setAt((a) => { if (a.s !== s) return { s, k: years[s].topAt }; const k = a.k + step[e.key], q = a.k % 24; return { s, k: Math.abs(step[e.key]) < 24 ? Math.max(0, Math.min(8759, k)) : Math.max(q, Math.min(8736 + q, k)) }; }); };   // the first press shows the strip's dearest hour; a day's step keeps the hour
  const months = Array.from({ length: 12 }, (_, i) => { const d = new Date(Date.UTC(y0, m0 + i, 1)); return { at: Math.round((d.getTime() - Date.UTC(y0, m0, 1)) / 864e5), name: MON[d.getUTCMonth()] }; });
  const dayOf = (t: string) => Math.round((Date.parse(t) - Date.UTC(y0, m0, 1)) / 864e5), dm = (t: string) => `${Number(t.slice(8, 10))} ${MON[Number(t.slice(5, 7)) - 1]}`, a0 = dayOf(cold.from), a1 = dayOf(cold.to) + 1, chill = [a0, a1];
  const v = data[at.s][at.k], d = dateOf(Math.floor(at.k / 24)), h = at.k % 24, y = years[at.s];
  return (
    <div className="f-year" onBlur={(e) => { if (!e.currentTarget.contains(e.relatedTarget)) rest(); }}>
      <p className="f-unit">Dollars a MWh<span><i className="f-miss" />Hours missing</span></p>
      <ul className="f-steps" aria-label="Price of a MWh">{STEPS.map((x) => <li key={x.words}><i style={{ background: x.color }} /><span aria-hidden="true">{x.edge}</span><span className="sr-only">{x.words}</span></li>)}</ul>
      <p className="f-read sr-only" aria-live="polite">
        {v === NONE ? <b>No price held</b> : <><b>{usd(v / 10)}</b> a MWh</>} {y.id === "spp" ? "on the northern Plains" : `in ${y.place}`}, {d.getUTCDate()}&nbsp;{MON[d.getUTCMonth()]} {d.getUTCFullYear()}, {hourWords(h)} to {hourWords((h + 1) % 24)}{touched ? "." : ": its cheapest hour of the year."}
      </p>
      {years.map((q, s) => (
        <div key={q.id} className="f-strip">
          <h4>{q.place} <span>{q.grid}</span><em><b>{q.below.toLocaleString("en-US")}</b> hours below zero <span className="h-br"><i className="h-box" aria-hidden="true" />Highest {usd(q.top)}, {dateOf(Math.floor(q.topAt / 24)).getUTCDate()} {MON[dateOf(Math.floor(q.topAt / 24)).getUTCMonth()]} {dateOf(Math.floor(q.topAt / 24)).getUTCFullYear()}, {hourWords(q.topAt % 24)}</span></em></h4>
          {cold.on.includes(q.id) && <p className="f-cold" style={{ left: 0, marginLeft: `${(100 * chill[0]) / 365}%`, "--w": `${(100 * (chill[1] - chill[0])) / (365 - chill[0])}%` } as CSSProperties}><i />Cold spell, {dm(cold.from)} to {dm(cold.to)} {cold.to.slice(0, 4)}</p>}
          {s === 0 && !cold.on.includes(q.id) && <p className="f-cold" style={{ marginLeft: `${(100 * (Math.floor(q.lowAt / 24) + 0.5)) / 365}%` }} aria-hidden="true">Cheapest hour, {usd(data[0][q.lowAt] / 10)}, {dateOf(Math.floor(q.lowAt / 24)).getUTCDate()} {MON[dateOf(Math.floor(q.lowAt / 24)).getUTCMonth()]}, {hourWords(q.lowAt % 24)}</p>}
          <div className="f-cells" role="application" tabIndex={0} aria-label={`${q.place}: ${365} days by 24 hours. Arrow keys move the hour and the day, Page Up and Page Down thirty days. ${q.below} hours below zero, ${q.over} at 200 dollars or more.`} onPointerMove={(e) => { if (finger.along(e)) read(s)(e); }} onPointerDown={(e) => { finger.down(e); if (e.pointerType !== "touch") read(s)(e); }} onPointerUp={read(s)} onPointerLeave={(e) => { if (e.pointerType !== "touch") rest(); }} onKeyDown={keys(s)}>
            <canvas ref={(e) => { refs.current[s] = e; }} width={365} height={24} aria-hidden="true" />
            {s === 0 && <><s style={{ left: `${(100 * (Math.floor(q.lowAt / 24) + 0.5)) / 365}%`, height: `calc(${(100 * (q.lowAt % 24 + 0.5)) / 24}% + 6px)` }} /></>}
            <i style={{ left: `${(100 * Math.floor(q.topAt / 24)) / 365}%`, top: `${(100 * (q.topAt % 24)) / 24}%` }} />
            {touched && at.s === s && <i style={{ left: `${(100 * Math.floor(at.k / 24)) / 365}%`, top: `${(100 * h) / 24}%` }}><u className={`${at.k > 5500 ? "u-l" : ""}${h < 6 ? " u-d" : ""}`}>{v === NONE ? "missing" : usd(v / 10)}, {d.getUTCDate()} {MON[d.getUTCMonth()].slice(0, 3)}, {hourWords(h)}</u></i>}
          </div>
          <p className="f-hrs" aria-hidden="true"><span>midnight</span><span>6 am</span><span>noon</span><span>6 pm</span></p>
          <div className="f-months" aria-hidden="true">{months.map((m) => <span key={m.at} style={{ left: `${(100 * m.at) / 365}%` }}>{m.name.slice(0, 3)}</span>)}</div>
        </div>
      ))}
    </div>
  );
}

const FILL: Record<string, string> = { nuclear: "#620059", wind: "#6FB1C9", hydro: "#3F7C93", coal: "#4A463E", gas: "#9C9484", solar: "#F4C542", storage: "#175E54", other: "#E4DFD3" };
export function OneDay({ mix, aside }: { aside: ReactNode; mix: Mix }) {
  const [at, setAt] = useState<number | null>(null), finger = useAlong(), chart = useRef<HTMLDivElement | null>(null);
  const n = mix.hours.length, tot = mix.hours.map((_, h) => mix.sources.reduce((a, s) => a + s.mw[h], 0));
  // what fills is drawn below zero, so the bands above it are each as tall as what they made
  const up = mix.hours.map((_, h) => mix.sources.reduce((a, s) => a + Math.max(0, s.mw[h]), 0)), top = Math.ceil(Math.max(...up) / 2e4) * 2e4 + 2e4, fill = mix.sources.find((s) => s.id === "storage")!, low = Math.floor(Math.min(0, ...fill.mw) / 2e4) * 2e4;
  const out = Math.max(...fill.mw) > 0 ? fill.mw.indexOf(Math.max(...fill.mw)) : 0;
  const lift = mix.sources.slice(0, mix.sources.findIndex((s) => s.id === "storage")).reduce((a, s) => a + Math.max(0, s.mw[out]), 0) + fill.mw[out] / 2;   // the middle of what storage gave back in that hour
  const rest = mix.sources.find((s) => s.id === "other")!, odd = rest.mw.indexOf(Math.max(...rest.mw.slice(4, 10)), 4);   // the morning hour in which the unnamed rest was thickest
  const marks = [0, 1, 2, 3, 4, 5].map((k) => k * 1e5).filter((v) => v < top);
  const X = (h: number) => (h / (n - 1)) * 400, Y = (v: number) => (260 * (top - v)) / (top - low);
  const base = tot.map(() => 0);
  const bands = mix.sources.map((s) => { const under = [...base]; s.mw.forEach((v, h) => { base[h] += Math.max(0, v); }); return { s, d: `M${under.map((v, h) => `${X(h).toFixed(1)},${Y(v).toFixed(1)}`).join("L")}L${[...base].map((v, h) => `${X(h).toFixed(1)},${Y(v).toFixed(1)}`).reverse().join("L")}Z` }; });
  const pick = (e: PointerEvent<HTMLElement>) => { const b = e.currentTarget.getBoundingClientRect(); setAt(Math.max(0, Math.min(n - 1, Math.round(((e.clientX - b.left) / b.width) * (n - 1))))); };
  const keys = (e: KeyboardEvent) => { if (e.altKey || e.ctrlKey || e.metaKey) return; if (e.key === "Escape") { setAt(null); return; } if (e.key === "Home" || e.key === "End") { e.preventDefault(); setAt(e.key === "Home" ? 0 : n - 1); return; } const d = e.key === "ArrowRight" || e.key === "ArrowUp" ? 1 : e.key === "ArrowLeft" || e.key === "ArrowDown" ? -1 : 0; if (!d) return; e.preventDefault(); setAt((a) => Math.max(0, Math.min(n - 1, (a ?? 12) + d))); };
  const all = at === null ? mix.gwh : tot[at] / 1000;
  // a band's name stands on it where it is thick enough to hold one: the sun's at its own noon, the others' at two in the morning
  const names = mix.sources.map((s, i) => { const under = (k: number) => mix.sources.slice(0, i).reduce((a, q) => a + Math.max(0, q.mw[k]), 0), room = (k: number) => { const ks = [-2, -1, 0, 1, 2].map((d) => k + d); return [Math.max(...ks.map(under)), Math.min(...ks.map((j) => under(j) + s.mw[j]))]; }; /* the thinnest band's name stands where the band is clear for its whole width */ const h = s.id === "solar" ? s.mw.indexOf(Math.max(...s.mw)) : s.id === "hydro" ? Array.from({ length: n - 6 }, (_, k) => k + 3).reduce((a, k) => (room(k)[1] - room(k)[0] > room(a)[1] - room(a)[0] ? k : a), 3) : 2; const [low, end] = s.id === "hydro" ? room(h) : [under(h), under(h) + s.mw[h]], mid = (low + end) / 2, cut = marks.find((m) => m > low && m < end && Math.abs(Y(m) - Y(mid)) < 5); /* a rule through the name: it moves to the thicker side */ return { s, h, y: (100 * Y(cut === undefined ? mid : cut - low > end - cut ? (low + cut) / 2 : (cut + end) / 2)) / 260, tall: (s.mw[h] / (top - low)) * 460 }; }).filter((q) => q.tall > 15 && q.s.id !== "other");
  // the two that trade places, each from zero on one scale
  const two = ["gas", "solar"].map((id) => mix.sources.find((s) => s.id === id)!), high = Math.max(...two.flatMap((s) => s.mw));
  return (<>
    <h3 className="f-label">Power made in each hour of the day, by source, Eastern time</h3>
    <div className="f-day" onBlur={(e) => { if (!e.currentTarget.contains(e.relatedTarget)) setAt(null); }}>
      <div className="f-stack" ref={chart} role="slider" tabIndex={0} aria-label="Hour of the day's generation; the table beside it gives every source" aria-valuemin={0} aria-valuemax={n - 1} aria-valuenow={at ?? 0} aria-valuetext={at === null ? `The whole day, ${Math.round(mix.gwh).toLocaleString("en-US")} gigawatt-hours` : `${hourWords(at)}: ${[...mix.sources].sort((a, b) => b.mw[at] - a.mw[at]).map((s) => `${s.name} ${Math.round(s.mw[at] / 1000)}`).join(", ")} gigawatts`} onPointerMove={(e) => { if (finger.along(e)) pick(e); }} onPointerDown={(e) => { finger.down(e); if (e.pointerType !== "touch") pick(e); }} onPointerUp={pick} onPointerLeave={(e) => { if (e.pointerType !== "touch") setAt(null); }} onKeyDown={keys}>
        <svg viewBox="0 0 400 260" preserveAspectRatio="none" aria-hidden="true">
          {bands.map((b) => <path key={b.s.id} d={b.d} fill={FILL[b.s.id]} />)}
          <path d={`M0,${Y(0)}L${fill.mw.map((v, h) => `${X(h).toFixed(1)},${Y(Math.min(0, v)).toFixed(1)}`).join("L")}L400,${Y(0)}Z`} fill={FILL.storage} />
          {marks.map((v) => <line key={v} x1="0" x2="400" y1={Y(v)} y2={Y(v)} className={v ? "s-grid" : "s-zero"} />)}
          {at !== null && <line x1={X(at)} x2={X(at)} y1="0" y2="260" className="s-at" />}
        </svg>
        {names.map((q) => <b key={q.s.id} aria-hidden="true" className={`s-name s-${q.s.id}${q.h === 2 ? " s-in" : ""}`} style={{ left: q.h === 2 ? "12px" : `${(100 * q.h) / (n - 1)}%`, top: `calc(${(q.y / 100).toFixed(4)} * var(--tall))` }}>{q.s.name}</b>)}
        {low < 0 && <b aria-hidden="true" className="s-name s-fills" style={{ ["--dip" as string]: `${(100 * (fill.mw.findLastIndex((v) => v < -1000) + 1)) / (n - 1)}%` }}>Storage, filling</b>}
        {out > 0 && <b aria-hidden="true" className="s-name s-gives" style={{ left: `${(100 * out) / (n - 1)}%`, top: 0 }}>Storage, emptying<i style={{ height: `calc(${(Y(lift) / 260).toFixed(4)} * var(--tall) - 15px)` }} /></b>}
        <b aria-hidden="true" className="s-name s-gives" style={{ left: `${(100 * odd) / (n - 1)}%`, top: 0 }}>Everything else<i style={{ height: `calc(${(Y(up[odd] - rest.mw[odd] / 2) / 260).toFixed(4)} * var(--tall) - 15px)` }} /></b>
        <ul aria-hidden="true">{marks.map((v, i) => <li key={v} style={{ top: `${(100 * Y(v)) / 260}%` }}>{i === marks.length - 1 && <em>GW</em>}{v / 1000}</li>)}</ul>
        <p aria-hidden="true" className={low < 0 ? "s-hours" : undefined}><span>midnight</span><span>noon</span><span>11 pm</span></p>
      </div>
      <table>
        <caption>{at === null ? "The whole day" : `${hourWords(at)} to ${hourWords((at + 1) % 24)}`}{at !== null && <button type="button" className="f-whole" onClick={() => { setAt(null); chart.current?.focus({ preventScroll: true }); }}>The whole day</button>}</caption>
        <thead><tr><th scope="col">Source</th><th scope="col">{at === null ? "GWh" : "GW"}</th><th scope="col">Share</th></tr></thead>
        <tbody>{[...mix.sources].reverse().map((s) => { const v = at === null ? s.gwh : s.mw[at] / 1000; return <tr key={s.id}><th scope="row"><i style={{ background: FILL[s.id] }} />{s.name}</th><td>{Math.round(v).toLocaleString("en-US").replace("-", "\u2212")}</td><td>{Math.round((100 * v) / all).toString().replace(/^-0$/, "0").replace("-", "\u2212")}%</td></tr>; })}</tbody>
        <tfoot><tr><th scope="row">All</th><td>{Math.round(all).toLocaleString("en-US")}</td><td>100%</td></tr></tfoot>
      </table>
      <p className="f-by-the-by">{aside}</p>
    </div>
    <figure className="f-pair">
      <figcaption>Natural gas and the sun on one scale, gigawatts</figcaption>
      <div>
        <svg viewBox="0 0 400 100" preserveAspectRatio="none" aria-hidden="true">
          {[100, 200].filter((g) => g * 1000 < high).map((g) => <line key={g} x1="0" x2="400" y1={100 - (1e5 * g) / high} y2={100 - (1e5 * g) / high} className="s-rule" />)}
          <path d={`M0,100L${two[1].mw.map((v, h) => `${X(h).toFixed(1)},${(100 - (100 * Math.max(0, v)) / high).toFixed(1)}`).join("L")}L400,100Z`} className="s-sun" />
          <path d={`M${two[1].mw.map((v, h) => `${X(h).toFixed(1)},${(100 - (100 * Math.max(0, v)) / high).toFixed(1)}`).join("L")}`} className="s-gas" style={{ stroke: FILL.solar }} />
          <path d={`M${two[0].mw.map((v, h) => `${X(h).toFixed(1)},${(100 - (100 * v) / high).toFixed(1)}`).join("L")}`} className="s-gas" />
          {at !== null && <line x1={X(at)} x2={X(at)} y1="0" y2="100" className="s-two" />}
        </svg>
        <ul>{[0, 100, 200].filter((g) => g * 1000 < high).map((g) => <li key={g} style={{ top: `${100 - (1e5 * g) / high}%` }}>{g}</li>)}</ul>
        <b className="s-by" style={{ ["--near" as string]: `${(100 - (100 * Math.min(...two[0].mw.slice(0, 5))) / high + 4).toFixed(1)}%`, ["--end" as string]: `${(100 - (100 * two[0].mw[n - 1]) / high).toFixed(1)}%`, ["--under" as string]: `${(100 - (100 * Math.min(...two[0].mw)) / high + 5).toFixed(1)}%` }}>Natural gas <i>{at === null ? `${Math.round(Math.min(...two[0].mw) / 1000)} to ${Math.round(high / 1000)}` : Math.round(two[0].mw[at] / 1000)}</i></b>
        <b className="s-by-sun" style={{ ["--at" as string]: `${((100 * two[1].mw.indexOf(Math.max(...two[1].mw))) / (n - 1)).toFixed(1)}%` }}>Sun <i>{at === null ? `0 to ${Math.round(Math.max(...two[1].mw) / 1000)}` : Math.round(two[1].mw[at] / 1000)}</i></b>
      </div>
      <p aria-hidden="true"><span>midnight</span><span>noon</span><span>11 pm</span></p>
      <p className="f-src">Hours are Eastern standard time. Shares are rounded. EIA, Form EIA&#8209;930.</p>
    </figure>
  </>);
}
