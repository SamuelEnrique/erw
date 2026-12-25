// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): four pages of the AI power thesis: the plants by how far each has got, the
// dates promised and kept, what a megawatt costs, and what an owner earns. The words and the figures are
// data/thesis/on-site-power-for-ai-datacenters.pages.json; the chart parts are Parts.tsx, and the drawings made for one page stand here.
import type { CSSProperties } from "react";
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Plate } from "@/components/news/News";
import { Ledger } from "../Ledger";
import { Band, Opening, Story, Wide } from "../Pages";
import { T } from "../Rows";
import { at, Mini, month, n, Ranges, span, Src, Squares, type Row } from "./Parts";
import { TermsOf, type TermsData } from "./Terms";
import "./b.css";

type P = { w: typeof A };
/** one paragraph takes the whole measure beside its headline, two take a column each */
const one = (t: string[]) => (t.length === 1 ? t[0] : t);
const vars = (o: Record<string, string | number>) => o as CSSProperties;

/* ---- the plants, by how far each has got: one scale of MW through four groups, and no total */
type Plant = [site: string, mw: number | null, what: string, whose: string, printed?: string];
/** under the last group a contract is an outline, and what is only permitted or planned a dashed one */
const PLANNED = new Set(["GW Ranch, Pecos County, Texas", "Jupiter, New Mexico, for Oracle"]);
const MOST = 8000;
export function TheMap({ w }: P) {
  const m = w.map, groups = m.groups as unknown as [string, string, Plant[]][], c = m.count, rows = c.rows as unknown as [string, string, number, string][];
  return (
    <>
      <Opening head={m.head} deck={m.deck} />
      <div className="cols c-48 b-open"><Plate id="ten" head title={m.ten.title}>
        <div className="b-ten">{[[groups[0][2].length, "ink", m.ten.runs] as const, [groups[1][2].length, "ink-line", m.ten.part] as const].map(([k, mark, say]) => <div key={say}><Squares size={34} label={`${k} sites ${say}`} of={[{ n: k, c: mark }]} /><p><b>{k}</b>{say}</p></div>)}</div>
      </Plate>
      <Plate id="count" head title={c.title} unit={c.unit} source={<Src s={c.source} />}>
        <div className="b-count"><Ledger cap={c.title} cols={c.cols} rows={rows.map(([who, what, gw, as], i) => [who, what, <Mini key="gw" v={gw} top={191} wide={200} c={i > 1 ? "grey" : i ? "ink" : "red"} />, <T key="as" s={as} />])} /></div>
      </Plate></div>
      <Band><Wide head={m.far.head} text={m.far.text} /><Plate id="plants" title={m.title} unit={m.unit} colors={m} source={<Src s={m.source} />}>
        <div className="b-map" data-scale="plants">
          <div className="b-plant b-heads" aria-hidden="true">{m.cols.map((q) => <span key={q}>{q}</span>)}</div>
          {groups.map(([name, mark, of]) => (
            <section key={name}>
              <h3 className="b-group">{name}</h3>
              {of.map(([site, mw, what, whose, printed]) => (
                <div key={site} className="b-plant">
                  <p className="b-name">{site}</p>
                  <div className="b-track">{mw === null ? <span className="note">{printed}</span> : <><i className="rng-part" data-c={mark !== "dash" || PLANNED.has(site) ? mark : "firm"} data-bar={mw} style={{ width: `${(100 * mw) / MOST}%`, height: 18 }} /><span className="fig">{printed || n(mw)}</span></>}</div>
                  <p className="b-what"><T s={what} /></p>
                  <p className="b-whose"><T s={whose} /></p>
                </div>))}
            </section>))}
        </div>
      </Plate></Band>
      <Band><Wide head={c.head} text={c.text} /></Band>
    </>
  );
}

