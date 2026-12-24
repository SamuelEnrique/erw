// Energy Research Warehouse (ERW) site, chain 1002 (sessions 44000 and 44004): the parts of a composed report page that are
// ruled rows of words and bars, drawn on the server as plain HTML. A bar's length is its value on one scale, and every row
// of a drawing has a track of the same width at every width of screen (data-scale and data-bar are read by
// docs/state/c1002/tools/bars_true.mjs, which measures them). Colors keep one law, written at the head of news.css.
import { Fragment, type CSSProperties, type ReactNode } from "react";
import { inline, type Inline } from "@/lib/thesis/reportmd";
import { Fold } from "./Fold";

/** The apostrophes and quotation marks a page is set with. The full text keeps the report's own characters. */
/** a number is not parted from its unit, its month or its currency at the end of a line */
const BIND = /(USD|\d(?= (?:MW|GW|ft|per|million|billion|January|February|March|April|May|June|July|August|September|October|November|December)\b)) /g;
export const curly = (s: string) => s.replace(/(^|[\s(])"/g, "$1“").replace(/"/g, "”").replace(/(^|[\s(])'(?=\D)/g, "$1‘").replace(/'/g, "’").replace(BIND, `$1${String.fromCharCode(160)}`).replace(/\bSeries (?=[A-E]\b)/g, `Series${String.fromCharCode(160)}`);
export function curlyAll<V>(v: V): V {
  if (typeof v === "string") return curly(v) as V;
  if (Array.isArray(v)) return v.map(curlyAll) as V;
  if (v && typeof v === "object") return Object.fromEntries(Object.entries(v).map(([k, w]) => [k, curlyAll(w)])) as V;
  return v;
}

/** A source's number as a page shows it: a document by its number alone, a table of data with its T. */
export const shown = (id: string) => id.replace(/^S/, "");
const JOIN = String.fromCharCode(0x2060);   // holds a mark to the word before it, so that no line begins with a mark
/** The marks after a claim: a dagger for a figure worked out, one or two sources as links, more as a count that opens them
 * all (PaperShell). */
function Marks({ ids, base }: { ids: string[]; base?: string }) {
  const src = ids.filter((i) => /^[STR]\d+$/.test(i)).sort((x, y) => x.charCodeAt(0) - y.charCodeAt(0) || Number(x.slice(1)) - Number(y.slice(1)));
  return (
    <span className="mark" data-marks="1">{JOIN}
      {ids.includes("a") ? <span data-src="a">†<span className="sr"> worked out from cited figures</span></span> : null}
      {base ? src.map((id) => <a key={id} href={`${base}#${id}`} aria-label={`Source ${id}, in the sample`}>{shown(id)}</a>) : src.length > 2 ? <button type="button" data-src={src.join(" ")} aria-haspopup="dialog" aria-label={`${src.length} sources: ${src.join(", ")}`}>{src.length} sources</button>
        : src.map((id) => <a key={id} href={`#${id}`} data-src={id} aria-label={`Source ${id}`}>{shown(id)}</a>)}
    </span>
  );
}
/** `base`: the marks open the report at that address, on a page that is not the report's own. */
/** `keep`: in a line of sources a mark stands against its own name, and the stop after it, so that it cannot be read as the next name's. */
export function Marked({ x: all, base, keep }: { x: Inline[]; base?: string; keep?: boolean }) {
  // "(section 5)" points about the report's own text: on a composed page it is left out, the full text keeps it
  const x = all.map((p, i) => (p.t === "text" ? { ...p, s: (all[i + 1]?.t === "sections" ? p.s.replace(/ \($/, "") : p.s).replace(/^\)/, () => (all[i - 1]?.t === "sections" ? "" : ")")) } : p)).filter((p, i) => !(p.t === "sections" && all[i - 1]?.t === "text" && / \($/.test((all[i - 1] as { s: string }).s) && all[i + 1]?.t === "text" && (all[i + 1] as { s: string }).s.startsWith(")")));
  // a mark stands after the comma or the full stop, as a printer sets it, not between the word and its stop
  if (keep) x.forEach((p, i) => { if (p.t === "text" && x[i + 1]?.t === "mark") x[i] = { t: "text", s: p.s.trimEnd() }; });
  else for (let i = 1; i < x.length; i++) {
    const stop = x[i].t === "text" && x[i - 1].t === "mark" ? /^[.,;:]/.exec((x[i] as { s: string }).s)?.[0] : undefined;
    if (!stop) continue;
    const before = x[i - 2];
    if (before?.t === "text") x[i - 2] = { t: "text", s: before.s.trimEnd() + stop };
    else { x.splice(i - 1, 0, { t: "text", s: stop }); i += 1; }
    x[i] = { t: "text", s: (x[i] as { s: string }).s.slice(1) };
  }
  return x.map((p, i) => {
    if (p.t === "mark") return <Marks key={i} ids={p.ids} base={base} />;
    if (p.t === "bold") return <strong key={i}>{curly(p.s)}</strong>;
    if (p.t === "sections") { const one = /^\D*(\d+)$/.exec(p.s); return one ? <a key={i} href={`#section-${one[1]}`}>{p.s.replace(/section (\d+)/, "full text, $1")}</a> : <Fragment key={i}>{p.s.split(/(\d+)/).map((q, j) => (j % 2 ? <a key={j} href={`#section-${q}`}>{q}</a> : q))}</Fragment>; }
    return <Fragment key={i}>{curly(p.s)}</Fragment>;
  });
}
export const T = ({ s, base, keep }: { s: string; base?: string; keep?: boolean }) => <Marked x={inline(s)} base={base} keep={keep} />;

/** Words with figures in them: the figures in the figures' face, the words in the text's. */
export const Fig = ({ s }: { s: string }) => <>{s.split(/((?:USD )?\d[\d.,]*%?)/).map((q, i) => (i % 2 ? <span key={i} className="fig">{q}</span> : q))}</>;
/** The same for a line that ends in its marks. */
const FigT = ({ s, base }: { s: string; base?: string }) => <>{s.replace(/( \[[^\]]+\])([.,;:])/g, "$2$1").split(/( \[[^\]]+\])/).map((q, i) => (i % 2 ? <T key={i} s={q} base={base} /> : <Fig key={i} s={curly(q)} />))}</>;

/** One bar on its drawing's scale: v of top, in the track it stands in. */
export const Bar = ({ v, top, c = "ink", h = 14, end = false }: { v: number; top: number; c?: string; h?: number; end?: boolean }) =>
  <div className="bar" data-c={c} data-bar={v} data-end={end ? 1 : undefined} style={{ width: `${(100 * v) / top}%`, height: h, minWidth: 1 }} />;

/** How much is sold: the outline is the plant, the filled part what a contract holds. */
export function Sold({ rows }: { rows: { name: string; sold: number; of: number; says: string }[] }) {
  return <div>{rows.map((r) => (
    <div key={r.name} className="sold"><p><b>{r.name}</b><span><FigT s={r.says} /></span></p><div className="track whole"><Bar v={(100 * r.sold) / r.of} top={100} /></div></div>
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

const PART: Record<string, CSSProperties> = { grey: { background: "var(--grey)" }, ink: { background: "var(--ink)" }, cardinal: { background: "var(--cardinal)" }, quiet: { background: "var(--pale)" }, "open-ink": { background: "#FFFFFF", border: "1.5px solid var(--ink)", borderLeft: 0 }, "open-cardinal": { background: "#FFFFFF", border: "1.5px solid var(--cardinal)", borderLeft: 0 } };
/** One bar cut in parts, each named under itself; on a phone, in a list under the bar. */
export function Split({ parts, name = "split", base, within, inside, reach }: { inside?: boolean; reach?: { n: number; say: string }; within?: boolean; base?: string; parts: { name: string; value: number; says: string; color: string }[]; name?: string }) {
  const all = parts.reduce((a, p) => a + p.value, 0), w = (v: number) => `${(100 * v) / all}%`;
  return (
    <div>
      {reach ? <p className="split-reach" style={{ width: w(parts.slice(0, reach.n).reduce((a, p) => a + p.value, 0)) }}><Fig s={reach.say} /></p> : null}
      <div className="split" data-scale={name} data-inside={inside ? 1 : undefined}>{parts.map((p, i) => <div key={p.name} className="part" data-bar={p.value} style={{ width: w(p.value), ...PART[p.color], boxShadow: undefined, ...(i && !p.color.startsWith("open") ? { borderLeft: "2px solid #FFFFFF" } : null), ...(within || inside ? { color: p.color === "quiet" || p.color.startsWith("open") ? "var(--ink)" : "#FFFFFF" } : null) }}>{within || inside ? <p><b>{p.name}</b><span className="fig">{inside ? <FigT s={p.says} base={base} /> : p.says}</span></p> : null}</div>)}</div>
      {within ? null : <><div className="split-under" data-inside={inside ? 1 : undefined}>{parts.map((p) => <p key={p.name} style={{ width: w(p.value) }}><b style={{ display: "block" }}>{p.name}</b><FigT s={p.says} base={base} /></p>)}</div>
      <div className="split-list">{parts.map((p) => <p key={p.name}><span className="swatch" style={{ ...PART[p.color], borderLeft: p.color.startsWith("open") ? `1.5px solid var(--${p.color.slice(5)})` : undefined }} /><b>{p.name}</b><span><FigT s={p.says} base={base} /></span></p>)}</div></>}
    </div>
  );
}

type Keep = { title: string; unit: string; dock: string; gap: string; under: string; rows: { name: string; v: number; hi?: number; say: string }[] };
/** The price abroad on one ruler, cut where the cargo left the dock; under it, on the same scale, what a plant got for as much gas. */
export function Keeps({ w, all, dock }: { w: Keep; all: number; dock: number }) {
  const pc = (v: number) => `${(100 * v) / all}%`;
  return (
    <div data-scale="keeps">
      <div className="keep-bar"><div data-bar={dock} style={{ width: pc(dock) }}><b className="fig">{dock.toFixed(2)}</b><span>{w.dock}</span></div><div data-bar={Number((all - dock).toFixed(2))} style={{ width: pc(all - dock) }}><b className="fig">{(all - dock).toFixed(2)}</b><span>{w.gap}</span></div></div>
      <p className="keep-under">{w.under}</p>
      {w.rows.map((r) => <div key={r.name} className="keep-row" data-far={r.v > all / 2 ? 1 : undefined}><p><b className="fig">{r.say}</b> {r.name}</p><div className="keep-line"><i style={{ width: pc(r.v) }} data-bar={r.v} />{r.hi ? <i style={{ width: pc(r.hi - r.v) }} data-open="1" /> : null}</div></div>)}
    </div>
  );
}

export type Deal = { n: number; kind: string; who: string; amount: string; v: number; date: string; source: string };
/** USD billion, its points under one another: a figure of two places leaves the third's room empty. */
const Billions = ({ v }: { v: number }) => { const s = v.toFixed(3); return <>{s.replace(/0$/, "")}{s.endsWith("0") ? <span aria-hidden="true" style={{ visibility: "hidden" }}>0</span> : null}</>; };
/** The financings by what they were for, one table on one scale. An amount that is not one plain sum keeps its words. */
export function Deals({ groups, deals }: { groups: { name: string; rows: number[]; sum: string; color: string }[]; deals: Deal[] }) {
  const top = Math.max(...deals.map((d) => d.v)), day = (s: string) => s.charAt(0).toUpperCase() + s.slice(1), plainSum = /^(about |more than )?USD [\d.,]+ (?:billion|million)$/;
  // a cell of two debts and two sums is read in pairs, each sum with its own terms
  const terms = (d: Deal) => { const a = d.amount.split("; "), q = d.kind.split("; "); return a.length > 1 && a.length === q.length ? a.map((m, i) => `${m.replace(/\.0 /, " ")}: ${q[i].charAt(0).toLowerCase() + q[i].slice(1)}`).join("; ") : plainSum.test(d.amount) ? d.kind : `${d.kind}: ${d.amount}`; }, near = (d: Deal) => ({ "about ": "about ", "more than ": "over " })[plainSum.exec(d.amount)?.[1] ?? ""] ?? "";
  return (
    <Fold n={deals.length} rest={groups.slice(1).reduce((a, g) => a + Math.max(0, g.rows.length - 2), 0)} className="deals" what="financings"><table className="stack" data-scale="deals">
      <thead><tr><th scope="col" style={{ width: "25.8%" }}>Who</th><th scope="col" style={{ width: "25.8%" }}>What it was, and its terms</th><th scope="col" className="num" style={{ width: "8.6%" }}>USD billion</th><th scope="col" style={{ width: "19%" }}><span className="sr">Drawn</span></th><th scope="col">Date</th></tr></thead>
      {groups.map((g, k) => { const left = k ? g.rows.map((n) => deals.find((d) => d.n === n)!).sort((a, b) => b.v - a.v).slice(2) : []; return (
        <tbody key={g.name}>
          <tr className="group"><th scope="rowgroup" colSpan={2} data-half="1">{g.name}</th><td className="num" data-half="2">{g.sum ? <><Billions v={Number(g.sum)} /><span className="hang"><Marks ids={["a"]} /></span></> : null}</td><td /><td /></tr>
          {g.rows.map((n) => deals.find((d) => d.n === n)!).sort((a, b) => b.v - a.v).map((d, i) => (
            <tr key={d.n} data-deep={k && i > 1 ? 1 : undefined}>
              <th scope="row" data-half="1">{curly(d.who)}</th>
              <td>{curly(terms(d))}<T s={` ${d.source}`} /><span className="narrow-only">{day(d.date)}</span></td>
              <td className="num" data-half="2">{near(d) ? <span className="near">{near(d)}</span> : null}<Billions v={d.v} /></td>
              <td><div className="track"><Bar v={d.v} top={top} c={g.color} /></div></td>
              <td className="wide-only" style={{ color: "var(--grey)" }}>{day(d.date)}</td>
            </tr>
          ))}
          {left.length ? <tr className="and-more"><td colSpan={5}>and {left.length} more, <span className="fig">{Number(left.reduce((a, d) => a + d.v, 0).toFixed(3))}</span></td></tr> : null}
        </tbody>); })}
    </table></Fold>
  );
}

const KIND: Record<string, CSSProperties> = {
  company: { background: "var(--ink)", color: "#FFFFFF" }, named: { background: "var(--cardinal)", color: "#FFFFFF" }, mixed: { background: "repeating-linear-gradient(135deg, var(--cardinal) 0 5px, var(--pale) 5px 10px)" },
  fund: { background: "var(--stone)", color: "var(--ink)" }, state: { background: "var(--stone)", color: "var(--ink)" }, buyer: { background: "var(--stone)", color: "var(--ink)" }, open: { background: "#FFFFFF", color: "var(--ink)", border: "1px solid var(--quiet)" },
};
const SHARE = /^(about )?[\d.]+%$/, fits = (name: string | number, v: string | number) => String(name).length * 6.7 + 58 < Number(v) * 8.9;
const OTHER = new Set(["fund", "state", "buyer"]);
type Plant = { of?: string; name: string; status: string; marks: string; parts: (string | number)[][] };
/** Who owns what: a strip a plant, cut at each owner's share. A name its part cannot hold stands under the strip. */
export function Owners({ plants, kinds }: { plants: Plant[]; kinds: string[][] }) {
  const word = Object.fromEntries(kinds);
  return (
    <div>
      <p className="key">{kinds.map(([k, name]) => <span key={k}><span className="swatch" style={KIND[k]} />{name}</span>)}</p>
      <Fold n={plants.length} rest={plants.filter((p) => p.of === plants[plants.length - 1].of).length} what="plants">{plants.map((p, i) => { const blank = p.parts.filter(([name, v, kind]) => kind === "fund" && !fits(name, v)).map((q) => q[0]), no = (name: string | number) => (blank.length > 1 && blank.includes(name) ? blank.indexOf(name) + 1 : 0); return (<Fragment key={p.name}>{p.of && p.of !== plants[i - 1]?.of ? <h3 className="smallhead own-head" data-deep={i ? 1 : undefined}>{p.of}</h3> : null}
        <div className="own" data-deep={p.of !== plants[0].of ? 1 : undefined}>
          <p><b>{p.name}</b><T s={` ${p.marks}`} /><span className="note" style={{ display: "block" }}>{p.status}</span></p>
          <div>
            <div className="own-bar" data-scale={`own ${p.name}`}>{p.parts.map(([name, v, kind, says]) => {
              const inside = kind !== "mixed" && fits(name, v);
              return <div key={String(name)} data-bar={v} style={{ ...KIND[String(kind)], width: `${v}%`, padding: inside ? "0 9px" : 0 }} title={`${name}, ${word[String(kind)].toLowerCase()}: ${says}`}>{inside ? <><span>{name}</span><span><Fig s={SHARE.test(String(says)) ? String(says) : says === "the rest" ? "" : `${/^at least/.test(String(says)) ? "at least " : ""}${Number(v)}%`} /></span></> : no(name) && Number(v) > 3 ? <span className="fig own-no">{no(name)}</span> : null}</div>; })}</div>
            <p className="own-list">{p.parts.map(([name, v, kind, says]) => { const inside = kind !== "mixed" && fits(name, v) && (SHARE.test(String(says)) || /^(the rest|at least)/.test(String(says)));
              return <span key={String(name)} data-in={inside ? 1 : 0}><span className="swatch" style={KIND[String(kind)]} /><span>{no(name) && Number(v) > 3 ? <span className="fig fig-no">{no(name)} </span> : null}{name}, <Fig s={String(says)} /></span></span>; })}</p>
          </div>
        </div></Fragment>); })}</Fold>
    </div>
  );
}

type Sale = { date: string; seller: string; buyer: string; v: number; say: string; source: string };
/** The agreements: a row a buyer, a segment a contract; what a contract calls "up to" is an outline. */
export function Sales({ rows, lead }: { rows: Sale[]; lead: string }) {
  const by = new Map<string, Sale[]>();
  for (const r of rows) by.set(r.buyer, [...(by.get(r.buyer) ?? []), r]);
  const sum = (q: Sale[]) => q.reduce((a, r) => a + r.v, 0), firm = (r: Sale) => !/^up to/i.test(r.say), all = [...by].sort((a, b) => sum(b[1]) - sum(a[1])), top = sum(all[0][1]);
  const Row = ({ buyer, of }: { buyer: string; of: Sale[] }) => (
    <div className="sale">
      <p className="who"><b>{curly(buyer)}</b></p><p className="note">{[...of].sort((a, b) => b.v - a.v).map((r, i) => <Fragment key={r.date + r.seller}>{i ? "; " : ""}{of.length > 1 ? `${r.say.split(/[,:]/)[0]} from ` : "from "}{curly(r.seller)}, {/December/.test(r.date) ? r.date : r.date.replace(/ 2026$/, "")}<T s={` ${r.source}`} /></Fragment>)}</p>
      <p className="v">{of.some((r) => !firm(r)) ? "up to " : ""}<span className="fig">{Number(sum(of).toFixed(2))}</span></p>
      <div className="track">{[...of].sort((a, b) => b.v - a.v).map((r, i) => <Bar key={r.date + r.seller} v={r.v} top={top} c={`${firm(r) ? "" : "open-"}${buyer === lead ? "cardinal" : "ink"}`.replace("open-ink", "open")} end={i > 0} />)}</div>
    </div>);
  return <div data-scale="sales"><Fold n={all.length} className="sales" what="buyers">{all.map(([buyer, of]) => <Row key={buyer} buyer={buyer} of={of} />)}</Fold></div>;
}

export type Company = { name: string; kind: string; line: string; runs?: number; builds?: number; plans?: number; says: string; fields: string[][]; lead?: boolean;
  problem?: string; solution?: string; founders?: string; raised?: string; people?: string; founded?: string; place?: string };
/** Every company on one scale: what runs, what is being built, what is only planned. */
export function Capacities({ groups }: { groups: { name: string; say?: string; of: Company[]; planned?: boolean }[] }) {
  const size = (c: Company) => (c.runs ?? 0) + (c.builds ?? 0) + (c.plans ?? 0), top = Math.max(...groups.flatMap((g) => g.of).map(size));
  return (
    <div data-scale="capacities">{groups.map((g) => (
      <div key={g.name}><p className="cap-group">{g.name}</p>{g.of.filter(size).sort((a, b) => (b.runs ?? 0) - (a.runs ?? 0) || size(b) - size(a)).map((c) => (
        <div key={c.name} className="cap"><p>{c.name}</p>
          <div className="cap-line"><div className="cap-bars" style={{ width: `${(62 * size(c)) / top}%` }}>{c.runs ? <Bar v={c.runs} top={size(c)} h={16} /> : null}{c.builds ? <Bar v={c.builds} top={size(c)} h={16} c={g.planned ? "open" : "cardinal"} /> : null}{c.plans ? <Bar v={c.plans} top={size(c)} h={16} c="open" end /> : null}</div>
          <p><FigT s={c.says} /></p></div></div>
      ))}</div>
    ))}</div>
  );
}
/** Every company in one ruled list: its name, its size on one scale, what it has and what comes next. */
export function CompanyLedger({ groups }: { groups: { name: string; of: Company[]; planned?: boolean }[] }) {
  const size = (c: Company) => (c.runs ?? 0) + (c.builds ?? 0) + (c.plans ?? 0), all = groups.flatMap((g) => g.of), top = Math.max(...all.map(size));
  return (
    <Fold n={all.length} rest={all.length - 2} what="companies" say="Show the notes on every company" className="co-ledger"><div data-scale="capacities">{groups.map((g) => (
      <section key={g.name} aria-label={g.name}><h3 className="subhead">{g.name}</h3>
        {[...g.of].sort((a, b) => (b.runs ?? 0) - (a.runs ?? 0) || size(b) - size(a)).map((c) => (
          <article key={c.name} className="co-line" data-lead={c.lead ? 1 : undefined}>
            <div><h4>{c.name}</h4><p className="note">{c.kind}</p></div>
            <div>{size(c) ? <div className="cap-bars" style={{ width: `${(100 * size(c)) / top}%` }}>{c.runs ? <Bar v={c.runs} top={size(c)} h={18} /> : null}{c.builds ? <Bar v={c.builds} top={size(c)} h={18} c={g.planned ? "open" : "cardinal"} /> : null}{c.plans ? <Bar v={c.plans} top={size(c)} h={18} c="open" end /> : null}</div> : null}
              <p className="co-says">{c.says ? <FigT s={c.says} /> : <span className="grey">no size found</span>}</p></div>
            <div data-deep={c.lead ? undefined : 1}><p><T s={c.line} /></p>{c.fields.map(([k, v]) => <p key={k}><span className="grey">{k}:</span> <T s={v} /></p>)}</div>
          </article>))}
      </section>))}</div></Fold>
  );
}
/** One company in full. A young company brings its problem, solution, founders, raised, people, founded and place; a
 * field the report does not hold is not drawn. */
export function Profile({ c }: { c: Company }) {
  const facts: [string, string | undefined][] = [["Founders", c.founders], ["Raised", c.raised], ["People", c.people], ["Founded", c.founded], ["Place", c.place], ...c.fields.map((f): [string, string] => [f[0], f[1]])];
  return (
    <article className="lead-co">
      <h2>{c.name}</h2><p className="note" style={{ marginTop: 4 }}>{c.kind}</p>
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
    <><h2 className="subhead group-name">{name}</h2>
    <Fold n={of.length} rest={Math.max(0, of.length - 2)} what="companies"><table className="stack dir"><caption className="sr">{name}</caption>
      <thead className="sr"><tr><th scope="col">Company</th><th scope="col">What it has</th><th scope="col">Its owners, its money, what comes next</th></tr></thead>
      <tbody>{of.map((c, i) => (
        <tr key={c.name} data-deep={i > 1 ? 1 : undefined}><th scope="row"><span className="serif" style={{ fontSize: 19, fontWeight: 650, lineHeight: 1.24 }}>{c.name}</span><span className="note" style={{ display: "block", fontWeight: 400 }}>{c.kind}</span></th>
          <td colSpan={c.fields.length ? 1 : 2}><T s={c.runs || c.builds || !c.says || /^suspended/.test(c.says) ? c.line : `${c.line} It has ${c.says}.`} /></td>
          {c.fields.length ? <td>{c.fields.map(([k, v]) => <p key={k} style={{ marginBottom: 3 }}><span style={{ color: "var(--grey)" }}>{k}:</span> <T s={v} /></p>)}</td> : null}</tr>
      ))}</tbody>
    </table></Fold></>
  );
}

type Bars = { name: string; v: number; say: string; color: string; more?: { v: number; color: string }[] }[];
export function Measure({ rows, of, name, filled }: { rows: Bars; of?: number; name: string; filled?: boolean }) {
  const top = of ?? Math.max(...rows.map((r) => r.v + (r.more ?? []).reduce((a, q) => a + q.v, 0)));
  return <div data-scale={name}>{rows.map((r) => <div key={r.name} style={{ paddingBottom: 9 }}>
    <p style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-end", gap: 10, fontSize: 13, lineHeight: 1.35, paddingBottom: 3 }}><span>{r.name}</span><span style={{ whiteSpace: "nowrap" }}><Fig s={r.say} /></span></p>
    <div className={`track${of ? " whole" : ""}`} data-filled={filled ? 1 : undefined}><Bar v={r.v} top={top} c={r.color} h={16} />{r.more?.map((q) => <Bar key={q.v} v={q.v} top={top} c={q.color} h={16} end />)}</div>
  </div>)}</div>;
}
export type Belief = { claim: string; for: string[]; against: string[]; due: string; soon?: boolean; on?: string; draw: { title: string; of?: number; rows: Bars } };
/** The beliefs as one ruled table: the belief and its date, for, against, and the one measure it turns on. */
export function Beliefs({ of }: { of: Belief[] }) {
  const list = (name: string, s: string[]): ReactNode => <div><p className="only">{name}</p><ul>{s.map((q) => <li key={q}><T s={q} /></li>)}</ul></div>;
  return (
    <div>
      <div className="belief heads" aria-hidden="true" data-heads="1"><span>The belief, and when its answer is due</span><span>What the record shows for it</span><span>What it shows against it</span><span>What it turns on</span></div>
      {of.map((b, i) => (
        <section key={b.claim} className="belief" aria-label={b.claim}>
          <div><h2 className="subhead" style={{ fontSize: 22 }}><span className="n">{i + 1}</span>{b.claim}</h2><p className="when" data-soon={b.soon ? 1 : undefined}>Due <T s={b.due} /></p>{b.on ? <p className="on"><b>Who depends on it.</b> <T s={b.on} /></p> : null}</div>
          {list("What the record shows for it", b.for)}
          {list("What it shows against it", b.against)}
          <figure><figcaption className="note" style={{ paddingBottom: 7 }}>{b.draw.title}</figcaption><Measure {...b.draw} name={`belief ${i + 1}`} />
          </figure>
        </section>))}
    </div>
  );
}

export type Due = { lead?: boolean; from: string; to: string; when: string; text: string; kind: string };
const OPENS: [string, string] = ["var(--ink)", "A plant opens, or returns"], DECIDES: [string, string] = ["open", "A company decides, or a court hears"];
const WHAT: Record<string, [string, string]> = { plant: OPENS, world: OPENS, decision: DECIDES, court: DECIDES };
/** The calendar of answers: the question at the left, its months at the right. 2027 and the years after it are two panels, each
 * with its own scale and its own head. On a phone the months stand under the question, with the same heads once above. */
export function Calendar({ of, open }: { of: Due[]; open?: boolean }) {
  const A = 66, B0 = 70, day = (s: string) => Date.parse(`${s}T00:00:00Z`) / 864e5, a = day("2027-01-01"), b = day("2028-01-01"), z = day("2032-01-01");
  const X = (s: string, last = false) => { const d = day(s) + (last ? 1 : 0); return d <= b ? (A * (d - a)) / (b - a) : B0 + ((100 - B0) * (d - b)) / (z - b); };
  const quarters: [string, number][] = [["January", 0], ["April", X("2027-04-01")], ["July", X("2027-07-01")], ["October", X("2027-10-01")]], years: [number, number][] = [2028, 2029, 2030, 2031].map((y) => [y, y === 2028 ? B0 : X(`${y}-01-01`)]);
  const lines = [...quarters.slice(1), ...years.slice(1)].map((q) => q[1]);
  return (
    <div className="cal">
      {open ? null : <p className="key">{[OPENS, DECIDES].map(([c, name]) => <span key={name}><span className="swatch" style={c === "open" ? { background: "#fff", border: "1.5px solid var(--ink)" } : { background: c }} />{name}</span>)}</p>}
      <div className="cal-row cal-heads" aria-hidden="true"><span /><div>
        <b style={{ left: 0 }}>2027</b><b className="wide-only" style={{ left: `${B0}%` }}>2028 to 2031</b>
        {quarters.map(([m, x]) => <span key={m} style={{ left: `${x}%` }}>{m.slice(0, 3)}<span className="wide-only">{m.slice(3)}</span></span>)}{years.map(([y, x]) => <span key={y} style={{ left: `${x}%` }}><span className="wide-only">{y}</span><span className="narrow-only">’{String(y).slice(2)}</span></span>)}
        <i style={{ left: 0, width: `${A}%` }} /><i style={{ left: `${B0}%`, right: 0 }} /></div></div>
      {of.map((q, i) => { const x1 = X(q.from), x2 = X(q.to, true), one = q.from === q.to, wide = one ? 0.3 : Math.max(1.2, x2 - x1), left = one ? x1 : Math.max(0, x2 - wide); return (
        <div key={q.text} className="cal-row" data-lead={q.lead ? 1 : undefined}>
          <p><b>{q.when}</b><span><T s={q.text} /><span className="sr">, {WHAT[q.kind][1].toLowerCase()}</span></span></p>
          <div>{lines.map((x) => <u key={x} style={{ left: `${x}%` }} />)}<div className="cal-bar" style={{ left: `${left}%`, width: `${wide}%`, ...(open ? (i ? { background: "#fff", boxShadow: "inset 0 0 0 1.5px var(--ink)" } : { background: "var(--cardinal)" }) : q.lead ? { background: "var(--cardinal)" } : WHAT[q.kind][0] === "open" ? { background: "#fff", boxShadow: "inset 0 0 0 1.5px var(--ink)" } : { background: WHAT[q.kind][0] }) }} /></div>
        </div>); })}
    </div>
  );
}
