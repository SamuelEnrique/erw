"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44013): the drawings of the geothermal thesis. Each is made for the one thing
// its page says; values come in from the thesis's own data files (data/thesis/next-generation-geothermal.data.json). One law of
// color: cardinal is the one thing the headline is about, ink what runs, is signed or is closed, stone the context, an outline
// what is not firm. Under 640 px a drawing is another one, not the same one smaller.
import { Fragment, type ReactNode } from "react";
import { useWidth } from "@/components/svgchart";

const INK = "var(--ink)", RED = "var(--cardinal)", HAIR = "var(--hair)", QUIET = "var(--quiet)", PALE = "var(--pale)";
const HALO = { paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 } as const;
const n0 = (v: number) => v.toLocaleString("en-US"), n1 = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
function wrap(s: string, n: number): string[] { const out: string[] = []; for (const w of s.split(" ")) { const l = out[out.length - 1]; if (l !== undefined && l.length + 1 + w.length <= n) out[out.length - 1] = `${l} ${w}`; else out.push(w); } return out; }

/* ---- one company's part of the niche: three sums, each drawn the full width, his part in red */
export function OneOf({ rows, name, rest, slim }: { slim?: boolean; name: string; rest: string; rows: { title: string; unit: string; all: number; one: number; runs?: number; says?: string }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(820), small = W < 620, h = slim ? 44 : small ? 54 : 92, line = h + (small ? 62 : 52), at = (i: number) => i * line + (rows.slice(0, i).some((r) => r.runs) ? 18 : 0);
  const say = (v: number) => (v % 1 ? n1(v) : n0(v));
  return (
    <div ref={box}><svg width={W} height={at(rows.length) + 8} role="img" aria-label={rows.map((r) => `${r.title}, ${r.unit}: ${name} ${say(r.one)} of ${say(r.all)}`).join("; ")}>
      {rows.map((r, i) => { const y = at(i) + (small ? 38 : 24), w = (W * r.one) / r.all; return <g key={r.title}>
        <text x={0} y={at(i) + 14} className="b" style={{ fontSize: 14 }}>{r.title}</text>{r.runs && r.says ? <text x={0} y={y + h + 18} className="b">{r.says}</text> : null}<text x={small ? 0 : W} y={at(i) + (small ? 31 : 14)} textAnchor={small ? "start" : "end"} className="g">{r.unit.startsWith("USD") ? <>USD <tspan className="n" style={{ fill: INK }}>{say(r.all)}</tspan> million</> : <><tspan className="n" style={{ fill: INK }}>{say(r.all)}</tspan> {r.unit}</>}</text>
        {r.runs ? <><rect x={0.8} y={y + 0.8} width={w - 2.6} height={h - 1.6} fill="#fff" stroke={RED} strokeWidth="1.6" /><rect x={0} y={y} width={(W * r.runs) / r.all} height={h} fill={INK} /></> : <rect x={0} y={y} width={w - 1} height={h} fill={RED} />}<rect x={w + 1} y={y} width={W - w - 1} height={h} fill={PALE} />
        <text x={12 + (r.runs ? (W * r.runs) / r.all : 0)} y={y + h / 2 + (small || slim ? 10 : 14)} className="n" style={{ fill: r.runs ? RED : "#fff", fontSize: small || slim ? 30 : 42, letterSpacing: "-0.04em" }}>{((100 * r.one) / r.all).toFixed(1)}%</text>
        <text x={w - 10} y={y + h - 11} textAnchor="end" style={{ fill: r.runs ? RED : "#fff" }}>{small ? "" : `${name} `}<tspan className="n">{say(r.one)}</tspan></text>
        {rest && W - w > 118 ? <text x={w + 11} y={y + h - 11}>{rest}</text> : null}</g>; })}
    </svg></div>
  );
}

/* ---- what was done and what is due, in order: a column each on the desk, a list on a phone */
export function Dates({ of }: { of: { day: string; say: ReactNode; done: boolean }[] }) {
  return <ol className="dates" style={{ gridTemplateColumns: `repeat(${of.length}, minmax(0, 1fr))` }}>{of.map((q) => <li key={q.day} data-done={q.done ? 1 : 0}><b>{q.day}</b><span>{q.say}</span></li>)}</ol>;
}

/* ---- twenty-five years of building laid end to end, and the contracts under it, on one scale */
export function Lengths({ years, contracts, words }: { years: { year: number; v: number; units: number }[]; contracts: { name: string; v: number; run: number; plan?: boolean }[]; words: { built: string; sold: string; runs: string; best: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, all = years.reduce((a, y) => a + y.v, 0), S = W / all, h = small ? 58 : 84, y1 = 30, y2 = y1 + h + (small ? 74 : 70), best = years.reduce((a, y) => (y.v > a.v ? y : a));
  const cuts = years.map((y, i) => ({ ...y, x: years.slice(0, i).reduce((a, q) => a + q.v, 0) * S })), sold = contracts.map((c, i) => ({ ...c, x: contracts.slice(0, i).reduce((a, q) => a + q.v, 0) * S })), total = contracts.filter((c) => !c.plan).reduce((a, c) => a + c.v, 0), on = contracts.reduce((a, c) => a + c.run, 0);
  return (
    <div ref={box}><svg width={W} height={y2 + h + (small ? 24 + 18 * sold.length + 12 : 62)} role="img" aria-label={`MW. ${words.built}: ${n1(all)}, ${years.filter((y) => y.v).map((y) => `${y.year} ${n1(y.v)}`).join(", ")}. ${words.sold}: ${n0(total)}, ${contracts.map((c) => `${c.name} ${n0(c.v)}`).join(", ")}. ${words.runs}: ${on}.`}>
      <text x={0} y={18} className="b" style={{ fontSize: small ? 13 : 15 }}>{words.built}</text><text x={W} y={19} textAnchor="end" className="n" style={{ fontSize: small ? 17 : 24 }}>{n1(all)}</text>
      {cuts.map((y) => (y.v ? <g key={y.year}><rect x={y.x} y={y1} width={Math.max(0.6, y.v * S - 1.2)} height={h} fill={y.year === best.year ? INK : "var(--grey)"} />{y.v * S > (small ? 30 : 34) && y.year !== best.year ? <text x={y.x + 5} y={y1 + h - 9} className="n" style={{ fill: "#fff", fontSize: 12 }}>{small ? `’${String(y.year).slice(2)}` : y.year}</text> : null}</g> : null))}
      <text x={cuts.find((q) => q.year === best.year)!.x} y={y1 + h + 18}>{words.best} <tspan className="n">{n1(best.v)}</tspan></text>
      <text x={0} y={y2 - 11} className="b" style={{ fontSize: small ? 13 : 15, fill: RED }}>{words.sold}</text><text x={total * S} y={y2 - 10} textAnchor="end" className="n" style={{ fontSize: small ? 17 : 24, fill: RED }}>{small ? "" : n0(total)}</text>
      {small ? <text x={W} y={y2 - 10} textAnchor="end" className="n" style={{ fontSize: 17, fill: RED }}>{n0(total)}</text> : null}
      {sold.map((c) => <g key={c.name}><rect x={c.x + 0.8} y={y2 + 0.8} width={c.v * S - 3} height={h - 1.6} fill="#fff" stroke={c.plan ? "var(--grey)" : RED} strokeDasharray={c.plan ? "5 4" : undefined} strokeWidth="1.6" />{small ? null : <><text x={c.x + (c.v > 60 ? 0 : 0)} y={y2 + h + 18}>{wrap(c.name, c.plan ? 34 : Math.max(11, Math.floor((c.v * S) / 6.6))).map((l, i) => <tspan key={l} x={c.x} dy={i ? 15 : 0}>{l}</tspan>)}</text><text x={(c.x ? c.x : on * S) + 9} y={y2 + 27} className="n" style={{ fontSize: 17, fill: c.plan ? "var(--grey)" : RED }}>{n0(c.v)}</text></>}</g>)}
      <rect x={0} y={y2} width={on * S} height={h} fill={INK} />{small ? null : <text x={on * S + 9} y={y2 + h - 12} style={{ fontWeight: 600 }}>{words.runs} <tspan className="n">{on}</tspan></text>}
      {small ? sold.filter((c) => c.v * S > 44).map((c) => <text key={c.v} x={(c.x ? c.x : on * S) + 8} y={y2 + h / 2 + 6} className="n" style={{ fontSize: 16, fill: RED }}>{n0(c.v)}</text>) : null}
      {small ? sold.map((c, i) => <text key={c.name} x={0} y={y2 + h + 21 + i * 18}><tspan className="n">{n0(c.v)}</tspan>  {c.name}{i ? "" : `, ${on} of it running`}</text>) : null}
    </svg></div>
  );
}

/* ---- the queue: a bar a group of years, what operates, what is open, what was withdrawn */
export function Queue({ of, fleet, words }: { of: { name: string; run: number; open: number; gone: number; all: number; n: number }[]; fleet: number; words: { run: string; open: string; gone: string; fleet: string; asked: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(800), small = W < 560, L = small ? 0 : 118, top = Math.max(...of.map((q) => q.all)), S = (W - L - (small ? 58 : 84)) / top, line = small ? 48 : 40, Y0 = 52, H = Y0 + of.length * line + 10;
  return (
    <div ref={box}><p className="key"><span><span className="swatch" style={{ background: INK }} />{words.run}</span><span><span className="swatch" style={{ background: "#fff", border: `1.5px solid ${RED}` }} />{words.open}</span><span><span className="swatch" style={{ background: PALE }} />{words.gone}</span></p>
    <svg width={W} height={H} role="img" aria-label={`MW requested. ${of.map((q) => `${q.name}: ${n1(q.all)}, of it ${n1(q.run)} operating, ${n1(q.gone)} withdrawn, ${n1(q.open)} open`).join("; ")}. ${words.fleet} ${n1(fleet)}.`}>
      <text x={W} y={Y0 - (small ? 6 : 12)} textAnchor="end" className="g" style={{ fontSize: 12 }}>{words.asked}</text><text x={L + fleet * S} y={14} textAnchor="end" className="b">{words.fleet} <tspan className="n" style={{ fontWeight: 400 }}>{n1(fleet)}</tspan></text><line x1={L + fleet * S} x2={L + fleet * S} y1={22} y2={H - 4} stroke={INK} strokeDasharray="4 3" />
      {of.map((q, i) => { const y = Y0 + i * line + (small ? 17 : 0), h = 24, x2 = L + q.run * S, x3 = x2 + q.open * S; return <g key={q.name}>
        <text x={0} y={small ? y - 5 : y + 17} style={small ? HALO : undefined}>{q.name}</text>
        <rect x={L} y={y} width={q.run ? Math.max(1.5, q.run * S) : 0} height={h} fill={INK} />{q.open * S > 6 ? <rect x={x2 + 0.8} y={y + 0.8} width={q.open * S - 1.6} height={h - 1.6} fill="#fff" stroke={RED} strokeWidth="1.6" /> : q.open ? <line x1={x2 + 0.8} x2={x2 + 0.8} y1={y} y2={y + h} stroke={RED} strokeWidth="1.6" /> : null}<rect x={x3 + (q.open || q.run ? 1 : 0)} y={y} width={Math.max(0, q.gone * S - 1)} height={h} fill={PALE} />
        <text x={W} y={y + 17} textAnchor="end" className="n">{n0(Math.round(q.all))}</text></g>; })}
    </svg></div>
  );
}

/* ---- the wells, hung from the ground: depth downward on one scale, the temperature at the foot */
// A well still being drilled ends in a short open stub: the stub has no scale, because no page gives the depth it will reach.
export type Well = { who: string; what: string; ft: number; basis: string; temp: string; hot: number; days: string; now: string; plan?: boolean };
const STUB = 26;
export function Wells({ of, words }: { of: Well[]; words: { ground: string; feet: string; on: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 760, top = 20000;
  if (small) {
    const S = (W - 8) / top, line = 74;
    return <div ref={box}><svg width={W} height={of.length * line + 22} role="img" aria-label={of.map((q) => `${q.who}, ${q.what}: ${n0(q.ft)} feet, ${q.basis}; ${q.temp}; ${q.days}`).join("; ")}>
      {[0, 5000, 10000, 15000, 20000].map((t) => <g key={t}>{of.map((q, i) => <line key={q.what} x1={t * S} x2={t * S} y1={24 + i * line + 31} y2={24 + i * line + 48} stroke={QUIET} />)}<text x={t * S} y={11} textAnchor={t === 0 ? "start" : t === top ? "end" : "middle"} className="n g">{n0(t)}</text></g>)}
      {of.map((q, i) => { const y = 24 + i * line; return <g key={q.what}><text x={0} y={y + 12} className="b" style={HALO}>{q.who}</text><text x={0} y={y + 28} style={HALO}>{q.what}</text>
        {/hole/.test(q.basis) ? <rect x={0.8} y={y + 35.8} width={q.ft * S - 1.6} height={7.4} fill="#fff" stroke={INK} strokeWidth="1.6" /> : <rect x={0} y={y + 35} width={q.ft * S} height={9} fill={INK} />}{q.plan ? <path d={`M${q.ft * S + STUB},${y + 35.6} H${q.ft * S + 1} M${q.ft * S + STUB},${y + 43.4} H${q.ft * S + 1}`} stroke={INK} strokeWidth="1.3" strokeDasharray="4 3" /> : null}<text x={0} y={y + 60} style={{ fontSize: 12.5, ...HALO }}>{q.days ? <tspan className="b" style={{ fill: q.who === "Fervo" ? RED : INK }}>{q.days.replace(/^in /, "")}, </tspan> : null}<tspan className="n">{n0(q.ft)}</tspan> ft{q.basis === "at most" ? " at most" : ""}, {q.temp}{q.plan ? `, ${words.on}` : ""}</text></g>; })}
    </svg></div>;
  }
  const L = 122, T = 74, D = 540, H = D, S = (D - T - 40) / top, slot = (W - L) / of.length, Y = (v: number) => T + v * S;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={of.map((q) => `${q.who}, ${q.what}: ${n0(q.ft)} feet, ${q.basis}; ${q.temp}; ${q.days}`).join("; ")}>
      {[5000, 10000, 15000, 20000].map((t) => <g key={t}><line x1={L} x2={W} y1={Y(t)} y2={Y(t)} stroke={HAIR} /><text x={L - 10} y={Y(t) + 4} textAnchor="end" className="n g">{n0(t)}</text></g>)}
      <rect x={L} y={T} width={W - L} height={3} fill={INK} /><text x={0} y={T + 5} className="b">{words.ground}</text><text x={L - 10} y={Y(5000) + 20} textAnchor="end" className="g">{words.feet}</text>
      {of.map((q, i) => { const x = L + slot * i + 16, hot = q.hot > 500, target = /target/.test(q.temp), at = Y(q.ft); return <g key={q.what}>
        <text x={x - 6} y={18} className="b">{q.who}</text>{wrap(q.what, Math.floor((slot - 14) / 6.2)).map((l, m) => <text key={l} x={x - 6} y={35 + m * 15} style={{ fontSize: 12.5 }}>{l}</text>)}
        {/hole/.test(q.basis) ? <rect x={x + 0.8} y={T} width={10.4} height={at - T - 0.8} data-ft={q.ft} fill="#fff" stroke={INK} strokeWidth="1.6" /> : <rect x={x} y={T} width={12} height={at - T} data-ft={q.ft} fill={INK} />}
        {q.plan ? <path d={`M${x + 0.8},${at + 1} V${at + STUB + 14} M${x + 11.2},${at + 1} V${at + STUB + 14}`} stroke={INK} strokeWidth="1.6" strokeDasharray="5 4" /> : null}
        {q.days ? <><text x={x + 22} y={at - 36} style={HALO}>{/under/.test(q.days) ? "under " : ""}<tspan className="n" style={{ fontSize: 27, fill: q.who === "Fervo" ? RED : INK }}>{q.days.replace(/^in |under | days$/g, "").replace(" and ", ", ")}</tspan> days</text></> : null}<text x={x + 22} y={at - 18} style={HALO}><tspan className="n">{n0(q.ft)}</tspan> ft {q.basis}</text>{wrap(target ? `${words.on}; 750°F is the target` : q.hot ? `in rock at ${q.temp}` : q.temp, 17).map((l, m) => <text key={l} x={x + 22} y={at - 2 + m * 15} className="g" style={{ ...HALO, ...(hot && !target ? { fill: INK, fontWeight: 600 } : {}) }}>{l}</text>)}</g>; })}
    </svg></div>
  );
}

/* ---- a kilowatt, by who says so: reported solid, a target outlined, an estimate or a model in stone */
type Kw = { name: string; v: number; kind: "reported" | "target" | "aim" | "model" | "old" | "sold"; note: string; first?: number };
export function Kilowatt({ of }: { of: { group: string; of: Kw[] }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, L = small ? 0 : 400, S = (W - L - (small ? 4 : 74)) / Math.max(...of.flatMap((g) => g.of.map((q) => q.v))), line = small ? 42 : 27, head = 34;
  const fill = { reported: RED, target: "#fff", aim: "#fff", model: PALE, old: "#fff", sold: INK }, edge = { target: RED, aim: INK, old: INK } as Record<string, string>;
  let y = 0; const rows = of.map((g) => { const at = y; y += head + g.of.length * line + 8; return at; });
  return (
    <div ref={box}><svg width={W} height={y} role="img" aria-label={of.map((g) => `${g.group}: ${g.of.map((q) => `${q.name} USD ${n0(q.v)}`).join(", ")}`).join("; ")}>
      {of.map((g, k) => <g key={g.group}><line x1={0} x2={W} y1={rows[k] + 0.5} y2={rows[k] + 0.5} stroke={k ? HAIR : INK} /><text x={0} y={rows[k] + 22} className="b">{g.group}</text>
        {g.of.map((q, i) => { const o = rows[k] + head + i * line, by = o + (small ? 19 : 2), h = small ? 13 : 19, w = q.v * S, line2 = edge[q.kind]; return <g key={q.name}><text x={0} y={o + 14}>{q.name}{q.note ? <tspan className="g">. {q.note}</tspan> : null}</text>
          <rect x={L + (line2 ? 0.8 : 0)} y={by + (line2 ? 0.8 : 0)} width={w - (line2 ? 1.6 : 0)} height={h - (line2 ? 1.6 : 0)} fill={fill[q.kind]} stroke={line2} strokeWidth="1.6" strokeDasharray={q.kind === "old" ? "5 3" : undefined} />{q.first ? <rect x={L} y={by} width={q.first * S} height={h} fill={RED} /> : null}
          <text x={small ? W : L + w + 9} y={o + (small ? 14 : 17)} textAnchor={small ? "end" : "start"} className="n" style={{ fontSize: q.kind === "reported" ? 20 : 15, fill: q.kind === "reported" ? RED : INK }}>{n0(q.v)}</text></g>; })}</g>)}
    </svg></div>
  );
}

/* ---- the twelve months' money and the loan that is not closed, on one scale */
export function Money({ parts, loan, words }: { parts: { name: string; v: number; c: string }[]; loan: { v: number }; words: { raised: string; loan: string; loanShort: string; loanNote: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, all = parts.reduce((a, p) => a + p.v, 0), S = W / loan.v, h = small ? 56 : 84, cut = parts.map((p, i) => ({ ...p, x: parts.slice(0, i).reduce((a, q) => a + q.v, 0) * S })), y2 = 26 + h + (small ? 48 + parts.length * 20 : 78), col: Record<string, string> = { red: RED, ink: INK, grey: "var(--grey)", quiet: QUIET };
  return (
    <div ref={box}><svg width={W} height={y2 + h + 28} role="img" aria-label={`USD million. ${words.raised} ${n1(all)}: ${parts.map((p) => `${p.name} ${n1(p.v)}`).join(", ")}. ${words.loan}: up to ${n0(loan.v)}, ${words.loanNote}.`}>
      <text x={0} y={16} className="b" style={{ fontSize: small ? 13 : 15 }}>{words.raised}</text><text x={all * S} y={17} textAnchor="end" className="n" style={{ fontSize: small ? 16 : 24 }}>{small ? "" : n1(all)}</text>{small ? <text x={W} y={17} textAnchor="end" className="n" style={{ fontSize: 16 }}>{n1(all)}</text> : null}
      {cut.map((p) => <rect key={p.name} x={p.x} y={26} width={Math.max(1.5, p.v * S - 1.5)} height={h} fill={col[p.c]} />)}
      {small ? cut.map((p, i) => <g key={p.name}><rect x={0} y={26 + h + 12 + i * 20} width={11} height={11} fill={col[p.c]} /><text x={18} y={26 + h + 22 + i * 20} style={{ fill: p.c === "red" ? RED : INK }}>{p.name}</text><text x={W} y={26 + h + 22 + i * 20} textAnchor="end" className="n">{n1(p.v)}</text></g>)
        : cut.map((p) => (p.v * S > 70 ? <g key={p.name}><text x={p.x} y={26 + h + 19} className="b" style={{ fill: p.c === "red" ? RED : INK }}>{p.name}</text><text x={p.x} y={26 + h + 36} className="n">{n1(p.v)}</text></g> : <g key={p.name}><line x1={p.x + (p.v * S) / 2} x2={p.x + (p.v * S) / 2} y1={26 + h} y2={26 + h + 54} stroke={INK} /><text x={p.x + (p.v * S) / 2 + 7} y={26 + h + 58}>{p.name} <tspan className="n">{n1(p.v)}</tspan></text></g>))}
      <rect x={0.8} y={y2 + 0.8} width={loan.v * S - 1.6} height={h - 1.6} fill="#fff" stroke={RED} strokeWidth="1.6" strokeDasharray="6 4" /><text x={small ? 0 : 14} y={small ? y2 - 9 : y2 + 36} className="b" style={{ fontSize: small ? 13 : 15 }}>{small ? words.loanShort : words.loan}</text><text x={14} y={y2 + (small ? 33 : 57)}>{words.loanNote}</text><text x={small ? W : W - 12} y={small ? y2 - 9 : y2 + 50} textAnchor="end" className="n" style={{ fontSize: small ? 16 : 24 }}><tspan style={{ fontSize: 13 }}>up to </tspan>{n0(loan.v)}</text>
    </svg></div>
  );
}

/* ---- venture rounds by year: one company under, the others over it */
export function Rounds({ of, words }: { of: { year: number; one: number; rest: number; n: number }[]; words: { one: string; rest: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(716), H = 300, T = 26, B = 44, slot = W / of.length, top = Math.max(...of.map((q) => q.one + q.rest)), say = (v: number) => (W < 420 ? n0(Math.round(v)) : n1(v)), Y = (v: number) => T + (H - T - B) * (1 - v / top);
  return (
    <div ref={box}><p className="key"><span><span className="swatch" style={{ background: PALE }} />{words.rest}</span><span><span className="swatch" style={{ background: RED }} />{words.one}</span></p><svg width={W} height={H} role="img" aria-label={of.map((q) => `${q.year}: ${words.rest} ${n1(q.rest)}, ${words.one} ${n1(q.one)}, ${q.n} rounds`).join("; ")}>
      {of.map((q, i) => { const x = slot * i + slot * 0.16, w = slot * 0.68; return <g key={q.year}><rect x={x} y={Y(q.rest)} width={w} height={Math.max(0, Y(0) - Y(q.rest))} fill={PALE} />{q.one ? <><rect x={x} y={Y(q.rest + q.one)} width={w} height={Y(q.rest) - Y(q.rest + q.one) - 1.5} fill={RED} /><text x={x + w / 2} y={Y(q.rest + q.one) + (Y(q.rest) - Y(q.rest + q.one) < 24 ? -6 : 19)} textAnchor="middle" className="n" style={{ fill: Y(q.rest) - Y(q.rest + q.one) < 24 ? RED : "#fff" }}>{say(q.one)}</text></> : null}
        <text x={x + w / 2} y={(q.rest > 45 ? Y(q.rest) + 16 : Y(q.rest) - 6)} textAnchor="middle" className="n" style={{ fill: INK }}>{q.rest ? say(q.rest) : "0"}</text>
        <text x={x + w / 2} y={H - 26} textAnchor="middle" className="b">{q.year}</text><text x={x + w / 2} y={H - 8} textAnchor="middle" className="g" style={{ fontSize: 12 }}>{W < 420 ? q.n : q.n === 1 ? "1 round" : `${q.n || "no"} rounds`}</text></g>; })}
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
    </svg></div>
  );
}

/* ---- what one share cost, sale by sale, and what it trades at */
export function Shares({ of, word }: { word: string; of: { name: string; when: string; v: number; kind: "private" | "listed" }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), last = of.filter((q) => q.kind === "private").at(-1)!, label = of.map((q) => `${q.name}, ${q.when}: USD ${q.v.toFixed(2)}`).join("; ");
  if (W < 700) return <div ref={box}><div data-scale="shares" role="img" aria-label={label}>{of.map((q) => <div key={q.name} className="lie"><p><b>{q.name}</b> <span className="note">{q.when}</span><span className="fig">{q.v.toFixed(2)}</span></p><div className="track" style={{ position: "relative" }}><div className="bar" data-c={q.kind === "listed" ? "cardinal" : "ink"} data-bar={q.v} style={{ width: `${(100 * q.v) / 27}%`, height: 16 }} />{q.kind === "listed" ? <i style={{ left: `${(100 * last.v) / 27}%` }} /> : null}</div></div>)}</div><p className="note">{word}, {last.v.toFixed(2)}, is the dark line.</p></div>;
  const H = 340, T = 34, B = 58, slot = W / of.length, Y = (v: number) => T + (H - T - B) * (1 - v / 27), k = of.indexOf(last);
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={label}>
      {of.map((q, i) => { const x = slot * i + slot * 0.1, w = slot * 0.8; return <g key={q.name + q.when}><rect x={x} y={Y(q.v)} width={w} height={Y(0) - Y(q.v)} fill={q.kind === "listed" ? RED : INK} />
        <text x={x + w / 2} y={Y(q.v) - 8} textAnchor="middle" className="n" style={{ fontSize: 19, fill: q.kind === "listed" ? RED : INK, ...(q.v < last.v && q.kind === "listed" ? { ...HALO } : {}) }}>{q.v.toFixed(2)}</text>
        <text x={x + w / 2} y={H - 38} textAnchor="middle" className="b">{q.name}</text><text x={x + w / 2} y={H - 21} textAnchor="middle" className="g" style={{ fontSize: 12 }}>{q.when}</text></g>; })}
      <line x1={slot * (k + 0.9)} x2={W} y1={Y(last.v)} y2={Y(last.v)} stroke={INK} strokeWidth="1.5" strokeDasharray="5 4" />
      {of.map((q, i) => (i > k && q.v > last.v ? <g key={q.name}><line x1={slot * (i + 0.1)} x2={slot * (i + 0.9)} y1={Y(last.v)} y2={Y(last.v)} stroke={RED} strokeWidth="2.5" /><line x1={slot * (i + 0.1)} x2={slot * (i + 0.9)} y1={Y(last.v)} y2={Y(last.v)} stroke="#fff" strokeWidth="1.5" strokeDasharray="5 4" /></g> : null))}
      <text x={slot * (k + 2.5)} y={Y(last.v) - 9} textAnchor="middle" style={{ fontSize: 12, ...HALO }}>{word}</text>
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
    </svg></div>
  );
}

/* ---- the flow tests, one after another: as wide as they lasted, as high as they flowed, on one scale */
export function Flows({ of, line, words }: { of: { who: string; when: string; days: number; at: number; peak?: number; say: string; c: string; upto?: boolean }[]; line?: [number, string]; words: { peak: string; days: string; lineShort: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, gap = small ? 0 : 56, S = small ? (W - 4) / 40 : (W - 2 * gap - 4) / of.reduce((a, q) => a + q.days, 0), K = small ? 1.15 : 2.35, top = 126;
  const Test = ({ q, x, y }: { q: (typeof of)[number]; x: number; y: number }) => { const w = q.days * S, h = q.at * K, red = q.c === "red", c = red ? RED : INK, line4 = 34, inside = h > 90; return <g>
    <rect x={x + (q.upto ? 0.8 : 0)} y={y - h + (q.upto ? 0.8 : 0)} width={w - (q.upto ? 1.6 : 0)} height={h} fill={q.upto ? "#fff" : c} stroke={q.upto ? c : undefined} strokeWidth="1.6" />{q.peak ? <><rect x={x} y={y - q.peak * K} width={S} height={(q.peak - q.at) * K} fill={c} /><text x={x + S + 8} y={y - q.peak * K + 13}>{words.peak}</text></> : null}
    <text x={inside ? x + 14 : x} y={inside ? y - h + (small ? 34 : 48) : y - h - 30} className="n" style={{ fontSize: small ? 28 : 40, letterSpacing: "-0.04em", fill: inside ? (q.upto ? c : "#fff") : c, ...(inside ? {} : HALO) }}>{q.at}</text><text x={inside ? x + 14 : x} y={inside ? y - h + (small ? 52 : 70) : y - h - 8} style={{ fill: inside && !q.upto ? "#fff" : INK, ...(inside ? {} : HALO) }}>{q.say}</text>
    <text x={x + w - 8} y={y - 13} textAnchor="end" className="n" style={{ fill: q.upto ? c : "#fff", fontSize: 14 }}>{q.days} {words.days}</text><text x={x} y={y + 19} className="b">{q.who}</text><text x={x} y={y + line4 + 3} className="g">{q.when}</text></g>; };
  const label = of.map((q) => `${q.who}, ${q.when}: ${q.days} days, ${q.say}`).join("; ");
  if (small) { let y = 0; return <div ref={box}><svg width={W} height={of.reduce((a, q) => a + Math.max(q.peak ?? 0, q.at + (q.at * K > 90 ? 4 : 44)) * K + 62, 0)} role="img" aria-label={label}>{of.map((q) => { y += Math.max(q.peak ?? 0, q.at + (q.at * K > 90 ? 4 : 44)) * K + 62; return <Test key={q.who} q={q} x={0} y={y - 52} />; })}</svg>{line ? <p className="note">{words.lineShort}</p> : null}</div>; }
  const G = 24 + top * K; let x = 0;
  return <div ref={box}><svg width={W} height={G + 46} role="img" aria-label={line ? `${label}. ${line[1]}` : label}>{of.map((q) => { const at = x; x += q.days * S + gap; return <Test key={q.who} q={q} x={at} y={G} />; })}{line ? <><line x1={0} x2={of[0].days * S + gap + of[1].days * S + gap - 12} y1={G - line[0] * K} y2={G - line[0] * K} stroke={INK} strokeDasharray="5 4" /><line x1={of[0].days * S + gap + of[1].days * S + gap} x2={W} y1={G - line[0] * K} y2={G - line[0] * K} stroke="#fff" strokeDasharray="5 4" /><text x={0} y={G - line[0] * K - 9}>{line[1]}</text></> : null}<line x1={0} x2={W} y1={G + 0.5} y2={G + 0.5} stroke={INK} /></svg></div>;
}

/* ---- one kilowatt: a year's revenue cut in two, and what is left as a share of the cost, against the price of the one loan */
export function OneKw({ sale, run, credit, cases, words }: { sale: number; run: number; credit: number; cases: { name: string; cost: number; at: number[]; c: string }[]; words: { in: string; parts: string[]; bars?: string[] } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, S = (W - 2) / (sale + credit), h = small ? 48 : 64, top = 18, line = small ? 44 : 30, two = small ? 1 : 2, gap = 40, cw = (W - gap * (two - 1)) / two, K = (cw - (small ? 58 : 268)) / top, L = small ? 0 : 210, Y = h + (small ? 104 : 86), H1 = cases.length ? 38 + cases[0].at.length * line + 12 : 0;
  return (
    <div ref={box}><svg width={W} height={cases.length ? Y + (small ? 2 * H1 : H1) + 4 : h + 48} role="img" aria-label={`USD a year for one kilowatt: ${words.in} ${n0(sale)}, ${words.parts[0]} ${run}, ${words.parts[1]} ${sale - run}, ${words.parts[2]} ${credit}. ${cases.map((q) => `${q.name}: ${q.at.map((v, i) => `${words.bars?.[i]} ${v.toFixed(1)}%`).join(", ")}`).join("; ")}.`}>
      <text x={0} y={11} className="b">{words.in} <tspan className="n">{n0(sale)}</tspan></text><path d={`M0.8,22 v-4.5 H${sale * S - 0.8} v4.5`} fill="none" stroke={INK} strokeWidth="1.3" />
      <rect x={0} y={24} width={run * S - 1} height={h} fill={PALE} /><rect x={run * S} y={24} width={(sale - run) * S} height={h} fill={RED} /><rect x={sale * S + 2} y={24.8} width={credit * S - 2} height={h - 1.6} fill="#fff" stroke={INK} strokeWidth="1.6" />
      <text x={10} y={24 + h / 2 + 7} className="n" style={{ fontSize: small ? 17 : 22 }}>{run}</text><text x={run * S + 12} y={24 + h / 2 + (small ? 8 : 12)} className="n" style={{ fontSize: small ? 24 : 34, fill: "#fff", letterSpacing: "-0.03em" }}>{sale - run}</text><text x={sale * S + 12} y={24 + h / 2 + 7} className="n" style={{ fontSize: small ? 17 : 22 }}>{credit}</text>
      <text x={0} y={24 + h + 18}>{words.parts[0]}</text><text x={run * S} y={24 + h + 18} className="b" style={{ fill: RED }}>{small ? "" : words.parts[1]}</text>{small ? <><text x={run * S + 12} y={24 + h + 18} className="b" style={{ fill: RED }}>{words.parts[1]}</text><text x={W} y={24 + h + 18} textAnchor="end">{words.parts[2]}</text></> : <text x={sale * S + 2} y={24 + h + 18}>{words.parts[2]}</text>}
      {cases.map((q, i) => { const x = small ? 0 : i * (cw + gap), y = Y + (small ? i * H1 : 0); return <g key={q.name}><line x1={x} x2={x + cw} y1={y} y2={y} stroke={INK} /><text x={x} y={y + 21} className="b" style={{ fontSize: 14 }}>{q.name}</text>
        {q.at.map((v, k) => { const yy = y + 30 + k * line, by = yy + (small ? 19 : 3); return <g key={k}><text x={x} y={yy + (small ? 14 : 18)} style={HALO}>{words.bars?.[k]}</text><rect x={x + L + (k ? 0.8 : 0)} y={by + (k ? 0.8 : 0)} width={v * K - (k ? 1.6 : 0)} height={small ? 14 : 20} fill={k ? "#fff" : q.c === "red" ? RED : INK} stroke={k ? (q.c === "red" ? RED : INK) : undefined} strokeWidth="1.6" /><text x={x + L + v * K + 8} y={by + (small ? 13 : 16)} className="n" style={{ fontSize: k ? 15 : 19, fill: q.c === "red" ? RED : INK }}>{v.toFixed(1)}%</text></g>; })}</g>; })}
    </svg></div>
  );
}

/* ---- the whole company at each price: private prices in black, the market's in red */
/** the days each well took, a bar for each */
export function Days({ of }: { of: { name: string; v: number; say: string }[] }) {
  const top = Math.max(...of.map((q) => q.v));
  return <div data-scale="days" className="values">{of.map((q) => <div key={q.name}><p><b>{q.name}</b></p><div className="track"><div className="bar" data-c="cardinal" data-bar={q.v} style={{ width: `${(100 * q.v) / top}%`, height: 24 }} /><p className="fig">{q.say}</p></div></div>)}</div>;
}
export function Values({ of }: { of: { name: string; when: string; v: number; listed: boolean }[] }) {
  const top = Math.max(...of.map((q) => q.v));
  return <div data-scale="value" className="values">{of.map((q) => <div key={q.name}><p><b>{q.name}</b><span className="note">{q.when}</span></p><div className="track"><div className="bar" data-c={q.listed ? "cardinal" : "ink"} data-bar={q.v} style={{ width: `${(100 * q.v) / top}%`, height: 24 }} /><p className="fig">{n1(q.v)}</p></div></div>)}</div>;
}

/* ---- one company's money, layer over layer */
export function Stack({ of, also }: { also: string; of: { layer: string; parts: { name: string; v: number; firm: boolean; lead?: boolean }[]; c: string }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, L = small ? 0 : 196, top = Math.max(...of.map((q) => q.parts.reduce((a, p) => a + p.v, 0))), S = (W - L - 2) / top, h = small ? 26 : 34, big = (q: (typeof of)[number]) => !small && q.parts.reduce((a, p) => a + p.v, 0) * S > 600 && q.parts.length > 1, tall = (q: (typeof of)[number]) => (small ? (q.parts.length > 3 ? 94 : 78) : big(q) ? 84 : 48);
  return <div ref={box}><svg width={W} height={of.reduce((a, q) => a + tall(q), 0)} role="img" aria-label={of.map((q) => `${q.layer}: ${q.parts.map((p) => `${p.name} ${n1(p.v)}`).join(", ")}`).join("; ")}>{of.map((q, i) => { const y = of.slice(0, i).reduce((a, p) => a + tall(p), 0) + 4; let x = L; const all = q.parts.reduce((a, p) => a + p.v, 0) * S, c = q.c === "red" ? RED : q.c === "grey" ? "var(--grey)" : INK, inline = !small && all > 600;
    return <g key={q.layer}><line x1={0} x2={W} y1={y - 3} y2={y - 3} stroke={HAIR} /><text x={0} y={y + (small ? 14 : 22)} className="b">{q.layer}</text>
      {q.parts.map((p) => { const w = p.v * S, at = x; x += w; return <g key={p.name}><rect x={at + (p.firm ? 0 : 0.8)} y={y + (small ? 22 : 4) + (p.firm ? 0 : 0.8)} width={Math.max(1.2, w - 1.5)} height={h - (p.firm ? 0 : 1.6)} fill={p.firm || w < 8 ? (p.lead ? RED : c) : "#fff"} stroke={p.firm || w < 8 ? undefined : c} strokeWidth="1.6" strokeDasharray={p.firm || w < 8 ? undefined : "6 4"} />{inline && w > 60 ? <text x={at + (p.firm ? 0 : 12)} y={p.firm ? y + 53 : y + 27} style={{ fontSize: 12.5 }}>{p.name} <tspan className="n" style={{ fontSize: p.firm ? 12.5 : 19 }}>{n1(p.v).replace(/\.0$/, "")}</tspan></text> : null}</g>; })}
      {inline ? (q.parts.some((p) => p.v * S <= 60) ? <text x={L} y={y + 71} style={{ fontSize: 12.5 }}>{q.parts.filter((p) => p.v * S <= 60).map((p, k) => <tspan key={p.name}>{k ? ", " : "Also "}{p.name} <tspan className="n">{n1(p.v)}</tspan></tspan>)}</text> : null) : <text x={small ? 0 : L + all + 12} y={small ? y + 66 : y + 26} style={{ fontSize: 12.5 }}>{(small && q.parts.length > 3 ? q.parts.filter((p) => p.v > 100) : q.parts).map((p, k) => <tspan key={p.name}>{k ? ", " : ""}{p.name} <tspan className="n">{n1(p.v).replace(/\.0$/, "")}</tspan></tspan>)}{small && q.parts.length > 3 ? <tspan x={0} dy={16}>{also} {q.parts.filter((p) => p.v <= 100).map((p) => p.name).join(", ")}, <tspan className="n">{n1(q.parts.filter((p) => p.v <= 100).reduce((a, p) => a + p.v, 0))}</tspan></tspan> : null}</text>}</g>; })}</svg></div>;
}

/* ---- the money by place in the chain and by year: a square's area is its sum */
export function Grid({ rows, cols, all, lead, none, undated, total, hot }: { hot: string[]; total: number; rows: { name: string; v: number[]; all: number }[]; cols: string[]; all: string; lead?: string; none: string; undated: string[] }) {
  const foot = cols.map((_, i) => rows.reduce((a, q) => a + q.v[i], 0)), whole = total;
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, L = small ? 0 : 214, R = small ? 62 : 96, slot = (W - L - R) / cols.length, top = Math.max(...rows.flatMap((q) => q.v)), K = Math.min(small ? slot - 2 : slot - 14, 92) / Math.sqrt(top), tall = (q: { v: number[] }) => Math.max(small ? 46 : 38, Math.sqrt(Math.max(...q.v)) * K + (small ? 46 : 16)), Y1 = small ? 36 : 26;
  let y = Y1; const at = rows.map((q) => { const o = y; y += tall(q); return o; });
  return <div ref={box}><svg width={W} height={y + (small ? 54 : 34)} role="img" aria-label={[...rows, { name: all, v: foot, all: whole }].map((q) => `${q.name}: ${q.v.map((v, i) => (v ? `${cols[i]} ${n1(v)}` : "")).filter(Boolean).join(", ") || "none"}, all ${n1(q.all)}`).join("; ")}>
    {cols.map((c, i) => <text key={c} x={L + slot * (i + 0.5)} y={14} textAnchor="middle" className={hot.includes(c) ? "b" : "g"} style={{ fontSize: 12, fill: hot.includes(c) ? RED : undefined }}>{small ? (i === cols.length - 1 ? undated.map((u, k) => <tspan key={u} x={L + slot * (i + 0.5)} dy={k ? 14 : 0}>{u}</tspan>) : c.replace(/^to 20/, "to ’").replace(/^20/, "’")) : c}</text>)}<text x={W} y={14} textAnchor="end" className="g" style={{ fontSize: 12 }}>{all}</text>
    {rows.map((q, r) => { const o = at[r], h = tall(q), red = q.name === lead, mid = small ? o + 22 + (h - 44) / 2 : o + h / 2; return <g key={q.name}><line x1={0} x2={W} y1={o} y2={o} stroke={r ? HAIR : INK} /><text x={0} y={small ? o + 15 : mid + 5} className="b" style={{ fill: red ? RED : INK }}>{q.name}</text>
      {q.v.map((v, i) => { const s = Math.sqrt(v) * K, x = L + slot * (i + 0.5), box2 = !small && s > 44; return v ? <g key={cols[i]}><rect x={x - s / 2} y={mid - s / 2} width={s} height={s} fill={red ? RED : INK} />{small ? <text x={x} y={o + h - 7} textAnchor="middle" className="n" style={{ fontSize: 12, fill: red ? RED : INK }}>{v < 10 ? n1(v) : n0(Math.round(v))}</text> : <text x={box2 ? x : x + s / 2 + 5} y={mid + 5} textAnchor={box2 ? "middle" : "start"} className="n" style={{ fontSize: 13, fill: box2 ? "#fff" : INK }}>{n1(v)}</text>}</g> : null; })}
      <text x={W} y={small ? o + 15 : mid + 5} textAnchor="end" className={q.all ? "n" : "g"} style={{ fontSize: q.all ? 15 : 13, fill: red ? RED : q.all ? INK : undefined }}>{q.all ? n1(q.all) : none}</text></g>; })}
    <line x1={0} x2={W} y1={y} y2={y} stroke={INK} /><text x={0} y={small ? y + 17 : y + 23} className="b">{all}</text>{foot.map((v, i) => <text key={cols[i]} x={L + slot * (i + 0.5)} y={small ? y + 40 : y + 23} textAnchor="middle" className="n" style={{ fontSize: small ? 12 : 15, fill: hot.includes(cols[i]) ? RED : INK }}>{small ? n0(Math.round(v)) : n1(v)}</text>)}<text x={W} y={small ? y + 17 : y + 23} textAnchor="end" className="n" style={{ fontSize: 15 }}>{n1(whole)}</text></svg></div>;
}

/* ---- wells, one line each */
export function Tally({ of }: { of: { name: string; low: number; high: number; done: boolean }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(800), step = W < 560 ? 6.4 : 7.4, per = Math.floor(W / step), h = 26;
  return <div ref={box}>{of.map((q) => { const rows = Math.ceil(q.high / per); return <div key={q.name} className="tally"><p><span>{q.name}</span><span className="fig" data-red={q.done ? undefined : 1}>{q.low === q.high ? q.low : <>{q.low}<i> to </i>{q.high}</>}</span></p><svg width={W} height={rows * (h + 6)} role="img" aria-label={`${q.name}: ${q.low === q.high ? q.low : `${q.low} to ${q.high}`}`}>{Array.from({ length: q.high }, (_, i) => <line key={i} x1={(i % per) * step + 1.5} x2={(i % per) * step + 1.5} y1={Math.floor(i / per) * (h + 6)} y2={Math.floor(i / per) * (h + 6) + h} stroke={q.done ? INK : i < q.low ? RED : "#d9b3b3"} strokeWidth="2.6" />)}</svg></div>; })}</div>;
}

/* ---- prices of a megawatt-hour, from one end to the other */
export function Prices({ of }: { of: { name: string; lo: number; hi: number; c: string; note: string }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(716), small = W < 560, L = small ? 0 : 262, a = 60, b = 120, S = (W - L - (small ? 0 : 12)) / (b - a), X = (v: number) => L + (v - a) * S, line = small ? 54 : 44, H = 24 + of.length * line;
  return <div ref={box}><svg width={W} height={H} role="img" aria-label={of.map((q) => `${q.name}: ${q.lo === q.hi ? q.lo : `${q.lo} to ${q.hi}`}, ${q.note}`).join("; ")}>
    {[60, 80, 100, 120].map((t) => <g key={t}>{small ? of.map((_, i) => <line key={i} x1={X(t)} x2={X(t)} y1={24 + i * line + 22} y2={24 + i * line + 46} stroke={HAIR} />) : <line x1={X(t)} x2={X(t)} y1={18} y2={H} stroke={HAIR} />}<text x={X(t)} y={12} textAnchor={t === 60 && small ? "start" : t === 120 ? "end" : "middle"} className="n g" style={{ fontSize: 12 }}>{t}</text></g>)}
    {of.map((q, i) => { const y = 24 + i * line, by = y + (small ? 26 : 12), one = q.hi === q.lo, c = q.c === "red" ? RED : q.c === "ink" || q.c === "open" ? INK : "var(--grey)", right = X(q.hi) > W - 92; return <g key={q.name}>
      <text x={0} y={y + (small ? 15 : 16)} className={q.c === "pale" ? undefined : "b"} style={{ ...(small ? {} : HALO), fill: q.c === "red" ? RED : INK }}>{q.name}{small ? <tspan className="g" style={{ fontWeight: 400 }}>, {q.note}</tspan> : null}</text>{small ? null : <text x={0} y={y + 32} className="g" style={{ fontSize: 12 }}>{q.note}</text>}
      {one ? <circle cx={X(q.lo)} cy={by + 8} r={7} fill={q.c === "open" ? "#fff" : c} stroke={c} strokeWidth="1.6" /> : <rect x={X(q.lo)} y={by} width={(q.hi - q.lo) * S} height={16} fill={c} />}
      <text x={one ? X(q.lo) + (right ? -13 : 13) : X(q.lo) - 6} y={by + 13} textAnchor={one ? (right ? "end" : "start") : small && X(q.lo) < 44 ? "start" : "end"} className="n" style={{ ...HALO, fill: c }} dx={!one && small && X(q.lo) < 44 ? (q.hi - q.lo) * S + 12 : 0}>{!one && small && X(q.lo) < 44 ? `${q.lo} to ${q.hi}` : q.lo}</text>{one || (small && X(q.lo) < 44) ? null : <text x={X(q.hi) + 6} y={by + 13} className="n" style={{ ...HALO, fill: c }}>{q.hi}</text>}</g>; })}</svg></div>;
}

/* ---- the contracts: solid where a contract stands, an outline where it does not */
export function Contracts({ of, lead, groups }: { groups: string[]; of: { seller: string; buyer: string; mw: number; firm: boolean; group: number; runs?: number; says: ReactNode; upto?: string }[]; lead: string }) {
  const top = Math.max(...of.map((q) => q.mw));
  return <div data-scale="contracts" className="contracts">{of.map((q, i) => { const red = q.buyer.replace(/^NV Energy, for /, "") === lead; return <Fragment key={q.seller + q.buyer + q.mw}>{q.group !== of[i - 1]?.group ? <h3 className="smallhead">{groups[q.group]}</h3> : null}<div><p><b>{q.seller}</b> to {q.buyer}</p><p className="fig v">{q.upto ? <span className="near">{q.upto} </span> : null}{n0(q.mw)}</p><div className="track"><div className="bar" data-c={red ? "open-cardinal" : "open"} data-dash={q.firm ? undefined : 1} data-bar={q.mw} style={{ width: `${(100 * q.mw) / top}%`, height: 20 }}>{q.runs ? <i style={{ width: `${(100 * q.runs) / q.mw}%` }} /> : null}</div></div><p className="note">{q.says}</p></div></Fragment>; })}</div>;
}

/* ---- a case at a time, each a line from a first figure to a second, against what they have to beat */
export type Lane = { a: number; b: number; c: "red" | "ink"; name: string };
export function Spans({ of, marks, lo, hi, ticks, unit, ends }: { of: { name: string; note?: string; part?: string; lanes: Lane[] }[]; marks: { v: number; say: string }[]; lo: number; hi: number; ticks: number[]; unit: string; ends: [string, string] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, L = small ? 34 : 400, R = small ? 44 : 60, S = (W - L - R) / (hi - lo), X = (v: number) => L + (v - lo) * S, lane = small ? 40 : 31, head = small ? 26 : 0, top = small ? 30 + marks.length * 18 : 30 + marks.length * 18, tall = of.map((q) => head + (small && q.note ? 17 : 0) + q.lanes.length * lane + (q.lanes.length === 1 ? 24 : 16)), up = of.map((q) => (q.part ? 40 : 0)), at = tall.map((_, i) => top + up[i] + tall.slice(0, i).reduce((x, y, k) => x + y + up[k], 0)), H = top + tall.reduce((x, y, k) => x + y + up[k], 0) + 4, f = (v: number) => `${v < 0 ? String.fromCharCode(8722) : ""}${unit === "%" ? Math.abs(v).toFixed(1) : Math.abs(v).toFixed(2)}${unit === "%" ? "%" : ""}`;
  return <div ref={box}><svg width={W} height={H} role="img" aria-label={of.map((q) => `${q.name}: ${q.lanes.map((l) => `${l.name}, ${ends[0]} ${f(l.a)}, ${ends[1]} ${f(l.b)}`).join("; ")}`).join(". ")}>
    {ticks.map((t) => <g key={t}><line x1={X(t)} x2={X(t)} y1={top - 6} y2={H} stroke={HAIR} /><text x={X(t)} y={top - 12} textAnchor="middle" className="n g" style={{ fontSize: 12 }}>{unit === "%" ? `${t < 0 ? String.fromCharCode(8722) : ""}${Math.abs(t)}%` : t.toFixed(1)}</text></g>)}
    {marks.map((m, i) => { const long = m.say.length * 7, flip = small ? X(m.v) + 7 + long > W : X(m.v) > W * 0.5, tx = flip && small ? Math.max(long, Math.min(W, X(m.v) + long / 2)) : X(m.v) + (flip ? -7 : 7), from = small && flip ? i * 18 + 19 : i * 18 + 4; return <g key={m.say}>{small ? <><line x1={X(m.v)} x2={X(m.v)} y1={from} y2={top} stroke={INK} strokeWidth="1.5" />{at.map((y, k) => <line key={k} x1={X(m.v)} x2={X(m.v)} y1={y + head + (of[k].note ? 17 : 0) + 4} y2={y + tall[k]} stroke={INK} strokeWidth="1.5" />)}</> : <line x1={X(m.v)} x2={X(m.v)} y1={from} y2={H} stroke={INK} strokeWidth="1.5" />}<text x={tx} y={i * 18 + 14} textAnchor={flip ? "end" : "start"} className="b">{m.say}</text></g>; })}
    {of.map((q, i) => { const y = at[i], y0 = y + head + (small && q.note ? 17 : 0) + 6; return <g key={q.name}><line x1={0} x2={W} y1={y} y2={y} stroke={i || q.part ? HAIR : INK} />{q.part ? <><line x1={0} x2={W} y1={y - 40} y2={y - 40} stroke={INK} /><text x={0} y={y - 13} className="b" style={{ ...HALO, fontFamily: "var(--font-serif)", fontSize: small ? 16 : 17 }}>{q.part}</text></> : null}
      <text x={0} y={y + 20} className="b" style={HALO}>{q.name}</text>{q.note ? <text x={0} y={y + 38} className="g" style={HALO}>{q.note}</text> : null}
      {q.lanes.map((l, k) => { const yy = y0 + k * lane + 13, c = l.c === "red" ? RED : INK, back = l.b < l.a, wide = 8 * f(l.a).length; const put = (v: number, right: boolean) => { const w = 8 * f(v).length + 14, x = X(v), hit = marks.find((m) => (right ? X(m.v) > x - 2 && X(m.v) < x + w : X(m.v) < x + 2 && X(m.v) > x - w)); return hit ? { x: right ? Math.min(x - 8, X(hit.v) - 5) : Math.max(x - 8, X(hit.v) + 5), y: yy + 21, textAnchor: (right ? (X(hit.v) - x < 24 ? "end" : "start") : "start") as "start" } : { x: x + (right ? 12 : -12), y: yy + 5, textAnchor: (right ? "start" : "end") as "start" }; }; const pa = put(l.a, back), pb = put(l.b, !back); return <g key={l.name}>{pa.y === yy + 5 ? <rect x={back ? X(l.a) + 10 : X(l.a) - 13 - wide} y={yy - 9} width={wide + 3} height={18} fill="#fff" /> : null}<line x1={X(l.a)} x2={X(l.b)} y1={yy} y2={yy} stroke={c} strokeWidth="2" /><circle cx={X(l.a)} cy={yy} r="6.5" fill={c} /><circle cx={X(l.b)} cy={yy} r="5.7" fill="#fff" stroke={c} strokeWidth="1.8" />
        <text {...pa} className="n" style={{ ...HALO, fill: c }}>{f(l.a)}</text><text {...pb} className="n" style={{ ...HALO, fill: c }}>{f(l.b)}</text></g>; })}</g>; })}
  </svg></div>;
}
/* ---- the rock's heat against the tools' ratings, on one thermometer */
export type Heat = { who: string; what: string; lo: number; hi: number; c: "red" | "ink"; say: string; open?: boolean };
export function Heats({ groups, lo, hi, ticks, guide }: { groups: { name: string; of: Heat[] }[]; lo: number; hi: number; ticks: number[]; guide: { v: number; say: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, L = small ? 8 : 400, S = (W - L - (small ? 20 : 170)) / (hi - lo), X = (v: number) => L + (Math.max(lo, v) - lo) * S, line = small ? 52 : 34, head = 38, top = 64, near = (t: number) => Math.abs(X(t) - X(guide.v)) < 34;
  const at = groups.map((_, i) => top + groups.slice(0, i).reduce((a, g) => a + head + g.of.length * line + 10, 0)), H = top + groups.reduce((a, g) => a + head + g.of.length * line + 10, 0);
  return <div ref={box}><svg width={W} height={H} role="img" aria-label={groups.map((g) => `${g.name}: ${g.of.map((q) => `${q.who}, ${q.what}, ${q.say}`).join("; ")}`).join(". ")}>
    {ticks.map((t) => <g key={t}><line x1={X(t)} x2={X(t)} y1={top - 6} y2={H} stroke={HAIR} />{[[t, "C"], [Math.round(t * 1.8 + 32), "F"]].map(([v, of], m) => <text key={of} x={X(t) + (near(t) ? -4 : 0)} y={top - 28 + 16 * m} textAnchor={near(t) ? "end" : "middle"} className="n g" style={{ fontSize: 12 }}>{Number(v).toLocaleString("en-US")}°{of}</text>)}</g>)}
    {small ? <><line x1={X(guide.v)} x2={X(guide.v)} y1={20} y2={top} stroke={INK} strokeWidth="1.5" strokeDasharray="4 3" />{groups.map((g, k) => g.of.map((q, i) => { const y = at[k] + head + i * line; return <line key={q.who + q.what} x1={X(guide.v)} x2={X(guide.v)} y1={y + 20} y2={y + 44} stroke={INK} strokeWidth="1.5" strokeDasharray="4 3" />; }))}</> : <line x1={X(guide.v)} x2={X(guide.v)} y1={20} y2={H} stroke={INK} strokeWidth="1.5" strokeDasharray="4 3" />}<text x={X(guide.v) + (small ? 6 : 7)} y={14} className="b">{guide.say}</text>
    {groups.map((g, k) => <g key={g.name}><line x1={0} x2={W} y1={at[k]} y2={at[k]} stroke={INK} /><text x={0} y={at[k] + 23} className="b" style={{ ...HALO, fontSize: 14 }}>{g.name}</text>
      {g.of.map((q, i) => { const y = at[k] + head + i * line, by = y + (small ? 24 : 3), c = q.c === "red" ? RED : INK, one = q.lo === q.hi, w = X(q.hi) - X(q.lo), low = one && !small && q.hi < guide.v; return <g key={q.who + q.what}><text x={0} y={y + 14} style={HALO}><tspan className="b" style={{ fill: c }}>{q.who}</tspan><tspan className="g">, {q.what}</tspan></text>
        {one ? <circle cx={X(q.lo)} cy={by + 8} r="7.5" fill={q.open ? "#fff" : c} stroke={c} strokeWidth="1.8" /> : q.open ? <><rect x={X(q.lo) + 0.8} y={by + 0.8} width={w - 1.6} height={14.4} fill="#fff" stroke={c} strokeWidth="1.6" /><circle cx={X(q.lo)} cy={by + 8} r="7.5" fill={c} /></> : <rect x={X(q.lo)} y={by} width={w} height={16} fill={c} />}
        <text x={low ? X(q.lo) - 13 : X(q.hi) + 13 > W - 96 ? W : small && X(q.hi) < X(guide.v) && X(q.hi) + 48 > X(guide.v) ? X(guide.v) + 12 : X(q.hi) + 13} y={X(q.hi) + 13 > W - 96 ? y + 14 : by + 13} textAnchor={low || X(q.hi) + 13 > W - 96 ? "end" : "start"} className="n" style={{ ...HALO, fill: c }}>{q.say}</text>{q.lo < lo ? <path d={`M${X(lo) + 12},${by + 19}l7,-22M${X(lo) + 19},${by + 19}l7,-22`} stroke="#fff" strokeWidth="3" /> : null}</g>; })}</g>)}
  </svg></div>;
}
/* ---- the cash and the conditional loan, laid along what the megawatts being built cost whole */
export function Cover({ cost, cash, loan, words }: { cost: number; cash: number; loan: number; words: { cost: string; cash: string; gap: string; loan: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, S = (W - 2) / (cash + loan), h = small ? 46 : 62, gap = cost - cash, x = cash * S, y2 = small ? 116 : 130, gy = y2 + h + 14;
  return <div ref={box}><svg width={W} height={gy + (small ? 62 : 46)} role="img" aria-label={`USD million. ${words.cost} ${n1(cost)}. ${words.cash} ${n1(cash)}. ${words.gap} ${n1(gap)}. ${words.loan} ${n0(loan)}.`}>
    <text x={0} y={14} className="b">{words.cost}</text><rect x={0} y={24} width={cost * S} height={h} fill={PALE} /><text x={12} y={24 + h / 2 + 9} className="n" style={{ fontSize: small ? 22 : 28 }}>{n1(cost)}</text>
    <line x1={cost * S} x2={cost * S} y1={24} y2={small ? 24 + h + 6 : y2} stroke={INK} strokeWidth="1.5" />
    <text x={0} y={y2 - 10} className="b" style={{ fill: RED }}>{words.cash}</text><rect x={0} y={y2} width={x - 1} height={h} fill={RED} /><text x={12} y={y2 + h / 2 + 9} className="n" style={{ fontSize: small ? 22 : 28, fill: "#fff" }}>{n1(cash)}</text>
    <rect x={x + 1} y={y2 + 0.8} width={loan * S - 2} height={h - 1.6} fill="#fff" stroke={RED} strokeWidth="1.6" strokeDasharray="6 4" /><text x={W} y={y2 - 10} textAnchor="end" style={HALO}>{words.loan}</text><text x={W - 12} y={y2 + h / 2 + 9} textAnchor="end" className="n" style={{ fontSize: small ? 18 : 24, fill: RED }}>{n0(loan)}</text><line x1={cost * S} x2={cost * S} y1={y2 + 1} y2={gy} stroke={INK} strokeWidth="1.5" />
    <path d={`M${x + 1},${gy - 6}v6H${cost * S}v-6`} fill="none" stroke={INK} />
    {small ? <><text x={cost * S} y={gy + 24} textAnchor="end" className="n" style={{ fontSize: 20 }}>{n1(gap)}</text>{<text x={cost * S} y={gy + 42} textAnchor="end">{words.gap}</text>}</> : <text x={x + 1} y={gy + 28}><tspan className="n" style={{ fontSize: 22 }}>{n1(gap)}</tspan><tspan dx="10">{words.gap}</tspan></text>}
  </svg></div>;
}
/* ---- the leader beside the incumbent, one measure under another */
export function Beside({ of, one, other }: { one: string; other: string; of: { name: string; unit: string; a: number; b: number; say: [string, string] }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, L = small ? 0 : 150, R = small ? 96 : 130, line = small ? 44 : 40, head = 40, tall = head + 2 * line + 14;
  return <div ref={box}><svg width={W} height={of.length * tall} role="img" aria-label={of.map((q) => `${q.name}, ${q.unit}: ${one} ${q.say[0]}, ${other} ${q.say[1]}`).join("; ")}>
    {of.map((q, i) => { const S = (W - L - R) / Math.max(...of.filter((p) => p.unit === q.unit).flatMap((p) => [p.a, p.b])), y = i * tall; return <g key={q.name}><line x1={0} x2={W} y1={y + 0.5} y2={y + 0.5} stroke={i ? HAIR : INK} /><text x={0} y={y + 24} className="b" style={{ fontSize: 15 }}>{q.name}<tspan className="g" style={{ fontWeight: 400, fontSize: 13 }}>, {q.unit}</tspan></text>
      {[[one, q.a, RED, q.say[0]], [other, q.b, INK, q.say[1]]].map(([n, v, c, s], k) => { const yy = y + head + k * line, by = yy + (small ? 18 : 0), w = Math.max(2, Number(v) * S); return <g key={k}><text x={0} y={yy + (small ? 12 : 21)} style={{ fill: String(c) }}>{n}</text><rect x={L} y={by} width={w} height={small ? 20 : 30} fill={String(c)} /><text x={L + w + 10} y={by + (small ? 16 : 22)} className="n" style={{ fontSize: small ? 17 : 22, fill: String(c) }}>{s}</text></g>; })}</g>; })}
  </svg></div>;
}
