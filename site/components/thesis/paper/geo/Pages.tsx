// Energy Research Warehouse (ERW) site, chain 1002 (session 44013): the pages of the geothermal thesis, each one composed argument. The
// words are data/thesis/next-generation-geothermal.pages.json; the figures come from the thesis's own data files; the
// profiles, the beliefs and the references are the thesis's own text (lib/thesis/reportmd.ts, readThesis).
import { Fragment, type ReactNode } from "react";
import { Key, Plate } from "@/components/news/News";
import { plain, type Card, type Held, type ReportText } from "@/lib/thesis/reportmd";
import data from "@/data/thesis/next-generation-geothermal.data.json";
import type words from "@/data/thesis/next-generation-geothermal.pages.json";
import { Band, Opening, Story, Wide } from "../Pages";
import { Bar, Calendar, curly, Measure, Split, T } from "../Rows";
import { Fold } from "../Fold";
import { TermsOf, type TermsWords } from "./Terms";
import { Beside, Contracts, Cover, Dates, Days, Flows, Grid, Heats, Kilowatt, Lengths, Money, OneKw, OneOf, Prices, Queue, Rounds, Shares, Spans, Stack, Tally, Values, Wells, type Well } from "./Drawings";

export type G = typeof words;
export type Thesis = ReportText & { cards: Card[]; beliefs: Held[] };
type P = { r: Thesis; w: G };
const NB = String.fromCharCode(160);
const Src = ({ s }: { s: string }) => <T keep s={s} />;
const sum = (v: number[]) => Math.round(v.reduce((a, b) => a + b, 0) * 10) / 10;
export const slug = (n: string) => `co-${n.toLowerCase().replace(/[^a-z0-9]+/g, "-")}`;
const board = (what: string) => { const q = data.niche_scoreboard.find((x) => x.what.startsWith(what)); if (!q) throw new Error(`the scoreboard has no ${what}`); return Number(q.value); };
export const cap = (s: string) => s[0].toUpperCase() + s.slice(1);
const degrees = (x: string) => x.replace(/ (\d+) C\b/g, " $1°C").replace(/(\d) °C/g, "$1°C").replace(/(\d+)°C/g, `$1${String.fromCharCode(0x2060)}°C`).replace(/\bmetre/g, "meter").replace(/\bre-entry/g, `re-${String.fromCharCode(0x2060)}entry`).replace(/ for wells above 210\D*C\b/, "");
/** the thesis marks its own sums with a dagger in the line; the pages set it as every other mark */
const dagger = (x: string) => x.replace(/† ?\[(?=[ST]\d)/g, " [a, ").replace(/†/g, " [a]");
const Co = ({ n }: { n: string }) => <a href={`#${slug(n)}`}>{n}</a>;
/** a page's headline, as the first page's index prints it */
const headOf = (w: G, k: string) => (w as unknown as Record<string, { head: string }>)[k].head;

/** the three shares of the niche that are one company, for the first page and for the tool's own front page */
export function OneCompany({ w, slim }: { w: G; slim?: boolean }) {
  const n = w.niche, inYear = data.capital_category.filter((q) => q.in_niche_total === "yes"), held = data.contracts_buyers.filter((q) => q.in_niche_sum === "yes"), fervo = (q: { who?: string; seller?: string }) => (q.who ?? q.seller ?? "").startsWith("Fervo");
  const nums = [[board("private money of the core"), board("of the core's money")], [sum(inYear.map((q) => q.usd_million)), sum(inYear.filter(fervo).map((q) => q.usd_million))], [sum(held.map((q) => Number(q.mw))), sum(held.filter(fervo).map((q) => Number(q.mw)))]];
  return <OneOf slim={slim} name={n.one.name} rest={n.one.rest} rows={n.one.rows.map(([title, unit], i) => ({ i, title, unit, all: nums[i][0], one: nums[i][1], ...(i === 2 ? { runs: board("in operation"), says: n.one.runs } : {}) })).filter((q) => !slim || q.i > 0).sort((a, b) => (slim ? 0 : (b.i === 2 ? 1 : 0) - (a.i === 2 ? 1 : 0)))} />;
}
/** For the landing page: the expected cost beside the federal estimate of 2023, and the fourteen young companies with the three that name a customer. */
/** the companies at or before a Series A, and how many of them name a customer or a partner */
export const early = (w: G): [number, number] => [data.firstcheck_table.length, Object.keys(w.first.named).length];
export const costPair = (): [number, number] => [data.cost_kw[0].usd_per_kw, data.cost_kw[4].usd_per_kw];
export function Niche({ w }: P) {
  const n = w.niche;
  return (
    <>
      <header className="splash-head"><h1 className="splash" tabIndex={-1}>{n.head}</h1></header>
      <div className="cols c-48 hero first-drawn"><div>{n.deck.map((d) => <p key={d} className="deck"><T s={d} /></p>)}<p className="body drafted">{n.draft}</p><div className="sides">{n.sides.map(([k, t]) => <div key={k}><h2 className="kicker">{k}</h2><p>{t}</p></div>)}</div></div>
        <Plate id="one" head title={n.one.title} unit={n.one.unit} colors={n.one} source={<Src s={n.one.source} />}><OneCompany w={w} /></Plate></div>
      <Band><Wide head={n.why.head} text={n.why.text} /><Plate id="dates" title={n.why.title} unit={n.why.unit} colors={n.why}><Dates of={n.why.dates.map((d) => ({ ...d, say: <T s={d.say} /> }))} /></Plate></Band>
      <Band><nav aria-label={n.insideHead}><h2 className="kicker">{n.insideHead}</h2><ul className="inside by-two">{n.inside.map(([k, name]) => <li key={k}><a href={`#${k}`}><span className="to">{name}</span><span className="t">{headOf(w, k)}</span></a></li>)}</ul></nav></Band>
      <Band><h2 className="kicker">Words used here</h2><dl className="gloss">{n.words.map(([k, v]) => <div key={k}><dt>{k}.</dt> <dd><T s={v} /></dd></div>)}</dl></Band>
    </>
  );
}

/** a page that opens on its drawing: the headline over the whole width, and what it says under the drawing */
const Front = ({ head }: { head: string }) => <header className="splash-head"><h1 className="splash" tabIndex={-1}>{head}</h1></header>;
const After = ({ deck }: { deck: string }) => <p className="deck after"><T s={deck} /></p>;
const one = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
export function Map({ w }: P) {
  const m = w.map, places = data.segments_year, y = m.years;
  const of = (s: string, scope: string) => data.map_segments.filter((q) => q.segment.startsWith(s) && q.scope === scope), list = (a: ReturnType<typeof of>) => a.map((q) => <span key={q.company} className="nm"><Co n={q.company} />{q.segment.includes(": ") && !q.segment.endsWith("not stated") ? <span className="note"> {q.segment.split(": ")[1]}</span> : null}</span>);
  return (
    <>
      <Opening head={m.head} deck={m.deck} />
      <Plate id="shares-of" head title={m.bar.title} unit={m.bar.unit} colors={m.bar} source={<Src s={m.source} />}><Split name="chain" parts={m.bar.parts.map(([name, keys, color]) => { const v = sum(places.filter((s) => keys.split("|").some((k) => s.segment.startsWith(k))).map((q) => q.usd_all_years)); return { name, value: v, says: `${one(v)}, ${one((100 * v) / sum(places.map((q) => q.usd_all_years)))}%`, color }; })} /></Plate>
      <Plate id="map" title={m.title} unit={m.unit} colors={m}>
        <div className="chain"><div className="chain-row chain-heads" aria-hidden="true">{m.cols.map((c) => <span key={c}>{c}</span>)}</div>
          {places.map(({ segment: s, usd_all_years: v }) => { const core = of(s, "core"), edge = of(s, "edge"); return (
            <div key={s} className="chain-row"><div><h3>{s}</h3></div>
              <p className="core" data-none={core.length ? undefined : 1}>{core.length ? <span className="only">In the core: </span> : null}{list(core)}</p><p className="edge" data-none={edge.length ? undefined : 1}>{edge.length ? <span className="only">At the edge: </span> : null}{list(edge)}</p>
              <p className="chain-sum">{v ? <><span className="only">{m.cols[3]}: </span><span className="fig">{one(v)}</span></> : <span className="note">{m.none}</span>}</p></div>); })}
        </div>
      </Plate>
      <Band><Wide head={y.head} text={y.text} /><Plate id="grid" title={y.title} unit={y.unit} colors={y} source={<Src s={m.source} />}><Grid total={sum(data.companies_table.map((q) => Number(q.first_tier_usd_million) || 0))} hot={["2024", "2025", "2026"]} cols={y.cols} all={y.all} none={y.none} undated={y.undated} rows={places.map((q) => ({ name: q.segment, all: q.usd_all_years, v: [q.usd_to_2020, q.usd_2021, q.usd_2022, q.usd_2023, q.usd_2024, q.usd_2025, q.usd_2026, Number(q.usd_undated)] }))} /></Plate></Band>
    </>
  );
}

export function TheWells({ w }: P) {
  const x = w.wells, l = x.ladder, F = (s: string) => { const m = /(\d+) F/.exec(s); return m ? Number(m[1]) : 0; }, basis: Record<string, string> = { vertical: "down", "true vertical": "down", measured: "of hole", "as deep as": "at most" };
  const of: Well[] = data.wells_ladder.filter((q) => Number(q.depth_feet) > 0).map((q, i) => ({ who: q.company_or_site.replace(/ (Energy|Geosystems)$/, "").replace(/,.*$/, ""), what: l.names[i], ft: Number(q.depth_feet), basis: basis[q.kind_of_depth] ?? "", temp: F(q.temperature) ? `${/target/.test(q.temperature) ? "750°F target" : `${F(q.temperature)}°F`}` : /FORGE/.test(q.company_or_site) ? `${x.forge}°F` : "rock temperature not given", hot: F(q.temperature) || (/FORGE/.test(q.company_or_site) ? x.forge : 0), days: q.days_to_depth ? `in ${q.days_to_depth} days` : "", now: q.what_it_is, plan: /target/.test(q.temperature) }));
  return (
    <>
      <Front head={x.head} />
      <Plate id="flows" head title={x.title} unit={x.unit} colors={x} source={<Src s={x.source} />}><Flows of={x.flows} line={x.lines[0] as [number, string]} words={x} /></Plate>
      <p className="says-it">{x.contract}</p>
      <Contract x={x} full />
      <p className="body under-it"><T s={x.deck} /></p>
      <div className="cols ruled c-444 facts3">{x.facts.map(([k, v, t]) => <div key={k}><h2 className="smallhead">{k}</h2><p className="big fig">{v}</p><p className="note"><T s={t} /></p></div>)}</div>
      <Band><Wide head={x.two.head} text={x.two.text} /><Ledger cap={x.two.head} cols={x.two.cols} say={[1, 2]} rows={x.two.rows.map((q) => q.map((c, i) => (i ? <T key={i} s={c} /> : c)))} /></Band>
      <Band><Wide head={l.head} text={l.text} /><Plate id="dug" title={x.dug.title} unit={x.dug.unit} source={<Src s={x.dug.source} />}><Days of={x.dug.rows.map(([name, v, say]) => ({ name: String(name), v: Number(v), say: String(say) }))} /></Plate><Plate id="wells" title={l.title} unit={l.unit} colors={l} source={<Src s={l.source} />}><Wells of={of} words={l} /></Plate></Band>
    </>
  );
}

export function Trends({ w }: P) {
  const t = w.trends, q = t.queue, held = data.contracts_buyers.filter((c) => c.in_niche_sum === "yes");
  return (
    <>
      <Front head={t.head} />
      <Plate id="lengths" head title={t.title} unit={t.unit} colors={t} source={<Src s={t.source} />}><Lengths years={data.additions_annual.filter((y) => Number(y.year) <= 2025).map((y) => ({ year: Number(y.year), v: y.added_nameplate_mw, units: y.units }))} contracts={held.map((c, i) => ({ name: t.contracts[i], v: Number(c.mw), run: 0 })).sort((a, b) => b.v - a.v).map((c, i) => ({ ...c, run: i ? 0 : board("in operation") }))} words={t} /></Plate>
      <After deck={t.deck} />
      <Band><div className="cols c-48"><Story head={q.head} text={q.text} /><Plate id="queue" title={q.title} unit={q.unit} colors={q} source={<Src s={q.source} />}><Queue of={data.queue_entered.map((e) => ({ name: String(e.entered), all: e.mw_requested, run: e.mw_operating, open: e.mw_still_open, gone: e.mw_withdrawn, n: e.requests }))} fleet={sum(data.fleet_operators.map((f) => f.net_summer_mw))} words={q} /></Plate></div></Band>
    </>
  );
}

export function Cost({ w }: P) {
  const c = w.cost;
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="kw" head title={c.title} unit={c.unit} colors={c} source={<Src s={c.source} />}><Kilowatt of={c.rows.map(([group, rows]) => ({ group: group as string, of: (rows as [number, string, string, string][]).map(([i, name, note, kind]) => ({ name, note, kind: kind as "reported", v: i > 100 ? i : data.cost_kw[i].usd_per_kw })) }))} /></Plate>
      <Band><div className="cols ruled c-444">{c.said.map(([h, t]) => <Story key={h} head={h} text={[t]} />)}</div></Band>
    </>
  );
}

