// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): two pages of the AI power thesis, what a backer has to believe and what
// nobody has told yet. The words and the figures are data/thesis/on-site-power-for-ai-datacenters.pages.json.
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Plate } from "@/components/news/News";
import { Band, Opening, Wide } from "../Pages";
import { T } from "../Rows";
import { month, Ranges, Src, Stacks } from "./Parts";

type P = { w: typeof A };
export function Believe({ w }: P) {
  const b = w.believe;
  return (
    <>
      <Opening head={b.head} deck={b.deck} />
      {["P", "Y"].map((k, c) => (
        <section key={k} className={c ? "band" : undefined}>
          <h2 className="head" style={{ marginBottom: 16 }}>{b.chains[c]}</h2>
          <div className="belief five heads" aria-hidden="true">{b.cols.map((q) => <span key={q}>{q}</span>)}</div>
          {b.rows.filter((q) => q[0].startsWith(k)).map((q, i) => (
            <section key={q[0]} className="belief five" data-key={b.keys.includes(q[0]) ? 1 : undefined} aria-label={q[1]}>
              <div><h3 className="subhead" style={{ fontSize: 22 }}><span className="n">{i + 1}</span>{q[1]}</h3></div>
              {q.slice(2).map((s, j) => <div key={j}><p className="only">{b.cols[j + 1]}</p><p className="cell"><T s={s} /></p></div>)}
            </section>))}
        </section>))}
      <Band><div className="cols c-57"><h2 className="head">{b.ask.head}</h2><ol className="asks">{b.ask.of.map((q) => <li key={q}>{q}</li>)}</ol></div></Band>
    </>
  );
}

const YEARS = [["2027-01", "January 2027", "2027"], ["2027-04", "April", ""], ["2027-07", "July", "July"], ["2027-10", "October", ""], ["2028-01", "January 2028", "2028"], ["2028-04", "April", ""]];
export function Unknown({ w }: P) {
  const u = w.unknown, g = u.gave;
  return (
    <>
      <Opening head={u.head} deck={u.deck} />
      <Plate id="calendar" head title={u.title} unit={u.unit}>
        <Ranges id="due" names={470} room={20} axis={{ lo: month("2026-12-24"), hi: month("2028-05"), ticks: YEARS.map(([v, say, sm]) => ({ v: month(v), say, sm })) }}
          rows={u.of.map((q, i) => ({ lead: i === LEAD(u.of), name: q.when, note: <T s={q.text} />, lanes: [{ lo: month(q.from), hi: q.from === q.to ? month(q.from) : month(q.to, true), c: q.from === q.to ? (i === LEAD(u.of) ? "red-ring" : "ring") : "line" }] }))} />
      </Plate>
      <Band><div className="cols c-57"><div><h2 className="head">{g.head}</h2><ul className="plain" style={{ marginTop: 14 }}>{g.none.map((q) => <li key={q}><T s={q} /></li>)}</ul></div>
        <Plate id="gave" title={g.title} source={<Src s={g.source} />}><Stacks id="gave" top={15} names={262} room={78} rows={g.rows.map(([name, v]) => ({ name, say: `${v} of 15`, parts: [{ v: Number(v), c: "ink" }, { v: 15 - Number(v), c: "line" }] }))} /></Plate></div></Band>
      <Band><Wide head={u.shut.head} text={u.shut.text} /></Band>
    </>
  );
}
/** the answer the headline is about: the Texas study */
const LEAD = (of: { from: string }[]) => of.findIndex((q) => q.from === "2027-10-08");
