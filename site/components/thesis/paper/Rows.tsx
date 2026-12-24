// Energy Research Warehouse (ERW) site, chain 1002 (session 44000): the parts of a composed report page that are ruled rows of words and
// bars, drawn on the server as plain HTML: the marks, the sold bars, the fees, an income statement, the financings, who owns
// what, the agreements, a company's profile, a belief, the calendar. A bar's length is its value on one scale a drawing.
import { Fragment, type CSSProperties, type ReactNode } from "react";
import { inline, type Inline } from "@/lib/thesis/reportmd";

/** The report's marks on a composed page: [S18] a raised link to its line, [a] a dagger (worked out from cited figures). */
export function Marked({ x }: { x: Inline[] }) {
  return x.map((p, i) => {
    if (p.t === "bold") return <strong key={i} style={{ fontWeight: 600 }}>{p.s}</strong>;
    if (p.t === "sections") return <Fragment key={i}>{p.s.split(/(\d+)/).map((q, j) => (j % 2 ? <a key={j} href={`#section-${q}`}>{q}</a> : q))}</Fragment>;
    if (p.t !== "mark") return <Fragment key={i}>{p.s}</Fragment>;
    return (
      <span key={i} className="mark" data-marks="1">
        {p.ids.map((id, j) => <Fragment key={id}>{j ? " " : ""}{/^[ST]\d+$/.test(id) ? <a href={`#${id}`} data-src={id} aria-label={`Source ${id}`}>{id}</a> : <span data-src="a">†</span>}</Fragment>)}
      </span>
    );
  });
}
export const T = ({ s }: { s: string }) => <Marked x={inline(s)} />;

const bar = (w: number, color: string, more: CSSProperties = {}): CSSProperties => ({ width: `${Math.max(0.3, w)}%`, background: color, height: 13, ...more });
export const COLOR: Record<string, string> = { cardinal: "var(--cardinal)", teal: "var(--teal)", ink: "var(--ink)", plum: "var(--plum)", poppy: "var(--poppy)", quiet: "var(--quiet)", open: "#FFFFFF" };
const openBar: CSSProperties = { outline: "1.5px solid var(--ink)", outlineOffset: -1.5 };

/** How much is sold: the whole is the plant, the filled part what a contract holds. */
export function Sold({ rows }: { rows: { name: string; sold: number; of: number; says: string }[] }) {
  return (
    <div>{rows.map((r) => (
      <div key={r.name} style={{ paddingBottom: 12 }}>
        <p style={{ display: "flex", justifyContent: "space-between", gap: 12, fontSize: 14, marginBottom: 4 }}><span style={{ fontWeight: 600 }}>{r.name}</span><span className="fig" style={{ fontSize: 13 }}><T s={r.says} /></span></p>
        <div style={{ background: "var(--fog)", outline: "1px solid var(--hair)", outlineOffset: -1 }}><div style={bar((100 * r.sold) / r.of, "var(--ink)")} /></div>
      </div>
    ))}</div>
  );
}

/** What a plant is paid, on one scale from zero: the length is the fee, a range ends in an open part. */
export function Fees({ rows, top }: { rows: { name: string; lo: number; hi: number; says: string }[]; top: number }) {
  return (
    <div>{rows.map((r) => (
      <div key={r.name} className="rule-hair cols c-48" style={{ padding: "11px 0 12px", rowGap: 6, alignItems: "center" }}>
        <p style={{ fontSize: 15, lineHeight: 1.3 }}>{r.name}</p>
        <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
          <div style={{ flex: "1 1 0", display: "flex" }}>
            <div style={bar((100 * r.lo) / top, r.lo > 10 ? "var(--cardinal)" : "var(--ink)", { height: 22 })} />
            {r.hi > r.lo ? <div style={bar((100 * (r.hi - r.lo)) / top, "#FFFFFF", { height: 22, border: `1.5px solid ${r.lo > 10 ? "var(--cardinal)" : "var(--ink)"}`, borderLeft: 0 })} /> : null}
            <span className="fig" style={{ paddingLeft: 9, whiteSpace: "nowrap", fontSize: 14 }}><T s={r.says} /></span>
          </div>
        </div>
      </div>
    ))}</div>
  );
}