/** what a kilowatt gives back: six cases against the cost of the money, the year behind them, and the federal loan's cover */
export function Return({ w }: P) {
  const x = w.return, y = x.year, k = x.loan, irr = (c: string, years: number, cost: number) => { const q = data.unit_model.find((r) => r.case.startsWith(c) && r.years === years && r.cost_usd_per_kw === cost); if (!q) throw new Error(`no return for ${c}`); return q.internal_rate_of_return_percent; };
  return (
    <>
      <Opening head={x.head} deck={x.deck} />
      <Plate id="returns" head title={x.title} unit={x.unit} colors={x} source={<Src s={x.source} />}><Spans lo={-5} hi={17} ticks={[-4, 0, 4, 8, 12, 16]} unit="%" ends={["15 years", "30 years"]} marks={[{ v: data.unit_cover[1].rate_percent, say: x.mark }]} of={x.rows.map(([c, name, note], i) => ({ name, note, part: x.parts[i], lanes: [{ name: x.lanes[0], c: "red", a: irr(c, 15, 7000), b: irr(c, 30, 7000) }, { name: x.lanes[1], c: "ink", a: irr(c, 15, 5500), b: irr(c, 30, 5500) }] }))} /></Plate>
      <Band><Wide head={x.terms.head} text={x.terms.text} /><TermsOf words={x.terms.words as TermsWords} loan={data.unit_cover[1].rate_percent} /></Band>
      <Band><Wide head={y.head} text={y.text} /><Plate id="back" title={y.title} unit={y.unit} colors={y} source={<Src s={y.source} />}><OneKw sale={y.sums[0]} run={y.sums[1]} credit={y.sums[2]} cases={[]} words={y} /></Plate></Band>
      <Band><Wide head={k.head} text={k.text} /><Plate id="cover" title={k.title} unit={k.unit} colors={k} source={<Src s={k.source} />}><Spans lo={0.6} hi={1.6} ticks={[0.8, 1.2, 1.6]} unit="" ends={k.ends as [string, string]} marks={k.marks.map(([v, say]) => ({ v: Number(v), say: String(say) }))} of={data.unit_cover.map((q, i) => ({ name: k.rows[i][0], note: k.rows[i][1], lanes: [{ name: k.rows[i][0], c: i ? "ink" : "red", a: q.cover_in_year_1, b: q.cover_in_year_15_if_revenue_falls_2_percent_a_year }] }))} /></Plate></Band>
      <Band><h2 className="head" style={{ marginBottom: 14 }}>{x.none.head}</h2><ul className="plain two-up">{x.none.of.map((q) => <li key={q}><T s={q} /></li>)}</ul></Band>
    </>
  );
}

