// Energy Research Warehouse (ERW) site, chain 1002 (session 44101): the first four pages of the AI power thesis, each one composed argument:
// the niche, the wait, who can still sell, and who pays when the grid is late. The words and the figures are
// data/thesis/on-site-power-for-ai-datacenters.pages.json; the shared chart parts are Parts.tsx, and the drawings made for one page only
// (the nine dates, the study's line, the sellers, the delivery years, the nine deals, the three lanes) stand here with their looks in a.css.
import type { CSSProperties } from "react";
import type A from "@/data/thesis/on-site-power-for-ai-datacenters.pages.json";
import { Plate } from "@/components/news/News";
import { Band, Opening, Story, Wide } from "../Pages";
import { T } from "../Rows";
import { at, n, Ranges, span, Src, Stacks, Swatch } from "./Parts";
import "./a.css";

type P = { w: typeof A };
const pc = (v: number) => `${Math.round(v * 1e4) / 1e4}%`;
/** a page's headline, as the first page's index prints it */
const headOf = (w: typeof A, k: string) => (w as unknown as Record<string, { head: string }>)[k].head;

/* ---- the niche */
/** the first page's drawing, for that page and for the front page of Thesis Builder */
export function Waits({ w, base }: P & { base?: string }) {
  return <Ranges id="one" names={268} room={92} h={base ? 20 : 30} axis={{ lo: 0, hi: 84, ticks: [0, 1, 2, 3, 4, 5, 6, 7].map((y) => ({ v: 12 * y, say: 12 * y })) }}
  rows={(w.niche.one.rows as [string, number, number, string, string][]).map(([name, lo, hi, c, note]) => ({ name, note: <T s={note} base={base} />, lead: c === "red", lanes: c === "ink" ? [{ lo, hi: lo, c: "dot", say: `${lo}, the median` }, { lo: hi, hi, c: "dot", say: `${hi}, the average` }] : [{ lo, hi, c, say: `${span(lo, hi)} months` }] }))} />;
}
/** A contract's years, a cell each: gray until the payments have returned the cost, red after it. */
function TenYears({ of }: { of: P["w"]["niche"]["years"] }) {
  const at = pc((100 * of.paid) / of.of);
  return (
    <div className="a-years" data-scale="years">
      <p className="a-years-say" style={{ left: at }}>{of.say}</p>
      <div className="a-years-bar"><i className="rng-part" data-c="grey" data-bar={of.paid} style={{ width: at }} /><i className="rng-part" data-c="red" data-bar={Math.round((of.of - of.paid) * 10) / 10} style={{ width: pc(100 - (100 * of.paid) / of.of) }} />{Array.from({ length: of.of - 1 }, (_, i) => <u key={i} style={{ left: pc((100 * (i + 1)) / of.of) }} />)}</div>
      <p className="a-years-of fig" aria-hidden="true">{Array.from({ length: of.of }, (_, i) => <span key={i}>{i + 1}</span>)}</p>
    </div>
  );
}
export function Niche({ w }: P) {
  const q = w.niche;
  return (
    <>
      <header className="splash-head"><h1 className="splash" tabIndex={-1}>{q.head}</h1></header>
      <div className="cols c-48 hero first-drawn">
        <div>{q.deck.map((d) => <p key={d} className="deck"><T s={d} /></p>)}<p className="body drafted a-draft"><b>{q.draft[0]}</b> {q.draft[1]}</p></div>
        <div className="a-two">
          <Plate id="years" head title={q.years.title} unit={q.years.unit} colors={q.years} source={<Src s={q.years.source} />}><TenYears of={q.years} /></Plate>
          <Plate id="one" title={q.one.title} unit={q.one.unit} colors={q.one} source={<Src s={q.one.source} />}>
            <Waits w={w} />
          </Plate>
        </div>
        <div className="sides a-sides">{q.sides.map(([k, t]) => <div key={k}><h2 className="kicker">{k}</h2><p><T s={t} /></p></div>)}</div>
      </div>
      <Band><Wide head={q.why.head} text={q.why.text} />
        <Plate id="dates" title={q.why.title} unit={q.why.unit} colors={q.why}>
          <ol className="a-dates">{q.why.dates.map((d) => <li key={d.day} data-done={d.done ? 1 : 0}><b>{d.day}</b><span><T s={d.say} /></span></li>)}</ol>
        </Plate></Band>
      <Band><nav aria-label={q.insideHead}><h2 className="kicker">{q.insideHead}</h2><div className="cols c-444 ruled a-routes">{(q.routes as unknown as [string, string[]][]).map(([who, to]) => <p key={who}><b>{who}</b>{to.map((k) => <a key={k} href={`#${k}`}>{q.inside.find((i) => i[0] === k)?.[1]}</a>)}</p>)}</div><ul className="inside by-two">{q.inside.map(([k, name]) => <li key={k}><a href={`#${k}`}><span className="to">{name}</span><span className="t">{headOf(w, k)}</span></a></li>)}</ul></nav></Band>
      <Band><h2 className="kicker">Words used here</h2><dl className="gloss">{q.words.map(([k, v]) => <div key={k}><dt>{k}.</dt> <dd><T s={v} /></dd></div>)}</dl></Band>
    </>
  );
}

