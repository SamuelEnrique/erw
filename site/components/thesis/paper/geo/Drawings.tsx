"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44013): the drawings of the geothermal thesis. Each is made for the one thing
// its page says; values come in from the thesis's own data files (data/thesis/next-generation-geothermal.data.json). One law of
// color: cardinal is the one thing the headline is about, ink what runs, is signed or is closed, stone the context, an outline
// what is not firm. Under 640 px a drawing is another one, not the same one smaller.
import type { ReactNode } from "react";
import { useWidth } from "@/components/svgchart";

const INK = "var(--ink)", RED = "var(--cardinal)", HAIR = "var(--hair)", QUIET = "var(--quiet)", PALE = "var(--pale)";
const HALO = { paintOrder: "stroke", stroke: "#fff", strokeWidth: 5 } as const;
const n0 = (v: number) => v.toLocaleString("en-US"), n1 = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
function wrap(s: string, n: number): string[] { const out: string[] = []; for (const w of s.split(" ")) { const l = out[out.length - 1]; if (l !== undefined && l.length + 1 + w.length <= n) out[out.length - 1] = `${l} ${w}`; else out.push(w); } return out; }

/* ---- one company's part of the niche: three sums, each drawn the full width, his part in red */
export function OneOf({ rows, name, rest, slim }: { slim?: boolean; name: string; rest: string; rows: { title: string; unit: string; all: number; one: number; runs?: number; says?: string }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(820), small = W < 620, h = slim ? 44 : small ? 54 : 76, line = h + (small ? 62 : 52);
  const say = (v: number) => (v % 1 ? n1(v) : n0(v));
  return (
    <div ref={box}><svg width={W} height={rows.length * line} role="img" aria-label={rows.map((r) => `${r.title}, ${r.unit}: ${name} ${say(r.one)} of ${say(r.all)}`).join("; ")}>
      {rows.map((r, i) => { const y = i * line + (small ? 38 : 24), w = (W * r.one) / r.all; return <g key={r.title}>
        <text x={0} y={i * line + 14} className="b" style={{ fontSize: 14 }}>{r.title}{r.runs && r.says ? <tspan style={{ fontWeight: 400 }}>{r.says}</tspan> : null}</text><text x={small ? 0 : W} y={i * line + (small ? 31 : 14)} textAnchor={small ? "start" : "end"} className="g">{r.unit.startsWith("USD") ? <>USD <tspan className="n" style={{ fill: INK }}>{say(r.all)}</tspan> million</> : <><tspan className="n" style={{ fill: INK }}>{say(r.all)}</tspan> {r.unit}</>}</text>
        {r.runs ? <><rect x={0.8} y={y + 0.8} width={w - 2.6} height={h - 1.6} fill="#fff" stroke={RED} strokeWidth="1.6" /><rect x={0} y={y} width={(W * r.runs) / r.all} height={h} fill={INK} /></> : <rect x={0} y={y} width={w - 1} height={h} fill={RED} />}<rect x={w + 1} y={y} width={W - w - 1} height={h} fill={PALE} />
        <text x={12 + (r.runs ? (W * r.runs) / r.all : 0)} y={y + h / 2 + (small || slim ? 10 : 14)} className="n" style={{ fill: r.runs ? RED : "#fff", fontSize: small || slim ? 30 : 42, letterSpacing: "-0.04em" }}>{((100 * r.one) / r.all).toFixed(1)}%</text>
        <text x={w - 10} y={y + h - 11} textAnchor="end" style={{ fill: r.runs ? RED : "#fff" }}>{small && w < 200 ? "" : `${name} `}<tspan className="n">{say(r.one)}</tspan></text>
        {W - w > 118 ? <text x={w + 11} y={y + h - 11}>{rest}</text> : null}</g>; })}
    </svg></div>
  );
}

/* ---- what was done and what is due, in order: a column each on the desk, a list on a phone */
export function Dates({ of }: { of: { day: string; say: ReactNode; done: boolean }[] }) {
  return <ol className="dates" style={{ gridTemplateColumns: `repeat(${of.length}, minmax(0, 1fr))` }}>{of.map((q) => <li key={q.day} data-done={q.done ? 1 : 0}><b>{q.day}</b><span>{q.say}</span></li>)}</ol>;
}

/* ---- twenty-five years of building laid end to end, and the contracts under it, on one scale */
export function Lengths({ years, contracts, words }: { years: { year: number; v: number; units: number }[]; contracts: { name: string; v: number; run: number }[]; words: { built: string; sold: string; runs: string; best: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, all = years.reduce((a, y) => a + y.v, 0), S = W / all, h = small ? 58 : 84, y1 = 30, y2 = y1 + h + (small ? 74 : 70), best = years.reduce((a, y) => (y.v > a.v ? y : a));
  const cuts = years.map((y, i) => ({ ...y, x: years.slice(0, i).reduce((a, q) => a + q.v, 0) * S })), sold = contracts.map((c, i) => ({ ...c, x: contracts.slice(0, i).reduce((a, q) => a + q.v, 0) * S })), total = contracts.reduce((a, c) => a + c.v, 0), on = contracts.reduce((a, c) => a + c.run, 0);
  return (
    <div ref={box}><svg width={W} height={y2 + h + (small ? 24 + 18 * sold.length + 12 : 62)} role="img" aria-label={`MW. ${words.built}: ${n1(all)}, ${years.filter((y) => y.v).map((y) => `${y.year} ${n1(y.v)}`).join(", ")}. ${words.sold}: ${n0(total)}, ${contracts.map((c) => `${c.name} ${n0(c.v)}`).join(", ")}. ${words.runs}: ${on}.`}>
      <text x={0} y={18} className="b" style={{ fontSize: small ? 13 : 15 }}>{words.built}</text><text x={W} y={19} textAnchor="end" className="n" style={{ fontSize: small ? 17 : 24 }}>{n1(all)}</text>
      {cuts.map((y) => (y.v ? <g key={y.year}><rect x={y.x} y={y1} width={Math.max(0.6, y.v * S - 1.2)} height={h} fill={y.year === best.year ? INK : "var(--grey)"} />{y.v * S > (small ? 26 : 34) ? <text x={y.x + 5} y={y1 + h - 9} className="n" style={{ fill: "#fff", fontSize: 12 }}>{small ? `’${String(y.year).slice(2)}` : y.year}</text> : null}</g> : null))}
      <text x={cuts.find((q) => q.year === best.year)!.x} y={y1 + h + 18}>{words.best} <tspan className="n">{n1(best.v)}</tspan></text>
      <text x={0} y={y2 - 11} className="b" style={{ fontSize: small ? 13 : 15, fill: RED }}>{words.sold}</text><text x={total * S} y={y2 - 10} textAnchor="end" className="n" style={{ fontSize: small ? 17 : 24, fill: RED }}>{small ? "" : n0(total)}</text>
      {small ? <text x={W} y={y2 - 10} textAnchor="end" className="n" style={{ fontSize: 17, fill: RED }}>{n0(total)}</text> : null}
      {sold.map((c) => <g key={c.name}><rect x={c.x + 0.8} y={y2 + 0.8} width={c.v * S - 3} height={h - 1.6} fill="#fff" stroke={RED} strokeWidth="1.6" />{small ? null : <><text x={c.x + (c.v > 60 ? 0 : 0)} y={y2 + h + 18}>{wrap(c.name, Math.max(11, Math.floor((c.v * S) / 6.6))).map((l, i) => <tspan key={l} x={c.x} dy={i ? 15 : 0}>{l}</tspan>)}</text><text x={(c.x ? c.x : on * S) + 9} y={y2 + 27} className="n" style={{ fontSize: 17, fill: RED }}>{n0(c.v)}</text></>}</g>)}
      <rect x={0} y={y2} width={on * S} height={h} fill={RED} />{small ? null : <text x={on * S + 9} y={y2 + h - 12}>{words.runs} <tspan className="n">{on}</tspan></text>}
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
        <rect x={L} y={y} width={q.run ? Math.max(1.5, q.run * S) : 0} height={h} fill={INK} />{q.open ? <rect x={x2 + 0.8} y={y + 0.8} width={Math.max(1, q.open * S - 1.6)} height={h - 1.6} fill="#fff" stroke={RED} strokeWidth="1.6" /> : null}<rect x={x3 + (q.open || q.run ? 1 : 0)} y={y} width={Math.max(0, q.gone * S - 1)} height={h} fill={PALE} />
        <text x={W} y={y + 17} textAnchor="end" className="n">{n0(Math.round(q.all))}</text></g>; })}
    </svg></div>
  );
}