/** what else the money buys: the listed incumbent, a plant that already runs, a private round */
export function Compare({ w }: P) {
  const x = w.compare, line = (k: string) => { const q = data.ormat_fervo.find((r) => r.line === k)!; return { a: Number(q.fervo_energy), b: Number(q.ormat_technologies) }; }, y = x.sales, v = x.ways, worth = data.fervo_value[data.fervo_value.length - 1].value_usd_million, price = Math.round((1000 * (worth - y.net[0] + y.net[1] + y.net[2])) / y.net[3]);
  return (
    <>
      <Front head={x.head} />
      <Plate id="beside" head title={x.title} unit={x.unit} colors={x} source={<Src s={x.source} />}><Beside one="Fervo" other="Ormat" of={x.rows.map(([k, name, unit, a, b]) => ({ name, unit, ...line(k), say: [a, b] as [string, string] }))} /></Plate>
      <After deck={x.deck} />
      <Band><Wide head={y.head} text={y.text} /><Plate id="sales" title={y.title} unit={y.unit} colors={y} source={<Src s={y.source} />}><Kilowatt of={[{ group: y.groups[0], of: data.plant_sales.map((q, i) => ({ name: y.names[i][0], note: y.names[i][1], kind: (q.status === "closed" ? "sold" : "old") as "sold", v: q.usd_per_kw })) }, { group: y.groups[2], of: [{ name: y.names[7][0], note: y.names[7][1], kind: "target" as const, first: price, v: price + data.cost_kw[1].usd_per_kw }, { name: y.names[8][0], note: y.names[8][1], kind: "target" as const, first: price, v: price + data.cost_kw[0].usd_per_kw }] }, { group: y.groups[1], of: [{ name: y.names[5][0], note: y.names[5][1], kind: "reported" as const, v: data.cost_kw[0].usd_per_kw }, { name: y.names[6][0], note: y.names[6][1], kind: "target" as const, v: data.cost_kw[1].usd_per_kw }] }]} /></Plate></Band>
      <Band><h2 className="head" style={{ marginBottom: 18 }}>{v.head}</h2><Ledger cap={v.head} cols={v.cols} say={[1, 2, 3]} rows={v.rows.map((r) => r.map((q, i) => (i ? <T key={i} s={q} /> : q)))} /></Band>
    </>
  );
}