/* ---- a promise and its latest word on one calendar: what lies past the red stop is late */
const YEARS = [2025, 2026, 2027, 2028, 2029, 2030], MONTHS = 72, TODAY = "2026-12-24";
const SAID: Record<string, string> = { kept: "Kept or beaten", late: "Put back", due: "Still to come" };
const Years = ({ again }: { again?: boolean }) => <div className={`b-slip b-years${again ? " b-again" : ""}`} aria-hidden="true"><span /><div className="b-cal">{YEARS.map((q, i) => <span key={q} className="fig" style={{ left: `${(100 * i) / 6}%` }}>{q}</span>)}{again ? null : <span className="b-today-say" style={{ left: `${(100 * month(TODAY, true)) / MONTHS}%` }}>24 December 2026</span>}</div><span /></div>;
function Told({ of, c, h = 12 }: { of: string[]; c: string; h?: number }) {
  const lo = month(of[0]), hi = month(of[1], true);
  return <i className="rng-bar" data-c={c} data-bar={hi - lo} style={{ left: `${(100 * lo) / MONTHS}%`, width: `${(100 * (hi - lo)) / MONTHS}%`, height: h }} />;
}
export function Promises({ w }: P) {
  const t = w.trends, d = t.days, y = t.why, of = [...new Set(t.rows.map((r) => r.so))], gone = [...new Set(y.rows.map((r) => r[0]))];
  return (
    <>
      <Opening head={t.head} deck={t.deck} />
      <Plate id="promises" head title={t.title} unit={t.unit} colors={t} source={<Src s={t.source} />}>
        <div className="b-slips" data-scale="promises">
          <Years />
          {of.map((so) => (
            <section key={so}>
              <h3 className="b-group">{SAID[so]}</h3><Years again />
              {t.rows.filter((r) => r.so === so).map((r) => { const late = so === "late", end = month(r.first[1], true), from = month(r.now[0]); return (
                <div key={r.who} className="b-slip">
                  <p className="b-name">{r.who}{r.mw === null ? null : <span className="note">{n(r.mw)} MW</span>}</p>
                  <div className="b-cal">
                    {YEARS.map((q, i) => (q === 2027 ? null : <u key={q} style={{ left: `${(100 * i) / 6}%` }} />))}<u className="b-today" style={{ left: `${(100 * month(TODAY, true)) / MONTHS}%` }} />
                    <div className="b-lane"><Told of={r.first} c="pale" /></div>
                    <div className="b-lane">{late && from > end ? <i className="b-gap" style={{ left: `${(100 * end) / MONTHS}%`, width: `${(100 * (from - end)) / MONTHS}%` }} /> : null}<Told of={r.now} c={late ? "red" : so === "due" ? "line" : "ink"} /></div>
                    {late ? <i className="b-stop" style={{ left: `${(100 * end) / MONTHS}%` }} /> : null}
                  </div>
                  <p className="b-what"><T s={r.say} /></p>
                </div>); })}
              {so === "kept" ? <div className="b-slip"><p className="b-name">{d.who}</p><p className="b-words"><T s={d.say} /></p></div> : null}
            </section>))}
        </div>
      </Plate>
      <Band><Wide head={y.head} text={one(y.text)} />
        <div className="b-why">
          <div className="b-miss b-heads" aria-hidden="true">{y.cols.map((q) => <span key={q}>{q}</span>)}</div>
          {gone.map((g) => (
            <section key={g} className="b-miss">
              <h3 className="subhead">{g}</h3>
              <div>{y.rows.filter((r) => r[0] === g).map(([, where, then]) => <div key={where} className="b-then"><p className="b-name">{where}</p><p className="b-what"><T s={then} /></p></div>)}</div>
            </section>))}
          <p className="plate-src"><Src s={y.source} /></p>
        </div></Band>
    </>
  );
}

/* ---- a megawatt by what the price buys: the steps go up, from a bare machine to a fuel cell plant */
type Price = [number, string, string, string];
export function Cost({ w }: P) {
  const c = w.cost, steps = c.rows as unknown as [string, Price[]][], [argo, machine] = c.said, m = c.mwh;
  const rows = m.rows as unknown as [string, number, number, string, string][], texas = rows[rows.length - 1];
  const names = [...new Set([texas, ...rows].map((r) => r[0]))];
  const line: Row[] = names.map((name) => { const of = rows.filter((r) => r[0] === name); return {
    name, lead: of[0][3] === "red", lanes: of.map(([, lo, hi, mark]) => ({ lo, hi, c: mark, say: span(lo, hi), before: hi < texas[1] })),
    side: of.map((r) => <span key={r[4]} className="b-lane-note"><T s={r[4]} /></span>) }; });
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="steps" head title={c.title} unit={c.unit} colors={c} source={<Src s={c.source} />}>
        <div className="b-steps">
          <div className="b-aside"><h3 className="subhead">{machine[0]}</h3><p className="body"><T s={machine[1]} /></p></div>
          {steps.map(([name, of]) => (
            <section key={name} style={vars({ "--n": of.length })}>
              <h3 className="b-step">{name}</h3>
              {of.map(([v, who, note, mark], k) => (
                <div key={who} className="b-price" style={vars({ "--v": v, "--k": k + 1 })}>
                  <div className="b-up"><span className="fig">{n(v, 2)}</span><i className="rng-part" data-c={mark} data-high={v} /></div>
                  <p><b>{who}</b><span className="note"><T s={note} /></span></p>
                </div>))}
            </section>))}
        </div>
      </Plate>
      <Band><Wide head={argo[0]} text={argo[1]} /></Band>
      <Band><Wide head={m.head} text={one(m.text)} />
        <Plate id="mwh" title={m.title} unit={m.unit} colors={m} source={<Src s={m.source} />}>
          <Ranges id="mwh" names={270} room={86} side={330} axis={{ lo: 0, hi: 125, ticks: at([0, 25, 50, 75, 100, 125]).map((t) => ({ ...t, sm: t.v % 50 ? "" : t.say })), mark: { v: texas[1], say: `Texas industry pays ${texas[1]}` } }} rows={line} />
        </Plate></Band>
    </>
  );
}

