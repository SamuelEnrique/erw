// Energy Research Warehouse (ERW) site, chain 1002 (sessions 44000 and 44004): the parts of a composed report page that are
// ruled rows of words and bars, drawn on the server as plain HTML. A bar's length is its value on one scale, and every row
// of a drawing has a track of the same width at every width of screen (data-scale and data-bar are read by
// docs/state/c1002/tools/bars_true.mjs, which measures them). Colors keep one law, written at the head of news.css.
import { Fragment, type CSSProperties, type ReactNode } from "react";
import { inline, type Inline } from "@/lib/thesis/reportmd";
import { Fold } from "./Fold";

/** The apostrophes and quotation marks a page is set with. The full text keeps the report's own characters. */
export const curly = (s: string) => s.replace(/(^|[\s(])"/g, "$1“").replace(/"/g, "”").replace(/(^|[\s(])'(?=\D)/g, "$1‘").replace(/'/g, "’");
export function curlyAll<V>(v: V): V {
  if (typeof v === "string") return curly(v) as V;
  if (Array.isArray(v)) return v.map(curlyAll) as V;
  if (v && typeof v === "object") return Object.fromEntries(Object.entries(v).map(([k, w]) => [k, curlyAll(w)])) as V;
  return v;
}

/** The marks after a claim: a dagger for a figure worked out, one or two sources as links, more as the first and a count
 * that opens them all (PaperShell). */
function Marks({ ids, base }: { ids: string[]; base?: string }) {
  const src = ids.filter((i) => /^[ST]\d+$/.test(i));
  return (
    <span className="mark" data-marks="1">
      {ids.includes("a") ? <span data-src="a">†<span className="sr"> worked out from cited figures</span></span> : null}
      {base ? src.map((id) => <a key={id} href={`${base}#${id}`} aria-label={`Source ${id}, in the sample`}>{id}</a>) : src.length > 2 ? <button type="button" data-src={src.join(" ")} aria-label={`${src.length} sources: ${src.join(", ")}`}>{src[0]} +{src.length - 1}</button>
        : src.map((id) => <a key={id} href={`#${id}`} data-src={id} aria-label={`Source ${id}`}>{id}</a>)}
    </span>
  );
}
/** `base`: the marks open the report at that address, on a page that is not the report's own. */
export function Marked({ x, base }: { x: Inline[]; base?: string }) {
  return x.map((p, i) => {
    if (p.t === "mark") return <Marks key={i} ids={p.ids} base={base} />;
    if (p.t === "bold") return <strong key={i}>{curly(p.s)}</strong>;
    if (p.t === "sections") { const one = /^\D*(\d+)$/.exec(p.s); return one ? <a key={i} href={`#section-${one[1]}`}>{p.s.replace(/section (\d+)/, "full text, $1")}</a> : <Fragment key={i}>{p.s.split(/(\d+)/).map((q, j) => (j % 2 ? <a key={j} href={`#section-${q}`}>{q}</a> : q))}</Fragment>; }
    return <Fragment key={i}>{curly(p.s)}</Fragment>;
  });
}
export const T = ({ s, base }: { s: string; base?: string }) => <Marked x={inline(s)} base={base} />;

/** One bar on its drawing's scale: v of top, in the track it stands in. */
export const Bar = ({ v, top, c = "ink", h = 14, end = false }: { v: number; top: number; c?: string; h?: number; end?: boolean }) =>
  <div className="bar" data-c={c} data-bar={v} data-end={end ? 1 : undefined} style={{ width: `${(100 * v) / top}%`, height: h, minWidth: 1 }} />;

/** How much is sold: the outline is the plant, the filled part what a contract holds. */
export function Sold({ rows }: { rows: { name: string; sold: number; of: number; says: string }[] }) {
  return <div>{rows.map((r) => (
    <div key={r.name} className="sold"><p><b>{r.name}</b><span className="fig" style={{ fontSize: 13 }}><T s={r.says} /></span></p><div className="track whole"><Bar v={(100 * r.sold) / r.of} top={100} /></div></div>
  ))}</div>;
}

/** What a plant is paid: the length is the fee, an open end the rest of a range, a thin bar a small part of the volume. */
export function Fees({ rows }: { rows: { name: string; lo: number; hi: number; says: string; thin?: boolean }[] }) {
  const top = Math.max(...rows.map((r) => r.hi));
  return <div data-scale="fees">{rows.map((r) => {
    const h = r.thin ? 7 : 24;
    return (
      <div key={r.name} className="fee"><p>{r.name}</p><p className="fig v"><T s={r.says} /></p>
        <div className="track"><Bar v={r.lo} top={top} h={h} c={r.lo > 10 ? "cardinal" : "ink"} />{r.hi > r.lo ? <Bar v={r.hi - r.lo} top={top} h={h} c={r.lo > 10 ? "open-cardinal" : "open"} end /> : null}</div></div>
    ); })}</div>;
}

/** An income statement whose rows are drawn: what comes in, what each line takes, what is left. */
export function Income({ rows }: { rows: { name: string; v: number; say: string }[] }) {
  const all = rows[0].v;
  let at = all;
  return <div data-scale="income">{rows.map((r, i) => {
    const sum = i === 0 || i === rows.length - 1;
    if (!sum) at -= r.v;
    return (
      <div key={r.name} className={`inc${sum ? " sum" : ""}`}><span>{r.name}</span><span className="fig" style={{ textAlign: "right", fontWeight: 400 }}>{r.say}</span>
        <div className="track"><div style={{ width: sum ? 0 : `${(100 * at) / all}%`, flex: "none" }} /><Bar v={r.v} top={all} c={i === rows.length - 1 ? "cardinal" : sum ? "ink" : "quiet"} /></div></div>
    ); })}</div>;
}

const PART: CSSProperties[] = [{ background: "var(--ink)" }, { background: "var(--cardinal)" }, { background: "#FFFFFF", border: "1.5px solid var(--cardinal)", borderLeft: 0 }];
/** One bar cut in parts, each named under itself; on a phone, in a list under the bar. */
export function Split({ parts }: { parts: { name: string; value: number; says: string }[] }) {
  const all = parts.reduce((a, p) => a + p.value, 0), w = (v: number) => `${(100 * v) / all}%`;
  return (
    <div>
      <div className="split" data-scale="split">{parts.map((p, i) => <div key={p.name} className="part" data-bar={p.value} style={{ width: w(p.value), ...PART[i] }} />)}</div>
      <div className="split-under">{parts.map((p) => <p key={p.name} style={{ width: w(p.value) }}><b style={{ display: "block" }}>{p.name}</b><T s={p.says} /></p>)}</div>
      <div className="split-list">{parts.map((p, i) => <p key={p.name}><span className="swatch" style={{ ...PART[i], borderLeft: i === 2 ? "1.5px solid var(--cardinal)" : undefined }} /><b>{p.name}</b><span><T s={p.says} /></span></p>)}</div>
    </div>
  );
}

export type Deal = { n: number; kind: string; who: string; amount: string; v: number; date: string; source: string };
/** USD billion with the places the figure has, two at the least: 9.75, 4.075. */
export const inBillions = (v: number) => v.toFixed(3).replace(/0$/, "");
/** The financings by what they were for, one table on one scale. An amount that is not one plain sum keeps its words. */
export function Deals({ groups, deals }: { groups: { name: string; rows: number[]; sum: string; color: string }[]; deals: Deal[] }) {
  const top = Math.max(...deals.map((d) => d.v)), simple = (s: string) => /^USD [\d.,]+ (billion|million)$/.test(s);
  return (
    <table className="stack" data-scale="deals">
      <thead><tr><th scope="col" style={{ width: "25%" }}>Who</th><th scope="col" style={{ width: "27%" }}>What it was, and its terms</th><th scope="col" className="num" style={{ width: "10%" }}>USD billion</th><th scope="col" style={{ width: "24%" }}><span className="sr">Drawn</span></th><th scope="col">Date</th></tr></thead>
      {groups.map((g) => (
        <tbody key={g.name}>
          <tr className="group"><th scope="rowgroup" colSpan={2} data-half="1">{g.name}</th><td className="num" data-half="2">{g.sum ? <>{g.sum}<Marks ids={["a"]} /></> : null}</td><td /><td /></tr>
          {g.rows.map((n) => deals.find((d) => d.n === n)!).sort((a, b) => b.v - a.v).map((d) => (
            <tr key={d.n}>
              <th scope="row" data-half="1">{curly(d.who)}</th>
              <td style={{ color: "var(--grey)" }}>{curly(d.kind)}{simple(d.amount) ? "" : `: ${curly(d.amount)}`}<T s={` ${d.source}`} /></td>
              <td className="num" data-half="2">{inBillions(d.v)}</td>
              <td><div className="track"><Bar v={d.v} top={top} c={g.color} /></div></td>
              <td style={{ color: "var(--grey)" }}>{d.date}</td>
            </tr>
          ))}
        </tbody>
      ))}
    </table>
  );
}

const KIND: Record<string, CSSProperties> = {
  company: { background: "var(--ink)", color: "#FFFFFF" }, named: { background: "var(--cardinal)", color: "#FFFFFF" }, fund: { background: "var(--plum)", color: "#FFFFFF" }, state: { background: "var(--teal)", color: "#FFFFFF" },
  buyer: { background: "#E4DED1", color: "var(--ink)", border: "1px solid var(--quiet)" }, open: { background: "#FFFFFF", color: "var(--ink)", border: "1px solid var(--quiet)" },
};
const SHARE = /^(about )?[\d.]+%$/, fits = (name: string | number, v: string | number) => String(name).length * 6.7 + 58 < Number(v) * 8.9;
type Plant = { name: string; status: string; marks: string; parts: (string | number)[][] };
/** Who owns what: a strip a plant, cut at each owner's share. A name its part cannot hold stands under the strip. */
export function Owners({ plants, kinds }: { plants: Plant[]; kinds: string[][] }) {
  const word = Object.fromEntries(kinds);
  return (
    <div>
      <p className="key">{kinds.map(([k, name]) => <span key={k}><span className="swatch" style={KIND[k]} />{name}</span>)}</p>
      {plants.map((p) => (
        <div key={p.name} className="own">
          <p><b>{p.name}</b><T s={` ${p.marks}`} /><span className="note" style={{ display: "block" }}>{p.status}</span></p>
          <div>
            <div className="own-bar" data-scale={`own ${p.name}`}>{p.parts.map(([name, v, kind, says]) => {
              const inside = fits(name, v);
              return <div key={String(name)} data-bar={v} style={{ ...KIND[String(kind)], width: `${v}%`, padding: inside ? "0 9px" : 0 }} title={`${name}, ${word[String(kind)].toLowerCase()}: ${says}`}>{inside ? <><span>{name}</span><span className="fig">{SHARE.test(String(says)) ? says : `${Number(v)}%`}</span></> : null}</div>; })}</div>
            <p className="own-list">{p.parts.map(([name, v, kind, says]) => { const inside = fits(name, v) && (SHARE.test(String(says)) || says === "the rest");
              return <span key={String(name)} data-in={inside ? 1 : 0}><span className="swatch" style={KIND[String(kind)]} />{name}, {says}</span>; })}</p>
          </div>
        </div>))}
    </div>
  );
}

/** The agreements: a row a contract, its volume as the report writes it, and a bar. */
export function Sales({ rows, colors }: { rows: { date: string; seller: string; buyer: string; v: number; say: string; source: string }[]; colors: (buyer: string) => string }) {
  const top = Math.max(...rows.map((r) => r.v));
  return (
    <div data-scale="sales"><Fold n={rows.length} className="sales" what="agreements">{[...rows].sort((a, b) => b.v - a.v).map((r) => (
      <div key={r.date + r.buyer + r.seller} className="sale">
        <p><b>{curly(r.buyer)}</b><span className="note">from {curly(r.seller)}, {r.date.replace(/ 2026$/, "")}<T s={` ${r.source}`} /></span></p>
        <p className="fig v">{r.say.split(/[,:]/)[0]}</p>
        <div className="track"><Bar v={r.v} top={top} c={colors(r.buyer)} /></div>
      </div>
    ))}</Fold></div>
  );
}

export type Company = { name: string; kind: string; line: string; runs?: number; builds?: number; says: string; fields: string[][]; lead?: boolean;
  problem?: string; solution?: string; founders?: string; raised?: string; people?: string; founded?: string; place?: string };
/** Every company on one scale: what runs, what is being built, what is only planned. */
export function Capacities({ groups }: { groups: { name: string; say?: string; of: Company[]; planned?: boolean }[] }) {
  const top = Math.max(...groups.flatMap((g) => g.of).map((c) => (c.runs ?? 0) + (c.builds ?? 0)));
  return (
    <div data-scale="capacities">{groups.map((g) => (
      <div key={g.name}><p className="cap-group">{g.name}</p>{g.of.filter((c) => c.runs || c.builds).map((c) => (
        <div key={c.name} className="cap"><p>{c.name}</p>
          <div className="track">{c.runs ? <Bar v={c.runs} top={top} h={16} /> : null}{c.builds ? <Bar v={c.builds} top={top} h={16} c={g.planned ? "open" : "cardinal"} /> : null}</div>
          <p><T s={c.says} /></p></div>
      ))}</div>
    ))}</div>
  );
}
/** One company in full. A young company brings its problem, solution, founders, raised, people, founded and place; a
 * field the report does not hold is not drawn. */
export function Profile({ c }: { c: Company }) {
  const facts: [string, string | undefined][] = [["Founders", c.founders], ["Raised", c.raised], ["People", c.people], ["Founded", c.founded], ["Place", c.place], ...c.fields.map((f): [string, string] => [f[0], f[1]])];
  return (
    <article className="lead-co">
      <h3>{c.name}</h3><p className="note" style={{ marginTop: 4 }}>{c.kind}</p>
      <p className="body" style={{ marginTop: 12 }}><T s={c.line} /></p>
      {c.problem ? <p className="body" style={{ marginTop: 8 }}><b>Problem.</b> <T s={c.problem} /></p> : null}
      {c.solution ? <p className="body" style={{ marginTop: 8 }}><b>Solution.</b> <T s={c.solution} /></p> : null}
      <dl className="facts">{facts.filter((f): f is [string, string] => Boolean(f[1])).map(([k, v]) => <div key={k}><dt>{k}</dt><dd><T s={v} /></dd></div>)}</dl>
    </article>
  );
}
/** The rest of a group, a ruled row each. */
export function CompanyTable({ name, of }: { name: string; of: Company[] }) {
  return (
    <table className="stack"><caption className="sr">{name}</caption>
      <thead><tr><th scope="col" style={{ width: "23%" }}>{name}</th><th scope="col" style={{ width: "36%" }}>What it has</th><th scope="col">Its owners, its money, what comes next</th></tr></thead>
      <tbody>{of.map((c) => (
        <tr key={c.name}><th scope="row"><span className="serif" style={{ fontSize: 19, fontWeight: 650, lineHeight: 1.24 }}>{c.name}</span><span className="note" style={{ display: "block", fontWeight: 400 }}>{c.kind}</span></th>
          <td><T s={c.runs || c.builds || !c.says || /^suspended/.test(c.says) ? c.line : `${c.line} It has ${c.says}.`} /></td>
          <td>{c.fields.map(([k, v]) => <p key={k} style={{ marginBottom: 3 }}><span style={{ color: "var(--grey)" }}>{k}:</span> <T s={v} /></p>)}</td></tr>
      ))}</tbody>
    </table>
  );
}

type Bars = { name: string; v: number; say: string; color: string }[];
export function Measure({ rows, of, name }: { rows: Bars; of?: number; name: string }) {
  const top = of ?? Math.max(...rows.map((r) => r.v));
  return <div data-scale={name}>{rows.map((r) => <div key={r.name} style={{ paddingBottom: 9 }}>
    <p style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-end", gap: 10, fontSize: 13, lineHeight: 1.35, paddingBottom: 3 }}><span>{r.name}</span><span className="fig" style={{ whiteSpace: "nowrap" }}>{r.say}</span></p>
    <div className={`track${of ? " whole" : ""}`}><Bar v={r.v} top={top} c={r.color} h={16} /></div>
  </div>)}</div>;
}
export type Belief = { claim: string; for: string[]; against: string[]; due: string; draw: { title: string; of?: number; rows: Bars } };
/** The beliefs as one ruled table: the belief and its date, for, against, and the one measure it turns on. */
export function Beliefs({ of }: { of: Belief[] }) {
  const list = (name: string, s: string[]): ReactNode => <div><p className="only">{name}</p><ul>{s.map((q) => <li key={q}><T s={q} /></li>)}</ul></div>;
  return (
    <div>
      <div className="belief heads" aria-hidden="true"><span>The belief, and when its answer is due</span><span>What the record shows for it</span><span>What it shows against it</span><span>What it turns on</span></div>
      {of.map((b, i) => (
        <section key={b.claim} className="belief" aria-label={b.claim}>
          <div><h2 className="subhead" style={{ fontSize: 22 }}><span className="n">{i + 1}</span>{b.claim}</h2><p className="due"><b>Due:</b> <T s={b.due} /></p></div>
          {list("What the record shows for it", b.for)}
          {list("What it shows against it", b.against)}
          <figure><figcaption className="note" style={{ paddingBottom: 7 }}>{b.draw.title}</figcaption><Measure {...b.draw} name={`belief ${i + 1}`} />
          </figure>
        </section>))}
    </div>
  );
}

export type Due = { from: string; to: string; when: string; text: string; kind: string };
const WHAT: Record<string, [string, string]> = { plant: ["var(--ink)", "a US plant"], decision: ["var(--plum)", "a decision to build"], court: ["var(--cardinal)", "a court"], world: ["var(--teal)", "the world outside"] };
/** The calendar of answers: the question at the left, its months at the right. 2027 and the years after it are two panels, each
 * with its own scale and its own head. */
export function Calendar({ of }: { of: Due[] }) {
  const A = 66, B0 = 70, day = (s: string) => Date.parse(`${s}T00:00:00Z`) / 864e5, a = day("2027-01-01"), b = day("2028-01-01"), z = day("2032-01-01");
  const X = (s: string, last = false) => { const d = day(s) + (last ? 1 : 0); return d <= b ? (A * (d - a)) / (b - a) : B0 + ((100 - B0) * (d - b)) / (z - b); };
  const lines = [16.5, 33, 49.5].concat([1, 2, 3].map((i) => B0 + ((100 - B0) * i) / 4));
  return (
    <div className="cal">
      <div className="cal-row cal-heads" aria-hidden="true"><span /><div>
        <b style={{ left: 0 }}>2027, by quarter</b><b style={{ left: `${B0}%` }}>2028 to 2031, by year</b>
        {["January", "April", "July", "October"].map((m, i) => <span key={m} style={{ left: `${(A * i) / 4}%` }}>{m}</span>)}{[2028, 2029, 2030, 2031].map((y, i) => <span key={y} style={{ left: `${B0 + ((100 - B0) * i) / 4}%` }}>{y}</span>)}
        <i style={{ left: 0, width: `${A}%` }} /><i style={{ left: `${B0}%`, right: 0 }} /></div></div>
      {of.map((q) => { const x1 = X(q.from); return (
        <div key={q.text} className="cal-row">
          <p><b>{q.when}</b><span><T s={q.text} /><span className="note">, {WHAT[q.kind][1]}</span></span></p>
          <div>{lines.map((x) => <u key={x} style={{ left: `${x}%` }} />)}<div className="cal-bar" style={{ left: `${x1}%`, width: `${Math.max(1, X(q.to, true) - x1)}%`, background: WHAT[q.kind][0] }} /></div>
        </div>); })}
    </div>
  );
}
