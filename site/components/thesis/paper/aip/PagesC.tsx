// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): pages of the AI power thesis, each one composed argument. The words and the
// figures are data/thesis/on-site-power-for-ai-datacenters.pages.json; the chart parts are Parts.tsx, and the drawings made for one page
// (the fifteen deals, the price of a megawatt, the Texas calendar, the permits) stand here with their styles in c.css.
import type { CSSProperties } from "react";
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Plate } from "@/components/news/News";
import { Ledger } from "../Ledger";
import { Band, Opening, Story, Wide } from "../Pages";
import { T } from "../Rows";
import { at, month, n, Ranges, span, Src, Stacks, type Row } from "./Parts";
import "./c.css";

type P = { w: typeof A };
const vars = (v: Record<string, string | number>) => v as CSSProperties;

/* ---- fifteen deals: what is filed about leaving, and what is not */
type Deal = [string, number, number | null, number, string, string, boolean];
const YEARS = 30;
function Deals({ c }: { c: P["w"]["compare"] }) {
  const all = c.rows as unknown as Deal[], groups = [all.filter((q) => q[6]), all.filter((q) => !q[6])];
  return (
    <table className="ledger c-deals" data-scale="deals">
      <caption className="sr">{c.title}</caption>
      <colgroup><col className="c-w1" /><col className="c-w2" /><col className="c-w3" /><col className="c-w4" /><col /></colgroup>
      <thead><tr><th scope="col">{c.cols[0]}</th><th scope="col" data-num="1">{c.cols[1]}</th><th scope="col" className="c-yrs"><span className="c-yrs-head">{c.cols[2]}, and those the customer may add</span><span className="c-ticks" aria-hidden="true">{[0, 10, 20, 30].map((v) => <span key={v} style={{ left: `${(100 * v) / YEARS}%` }} data-first={v ? undefined : 1}>{v}</span>)}</span></th><th scope="col">{c.cols[4]}</th><th scope="col">{c.cols[5]}</th></tr></thead>
      {groups.map((of, g) => (
        <tbody key={g} data-shut={g ? 1 : undefined}>
          <tr className="c-grp"><th scope="rowgroup" colSpan={5}><span className="sqs" aria-hidden="true">{of.map((q) => <i key={q[0]} data-c={g ? "red" : "ink"} />)}</span><span className="c-grp-say">{c.legend[g][1]}</span></th></tr>
          {of.map(([name, mw, years, option, buyer, leaves]) => (
            <tr key={name}>
              <th scope="row">{name}</th>
              <td data-num="1" data-h={c.cols[1]} className="c-mw">{n(mw)}</td>
              <td className="c-yrs"><span className="c-lines" aria-hidden="true">{[0, 10, 20, 30].map((v) => <u key={v} style={{ left: `${(100 * v) / YEARS}%` }} />)}</span>
                {years === null ? <span className="c-track note c-none">length not disclosed</span> : <span className="c-track"><i className="rng-part" data-c={c.legend[g][0]} data-bar={years} style={{ width: `${(100 * years) / YEARS}%` }} />{option ? <i className="rng-part" data-c="line" data-bar={option} style={{ width: `${(100 * option) / YEARS}%` }} /> : null}<span className="fig">{n(years)}{option ? ` + ${n(option)}` : ""}<span className="near"> years</span></span></span>}</td>
              <td data-say="1" data-h={c.cols[4]}><T s={buyer} /></td>
              {/^Not disclosed \[[^\]]+\]$/.test(leaves) ? <td data-say="1" className="c-leaves c-shut"><span className="far">Not disclosed</span><T s={leaves.slice(13)} /></td> : <td data-say="1" data-h={c.cols[5]} className="c-leaves"><T s={leaves} /></td>}
            </tr>))}
        </tbody>))}
    </table>
  );
}
export function Compare({ w }: P) {
  const c = w.compare, l = c.leave, f = c.fee, cost = Number(l.mark[1]);
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="deals" head title={c.title} unit={c.unit} colors={{ legend: c.marks }} source={<Src s={c.source} />}><Deals c={c} /></Plate>
      <Band><div className="cols ruled c-66">{c.said.map(([head, text]) => <Story key={head} small head={head} text={text} />)}</div></Band>
      <Band><Wide head={l.head} text={l.text} />
        <Plate id="leave" title={l.title} unit={l.unit} colors={l} source={<Src s={l.source} />}>
          <Stacks id="leave" top={1400} names={230} room={70} h={34} mark={{ v: cost, say: null }} rows={[{ name: l.mark[0], parts: [{ v: cost, c: "grey" }], say: n(cost) },
            ...l.rows.map(([name, paid, fee, back]) => ({ name, parts: [{ v: Number(paid), c: "ink", say: fee ? n(Number(paid)) : undefined }, { v: Number(fee), c: "red", say: n(Number(fee)) }], say: n(Number(back)) }))]} />
        </Plate></Band>
      <Band><div className="cols c-57"><Story head={f.head} text={f.text} />
        <Plate id="fee" title={f.title} unit={f.unit} source={<Src s={f.source} />}><Stacks id="fee" top={100} names={150} room={4} h={24} rows={f.rows.map(([name, v]) => ({ name, parts: [{ v: Number(v), c: "red", say: n(Number(v)) }, { v: 100 - Number(v), c: "line" }] }))} /></Plate></div></Band>
    </>
  );
}