/* ---- the return: three rows by three terms, then the same sum for a reader to run */
type Cell = [number, number];
export function Return({ w }: P) {
  const r = w.return, rows = r.rows as unknown as [string, Cell, Cell, Cell, string][], t = r.terms, l = r.length, o = r.money;
  const money = o.rows as unknown as [string, number, number, string, string][];
  return (
    <>
      <Opening head={r.head} deck={r.deck} />
      <Plate id="return" head title={r.title} unit={r.unit} colors={r} source={<Src s={r.source} />}>
        <Ranges id="return" names={250} room={84} h={18} axis={{ lo: 0, hi: 25, ticks: at([0, 5, 10, 15, 20, 25], "%") }} groups={[{ at: 0, say: r.cols[0] }]}
          rows={rows.map(([name, a, b, c, src]) => ({ name: <T s={`${name} ${src}`} />, lanes: [a, b, c].map(([lo, hi], i) => ({ lo, hi, c: r.legend[i][0], say: span(lo, hi) })) }))} />
      </Plate>
      <Band><Wide head={t.head} text={one(t.text)} />
        <TermsOf data={t as unknown as TermsData} />
        <div className="cols c-57 b-how"><p className="note"><T s={t.how} /></p><p className="note"><Src s={t.source} /></p></div></Band>
      <Band><div className="cols c-57"><Story head={l.head} text={l.text} /><Plate id="length" title={l.title} unit={l.unit} source={<Src s={l.source} />}><Lengths rows={l.rows as unknown as [string, number, number][]} /></Plate></div></Band>
      <Band><div className="cols c-66 ruled"><Story small head={r.price.head} text={r.price.text} /><Story small head={r.told.head} text={r.told.text} /></div></Band>
      <Band><Wide head={o.head} text={one(o.text)} />
        <Plate id="money" title={o.title} unit={o.unit} colors={o} source={<Src s={o.source} />}>
          <Ranges id="money" names={330} room={96} side={340} axis={{ lo: 0, hi: 16, ticks: at([0, 4, 8, 12, 16], "%") }} rows={money.map(([name, lo, hi, c, note]) => ({ name, lanes: [{ lo, hi, c, say: span(lo, hi) }], side: <T s={note} /> }))} />
        </Plate></Band>
      <Band><h2 className="head">{r.none.head}</h2><div className="cols c-444 ruled b-none">{(r.none.of as unknown as [string, string[]][]).map(([k, of]) => <div key={k}><h3 className="smallhead">{k}</h3><ul className="plain">{of.map((q) => <li key={q}><T s={q} /></li>)}</ul></div>)}</div></Band>
    </>
  );
}

/** the return by the years of the contract: each stands at its own year, over or under the line where the money is only returned */
function Lengths({ rows }: { rows: [string, number, number][] }) {
  const lo = -5, hi = 20, from = 3.4, to = 16.6, y = (v: number) => (100 * (hi - v)) / (hi - lo);
  return (
    <div className="b-len">
      <div className="b-len-in">
        {[0, 5, 10, 15, 20].map((v) => <span key={v} className="b-rule fig" data-zero={v ? undefined : 1} style={{ top: `${y(v)}%` }} aria-hidden="true">{v}%</span>)}
        {rows.map(([name, a, b], i) => (
          <div key={name} className="b-year" data-red={i < 2 ? 1 : undefined} data-under={b < 0 ? 1 : undefined} style={{ left: `${(100 * (parseInt(name, 10) - from)) / (to - from)}%` }}>
            <p className="b-len-name">{/^\d+ years$/.test(name) ? <>{parseInt(name, 10)}<span className="far"> years</span></> : name}</p>
            <i style={{ top: `${y(b)}%`, height: `${(100 * (b - a)) / (hi - lo)}%` }} data-high={b - a} />
            <span className="fig" style={{ top: `${y(b < 0 ? a : b)}%` }}>{span(a, b)}</span>
          </div>))}
      </div>
    </div>
  );
}