/** An income statement whose rows are drawn: what comes in, what each line takes, what is left. */
export function Income({ rows }: { rows: { name: string; v: number; say: string }[] }) {
  const all = rows[0].v;
  let at = all;
  return (
    <div>{rows.map((r, i) => {
      const first = i === 0, last = i === rows.length - 1;
      const from = first || last ? 0 : at - r.v;
      if (!first && !last) at -= r.v;
      return (
        <div key={r.name} className={first || last ? "rule-ink" : "rule-hair"} style={{ display: "grid", gridTemplateColumns: "minmax(0, 5fr) 44px minmax(0, 6fr)", gap: 14, padding: "7px 0", alignItems: "center", fontSize: 14, lineHeight: 1.3 }}>
          <span style={{ fontWeight: first || last ? 600 : 400 }}>{r.name.replace(/, after USD 16 million of other income/, "")}</span>
          <span className="fig" style={{ textAlign: "right" }}>{r.say}</span>
          <span style={{ paddingLeft: `${(100 * from) / all}%` }}><span style={{ display: "block", height: 15, width: `${Math.max(0.6, (100 * r.v) / (all - from))}%`, background: last ? "var(--cardinal)" : first ? "var(--ink)" : "var(--quiet)" }} /></span>
        </div>
      );
    })}</div>
  );
}

/** One bar cut in parts, each named under itself. */
export function Split({ parts }: { parts: { name: string; value: number; says: string }[] }) {
  const all = parts.reduce((a, p) => a + p.value, 0), look: CSSProperties[] = [{ background: "var(--ink)" }, { background: "var(--plum)" }, { background: "#FFFFFF", border: "1.5px solid var(--plum)", borderLeft: 0 }];
  return (
    <div style={{ display: "flex" }}>{parts.map((p, i) => (
      <div key={p.name} style={{ width: `${(100 * p.value) / all}%`, minWidth: 0 }}>
        <div style={{ height: 64, ...look[i] }} />
        <p style={{ fontSize: 14, lineHeight: 1.3, paddingTop: 8, paddingRight: 10 }}><span style={{ fontWeight: 600, display: "block" }}>{p.name}</span><span className="fig" style={{ fontSize: 13 }}><T s={p.says} /></span></p>
      </div>
    ))}</div>
  );
}

type Deal = { n: number; kind: string; who: string; amount: string; v: number; date: string; source: string };
/** The financings by what they were for: a bar a deal, the sum of its kind at the head. */
export function Deals({ groups, deals }: { groups: { name: string; rows: number[]; sum: string; color: string }[]; deals: Deal[] }) {
  const top = Math.max(...deals.map((d) => d.v));
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 30 }}>{groups.map((g) => (
      <section key={g.name} aria-label={g.name}>
        <p style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", gap: 16, borderBottom: "1px solid var(--ink)", paddingBottom: 5 }}>
          <span className="smallhead serif">{g.name}</span>{g.sum ? <span className="fig" style={{ fontSize: 20, whiteSpace: "nowrap" }}>{g.sum}<span className="mark"><span data-src="a">†</span></span></span> : null}
        </p>
        {g.rows.map((n) => deals.find((d) => d.n === n)!).sort((a, b) => b.v - a.v).map((d) => (
          <div key={d.n} className="deal">
            <p><span style={{ fontWeight: 600 }}>{d.who}</span></p>
            <p className="what">{d.kind}</p>
            <div className="bar"><div style={{ ...bar((100 * d.v) / top, COLOR[g.color], { height: 14, flexShrink: 0 }), ...(g.color === "open" ? openBar : {}) }} /></div>
            <p className="sum"><T s={`${d.amount} ${d.source}`} /></p>
            <p className="when">{d.date}</p>
          </div>
        ))}
      </section>
    ))}</div>
  );
}

const KIND: Record<string, CSSProperties> = {
  company: { background: "var(--ink)", color: "#FFFFFF" }, fund: { background: "var(--cardinal)", color: "#FFFFFF" }, state: { background: "var(--teal)", color: "#FFFFFF" },
  buyer: { background: "#DAD4C6", color: "var(--ink)" }, open: { background: "#FFFFFF", color: "var(--ink)", boxSizing: "border-box", border: "1px solid var(--quiet)" },
};
type Plant = { name: string; status: string; marks: string; parts: (string | number)[][] };
/** Who owns what: a strip a plant, cut at each owner's share. A name that does not fit its part stands under the strip. */
export function Owners({ plants, kinds }: { plants: Plant[]; kinds: string[][] }) {
  return (
    <div>
      <p style={{ display: "flex", flexWrap: "wrap", gap: "4px 22px", fontSize: 13, paddingBottom: 12 }}>{kinds.map(([k, name]) => <span key={k} style={{ display: "inline-flex", alignItems: "center", gap: 7 }}><span style={{ ...KIND[k], width: 14, height: 14, display: "inline-block" }} />{name}</span>)}</p>
      {plants.map((p) => { const over = p.parts.filter((q) => Number(q[1]) < 13); return (
        <div key={p.name} className="own">
          <p><span style={{ fontWeight: 600 }}>{p.name}</span><span className="mark"><T s={p.marks} /></span><span className="note" style={{ display: "block" }}>{p.status}</span></p>
          <div>
            <div style={{ display: "flex", gap: 1.5 }}>{p.parts.map((q) => <div key={String(q[0])} style={{ ...KIND[String(q[2])], width: `${q[1]}%`, height: 34, minWidth: 2, padding: Number(q[1]) < 13 ? 0 : "0 8px", display: "flex", alignItems: "center", overflow: "hidden", fontSize: 13, lineHeight: 1.1 }} title={`${q[0]}: ${q[3]}`}>{Number(q[1]) < 13 ? null : <span className="own-in"><span>{q[0]}</span> <span className="fig" style={{ whiteSpace: "nowrap" }}>{String(q[3]).length < 12 ? q[3] : ""}</span></span>}</div>)}</div>
            <p className="note own-more">{p.parts.filter((q) => over.includes(q) || String(q[3]).length >= 12).map((q) => `${q[0]} ${q[3]}`).join("; ")}</p>
            <p className="note own-all">{p.parts.map((q) => `${q[0]} ${q[3]}`).join("; ")}</p>
          </div>
        </div>); })}
    </div>
  );
}

