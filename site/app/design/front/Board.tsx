"use client";
// Chain 1001 (session 43000): the price board's fourteen cells. Under the pointer, the finger or the keyboard a cell gives its range over
// the sixty days before its own last value: the low and the high with their days, marked on the same line.
import { useState, type PointerEvent } from "react";
import type { Row } from "./facts";

const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const short = (t: string) => `${Number(t.slice(8, 10))} ${MON[Number(t.slice(5, 7)) - 1].slice(0, 3)}`;
const UNIT: Record<string, string> = { "USD/MWh": "$ a MWh", "USD/MMBtu": "$ a million Btu", Bcf: "billion cubic feet", "USD/bbl": "$ a barrel", "USD/gal": "$ a gallon", "USD/t CO2e": "$ a metric ton", percent: "percent" };
const fig = (v: number, whole: boolean) => (whole || Math.abs(v) >= 1000 ? Math.round(v).toLocaleString("en-US") : (Math.round(v * 100 + 1e-6) / 100).toFixed(2));   // half a cent rounds up, whatever the machine makes of 5.265

function Cell({ r, open, setOpen }: { r: Row; open: boolean; setOpen: (o: boolean) => void }) {
  const { v, days } = r, whole = r.unit === "Bcf", lo = Math.min(...v), hi = Math.max(...v);
  // sixty days back from the cell's own last value
  const from = Date.parse(r.last.t) - 60 * 864e5, k0 = days.findIndex((d) => Date.parse(d) >= from), part = v.slice(k0);
  const kl = k0 + part.indexOf(Math.min(...part)), kh = k0 + part.indexOf(Math.max(...part));
  const t0 = Date.parse(days[0]), t1 = Date.parse(days[days.length - 1]);
  const x = (i: number) => 3 + ((Date.parse(days[i]) - t0) / (t1 - t0)) * 93, y = (q: number) => 46 - ((q - lo) / (hi - lo || 1)) * 42, wk = Math.max(3, 96 - (7 * 864e5 * 93) / (t1 - t0));
  const months = Math.round((t1 - t0) / 864e5 / 30.4), span = months >= 11 && months <= 13 ? "1 year" : `${months} months`;
  // under a mouse the line gives the value and the day beneath it, and the week's change, which is the last week's, says which week that is
  const [pick, setPick] = useState<number | null>(null), sixty = open && pick === null;   // on the cell, the sixty days; on its line, a day, and the range stays the line's own
  const seek = (e: PointerEvent<SVGSVGElement>) => { if (e.pointerType === "touch") return; const b = e.currentTarget.getBoundingClientRect(), q = ((e.clientX - b.left) / b.width) * 100; setPick(days.reduce((m, _, i) => (Math.abs(x(i) - q) < Math.abs(x(m) - q) ? i : m), 0)); };
  const mean = r.unit === "USD/MWh" && !!r.week;   // a day's power price swings, so its week's change is the seven-day mean's, and the mean stands beside it
  const path = (a: number, b: number) => v.slice(a, b).map((q, i) => `${i ? "L" : "M"}${x(a + i).toFixed(1)},${y(q).toFixed(1)}`).join("");
  return (
    <li data-late={r.late || undefined} data-open={open || undefined} onPointerEnter={(e) => { if (e.pointerType !== "touch") setOpen(true); }} onPointerLeave={(e) => { if (e.pointerType !== "touch") { setOpen(false); setPick(null); } }} onPointerUp={(e) => { if (e.pointerType === "touch") setOpen(!open); }} onFocus={() => setOpen(true)} onBlur={() => setOpen(false)}>
      <h3><a href={`/board?s=${r.id}`}>{r.name}</a></h3><p className="b-where">{r.where}</p>
      <p className="b-value" data-pick={pick !== null || undefined}>{fig(pick === null ? r.last.v : v[pick], whole)}<time dateTime={pick === null ? r.last.t : days[pick]}>{short(pick === null ? r.last.t : days[pick])}</time></p><p className="b-unit">{sixty && r.unit === "Bcf" ? "bn cubic feet" : UNIT[r.unit] ?? r.unit}{r.unit === "USD/MWh" && !sixty && ", daily mean"}{sixty ? <span className="b-sixty">last 60 days</span> : months >= 11 && <span>{span}</span>}</p>
      <div className="b-line">
      <svg viewBox="0 0 100 50" preserveAspectRatio="xMinYMid meet" className="f-spark" aria-hidden="true" onPointerMove={seek} onPointerLeave={() => setPick(null)}>
        <rect x={wk} y="0" width={100 - wk} height="50" />
        <path d={path(0, v.length)} className={sixty ? "b-far" : undefined} />
        {sixty && <><path d={path(k0, v.length)} /><circle cx={x(kl)} cy={y(v[kl])} r="2.6" className="b-end" /><circle cx={x(kh)} cy={y(v[kh])} r="2.6" className="b-end" /></>}
        {pick !== null && <><line x1={x(pick)} x2={x(pick)} y1="0" y2="50" /><circle cx={x(pick)} cy={y(v[pick])} r="3" /></>}
        {pick === null && <circle cx={x(v.length - 1)} cy={y(v[v.length - 1])} r="3" />}
      </svg>
        <p className="b-ends"><span><i>high</i>{fig(sixty ? v[kh] : hi, whole)}</span><span><i>low</i>{fig(sixty ? v[kl] : lo, whole)}</span></p>
      </div>
        <p className="b-range">
          <span className="b-move">{r.week && Math.abs(r.week.pct) < 0.05 ? "unchanged in a week" : r.week && (mean && pick !== null ? <i>7-day <span className="b-w">mean </span>{fig(r.week.v + r.week.ch, whole)}, {short(r.last.t)}</i> : <><i>{mean && <>7-day <span className="b-w">mean </span>{fig(r.week.v + r.week.ch, whole)} </>}<svg viewBox="0 0 10 9" width="10" height="9" aria-label={r.week.ch >= 0 ? "up" : "down"} role="img"><path d={r.week.ch >= 0 ? "M5 0 10 9H0z" : "M5 9 0 0h10z"} /></svg>{r.unit === "percent" ? `${Math.abs(r.week.ch).toFixed(2)} ${pick === null ? "points" : "pt"}` : `${Math.abs(r.week.pct).toFixed(1)}%`}{pick !== null ? `, week to ${short(r.last.t)}` : mean ? "" : " in a week"}</i></>)}</span>
        </p>
    </li>
  );
}

export function Board({ rows }: { rows: Row[] }) {
  const [on, setOn] = useState<string | null>(null);   // one cell open at a time, so a finger's last answer does not stay behind
  const o = rows.find((r) => r.id === on), k = o ? o.v.slice(o.days.findIndex((d) => Date.parse(d) >= Date.parse(o.last.t) - 60 * 864e5)) : [];
  return <><p className="sr-only" role="status">{o ? `${o.name}, 60 days, low ${fig(Math.min(...k), o.unit === "Bcf")}, high ${fig(Math.max(...k), o.unit === "Bcf")}` : ""}</p><ol className="f-board">{rows.map((r) => <Cell key={r.id} r={r} open={on === r.id} setOpen={(o) => setOn((was) => (o ? r.id : was === r.id ? null : was))} />)}</ol></>;
}