export function Capital({ w }: P) {
  const c = w.capital, k = c.stack, g = c.gap, gap = (x: string) => data.fervo_gap.find((q) => q.line.startsWith(x))!.usd_million, by = yearsMoney(), loan = data.capital_category.find((q) => q.category.startsWith("federal"))!.usd_million, layers = k.layers as Record<string, string>;
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="money" head title={c.title} unit={c.unit} colors={c} source={<Src s={c.source} />}><Money parts={by.map((v, i) => ({ name: c.parts[i][0], c: c.parts[i][1], v }))} loan={{ v: loan }} words={c} /></Plate>
      <div className="cols c-66 under">{c.out.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
      <Band><Wide head={g.head} text={g.text} /><Plate id="gap" title={g.title} unit={g.unit} colors={g} source={<Src s={g.source} />}><Cover cost={gap("the same with 66 MW")} cash={gap("cash")} loan={gap("federal loan")} words={g} /></Plate></Band>
      <Band><Wide head={k.head} text={k.text} /><Plate id="stack" title={k.title} unit={k.unit} colors={k} source={<Src s={k.source} />}><Stack also={k.also} of={Object.keys(layers).map((l) => ({ layer: layers[l], c: "ink", parts: data.fervo_stack.map((q, i) => ({ ...q, name: k.names[i] })).filter((q) => q.layer === l && q.name !== "XRC").map((q) => ({ name: q.name, v: q.usd_million, lead: q.name === "Listing", firm: !/^conditional|no agreement/.test(q.where_it_stands) })) }))} /></Plate></Band>
      <Band><div className="cols c-57"><Story head={c.rounds.head} text={c.rounds.text} /><Plate id="rounds" title={c.rounds.title} unit={c.rounds.unit} colors={c.rounds} source={<Src s={c.rounds.source} />}><Rounds of={data.rounds_year.filter((q) => Number(q.year) >= 2021).map((q) => ({ year: Number(q.year), one: q.of_which_fervo_usd_million, rest: q.without_fervo_usd_million, n: q.rounds_and_offerings_counted }))} words={{ one: c.rounds.one, rest: c.rounds.all }} /></Plate></div></Band>
    </>
  );
}