/** The agreements: a row a contract, its volume as a bar in the seller's color. */
export function Sales({ rows, colors }: { rows: { date: string; seller: string; buyer: string; v: number; say: string; source: string }[]; colors: (seller: string) => string }) {
  const top = Math.max(...rows.map((r) => r.v));
  return (
    <div className="sales">{[...rows].sort((a, b) => b.v - a.v).map((r) => (
      <div key={r.date + r.buyer} className="sale">
        <p><span style={{ fontWeight: 600 }}>{r.buyer}</span> <span style={{ color: "var(--grey)" }}>from {r.seller}</span></p>
        <div style={{ display: "flex", alignItems: "center" }}><div style={bar((100 * r.v) / top, colors(r.seller), { height: 14 })} /></div>
        <p className="fig" style={{ fontSize: 13 }}><T s={`${/^\d/.test(r.say) || r.say.startsWith("up") || r.say.startsWith("about") ? r.say.split(/[,:]/)[0] : r.say} ${r.source}`} /></p>
        <p className="note">{r.date.replace(/ 2026$/, "")}</p>
      </div>
    ))}</div>
  );
}

export type Company = { name: string; kind: string; line: string; runs?: number; builds?: number; says: string; fields: string[][];
  problem?: string; solution?: string; founders?: string; raised?: string; people?: string; founded?: string; place?: string };
/** One company as a ruled profile. A young company brings its problem, solution, founders, raised, people, founded and
 * place; a plant's owner what it runs and builds. A field the report does not hold is not drawn. */
export function Profile({ c, top }: { c: Company; top: number }) {
  const facts: [string, string | undefined][] = [["Founders", c.founders], ["Raised", c.raised], ["People", c.people], ["Founded", c.founded], ["Place", c.place], ...c.fields.map((f): [string, string] => [f[0], f[1]])];
  return (
    <article className="co">
      <div>
        <h3 className="subhead">{c.name}</h3>
        <p className="note" style={{ marginTop: 3 }}>{c.kind}</p>
      </div>
      <div>
        <p style={{ fontSize: 16, lineHeight: 1.5 }}><T s={c.line} /></p>
        {c.problem ? <p style={{ marginTop: 8 }}><b style={{ fontWeight: 600 }}>Problem.</b> <T s={c.problem} /></p> : null}
        {c.solution ? <p style={{ marginTop: 8 }}><b style={{ fontWeight: 600 }}>Solution.</b> <T s={c.solution} /></p> : null}
        <dl>{facts.filter((f): f is [string, string] => Boolean(f[1])).map(([k, v]) => <div key={k}><dt>{k}</dt><dd><T s={v} /></dd></div>)}</dl>
      </div>
      <div>
        {c.runs || c.builds ? <div style={{ display: "flex", height: 26 }} aria-hidden="true">
          {c.runs ? <div style={{ width: `${(100 * c.runs) / top}%`, background: "var(--ink)" }} /> : null}
          {c.builds ? <div style={{ width: `${(100 * c.builds) / top}%`, border: "1.5px solid var(--ink)", borderLeft: c.runs ? 0 : undefined }} /> : null}
        </div> : null}
        <p className="note" style={{ marginTop: c.runs || c.builds ? 6 : 0, color: "var(--ink)" }}><T s={c.says} /></p>
      </div>
    </article>
  );
}

