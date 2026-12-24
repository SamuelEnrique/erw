"use client";
// Chain 1001 (session 43000): the price board's fourteen cells. Under the pointer, the finger or the keyboard a cell gives its range over
// the sixty days before its own last value: the low and the high with their days, marked on the same line.
import { useState } from "react";
import type { Row } from "./facts";

const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const short = (t: string) => `${Number(t.slice(8, 10))} ${MON[Number(t.slice(5, 7)) - 1].slice(0, 3)}`;
const UNIT: Record<string, string> = { "USD/MWh": "$ a MWh", "USD/MMBtu": "$ a million Btu", Bcf: "billion cubic feet", "USD/bbl": "$ a barrel", "USD/gal": "$ a gallon", "USD/t CO2e": "$ a ton", percent: "percent" };
const fig = (v: number, whole: boolean) => (whole || Math.abs(v) >= 1000 ? Math.round(v).toLocaleString("en-US") : v.toFixed(2));

function Cell({ r, today }: { r: Row; today: string }) {
  const [open, setOpen] = useState(false);
  const { v, days } = r, whole = r.unit === "Bcf", lo = Math.min(...v), hi = Math.max(...v);
  // sixty days back from the cell's own last value
  const from = Date.parse(r.last.t) - 60 * 864e5, k0 = days.findIndex((d) => Date.parse(d) >= from), part = v.slice(k0);
  const kl = k0 + part.indexOf(Math.min(...part)), kh = k0 + part.indexOf(Math.max(...part));
  const t0 = Date.parse(days[0]), t1 = Date.parse(days[days.length - 1]);
  const x = (i: number) => 3 + ((Date.parse(days[i]) - t0) / (t1 - t0)) * 131, y = (q: number) => 32 - ((q - lo) / (hi - lo || 1)) * 28;
  const old = Math.round((Date.parse(today) - Date.parse(r.last.t.slice(0, 10))) / 864e5);
  const span = (t: string) => (days[0].slice(0, 4) === r.last.t.slice(0, 4) ? short(t) : `${short(t)} ${t.slice(0, 4)}`);   // a line that crosses a year says so
  const path = (a: number, b: number) => v.slice(a, b).map((q, i) => `${i ? "L" : "M"}${x(a + i).toFixed(1)},${y(q).toFixed(1)}`).join("");
  return (
    <li tabIndex={0} data-late={r.late || undefined} data-open={open || undefined} onPointerEnter={(e) => { if (e.pointerType !== "touch") setOpen(true); }} onPointerLeave={(e) => { if (e.pointerType !== "touch") setOpen(false); }} onClick={() => setOpen(true)} onFocus={() => setOpen(true)} onBlur={() => setOpen(false)}>
      <h3>{r.name}</h3><p className="b-where">{r.where}</p>
      <p className="b-value">{fig(r.last.v, whole)}</p><p className="b-unit">{UNIT[r.unit] ?? r.unit}</p>
      <div className="b-line">
      <svg viewBox="0 0 140 36" preserveAspectRatio="xMinYMid meet" className="f-spark" aria-hidden="true">
        {open && <rect x={x(k0)} y="0" width={x(v.length - 1) - x(k0)} height="36" />}
        <path d={path(0, v.length)} className={open ? "b-far" : undefined} />
        {open && <><path d={path(k0, v.length)} /><circle cx={x(kl)} cy={y(v[kl])} r="2.6" className="b-end" /><circle cx={x(kh)} cy={y(v[kh])} r="2.6" className="b-end" /></>}
        <circle cx={x(v.length - 1)} cy={y(v[v.length - 1])} r="3" />
      </svg>
        <p className="b-ends"><span>{fig(hi, whole)}</span><span>{fig(lo, whole)}</span></p>
        <p className="b-span"><span>{span(days[0])}</span><time dateTime={r.last.t}>{r.late ? `${short(r.last.t)}, ${old} days old` : span(r.last.t)}</time></p>
      </div>
      {open ? (
        <p className="b-range" role="status">60 days: <b>{fig(v[kl], whole)}</b> to <b>{fig(v[kh], whole)}</b></p>
      ) : (
        <p className="b-range">
          <span className="b-move">{r.week && <><svg viewBox="0 0 10 9" width="10" height="9" aria-label={r.week.ch >= 0 ? "up" : "down"} role="img"><path d={r.week.ch >= 0 ? "M5 0 10 9H0z" : "M5 9 0 0h10z"} /></svg><b>{fig(Math.abs(r.week.ch), whole)}</b> in {r.late ? `the week to ${short(r.last.t)}` : "a week"}</>}</span>
        </p>
      )}
    </li>
  );
}

export function Board({ rows, today }: { rows: Row[]; today: string }) {
  return <ol className="f-board">{rows.map((r) => <Cell key={r.id} r={r} today={today} />)}</ol>;
}