/* ---- what a megawatt has fetched: one column a sale, on its side on a phone */
type Sale = [string, number, number, string, string];
const TOP = 2;
function Prices({ rows }: { rows: Sale[] }) {
  return (
    <div className="c-prices">
      <div className="c-levels" aria-hidden="true">{[0, 0.5, 1, 1.5, 2].map((v) => <span key={v} style={{ bottom: `${(100 * v) / TOP}%` }}><b>{n(v)}</b></span>)}</div>
      <ol>{rows.map(([name, lo, hi, c, note]) => (
        <li key={name} data-lead={c === "red" ? 1 : undefined} style={vars({ "--lo": lo / TOP, "--hi": hi / TOP })}>
          <p className="c-name"><b>{name}</b><span className="note"><T s={note} /></span></p>
          <div className="c-col"><div className="c-col-in">
            {c === "ring" ? <><i className="c-stem" /><i className="rng-pt c-at-lo" data-c={c} /><i className="rng-pt c-at-hi" data-c={c} /></> : <><i className="rng-bar c-fill" data-c={c} />{lo === hi ? null : <i className="c-cut" />}</>}
            <span className="c-price fig">{span(lo, hi, 2)}</span></div></div>
        </li>))}</ol>
    </div>
  );
}
export function Exit({ w }: P) {
  const e = w.exit, m = e.fourteen, v = e.worth, a = e.after;
  return (
    <>
      <Opening head={e.head} deck={e.deck} />
      <Plate id="prices" head title={e.title} unit={e.unit} colors={e} source={<Src s={e.source} />}><Prices rows={e.rows as unknown as Sale[]} /></Plate>
      <Band><div className="cols ruled c-66">{e.text.map(([head, text]) => <Story key={head} small head={head} text={text} />)}</div></Band>
      <Band><div className="cols c-57"><Story head={m.head} text={m.text} />
        <Plate id="fourteen" title={m.title} unit={m.unit} source={<Src s={m.source} />}>
          <div className="c-fourteen">{m.rows.map(([name, k, c]) => (
            <div key={name} style={{ gridColumn: `span ${k}` }}><p className="sqs" aria-hidden="true" style={{ gridTemplateColumns: `repeat(${k}, minmax(0, 1fr))` }}>{Array.from({ length: Number(k) }, (_, i) => <i key={i} data-c={String(c)} />)}</p>
              <p className="c-under"><b className="fig">{k}</b>{name}</p></div>))}</div>
        </Plate></div></Band>
      <Band><div className="cols c-57"><Story head={v.head} text={v.text} />
        <Plate id="worth" title={v.title} unit={v.unit} source={<Src s={v.source} />}><Ranges id="worth" names={150} room={90} h={20} axis={{ lo: 0, hi: 54, ticks: at([0, 12, 24, 36, 48]) }}
          rows={v.rows.map(([name, lo, hi], i) => ({ name, lead: name === "Half", lanes: [{ lo: Number(lo), hi: Number(hi), c: v.colors[i], say: span(Number(lo), Number(hi)) }] }))} /></Plate></div></Band>
      <Band><div className="cols c-48"><h2 className="head">{a.head}</h2><div><Ledger cap={a.head} cols={a.cols} rows={a.rows.map(([k, s]) => [k, <T key={k} s={s} />])} /><p className="plate-src"><Src s={a.source} /></p></div></div></Band>
    </>
  );
}

