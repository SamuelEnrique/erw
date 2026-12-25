// Energy Research Warehouse (ERW) site, chain 1002 (session 44103): the parts and the five pages that version 7 of the geothermal thesis adds:
// a table of any shape, what each blank is, the conditions, what could impair the leader, the toolmakers, the committee's table and
// the suppliers' proofs. The words and the figures are data/thesis/next-generation-geothermal.pages.json.
import { Fragment, type ReactNode } from "react";
import { Plate } from "@/components/news/News";
import { Band, Opening, Story, Wide } from "../Pages";
import { T } from "../Rows";
import { Ledger } from "../Ledger";
import { at, month, n, Ranges, Src, Stacks, Swatch, type Lane } from "../aip/Parts";
import type { G } from "./Pages";
import "../aip/aip.css";
import "./geo.css";

type Cell = string | number;
export type Tb = { head?: string; text?: string | string[]; title?: string; unit?: string; cols: string[]; rows: Cell[][]; source?: string; note?: string; close?: string };
const BLANK = /^(No page says|Not readable by us)(: its own site)?$/i, NUM = /^-?[\d,.]+%?$/;
const say = (v: Cell, i: number): ReactNode => (typeof v === "number" ? n(v) : v === "" ? "" : BLANK.test(v) ? <span className="blank">{v}</span> : i === 0 ? (/\[/.test(v) ? <T s={v} /> : v) : <T s={v.replace(/^-(?=\d)/, String.fromCharCode(8722))} />);
/** a table of the thesis as it stands: a column of figures is set to the right, a column of sentences across the whole width of a phone */
export function Tab({ t, name, group }: { t: Tb; name?: string; group?: string[] }) {
  const full = (i: number) => t.rows.map((r) => r[i]).filter((v) => v !== "" && v !== undefined), num = t.cols.map((_, i) => i).filter((i) => i > 0 && full(i).length && full(i).every((v) => typeof v === "number" || NUM.test(v)));
  return <Ledger cap={name ?? t.title ?? t.head ?? t.cols[0]} cols={t.cols} num={num} say={t.cols.map((_, i) => i).filter((i) => i && !num.includes(i) && full(i).some((v) => String(v).length > 34))} group={group ? { col: 99, of: group } : undefined} rows={t.rows.map((r) => r.map(say))} />;
}
/** the same table, shut: a page keeps its argument, and the rows are one tap away */
export const Shut = ({ t, open, children }: { t: Tb; open: string; children?: ReactNode }) => <details className="shut"><summary>{open}</summary><Tab t={t} />{t.source ? <p className="plate-src"><Src s={t.source} /></p> : null}{children}</details>;
export const TableBand = ({ t, open }: { t: Tb; open?: string }) => <Band>{t.head ? (t.text ? <Wide head={t.head} text={t.text} /> : <h2 className="head" style={{ marginBottom: 18 }}>{t.head}</h2>) : null}{open ? <Shut t={t} open={open} /> : <><Tab t={t} />{t.source ? <p className="plate-src"><Src s={t.source} /></p> : null}</>}{t.note ? <p className="note" style={{ marginTop: 14 }}><T s={t.note} /></p> : null}</Band>;
export const Close = ({ s }: { s: string }) => <p className="says-it closing">{s}</p>;
const Deck = ({ of }: { of: string[] }) => <div className="cols c-66 under decks">{of.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>;

/** the pages a row stands on, each a link: the words of the thesis are the pages' names */
const GO: Record<string, string> = { Capital: "capital", Return: "return", Plants: "trends", Buyers: "buyers", Wells: "wells", Conditions: "conditions", Comparables: "compare" };
const Where = ({ s }: { s: string }) => <>{s.split(", ").map((q, i) => <Fragment key={q}>{i ? ", " : ""}<a href={`#${GO[q]}`}>{q}</a></Fragment>)}</>;

export function Committee({ w }: { w: G }) {
  const c = w.committee;
  return (
    <>
      <Opening head={c.head} deck={c.deck[0]} />
      <Plate id="committee-table" head title={c.title} unit={c.unit} colors={c} source={<Src s={c.source} />}><div className="nine">
        {c.rows.map(([q, name, best, worst, where], i) => <Fragment key={name}>{q !== c.rows[i - 1]?.[0] ? <h3 className="nine-q">{q}</h3> : null}<div className="nine-row"><p className="nine-n">{name}</p><p className="nine-best" data-long={best.length > 60 ? 1 : undefined}><Swatch c="ink" /><span><T s={best} /></span></p><p className="nine-worst"><Swatch c="red-line" /><span><T s={worst} /></span></p><p className="nine-to"><Where s={where} /></p></div></Fragment>)}
      </div></Plate>
      <Band><div className="cols c-66"><div>{c.text.map(([h, t]) => <Story key={h} head={h} text={t} />)}</div><p className="body" style={{ marginTop: 44 }}><T s={c.deck[1]} /></p></div></Band>
      <Close s={c.close} />
    </>
  );
}

/** a cell of the two tables of proofs, with the mark its legend gives it */
const kind = (s: string) => (/^Reported/.test(s) ? "red-line" : /^Not readable/.test(s) ? "dash" : /^(No page says|Not a downhole)/.test(s) ? "line" : "ink");
const Proof = ({ s, red }: { s: string; red: boolean }) => { const k = kind(s), c = k === "red-line" && !red ? "ink" : k, bare = BLANK.test(s); return <span className="proof" data-k={c}><Swatch c={c} /><span className={bare ? "blank" : undefined}><T s={s} /></span></span>; };
export function Proofs({ t, red }: { t: { title: string; cols: string[]; rows: string[][] }; red: boolean }) {
  return <div className="proofs"><Ledger cap={t.title} cols={t.cols} say={[1, 2, 3, 4]} rows={t.rows.map((r) => r.map((c, i) => (i ? <Proof key={i} s={c} red={red} /> : c.replace(/ \(n\)$/, ` (n)`))))} /></div>;
}
function Tools({ w, k }: { w: G; k: "toolmakers" | "suppliers" }) {
  const x = w[k], cells = x.rows.flatMap((r) => r.slice(1, k === "suppliers" ? 5 : 4)), of = (c: string) => cells.filter((s) => kind(s) === c).length;
  return (
    <>
      <Opening head={x.head} deck={x.deck[1]} />
      <Plate id={k} head title={x.title} unit={x.unit} colors={x} source={<Src s={x.source} />}>
        <div className="blanks" role="img" aria-label={x.legend.map(([c, s]) => `${s}: ${of(c)}`).join("; ")}>{x.rows.map((r) => <div key={r[0]}><b>{r[0].replace(/ (Energy|Energy Technology|Integrated Circuits|Technologies|Drilling|GeoPower)?( \(n\))?$/, "")}</b>{r.slice(1, k === "suppliers" ? 5 : 4).map((s, i) => <Swatch key={i} c={kind(s) === "red-line" && k === "toolmakers" ? "ink" : kind(s)} />)}</div>)}</div>
        <Proofs t={x} red={k === "suppliers"} />
      </Plate>
      <p className="body under-it"><T s={x.deck[0]} /></p>
      <Band><div className="cols ruled c-444">{x.text.slice(0, 3).map(([h, t]) => <Story key={h} head={h} text={t} />)}</div>{x.text[3] ? <div style={{ marginTop: 30 }}><Story head={x.text[3][0]} text={x.text[3][1]} /></div> : null}</Band>
      <Close s={x.close} />
    </>
  );
}
export const Toolmakers = ({ w }: { w: G }) => <Tools w={w} k="toolmakers" />;
export const Suppliers = ({ w }: { w: G }) => <Tools w={w} k="suppliers" />;

/** days since 1 September 2026, and months since January 2025, for the two scales of what is dated */
const day = (s: string) => Math.round((Date.parse(s) - Date.parse("2026-09-01")) / 864e5);
export function Impair({ w }: { w: G }) {
  const x = w.impair, quakes = x.rows.filter((r) => /Magnitude/.test(r[2])), all = x.rows.find((r) => / to /.test(r[0]))!, paper = x.rows.find((r) => /reported/.test(r[3]))!, due = x.rows.filter((r) => !quakes.includes(r) && r !== all && r !== paper).sort((a, b) => a[0].localeCompare(b[0])), [from, to] = all[0].split(" to ");
  const past = (d: string) => d < "2026-12-24", date = (d: string) => { const [y, m, q] = d.split("-").map(Number); return `${q} ${["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][m - 1]} ${y}`; };
  const lead = (s: string) => { const i = s.search(/[:;,] |, 13 to/); return i < 0 ? { name: s } : { name: s.slice(0, i), note: s.slice(i + 2) }; };
  return (
    <>
      <Opening head={x.head} deck={x.deck[0]} />
      <Plate id="impair-days" head title={x.title} unit={x.unit} colors={x} source={<Src s={x.source} />}>
        <Ranges id="quakes" names={330} room={150} axis={{ lo: 0, hi: 91, ticks: [["2026-09-01", "Sept 2026"], ["2026-10-01", "Oct"], ["2026-11-01", "Nov"], ["2026-12-01", "Dec"]].map(([d, s]) => ({ v: day(d), say: s })) }} rows={[
          { name: `${all[2]} of magnitude 2.5 or more`, note: `Within 30 km of a point near Milford, Utah, ${date(from)} to ${date(to)}`, lanes: [{ lo: day(from), hi: day(to), c: "ink" }] },
          { name: "The three largest", note: "Their magnitudes; 13 to 16 km from Milford", lanes: quakes.map((r) => ({ lo: day(r[0]), hi: day(r[0]), c: "dot", say: r[2].replace("Magnitude ", ""), name: date(r[0]).replace(/ 2026$/, "") })) },
          { name: `More than ${paper[2]}, of magnitude 0.2 to 3.1`, note: <T s="Over two weeks, a paper wrote on 24 November 2026 (reported [R31])" />, lanes: [{ lo: day(paper[0]), hi: day(paper[0]), c: "line" }] },
        ]} />
        <div style={{ height: 26 }} />
        <Ranges id="deadlines" names={330} room={150} axis={{ lo: month("2026-07"), hi: month("2031-07"), ticks: [2027, 2028, 2029, 2030, 2031].map((y) => ({ v: month(`${y}-01`), say: String(y) })) }} rows={due.map((r) => ({ ...lead(r[1]), lanes: [{ lo: month(r[0]), hi: month(r[0]), c: past(r[0]) ? "dot" : "red-ring", say: date(r[0]) }] }))} />
      </Plate>
      <p className="body under-it"><T s={x.deck[1]} /></p>
      <Band><div className="cols ruled c-444">{x.text.slice(0, 3).map(([h, t]) => <Story key={h} head={h} text={t} />)}</div><div className="cols ruled c-66" style={{ marginTop: 34 }}>{x.text.slice(3).map(([h, t]) => <Story key={h} head={h} text={t} />)}</div></Band>
      <Band><div className="cols c-57"><h2 className="head">{x.also.head}</h2><ul className="plain">{x.also.of.map((q) => <li key={q}><T s={q} /></li>)}</ul></div></Band>
      <Close s={x.close} />
    </>
  );
}

export function Conditions({ w }: { w: G }) {
  const c = w.conditions, s = c.supplier, k = c.cost, a = c.allin, v = c.wells, [who, link, , ...heads] = c.cols, m = s.marks as [number, string][], km = k.marks as [number, string][];
  const bar = (v: number, col: string, name: string): Lane => ({ lo: 0, hi: v, c: col, say: n(v), name });
  return (
    <>
      <Opening head={c.head} deck={c.deck[0]} />
      <Plate id="links" title={c.title} unit={c.unit} source={<Src s={c.source} />}>
        <div className="link5 heads" aria-hidden="true"><span>{link}</span>{heads.map((h) => <span key={h}>{h}</span>)}</div>
        {c.rows.map(([g, name, ids, ...cells], i) => <Fragment key={name}>{g !== c.rows[i - 1]?.[0] ? <h3 className="nine-q">{g}</h3> : null}<section className="link5" aria-label={`${who}: ${g}. ${name}`}><div><h4>{name}</h4><p className="note"><a href="#believe">{ids}</a></p></div>{cells.map((q, j) => <div key={j}><p className="only">{heads[j]}</p><p className="cell"><T s={q} /></p></div>)}</section></Fragment>)}
      </Plate>
      <p className="body under-it"><T s={c.deck[1]} /></p>
      <Band><Wide head={s.head} text={s.text} />
        <Plate id="lines" title={s.title} unit={s.unit} colors={s} source={<Src s={s.source} />}>
          <Ranges id="supplier" names={330} room={130} h={11} axis={{ lo: 0, hi: 90, ticks: at([0, 30, 60, 90]), mark: m.map(([q, t]) => ({ v: q, say: t })) }} rows={s.rows.map((r) => ({ name: String(r[0]), note: `USD ${n(Number(r[1]))} a well`, lanes: [bar(Number(r[2]), "ink", "21 wells"), bar(Number(r[3]), "line", "40"), bar(Number(r[4]), "line", "105.5")] }))} />
          <Shut t={{ cols: s.cols, rows: s.rows }} open="Open the table, with the shares won" />
        </Plate></Band>
      <Band><Wide head={k.head} text={k.text} />
        <Plate id="bears" title={k.title} unit={k.unit} colors={k} source={<Src s={k.source} />}>
          <Ranges id="kilowatt" names={330} room={90} h={13} axis={{ lo: 0, hi: 11000, ticks: at([0, 3000, 6000, 9000]), mark: km.map(([q, t]) => ({ v: q, say: t, red: true })) }} rows={k.rows.map((r) => ({ name: `${r[1]} years`, note: String(r[0]), lanes: [{ lo: 0, hi: Number(r[2]), c: "ink", say: n(Number(r[2])) }, { lo: 0, hi: Number(r[3]), c: "pale", say: n(Number(r[3])) }] }))} />
        </Plate></Band>
      <Band><div className="cols c-57"><Story head={a.head} text={a.text} /><Plate id="allin" title={a.title} unit={a.unit} colors={a} source={<Src s={a.source} />}><Stacks id="allin" top={9213} names={210} room={70} h={34} rows={a.rows.map((r) => ({ name: String(r[0]), parts: [{ v: Number(r[1]), c: "red", say: n(Number(r[1])) }, { v: Number(r[2]) - Number(r[1]), c: "red-line", say: n(Number(r[2]) - Number(r[1])) }], say: n(Number(r[2])) }))} /></Plate></div></Band>
      <Band><Wide head={v.head} text={v.unit} /><Plate id="wellsof" title={v.title} colors={{ legend: [["ink", v.cols[1]], ["line", v.cols[2]]] }} source={<Src s={v.source} />}><Ranges id="wells-paid" names={210} room={70} axis={{ lo: 0, hi: 40, ticks: at([0, 10, 20, 30, 40]) }} rows={v.rows.map((r) => ({ name: String(r[0]), lanes: [{ lo: 0, hi: Number(r[1]), c: "ink", say: n(Number(r[1]), 1) }, { lo: 0, hi: Number(r[2]), c: "line", say: n(Number(r[2]), 1) }] }))} /></Plate></Band>
      <Close s={c.close} />
    </>
  );
}