export type Belief = { claim: string; for: string[]; against: string[]; due: string; draw: { title: string; of?: number; rows: { name: string; v: number; say: string; color: string }[] } };
/** The one measure a belief turns on: two or three bars on one scale, or a part of a whole. */
function Measure({ d }: { d: Belief["draw"] }) {
  const top = d.of ?? Math.max(...d.rows.map((r) => r.v));
  return (
    <figure style={{ margin: "18px 0 0" }}>
      <figcaption style={{ fontSize: 13, color: "var(--grey)", paddingBottom: 8 }}>{d.title}</figcaption>
      {d.rows.map((r) => <div key={r.name} style={{ paddingBottom: 9 }}>
        <p style={{ display: "flex", justifyContent: "space-between", gap: 10, fontSize: 13, lineHeight: 1.35, paddingBottom: 3 }}><span>{r.name}</span><span className="fig" style={{ whiteSpace: "nowrap" }}>{r.say}</span></p>
        <div style={d.of ? { background: "var(--fog)", outline: "1px solid var(--hair)", outlineOffset: -1 } : undefined}><div style={bar((100 * r.v) / top, COLOR[r.color], { height: 18 })} /></div>
      </div>)}
    </figure>
  );
}
export function BeliefView({ b, n }: { b: Belief; n: number }) {
  const side = (name: string, of: string[]): ReactNode => (
    <div><p style={{ fontWeight: 600, fontSize: 14, borderBottom: "1px solid var(--ink)", paddingBottom: 4 }}>{name}</p>
      {of.map((s) => <p key={s} style={{ fontSize: 15, lineHeight: 1.5, padding: "9px 0", borderBottom: "1px solid var(--hair)" }}><T s={s} /></p>)}</div>
  );
  return (
    <section className="belief" aria-label={b.claim}>
      <div><h2 className="subhead" style={{ fontSize: 26 }}><span style={{ color: "var(--cardinal)", fontWeight: 400, marginRight: 10 }}>{n}</span>{b.claim}</h2><p style={{ fontSize: 14, marginTop: 14 }}><span style={{ color: "var(--cardinal)", fontWeight: 600 }}>The answer is due:</span> <T s={b.due} /></p><Measure d={b.draw} /></div>
      {side("What the record shows for it", b.for)}
      {side("What it shows against it", b.against)}
    </section>
  );
}

export type Due = { from: string; to: string; when: string; text: string; kind: string };
/** The calendar of answers: 2027 takes most of the width, since most of the dates fall in it; the years after share the rest. */
export function Calendar({ of }: { of: Due[] }) {
  const cut = 66, day = (s: string) => Date.parse(`${s}T00:00:00Z`) / 864e5, a = day("2027-01-01"), b = day("2028-01-01"), z = day("2031-06-30");
  const X = (s: string) => { const d = day(s); return d <= b ? (cut * (d - a)) / (b - a) : cut + ((100 - cut) * (d - b)) / (z - b); };
  const ticks: [string, string][] = [["2027-01-01", "Jan 2027"], ["2027-04-01", "Apr"], ["2027-07-01", "Jul"], ["2027-10-01", "Oct"], ["2028-01-01", "2028"], ["2029-01-01", "2029"], ["2030-01-01", "2030"], ["2031-01-01", "2031"]];
  const color: Record<string, string> = { plant: "var(--ink)", world: "var(--teal)", court: "var(--cardinal)", decision: "var(--plum)" };
  const names: [string, string][] = [["plant", "A US plant"], ["decision", "A decision to build"], ["court", "A court"], ["world", "The world outside"]];
  return (
    <div className="cal">
      <p style={{ display: "flex", flexWrap: "wrap", gap: "4px 22px", fontSize: 13, paddingBottom: 14 }}>{names.map(([k, n]) => <span key={k} style={{ display: "inline-flex", alignItems: "center", gap: 7 }}><span style={{ background: color[k], width: 14, height: 14, display: "inline-block" }} />{n}</span>)}</p>
      <div className="cal-axis" aria-hidden="true">{ticks.map(([d, t]) => <span key={d} style={{ left: `${X(d)}%` }}>{t}</span>)}</div>
      {of.map((q) => { const x1 = X(q.from), x2 = X(q.to), w = Math.max(1.1, x2 - x1), right = x1 + w > 52; return (
        <div key={q.text} className="cal-row">
          {ticks.map(([d]) => <i key={d} style={{ left: `${X(d)}%` }} />)}
          <div className="cal-bar" style={{ left: `${x1}%`, width: `${w}%`, background: color[q.kind] }} />
          <p style={right ? { right: `${100 - x1 + 1}%`, textAlign: "right" } : { left: `${x1 + w + 1}%` }}><b style={{ fontWeight: 600 }}>{q.when}.</b> <T s={q.text} /></p>
        </div>); })}
    </div>
  );
}