/* ---- two stops and five dates on one line of time: the stops hang from it at the left, the dates on leaders at the right */
const FROM = month("2026-08"), UNTIL = month("2027-12", true), ALL = UNTIL - FROM;
const TICKS: [string, string][] = [["2026-08", "August 2026"], ["2026-10", "October"], ["2027-01", "January 2027"], ["2027-04", "April"], ["2027-07", "July"], ["2027-10", "October"]];
const day = (s: string) => new Date(`${s}T00:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "long", timeZone: "UTC" });
/** How deep each date's words hang, so that no leader crosses another's words: the three of January step down from the last to the first. */
const DEPTH = [3, 2, 1, 1, 2];
function Calendar({ r }: { r: P["w"]["rules"] }) {
  const x = r.dates.map((q) => month(q[0]) - FROM), cuts = [...x, ALL];
  return (
    <div className="c-time" data-scale="stops" style={vars({ "--all": ALL, "--left": x[0] })}>
      <div className="c-axis" aria-hidden="true">{TICKS.map(([v, say]) => <span key={v} data-year={/\d/.test(say) ? 1 : undefined} style={{ left: `${(100 * (month(v) - FROM)) / ALL}%` }}>{say}</span>)}</div>
      <div className="c-time-in" style={vars({ "--zones": `minmax(0, ${x[0]}fr) minmax(0, ${ALL - x[0]}fr)` })}>
        <ul className="c-stops">{r.bars.map(([name, a, b, note]) => { const s = month(a) - FROM, len = month(b, true) - month(a); return (
          <li key={name} style={vars({ "--s": s, "--len": len })}>
            <div className="c-line"><i className="rng-bar" data-c={r.legend[0][0]} data-bar={Math.round(len * 1000) / 1000} /></div>
            <p className="c-words"><b>{name}</b><span className="c-days">{day(a)} to {day(b)}</span><span className="note"><T s={note} /></span></p>
          </li>); })}</ul>
        <ul className="c-dues" style={vars({ "--cuts": x.map((_, i) => `minmax(0, ${cuts[i + 1] - cuts[i]}fr)`).join(" ") })}>{r.dates.map(([iso, say, text], i) => (
          <li key={iso} style={vars({ "--s": x[i] })}>
            <span className="c-lead" style={{ gridColumn: i + 1, gridRow: `1 / ${DEPTH[i] + 1}` }}><i className="rng-pt" data-c={r.legend[1][0]} /></span>
            <p className="c-due" data-back={i === 4 ? 1 : undefined} style={{ gridColumn: i < 3 ? `${i + 1} / 4` : "4 / 5", gridRow: DEPTH[i] }}><b>{say}<span className="near"> {iso.slice(0, 4)}</span></b><span><T s={text} /></span></p>
          </li>))}</ul>
      </div>
    </div>
  );
}
const SLOWEST = 900;
function Permits({ rows }: { rows: [string, number, number, number][] }) {
  const x = (v: number) => `${(100 * v) / SLOWEST}%`;
  return (
    <div className="c-permits" data-scale="permits"><div className="c-permit c-permit-axis" aria-hidden="true"><p /><div className="c-permit-in">{[[0, "0"], [365, "1 year"], [730, "2 years"]].map(([v, say]) => <span key={say} style={{ left: x(Number(v)) }}>{say}</span>)}</div></div>{rows.map(([name, lo, hi, mid]) => (
      <div key={name} className="c-permit"><p><b>{name}</b></p>
        <div className="c-permit-in">{[0, 365, 730].map((v) => <u key={v} style={{ left: x(v) }} />)}<span className="c-median fig" style={{ left: x(mid) }}>{n(mid)}</span>
          <i className="rng-bar" data-c="ink" data-bar={hi - lo} style={{ left: x(lo), width: x(hi - lo) }} /><i className="c-median-at" style={{ left: x(mid) }} />
          <span className="c-ends fig" style={{ left: `calc(${x(hi)} + 8px)` }}>{span(lo, hi)}</span></div></div>))}</div>
  );
}
export function Rules({ w }: P) {
  const r = w.rules, p = r.permits, a = r.air, s = r.states, cell = (rows: string[][]) => rows.map((q) => q.map((t) => <T key={t} s={t} />));
  return (
    <>
      <Opening head={r.head} deck={r.deck} />
      <Plate id="stops" head title={r.title} unit={r.unit} colors={r} source={<Src s={r.source} />}><Calendar r={r} /></Plate>
      <Band><Wide head={p.head} text={p.text} />
        <Plate id="permits" title={p.title} unit={p.unit} source={<Src s={p.source} />}><Permits rows={p.rows as unknown as [string, number, number, number][]} /></Plate></Band>
      <Band><Wide head={a.head} text={a.text[0]} /><Ledger cap={a.head} cols={a.cols} rows={cell(a.rows)} /><p className="plate-src"><Src s={a.source} /></p></Band>
      <Band><div className="cols c-57"><Story head={s.head} text={s.text} /><div><Ledger cap={s.head} cols={s.cols} rows={cell(s.rows)} /><p className="plate-src"><Src s={s.source} /></p></div></div></Band>
      <Band><Wide head={r.clock.head} text={r.clock.text} /></Band>
    </>
  );
}

/* ---- the money of the year in four blocks on one scale, the kinds never added */
type Kind = [string, [name: string, v: number, mark: string, note: string, printed?: string][]];
export function Capital({ w }: P) {
  const c = w.capital, s = c.slide, parts = c.parts as unknown as Kind[], high = 2.5, k21 = c.count, five = new Set(k21.five);
  const [young, ...others] = parts, inIt = k21.five.map((q) => young[1].find((r) => r[0] === q)!), sum = inIt.reduce((a, q) => a + q[1], 0), rest = k21.all - sum;
  const scale = { lo: 0, hi: 6000, ticks: at([0, 2000, 4000, 6000]) }, row = ([name, v, mark, note, printed]: Kind[1][number]): Row => ({ name, note: <T s={note} />, lead: mark === "red", lanes: [{ lo: 0, hi: v, c: mark, say: printed ?? n(v) }] });
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="count" head title={k21.title}>
        {/* the headline as one bar: the five in red, and what the other sixteen make together */}
        <div className="c-count" data-scale="count">
          <div className="c-count-bar">{[...inIt.map((q) => [q[0], q[1], "red"] as const), [k21.rest, rest, "pale"] as const].map(([name, v, c]) => <i key={name} className="rng-part" data-c={c} data-bar={v} style={{ width: `${(100 * v) / k21.all}%` }}><span className={v > 500 ? "rng-inside" : "rng-inside far c-slim"}>{name.split(" ")[0] === "The" ? k21.rest : name.split(/[ ,]/)[0]}</span></i>)}</div>
          <div className="c-count-say"><p style={{ width: `${(100 * sum) / k21.all}%` }}><b>Five rounds, {Math.round((100 * sum) / k21.all)} percent</b></p><p><b>Sixteen, {Math.round((100 * rest) / k21.all)} percent</b></p></div>
          <ul className="c-five">{inIt.map(([name, v, , note]) => <li key={name}><b>{name}</b><span className="fig">{n(v)}</span><span className="note"><T s={note} /></span></li>)}<li data-rest="1"><b>{k21.rest}</b><span className="fig">{n(rest)}</span><span className="note">{k21.restNote}</span></li></ul></div>
      </Plate>
      <Band><Wide head={c.deal.head} text={c.deal.text} /><Plate id="money" title={c.title} unit={c.unit} colors={c} source={<Src s={c.source} />}>
        <div className="c-kinds">{/* debt under the young companies, orders under the whole firms: the two columns then end near one another */}
          <section><h3 className="smallhead">{k21.others}</h3>
            <Ranges id="money-0" names={250} room={76} axis={scale} rows={young[1].filter((q) => !five.has(q[0])).map(row)} /></section>
          {[others[1], others[0], others[2]].map(([kind, of], k) => (
            <section key={kind} className={k ? undefined : "c-turn"}><h3 className="smallhead">{kind}</h3>
              <Ranges id={`money-${k + 1}`} names={250} room={76} axis={scale} rows={of.map(row)} /></section>))}</div>
      </Plate></Band>
      <Band><div className="cols c-75"><Story head={s.head} text={s.text} />
        <Plate id="buyout" title={s.title} unit={s.unit} source={<Src s={s.source} />}>
          <ol className="c-fall">{s.rows.map(([name, v]) => <li key={name}><div><span className="fig" data-end={v ? undefined : 1}>{n(Number(v))}</span><i style={{ height: `${(100 * Number(v)) / high}%` }} /></div><p>{name}</p></li>)}</ol>
        </Plate></div></Band>
    </>
  );
}