/* ---- the wait: what is lost in red and what only starts later in ink, two lanes a row */
type Lost = [string, number, number, string, string];
/** the lines of one name become the lanes of one row */
const lanesOf = (of: Lost[]) => of.reduce<{ name: string; of: Lost[] }[]>((all, r) => { const last = all[all.length - 1]; if (last?.name === r[0]) last.of.push(r); else all.push({ name: r[0], of: [r] }); return all; }, []);
export function Wait({ w }: P) {
  const q = w.wait, groups = (q.groups as unknown as [string, Lost[]][]).map(([say, of]) => ({ say, rows: lanesOf(of) }));
  const starts = groups.map((_, i) => groups.slice(0, i).reduce((a, g) => a + g.rows.length, 0));
  return (
    <>
      <Opening head={q.head} deck={q.deck} />
      <Plate id="wait" head title={q.title} unit={q.unit} colors={q} source={<Src s={q.source} />}>
        <Ranges id="wait" names={500} room={92} h={26} axis={{ lo: 0, hi: 36, ticks: at([0, 6, 12, 18, 24, 30, 36]) }} groups={groups.map((g, i) => ({ at: starts[i], say: g.say }))}
          rows={groups.flatMap((g) => g.rows).map((r) => ({ name: r.name, note: r.of.map(([, lo, , c, t]) => <span key={`${c}${lo}`} className="a-why"><Swatch c={c} /><span><T s={t} /></span></span>), lanes: r.of.map(([, lo, hi, c]) => ({ lo, hi, c, say: span(lo, hi) })) }))} />
      </Plate>
      <Band><div className="cols c-66 ruled">{q.text.map(([head, text]) => <Story key={head} small head={head} text={text} />)}</div></Band>
      <Band><Wide head={q.grid.head} text={q.grid.text} />
        <Plate id="study" title={q.grid.title} unit={q.grid.unit} colors={q.grid} source={<Src s={q.grid.source} />}><Study of={q.grid.rows as [string, number, string, string][]} /></Plate></Band>
    </>
  );
}
/** One line of months from today: what is set for the study stands over it, what was measured before stands under it. */
function Study({ of }: { of: [string, number, string, string][] }) {
  const hi = 33, x = (v: number) => pc((100 * v) / hi);
  return (
    <div className="a-line">
      <div className="a-line-at" aria-hidden="true">{[0, 6, 12, 18, 24, 30].map((v) => <span key={v} style={{ left: x(v) }}>{v}</span>)}</div>
      <ul>{of.map(([name, v, c, t], i) => <li key={name} data-c={c} data-back={of[i + 1] && of[i + 1][2] === c && of[i - 1]?.[2] !== c ? 1 : undefined} style={{ "--x": x(v), "--back": pc(100 - (100 * v) / hi) } as CSSProperties}><i aria-hidden="true" /><p><span className="fig">{n(v)}</span><b>{name}</b><span className="note"><T s={t} /></span></p></li>)}</ul>
    </div>
  );
}