/** the one listing: what a share cost, what the whole company came to, and every other way out */
export function Exit({ w }: P) {
  const e = w.exit, v = e.value, price = data.fervo_shareprice, one1 = (s: string) => price.find((q) => q.series_or_price.startsWith(s))!, x = e.exits;
  const sales = [...["Series A", "Series B", "Series C-1", "Series D-1", "Series D-3", "Series E-1"].map((s) => { const q = price.find((r) => r.series_or_price === s)!; return { name: s, when: /^not/.test(q.when) ? "" : q.when, v: q.price_on_listed_share_basis_usd, kind: "private" as const }; }),
    ...([["offering price", "Listing", "14 May 2026"], ["lowest close", "Lowest close", "5 November 2026"], ["close", "Close", "23 December 2026"]] as const).map(([s, name, when]) => ({ name, when, v: (s === "close" ? price.find((q) => q.series_or_price === s)! : one1(s)).price_on_listed_share_basis_usd, kind: "listed" as const }))];
  return (
    <>
      <Opening head={e.head} deck={e.deck} />
      <Plate id="shares" head title={e.title} unit={e.unit} colors={e} source={<Src s={e.source} />}><Shares of={sales} word={e.last} /></Plate>
      <div className="cols c-66 under">{e.text.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
      <Band><Wide head={v.head} text={v.text} /><Plate id="value" title={v.title} unit={v.unit} colors={v} source={<Src s={v.source} />}><Values of={data.fervo_value.map((q, i) => ({ name: v.rows[i], when: v.when[i], v: q.value_usd_million, listed: i > 2 }))} /></Plate></Band>
      <Band><h2 className="head" style={{ marginBottom: 18 }}>{x.head}</h2><Ledger cap={x.title} cols={x.cols} rows={x.rows.map((r) => r.map((q, i) => (i ? <T key={i} s={q} /> : q)))} /></Band>
    </>
  );
}
/** a table of short words: on a phone each row is a small block with its heads in front of the cells */
function Ledger({ cap: name, cols, rows, num = [], say = [], group, ids }: { ids?: string[]; cap: string; cols: string[]; rows: ReactNode[][]; num?: number[]; say?: number[]; group?: { col: number; of: string[]; part?: { at: number; say: string } } }) {
  return <table className="ledger"><caption className="sr">{name}</caption><thead><tr>{cols.map((c, i) => <th key={c} scope="col" data-in={group?.col === i ? 1 : undefined} data-num={num.includes(i) ? 1 : undefined}>{c}</th>)}</tr></thead><tbody>{rows.map((r, k) => <Fragment key={k}>{group?.part?.at === k ? <tr className="grp part" aria-hidden="true"><th colSpan={cols.length}>{group.part.say}</th></tr> : null}{group && (group.of[k] !== group.of[k - 1] || group.part?.at === k) ? <tr className="grp" aria-hidden="true"><th colSpan={cols.length}>{group.of[k]}</th></tr> : null}<tr id={ids?.[k]} tabIndex={ids ? -1 : undefined}>{r.map((q, i) => (i ? <td key={i} data-in={group?.col === i ? 1 : undefined} data-h={cols[i]} data-num={num.includes(i) ? 1 : undefined} data-say={say.includes(i) ? 1 : undefined} data-none={q === "" ? 1 : undefined}>{q}</td> : <th key={i} scope="row">{q}</th>))}</tr></Fragment>)}</tbody></table>;
}

/** the twelve months' money in four parts: Fervo's listing, its project loan, Zanskar's, the private rounds */
export function yearsMoney() {
  const of = (k: string, w: (q: (typeof data.capital_category)[number]) => boolean = () => true) => sum(data.capital_category.filter((q) => q.in_niche_total === "yes" && q.category === k && w(q)).map((q) => q.usd_million)), fervo = (q: { who: string }) => q.who.startsWith("Fervo");
  return [of("listed shares"), of("project debt", fervo), of("project debt", (q) => !fervo(q)), of("private rounds and offerings")];
}
export const nabors = () => data.investors_multi.find((q) => q.investor === "Nabors Industries")!.which_companies.split("; ");
export const costs = () => data.cost_kw.map((q) => q.usd_per_kw);
export const coreOf = () => [...new Set(data.map_segments.map((q) => q.segment))].map((g) => ({ place: g, of: data.map_segments.filter((q) => q.segment === g && q.scope === "core").map((q) => q.company) })).filter((q) => q.of.length);
const Tag = ({ n, c }: { n: string; c?: string }) => <a className="tag" data-c={c} href={`#${slug(n)}`}>{n}</a>;
export function Investors({ w }: P) {
  const v = w.investors, kinds = v.kinds as Record<string, string>, rows = data.investors_multi.filter((q) => q.two_or_more_in_the_first_tier === "yes").map((q) => ({ name: q.investor, kind: kinds[q.investor], pub: /^(US Department|ARPA)/.test(q.investor), pages: q.which_rounds, of: q.which_companies.split("; ") })).sort((a, b) => b.of.length - a.of.length || Number(/^(Nabors|Grantham)/.test(b.name)) - Number(/^(Nabors|Grantham)/.test(a.name)) || Number(b.name[0] === "N") - Number(a.name[0] === "N"));
  const List = ({ pub }: { pub: boolean }) => <div className="named">{rows.filter((q) => q.pub === pub).map((q, i) => <div key={q.name} data-lead={!pub && i < 2 ? 1 : undefined}><p><b>{q.name}</b>{q.kind ? <span className="note">{q.kind}</span> : null}</p><p className="fig">{q.of.length}</p><p className="tags">{q.of.map((n) => <Tag key={n} n={n} c={/round page/.test((q.pages.split(`${n} `)[1] ?? "").split(")")[0]) ? (!pub && i < 2 ? "red" : "ink") : "open"} />)}</p></div>)}</div>;
  return (
    <>
      <Opening head={v.head} deck={v.deck} />
      <Plate id="matrix" head title={v.title} unit={v.unit} colors={v} source={<Src s={v.source} />}><List pub={false} /><h3 className="smallhead" style={{ margin: "30px 0 4px" }}>{v.publicHead}</h3><Key of={v.publicLegend} /><List pub /></Plate>
      <Band><div className="cols ruled c-444">{v.text.map(([h, t]) => <Story key={h} head={h} text={t} />)}</div><p className="note" style={{ marginTop: 18 }}>{v.floor}</p></Band>
    </>
  );
}

/** the first check: who is that early, how hot the rock is against what their tools are rated for, whom they could sell to, and how many wells there are */
export function First({ w }: P) {
  const f = w.first, g = f.wells, h = f.heat, u = f.buys, bare = (x: string) => x.replace(/^(none named|not on a page open to us)$/, "").replace(/; none named$/, "").replace(/^reported: /, "Reported: "), named = f.named as Record<string, string>, whom = (n: string, x: string): ReactNode => { const k = named[n], i = k ? x.indexOf(k) : -1; return !x ? "" : i < 0 ? <T s={x} /> : <>{x.slice(0, i)}<b className="lit">{k}</b>{x.slice(i + k.length)}</>; };
  const stage = (n: string) => data.companies_table.find((q) => q.company === n)!.stage.split(/[,;(]/)[0].trim(), top = Math.max(...data.firstcheck_table.map((q) => q.private_money_with_the_reported_tier_usd_million));
  const money = (q: (typeof data.firstcheck_table)[number]): ReactNode => { const own = q.private_money_usd_million, all = q.private_money_with_the_reported_tier_usd_million; return all ? <span className="mbar"><i data-open={own ? undefined : 1} style={{ width: `${(62 * all) / top}%` }} /><b className="fig">{one(all)}</b></span> : ""; };
  const when = (q: (typeof data.firstcheck_table)[number]) => (/^none/.test(q.last_round_sum) ? "" : dated(String(q.last_round_date)).replace(/ /g, NB)), rows = [...data.firstcheck_table].sort((a, b) => Number(b.company in named) - Number(a.company in named) || b.private_money_with_the_reported_tier_usd_million - a.private_money_with_the_reported_tier_usd_million);
  const heat = (kind: string, names: string[][]) => data.tools_wells.filter((q) => q.kind === kind).map((q, i) => ({ who: names[i][0], what: names[i][1], say: names[i][2], open: names[i][3] === "open", lo: q.temperature_low_c, hi: q.temperature_high_c, c: (kind === "well" && q.company_or_site === "Fervo Energy" ? "red" : "ink") as "red" | "ink" }));
  return (
    <>
      <Opening head={f.head} deck={f.deck} />
      <Plate id="sixteen" title={f.strip.title}><p className="fourteen of-sixteen" role="img" aria-label={`${early(w)[0]} companies, ${early(w)[1]} of them in red`}>{Array.from({ length: early(w)[0] }, (_, i) => <i key={i} data-on={i < early(w)[1] ? 1 : undefined} />)}</p><div className="under-sixteen" style={{ gridTemplateColumns: `${early(w)[1]}fr ${early(w)[0] - early(w)[1]}fr` }}><p>{f.strip.names}</p><p><T s={f.strip.rest} /></p></div></Plate>
      <Plate id="first" head title={f.title} unit={f.unit} colors={f} source={<Src s={f.source} />}><Ledger cap={f.title} cols={f.cols} say={[2, 3, 4]} group={{ col: 9, of: rows.map((q) => f.groups[q.company in named ? 0 : 1]) }} rows={rows.map((q) => [<><Co n={q.company} />{okay(stage(q.company)) && !/open to us/.test(stage(q.company)) ? <span className="note stage">{STAGE[stage(q.company)] ?? cap(stage(q.company))}</span> : null}</>, money(q), cap(degrees(bare(q.what_it_sells)).replace(/^reported: /i, "")), whom(q.company, cap(bare(q.to_whom) || " ").trim()), when(q)])} /></Plate>
      <Band><Wide head={h.head} text={h.text} /><Plate id="heat" title={h.title} unit={h.unit} colors={h} source={<Src s={h.source} />}><Heats lo={150} hi={820} ticks={[200, 400, 600, 800]} guide={{ v: 210, say: h.guide }} groups={[{ name: h.groups[0], of: heat("well", h.rock) }, { name: h.groups[1], of: heat("tool", h.tools) }]} /></Plate></Band>
      <Band><Wide head={u.head} text={u.text} /><Ledger cap={u.head} cols={u.cols} say={[2, 3]} rows={data.supplier_kinds.map((q, i) => [u.rows[i][0], q.companies_of_the_thesis.split("; ").map((n, k) => <Fragment key={n}>{k ? ", " : ""}<Co n={n.replace("'s own platform", "")} /></Fragment>), <T key="now" s={u.rows[i][1]} />, <T key="next" s={u.rows[i][2]} />])} /></Band>
      <Band><div className="cols c-57"><Story head={g.head} text={g.text} /><Plate id="tally" title={g.title} unit={g.unit} colors={g} source={<Src s={g.source} />}><Tally of={g.rows.map(([name, low, high], i) => ({ name: String(name), low: Number(low), high: Number(high), done: !i }))} /></Plate></div></Band>
    </>
  );
}

/** the thesis's own table gives a stage in a filing's words; these are the same facts in a reader's */
const STAGE: Record<string, string> = { raise: "Money raised, kind not given", "investment of 2022": "One investment, 2022", "federal selection only": "Chosen for a federal award", "Form D offerings": "Round, stage not given" };
const field = (c: Card, k: string) => c.fields.find((f) => f.k === k || (k === "Status" && f.k.startsWith("Status")))?.x;
const raised = (n: string) => data.companies_table.find((q) => q.company === n)!.first_tier_usd_million;
const card = (n: string) => data.startups_card.find((q) => q.company === n)!;
const NOT = /^not (given|on|stated|settled|named)/i, okay = (x?: string) => (x && !NOT.test(x) ? x : undefined);
const DAY = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], dated = (s?: string) => { const [y, m, d] = (s ?? "").split("-"); return m ? `${d ? `${Number(d)}${NB}` : ""}${DAY[Number(m) - 1]} ${y}` : y; };
function Profile({ c, fix = {} }: { c: Card; fix?: { Product?: string; Founders?: string; Now?: string } }) {
  const q = card(c.name), t = data.companies_table.find((x) => x.company === c.name)!, now = okay(field(c, "Status")), when = c.fields.find((f) => f.k.startsWith("Status, "))?.k.slice(8), rows: [string, string | undefined][] = [["Problem", okay(q.problem) && !/states no problem|safe, scalable and/.test(q.problem) ? `${cap(q.problem.replace(/^the (investor's )?page states the problem only by implication: /i, ""))} [${q.problem_source}]` : undefined], ["Product", fix.Product ?? okay(field(c, "Product"))], ["Founders", fix.Founders ?? okay(field(c, "Founders"))?.replace(/; a later post on the company's site is titled on his stepping down as chief executive/, ", and has since stepped down, by the title of a later post on the company's site").replace(/ \(the pages read[^)]*\)/, "")], ["Raised", okay(field(c, "Money"))?.replace(" in the first tier", "").replace(/ \(page \d+\)/, "").replace(/^no round with a sum in USD/i, "No sum published")], ["Latest", fix.Now ?? now]];
  const total = okay(field(c, "Total it states"));
  return (
    <article className="co-card" id={slug(c.name)} tabIndex={-1}>
      <p className="co-place">{q.segment}{q.scope === "edge" ? ", at the edge" : ""}</p><h3>{c.name}</h3>{t.first_tier_usd_million ? <p className="co-sum" aria-hidden="true">USD {one(t.first_tier_usd_million)} million of private money</p> : null}
      <dl data-more="1">{rows.map(([k, x]) => (x ? <div key={k}><dt>{k}{k === "Latest" && when ? <span className="note">{dated(when)}</span> : null}</dt><dd><T s={cap(dagger(degrees(x)))} /></dd></div> : null))}</dl>
      <dl className="facts" data-more="1">{([["Founded", okay(t.founded)], ["Place", okay(t.place)], ["People", okay(field(c, "People"))?.replace(/[;,] no later count found/, "")], ["Says it has raised", total]] as const).map(([k, x]) => (x ? <div key={k} data-k={k.split(" ")[0]}><dt>{k}</dt><dd><T s={dagger(x.replace(/\.$/, ""))} /></dd></div> : null))}</dl>{field(c, "Sources") ? <p className="note co-src" data-more="1"><span>Sources</span><span><T s={field(c, "Sources")!} /></span></p> : null}
    </article>
  );
}
export function Startups({ r, w }: P) {
  const s = w.startups, first = (x: string) => (x === "Houston" ? 2 : x === "Texas" ? 1 : x === "not given" ? -1 : 0), spot = (q: (typeof data.origins_place)[number]) => (q.place === "Houston, Texas" ? "Houston" : q.place_group), groups = [...new Set(data.origins_place.map(spot))].map((g) => ({ g, of: data.origins_place.filter((q) => spot(q) === g) })).sort((a, b) => first(b.g) - first(a.g) || b.of.length - a.of.length || a.g.localeCompare(b.g)), big = groups.filter((q) => q.of.length > 1 && !(q.g in s.groups)), late = groups.filter((q) => !big.includes(q)), ordered = [...big, ...late].sort((a, b) => first(b.g) - first(a.g));
  const full = r.cards.filter((c) => !c.edge), core = full.filter((c) => card(c.name).scope === "core"), short = r.cards.filter((c) => c.edge);
  const Row = ({ g, of }: { g: string; of: typeof data.origins_place }) => <div className="where" data-lead={g === "Houston" ? 1 : undefined}><p><b>{(s.groups as Record<string, string>)[g] ?? g}</b></p><p className="fig">{of.length}</p><div>{[...of].sort((a, b) => a.scope.localeCompare(b.scope)).map((q) => <Tag key={q.company} n={q.company} c={q.scope === "core" ? (g === "Houston" ? "red" : "ink") : undefined} />)}</div></div>;
  const published = data.companies_table.filter((q) => Number(q.first_tier_usd_million) > 0).length;
  const last = (q: (typeof data.companies_table)[number]) => (s.last as Record<string, string>)[q.company] ?? (/^none/.test(q.last_round_sum) ? "" : cap([/^no sum/.test(q.last_round_sum) ? "" : q.last_round_sum, okay(q.last_round_lead) ? `led by ${q.last_round_lead}` : "", /undated/.test(q.last_round_date) ? "no date given" : dated(q.last_round_date), /^no sum/.test(q.last_round_sum) ? "sum not given" : ""].filter(Boolean).join(", ")));
  const table = [...data.companies_table].sort((a, b) => (a.core_or_edge === b.core_or_edge ? 0 : a.core_or_edge === "core" ? -1 : 1));
  return (
    <>
      <Opening head={s.head} deck={s.deck} />
      <Plate id="published" title={s.strip.title}><p className="fourteen of-36" role="img" aria-label={`${published} of ${data.companies_table.length} companies, in red`}>{Array.from({ length: data.companies_table.length }, (_, i) => <i key={i} data-on={i < published ? 1 : undefined} />)}</p><div className="under-sixteen" style={{ gridTemplateColumns: `${published}fr ${data.companies_table.length - published}fr` }}><p>{s.strip.yes}</p><p>{s.strip.no}</p></div></Plate>
      <section className="first-table"><h2 className="head">{s.tableHead}</h2><p className="body" style={{ margin: "8px 0 20px" }}>{s.tableNote} <T s={s.glanceNote} /></p><Ledger cap={s.tableHead} cols={s.cols} num={[4, 5]} say={[3]} group={{ col: 1, of: table.map((q) => q.segment.split(":")[0]), part: { at: table.findIndex((q) => q.core_or_edge === "edge"), say: s.edgeHead } }} rows={table.map((q) => [<Co key={q.company} n={q.company} />, <>{q.segment}{q.core_or_edge === "edge" ? <span className="note"> (edge)</span> : null}</>, (/open to us/.test(q.mw_contracted_or_furthest_project) && !(q.company in s.far) ? "" : cap(degrees((s.far as Record<string, string>)[q.company] ?? q.mw_contracted_or_furthest_project))).replace(/(\d) MW/g, `$1${NB}MW`), last(q), q.first_tier_usd_million ? one(q.first_tier_usd_million) : "", q.founded || ""])} /></section>
      <section className="band"><h2 className="head">{s.coreHead}</h2><p className="body" style={{ margin: "8px 0 20px" }}>{s.coreNote}</p><Fold n={core.length} rest={core.length} what="companies" say="Open every profile" className="co-cards">{core.map((c) => <Profile key={c.name} c={c} fix={(s.fix as Record<string, object>)[c.name]} />)}</Fold></section>
      <Band><Wide head={s.whereHead} text={[s.whereText]} />
      <div className="cols c-84"><Plate id="where" title={s.title} unit={s.unit} colors={s} source={<Src s={s.source} />}><div className="wheres">{ordered.map((q) => <Row key={q.g} {...q} />)}</div></Plate>
        <aside><h2 className="smallhead">{s.from.head}</h2><dl className="came">{s.from.of.map(([k, v]) => <div key={k}><dt><Co n={k} /></dt><dd><T s={v} /></dd></div>)}</dl><p className="note" style={{ marginTop: 10 }}>{s.from.note}</p></aside></div></Band>
      <section className="band"><h2 className="head">{s.shortHead}</h2><p className="body" style={{ margin: "8px 0 20px" }}>{s.shortNote}</p><Ledger cap={s.shortHead} cols={s.edgeCols} say={[1, 2]} ids={short.map((c) => slug(c.name))} group={{ col: 9, of: short.map((c) => card(c.name).segment.split(":")[0]) }} rows={short.map((c) => [c.name, <T key="does" s={((s.fix as Record<string, { Product?: string }>)[c.name]?.Product ?? cap(degrees(` ${field(c, "Product")!}`).trim())).replace(/ \(reported (\[R\d+, R\d+\])\)/, " $1")} />, <T key="why" s={cap((s.why as Record<string, string>)[c.name] ?? c.tag.replace(/named on a page read/, "named").replace(/ on a page read/g, " found"))} />])} /></section>
    </>
  );
}

export function Buyers({ w }: P) {
  const b = w.buyers, o = b.old, ops = [...data.fleet_operators].sort((a, c) => c.net_summer_mw - a.net_summer_mw), all = sum(ops.map((q) => q.net_summer_mw)), pct = (v: number) => Math.round((1000 * v) / all) / 10, four = ops.slice(0, 4).map((q) => pct(q.net_summer_mw));
  const parts = [...four, Math.round((100 - pct(sum(ops.slice(0, 4).map((q) => q.net_summer_mw)))) * 10) / 10].map((v, i) => ({ name: o.names[i], value: v, says: `${v.toFixed(1)}%`, color: i === 0 || i === 3 ? "cardinal" : i < 4 ? "ink" : "quiet" }));
  return (
    <>
      <Opening head={b.head} deck={b.deck} />
      <Plate id="contracts" head title={b.title} unit={b.unit} colors={b} source={<Src s={b.source} />}><Contracts lead="Google" of={data.contracts_buyers.map((q, i) => ({ seller: q.seller.replace(" (incumbent)", ""), one: i !== 1, group: q.in_niche_sum !== "yes" ? 2 : i === 1 ? 1 : 0, buyer: (b.names as Record<string, string>)[i] ?? q.buyer.replace("'s data centers", ""), mw: Number(q.mw), firm: q.in_niche_sum === "yes", runs: i === 1 ? board("in operation") : undefined, says: <T s={b.says[i]} />, upto: [5, 10].includes(i) ? "up to" : i === 6 ? "at least" : undefined })).filter((q) => q.mw > 0).sort((x, y) => Number(y.firm) - Number(x.firm) || Number(y.one) - Number(x.one) || y.mw - x.mw)} groups={b.groups} /></Plate>
      <Band><div className="cols c-57"><Story head={b.floor.head} text={b.floor.text} /><Plate id="prices" title={b.floor.title} unit={b.floor.unit} colors={b.floor} source={<Src s={b.floor.source} />}><Prices of={b.floor.rows.map(([name, lo, hi, c, note]) => ({ name: String(name), lo: Number(lo), hi: Number(hi), c: String(c), note: String(note) }))} /></Plate></div></Band>
      <Band><Wide head={o.head} text={o.text} /><Plate id="fleet" title={o.title} unit={o.unit} colors={o} source={<Src s={o.source} />}><Split parts={parts} name="fleet" /></Plate></Band>
    </>
  );
}

/** the text's own page numbers: these pages have names */
const noPage = (x: string) => x.replace(/, each a developer by its first or second box on page 3,/, "").replace(/ \(page \d+\)/g, "");
/** Fifteen years of a contract as one line, with the longest test at its true width. */
const Contract = ({ x, full }: { x: G["wells"]; full?: boolean }) => <div className="span15" data-plate="contract" role="img" aria-label={`${x.strip.years} years drawn as one line. ${x.strip.test}. ${x.strip.ran}.`}><div>{Array.from({ length: x.strip.years }, (_, i) => <i key={i} />)}<u style={{ width: `${(x.strip.hours / 24 / (x.strip.years * 365.25)) * 100}%` }} /><b style={{ width: `${(x.flows[0].days / (x.strip.years * 365.25)) * 100}%` }} /></div><p><span>{x.strip.test}</span>{full ? <span className="ran">{x.strip.ran}</span> : null}<span>{x.strip.end}</span></p></div>;
export function Believe({ r, w }: P) {
  const b = w.believe, mine = b.say as Record<string, string[] | undefined>, col = (h: string, x: ReactNode) => <div><p className="only">{h}</p><p className="cell">{x}</p></div>;
  return (
    <><Opening head={b.head} deck={b.deck} />
      <div className="cols ruled c-66 two-tests"><div><h2 className="smallhead">{b.pairs.rock}</h2><Contract x={w.wells} full /></div><div><h2 className="smallhead">{b.pairs.cost}</h2><div className="pair">{b.pair.map(([say, v]) => <div key={say}><p>{say}<span className="fig">{Number(v).toLocaleString("en-US")}</span></p><div style={{ width: `${(100 * Number(v)) / Number(b.pair[0][1])}%` }} data-c={v === b.pair[0][1] ? "red" : "open"} /></div>)}</div></div></div><p className="src-line"><Src s="Sources: Fervo's flow tests and pilot [S320, S323]; its costs [S14]; our calculations [a]." /></p>
      {["D", "V"].map((k, c) => <section key={k} className={c ? "band" : undefined}><h2 className="head" style={{ marginBottom: 16 }}>{b.chains[c]}</h2><div className="belief four heads" aria-hidden="true" data-heads="1">{b.cols.map((q) => <span key={q}>{q}</span>)}</div>
        {r.beliefs.filter((q) => q.id.startsWith(k)).map((q, i) => { const name = curly(plain(q.say)); return <section key={q.id} className="belief four" data-key={b.keys.includes(q.id) ? 1 : undefined} aria-label={name}><div><h3 className="subhead" style={{ fontSize: 22 }}><span className="n">{i + 1}</span>{name}</h3></div>{col(b.cols[1], <T s={mine[q.id]?.[0] ?? dagger(cap(noPage(q.for)))} />)}{col(b.cols[2], <T s={mine[q.id]?.[1] ?? dagger(cap(noPage(q.against)))} />)}{col(b.cols[3], <T s={dagger(cap((b.settle as Record<string, string>)[q.id] ?? q.settle))} />)}</section>; })}</section>)}</>
  );
}

export function Unknown({ r, w }: P) {
  const u = w.unknown, nobody = r.cards.filter((c) => !c.edge && /^no|^$/i.test(field(c, "Founders") ?? "")).length;
  return (
    <>
      <Opening head={u.head} deck={u.deck} />
      <Plate id="calendar" head title={u.title} unit={u.unit} colors={u}><Calendar of={u.of} open /></Plate>
      <Band><div className="cols c-57"><div><h2 className="head">{u.gave.head}</h2><ul className="plain" style={{ marginTop: 14 }}>{u.gave.none.map((q) => <li key={q}>{q}</li>)}</ul></div>
        <Plate id="gave" title={u.gave.title} source={<Src s="Our count of the 15 profiles [a]." />}><Measure name="gave" of={15} filled rows={u.gave.rows.map(([k, x]) => [k, k === "Founders" ? nobody : Number(x)] as const).sort((a, b) => b[1] - a[1]).map(([k, v]) => ({ name: String(k), v, say: `${v} of 15`, color: "ink" }))} /></Plate></div></Band>
      <Band><Wide head={u.shut.head} text={u.shut.text} /></Band>
    </>
  );
}