/* ---- the wells, hung from the ground: depth downward on one scale, the temperature at the foot */
export type Well = { who: string; what: string; ft: number; basis: string; temp: string; hot: number; days: string; now: string; plan?: boolean };
export function Wells({ of, words }: { of: Well[]; words: { ground: string; feet: string; none: string[]; blank: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 760, top = 20000;
  if (small) {
    const S = (W - 8) / top, line = 74;
    return <div ref={box}><svg width={W} height={of.length * line + 22} role="img" aria-label={of.map((q) => `${q.who}, ${q.what}: ${n0(q.ft)} feet, ${q.basis}; ${q.temp}; ${q.days}`).join("; ")}>
      {[0, 5000, 10000, 15000, 20000].map((t) => <g key={t}>{of.map((q, i) => <line key={q.what} x1={t * S} x2={t * S} y1={24 + i * line + 31} y2={24 + i * line + 48} stroke={QUIET} />)}<text x={t * S} y={11} textAnchor={t === 0 ? "start" : t === top ? "end" : "middle"} className="n g">{n0(t)}</text></g>)}
      {of.map((q, i) => { const y = 24 + i * line; return <g key={q.what}><text x={0} y={y + 12} className="b" style={HALO}>{q.who}</text><text x={0} y={y + 28} style={HALO}>{q.what}</text>
        <rect x={0} y={y + 35} width={q.ft * S} height={9} fill={q.hot > 500 ? RED : INK} />{q.plan ? <rect x={q.ft * S + 1} y={y + 35.6} width={5280 * S} height={7.8} fill="#fff" stroke={RED} strokeWidth="1.3" /> : null}<text x={0} y={y + 60} style={{ fontSize: 12, ...HALO }}><tspan className="n">{n0(q.ft)}</tspan> ft, {q.temp}{q.days ? `, ${q.days}` : ""}</text></g>; })}
    </svg>{words.none.length ? <p className="blank-note"><b>{words.none.join(", ")}.</b> {words.blank}</p> : null}</div>;
  }
  const L = 122, T = 74, D = 540, H = D + 30 + words.none.length * 34, S = (D - T - 40) / top, slot = (W - L) / of.length, Y = (v: number) => T + v * S;
  return (
    <div ref={box}><svg width={W} height={H} role="img" aria-label={of.map((q) => `${q.who}, ${q.what}: ${n0(q.ft)} feet, ${q.basis}; ${q.temp}; ${q.days}`).join("; ")}>
      {[5000, 10000, 15000, 20000].map((t) => <g key={t}><line x1={L} x2={W} y1={Y(t)} y2={Y(t)} stroke={HAIR} /><text x={L - 10} y={Y(t) + 4} textAnchor="end" className="n g">{n0(t)}</text></g>)}
      {words.none.map((n, i) => { const y = D + 26 + i * 34; return <g key={n}><text x={0} y={y + 18} className="b">{n}</text>{of.map((q, k) => <rect key={q.what} x={L + slot * k + 10} y={y} width={slot - 20} height={26} fill="var(--fog)" stroke={HAIR} />)}</g>; })}<text x={L + 10} y={D + 14} className="b" style={{ fill: RED }}>{words.blank}</text>
      <rect x={L} y={T} width={W - L} height={3} fill={INK} /><text x={0} y={T + 5} className="b">{words.ground}</text><text x={L - 10} y={Y(5000) + 20} textAnchor="end" className="g">{words.feet}</text>
      {of.map((q, i) => { const x = L + slot * i + 16, hot = q.hot > 500, target = /target/.test(q.temp), at = Y(q.ft), y = target ? Y(q.ft + 5280) + 17 : at; return <g key={q.what}>
        <text x={x - 6} y={18} className="b">{q.who}</text>{wrap(q.what, 25).map((l, m) => <text key={l} x={x - 6} y={35 + m * 15} style={{ fontSize: 12.5 }}>{l}</text>)}
        <rect x={x} y={T} width={12} height={at - T} data-ft={q.ft} fill={hot ? RED : INK} />
        {q.plan ? <rect x={x + 0.8} y={at + 1} width={10.4} height={5280 * S} fill="#fff" stroke={RED} strokeWidth="1.6" /> : null}
        {q.hot ? <text x={x + 22} y={y - (target ? 38 : 20)} className="n" style={{ fontSize: 26, fill: hot ? RED : INK, ...HALO }}>{q.temp.split(" ")[0]}</text> : null}{target || !q.hot ? <text x={x + 22} y={y - 21} style={HALO}>{q.hot ? "is the target" : "no temperature given"}</text> : null}
        <text x={x + 22} y={at - 3} style={HALO}><tspan className="n">{n0(q.ft)}</tspan> ft {q.basis}</text>{q.days ? <text x={x + 22} y={at + 14} style={HALO}>{q.days}</text> : null}</g>; })}
    </svg></div>
  );
}

/* ---- a kilowatt: the one reported figure solid, targets outlined, the model in stone */
export function Kilowatt({ of }: { of: { name: string; v: number; kind: "reported" | "target" | "model" | "old"; note: string }[] }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, L = small ? 0 : 330, top = 14000, S = (W - L - (small ? 4 : 70)) / top, line = small ? 58 : 38;
  const fill = { reported: RED, target: "#fff", model: PALE, old: "#fff" };
  return (
    <div ref={box}><svg width={W} height={of.length * line + 8} role="img" aria-label={of.map((q) => `${q.name}, ${q.note}: USD ${n0(q.v)} per kW`).join("; ")}>
      {of.map((q, i) => { const y = i * line + 4, by = y + (small ? 36 : 5), h = small ? 14 : 24, w = q.v * S; return <g key={q.name}>
        <line x1={0} x2={W} y1={y - 2} y2={y - 2} stroke={HAIR} /><text x={0} y={y + (small ? 14 : 14)} className="b">{q.name}</text><text x={0} y={y + (small ? 30 : 29)} className="g" style={{ fontSize: 12.5 }}>{q.note}</text>
        <rect x={L + (q.kind === "target" || q.kind === "old" ? 0.8 : 0)} y={by + (q.kind === "target" || q.kind === "old" ? 0.8 : 0)} width={w - (q.kind === "target" || q.kind === "old" ? 1.6 : 0)} height={h - (q.kind === "target" || q.kind === "old" ? 1.6 : 0)} fill={fill[q.kind]} stroke={q.kind === "target" ? RED : q.kind === "old" ? INK : undefined} strokeWidth="1.6" />
        <text x={small ? W : L + w + 9} y={small ? y + 14 : by + 18} textAnchor={small ? "end" : "start"} className="n" style={{ fontSize: q.kind === "reported" ? 19 : 15, fill: q.kind === "reported" ? RED : INK }}>{n0(q.v)}</text></g>; })}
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
      {small ? cut.map((p, i) => <g key={p.name}><rect x={0} y={26 + h + 12 + i * 20} width={11} height={11} fill={col[p.c]} /><text x={18} y={26 + h + 22 + i * 20}>{p.name}</text><text x={W} y={26 + h + 22 + i * 20} textAnchor="end" className="n">{n1(p.v)}</text></g>)
        : cut.map((p) => (p.v * S > 70 ? <g key={p.name}><text x={p.x} y={26 + h + 19} className="b" style={{ fill: p.c === "red" ? RED : INK }}>{p.name}</text><text x={p.x} y={26 + h + 36} className="n">{n1(p.v)}</text></g> : <text key={p.name} x={all * S + 12} y={26 + h / 2 + (p === cut[cut.length - 1] ? 15 : -5)}>{p.name} <tspan className="n">{n1(p.v)}</tspan></text>))}
      <rect x={0.8} y={y2 + 0.8} width={loan.v * S - 1.6} height={h - 1.6} fill="#fff" stroke={INK} strokeWidth="1.6" strokeDasharray="6 4" /><text x={small ? 0 : 14} y={small ? y2 - 9 : y2 + 36} className="b" style={{ fontSize: small ? 13 : 15 }}>{small ? words.loanShort : words.loan}</text><text x={14} y={y2 + (small ? 33 : 57)}>{words.loanNote}</text><text x={small ? W : W - 12} y={small ? y2 - 9 : y2 + 50} textAnchor="end" className="n" style={{ fontSize: small ? 16 : 24 }}><tspan style={{ fontSize: 13 }}>up to </tspan>{n0(loan.v)}</text>
    </svg></div>
  );
}

/* ---- venture rounds by year: one company under, the others over it */
export function Rounds({ of, words }: { of: { year: number; one: number; rest: number; n: number }[]; words: { one: string; rest: string } }) {
  const [box, W] = useWidth<HTMLDivElement>(716), H = 300, T = 26, B = 44, slot = W / of.length, top = Math.max(...of.map((q) => q.one + q.rest)), Y = (v: number) => T + (H - T - B) * (1 - v / top);
  return (
    <div ref={box}><p className="key"><span><span className="swatch" style={{ background: RED }} />{words.rest}</span><span><span className="swatch" style={{ background: PALE }} />{words.one}</span></p><svg width={W} height={H} role="img" aria-label={of.map((q) => `${q.year}: ${words.rest} ${n1(q.rest)}, ${words.one} ${n1(q.one)}, ${q.n} rounds`).join("; ")}>
      {of.map((q, i) => { const x = slot * i + slot * 0.16, w = slot * 0.68; return <g key={q.year}><rect x={x} y={Y(q.rest)} width={w} height={Math.max(0, Y(0) - Y(q.rest))} fill={RED} />{q.one ? <><rect x={x} y={Y(q.rest + q.one)} width={w} height={Y(q.rest) - Y(q.rest + q.one) - 1.5} fill={PALE} /><text x={x + w / 2} y={Y(q.rest + q.one) + 19} textAnchor="middle" className="n">{n1(q.one)}</text></> : null}
        <text x={x + w / 2} y={(q.rest > 45 ? Y(q.rest) + 16 : Y(q.rest) - 6)} textAnchor="middle" className="n" style={{ fill: q.rest > 45 ? "#fff" : INK }}>{q.rest ? n1(q.rest) : "0"}</text>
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
      <text x={slot * (k + 2.5)} y={Y(last.v) - 9} textAnchor="middle" style={{ fontSize: 12, ...HALO }}>{word}</text>
      <line x1={0} x2={W} y1={Y(0)} y2={Y(0)} stroke={INK} />
    </svg></div>
  );
}

/* ---- one kilowatt: its cost now and at the target, and the years of the one price that can be worked out, none of them firm */
export function Payback({ cost, target, fee, n, words }: { cost: number; target: number; fee: number; n: number; words: { cost: string; target: string; fees: string; at: [string, string] } }) {
  const [box, W] = useWidth<HTMLDivElement>(1240), small = W < 700, S = W / (fee * n), h = small ? 30 : 40, y1 = 24, y2 = y1 + h + 32, y3 = y2 + h + 42;
  const Drop = ({ v, from, c, say, k }: { v: number; from: number; c: string; say: string; k: number }) => <g><line x1={v * S} x2={v * S} y1={from} y2={y3 + h + 26 + k * 22} stroke={c} strokeWidth="1.5" /><text x={v * S - 8} y={y3 + h + 38 + k * 22} textAnchor="end" className="b" style={{ fill: c }}>{say}</text></g>;
  return (
    <div ref={box}><svg width={W} height={y3 + h + 70} role="img" aria-label={`USD. ${words.cost} ${n0(cost)}. ${words.target} ${n0(target)}. ${words.fees} ${n} years of ${n0(fee)}. ${words.at.join(". ")}`}>
      <Drop v={target} from={y2 + h} c={RED} say={words.at[0]} k={0} /><Drop v={cost} from={y1 + h} c={INK} say={words.at[1]} k={1} />
      <text x={0} y={y1 - 9} className="b">{words.cost}</text><rect x={0} y={y1} width={cost * S} height={h} fill={RED} /><text x={cost * S - 10} y={y1 + h / 2 + 7} textAnchor="end" className="n" style={{ fontSize: small ? 18 : 22, fill: "#fff" }}>{n0(cost)}</text>
      <text x={0} y={y2 - 8} className="b" style={HALO}>{words.target}</text><rect x={0.8} y={y2} width={target * S - 1.6} height={h} fill="#fff" stroke={RED} strokeWidth="1.6" /><text x={target * S - 10} y={y2 + h / 2 + 7} textAnchor="end" className="n" style={{ fontSize: small ? 18 : 22, fill: RED }}>{n0(target)}</text>
      <text x={0} y={y3 - 9} className="b" style={HALO}>{words.fees}</text>{Array.from({ length: n }, (_, i) => <g key={i}><rect x={i * fee * S + 1} y={y3} width={fee * S - 3.5} height={h} fill="#fff" stroke={INK} strokeWidth="1.3" /><text x={(i + 0.5) * fee * S} y={y3 + h / 2 + 5} textAnchor="middle" className="n" style={{ fontSize: small ? 12 : 14, fill: QUIET }}>{small && i % 2 ? "" : i + 1}</text></g>)}
    </svg></div>
  );
}

/* ---- the contracts: solid where a contract stands, an outline where it does not */
export function Contracts({ of, lead }: { of: { seller: string; buyer: string; mw: number; firm: boolean; runs?: number; says: ReactNode; upto?: string }[]; lead: string }) {
  const top = Math.max(...of.map((q) => q.mw));
  return <div data-scale="contracts" className="contracts">{of.map((q) => { const red = q.buyer.replace(/^NV Energy, for /, "") === lead; return <div key={q.seller + q.buyer + q.mw}><p><b>{q.seller}</b> to {q.buyer}</p><p className="fig v">{q.upto ? <span className="near">{q.upto} </span> : null}{n0(q.mw)}</p><div className="track"><div className="bar" data-c={red ? "open-cardinal" : "open"} data-dash={q.firm ? undefined : 1} data-bar={q.mw} style={{ width: `${(100 * q.mw) / top}%`, height: 20 }}>{q.runs ? <i style={{ width: `${(100 * q.runs) / q.mw}%` }} /> : null}</div></div><p className="note">{q.says}</p></div>; })}</div>;
}