/* ---- who can still sell */
export function Sellers({ w }: P) {
  const q = w.sellers, s = q.slots, d = q.deals, z = q.size, load = z.rows[0] as [string, number, string];
  return (
    <>
      <Opening head={q.head} deck={q.deck} />
      <Plate id="sellers" head title={q.title} unit={q.unit} colors={q} source={<Src s={q.source} />}><Sold of={q.rows} /></Plate>
      <Band><div className="cols c-444 ruled">{q.text.map(([head, text]) => <Story key={head} small head={head} text={text} />)}</div></Band>
      <Band><div className="cols c-57"><Story head={s.head} text={s.text} />
        <Plate id="slots" title={s.title} unit={s.unit} source={<Src s={s.source} />}><Slots of={s.rows as [string, number, number | null, string, string][]} /></Plate></div></Band>
      <Band><Wide head={d.head} text={d.text[0]} />
        <Plate id="deals" title={d.title} unit={d.unit} source={<Src s={d.source} />}><Deals cols={d.cols} of={d.rows as [string, number, number, number, string][]} /></Plate></Band>
      <Band><Wide head={q.bought.head} text={q.bought.text} /></Band>
      <Band><div className="cols c-57"><Story head={z.head} text={z.text} />
        <Plate id="size" title={z.title} unit={z.unit} source={<Src s={z.source} />}>
          <Stacks id="size" top={850} names={196} room={64} h={34} mark={{ v: load[1], say: <>{load[0]} <span className="fig a-load">{n(load[1])}</span></> }} rows={(z.rows.slice(1) as [string, number, string][]).map(([name, v, c]) => ({ name, say: n(v), parts: [{ v, c }] }))} />
        </Plate></div></Band>
    </>
  );
}
/** What each seller has is the thin line; what is promised, and what is left, is the bar over it. One has promised more than it has. */
function Sold({ of }: { of: P["w"]["sellers"]["rows"] }) {
  const top = Math.max(...of.map((r) => Math.max(r.has, r.sold + r.left)));
  return (
    <div className="a-sold" data-scale="sellers">{of.map((r) => (
      <div key={r.who} className="a-sold-row" data-lead={r.c === "red-line" ? 1 : undefined}>
        <p className="a-sold-who"><b>{r.who}</b><span className="note">{r.when}</span></p>
        <div className="a-sold-in rng">
          <div className="a-sold-bar"><i className="rng-part" data-c="ink" data-bar={r.sold} style={{ width: pc((100 * r.sold) / top) }}><span className="fig">{n(r.sold)}</span></i>
            {r.left ? <><i className="rng-part" data-c={r.c} data-bar={r.left} style={{ width: pc((100 * r.left) / top) }} /><span className="fig a-sold-left">{n(r.left)}</span></> : null}</div>
          <div className="a-sold-has"><i data-bar={r.has} style={{ width: pc((100 * r.has) / top) }} /><span>has <span className="fig">{n(r.has)}</span></span></div>
        </div>
        <p className="a-sold-say"><T s={r.say} /></p>
      </div>))}
    </div>
  );
}
/** A delivery year is a whole cell; a maker that names no last year keeps an open outline to the edge. */
const FROM = 2029, YEARS = [0, 1, 2, 3, 4].map((v) => FROM + v);
function Slots({ of }: { of: [string, number, number | null, string, string][] }) {
  return (
    <div className="a-slots rng" data-scale="slots">
      <div className="a-slots-row a-slots-heads" aria-hidden="true"><span /><div className="a-slots-in">{YEARS.map((y) => <span key={y} className="fig">{y}</span>)}</div></div>
      {of.map(([name, lo, hi, c, t]) => { const end = hi ?? lo, rest = YEARS[YEARS.length - 1] - end; return (
        <div key={name} className="a-slots-row">
          <p className="rng-name"><b>{name}</b><span className="note"><T s={t} /></span></p>
          <div className="a-slots-in">{YEARS.map((y) => <u key={y} />)}<div className="a-slots-bar">
            <i className="rng-part" data-c={c} data-bar={end - lo + 1} style={{ marginLeft: pc((100 * (lo - FROM)) / YEARS.length), width: pc((100 * (end - lo + 1)) / YEARS.length) }} />
            {hi === null ? <i className="rng-part" data-c={c === "red" ? "red-line" : "line"} data-open="1" data-bar={rest} style={{ width: pc((100 * rest) / YEARS.length) }} /> : null}</div></div>
        </div>); })}
    </div>
  );
}
/** Months from the deal, all of them plans: a ring for one month, an outlined bar from the first month to the last. */
const MONTHS = [0, 12, 24, 36, 48], TOP = 54;
function Deals({ cols, of }: { cols: string[]; of: [string, number, number, number, string][] }) {
  return (
    <div className="a-deals rng" data-scale="deals">
      <div className="a-deal a-deal-heads" aria-hidden="true"><span>{cols[0]}</span><span>{cols[1]}</span><span className="a-deal-ticks">{MONTHS.map((v) => <span key={v} className="fig" style={{ left: pc((100 * v) / TOP) }}>{v}</span>)}</span><span>{cols[4]}</span></div>
      {of.map(([name, mw, lo, hi, t], i) => (
        <div key={name} className="a-deal">{i % 3 ? null : <p className="a-deal-ticks near" aria-hidden="true">{MONTHS.map((v) => <span key={v} className="fig" style={{ left: pc((100 * v) / TOP) }}>{v}</span>)}</p>}
          <b className="a-deal-name">{name}</b>
          <p className="a-deal-mw"><span className="fig">{n(mw)}</span><span className="a-only"> {cols[1]}</span></p>
          <div className="a-deal-bar">{MONTHS.map((v) => <u key={v} style={{ left: pc((100 * v) / TOP) }} />)}{hi > lo ? <i className="rng-bar" data-c="line" data-bar={hi - lo} style={{ left: pc((100 * lo) / TOP), width: pc((100 * (hi - lo)) / TOP) }} /> : <i className="rng-pt" data-c="ring" style={{ left: pc((100 * lo) / TOP) }} />}<span className="fig" style={{ left: `calc(${pc((100 * hi) / TOP)} + 11px)` }}>{span(lo, hi)}</span></div>
          <p className="a-deal-what"><T s={t} /></p>
        </div>))}
    </div>
  );
}

/* ---- who pays when the grid is late */
const LANES = ["tenant", "landlord", "open"];
export function Late({ w }: P) {
  const q = w.late, z = q.loss, owed = z.rows as [string, number, number, string][];
  return (
    <>
      <Opening head={q.head} deck={q.deck} />
      <Plate id="lanes" head title={q.title} unit={q.unit} source={<Src s={q.source} />}>
        <table className="a-lanes"><caption className="sr">{q.title}</caption>
          <thead><tr><th scope="col">{q.cols[0]}</th>{q.legend.map(([c, say]) => <th key={c} scope="col" className="a-lane"><Swatch c={c} />{say}</th>)}<th scope="col">{q.cols[1]}</th><th scope="col">{q.cols[2]}</th></tr></thead>
          <tbody>{q.rows.map(([name, who, what, may]) => { const [a, b] = name.split("; "); return (
            <tr key={name} data-pair={name.startsWith("SB Energy") ? 1 : undefined}>
              <th scope="row">{a}{b ? <span className="note">{b}</span> : null}</th>
              {q.legend.map(([c, say], i) => <td key={c} className="a-lane" data-on={LANES[i] === who ? 1 : undefined}>{LANES[i] === who ? <><Swatch c={c} /><span className="a-lane-say">{say}</span></> : null}</td>)}
              <td data-h={q.cols[1]}><span><T s={what} /></span></td><td data-h={q.cols[2]}><span><T s={may} /></span></td>
            </tr>); })}</tbody></table>
      </Plate>
      <p className="says-it a-ended"><T s={q.ended} /></p>
      <Band><div className="cols c-66 ruled">{q.text.map(([head, text]) => <Story key={head} small head={head} text={text} />)}</div></Band>
      <Band><div className="cols c-75 a-loss">
        <Plate id="loss" title={z.title} unit={z.unit} source={<Src s={z.source} />}>
          <Stacks id="loss" top={90} names={190} room={76} h={56} rows={owed.map(([name, lo, hi, c]) => ({ name, note: (z.legend.find((l) => l[0] === c)?.[1] ?? "").replace(name, "").replace(/^, /, "") || undefined, say: span(lo, hi), parts: hi > lo ? [{ v: lo, c }, { v: hi - lo, c: "line" }] : [{ v: hi, c }] }))} />
        </Plate>
        <Story head={z.head} text={z.text} /></div></Band>
    </>
  );
}
