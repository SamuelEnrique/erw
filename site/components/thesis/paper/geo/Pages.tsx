// Energy Research Warehouse (ERW) site, chain 1002 (session 44013): the pages of the geothermal thesis, each one composed argument. The
// words are data/thesis/next-generation-geothermal.pages.json; the figures come from the thesis's own data files; the
// profiles, the beliefs and the references are the thesis's own text (lib/thesis/reportmd.ts, readThesis).
import { Fragment, type ComponentProps, type ReactNode } from "react";
import { Key, Plate as Frame } from "@/components/news/News";
import { plain, type Card, type Held, type ReportText } from "@/lib/thesis/reportmd";
import data from "@/data/thesis/next-generation-geothermal.data.json";
import type words from "@/data/thesis/next-generation-geothermal.pages.json";
import { Band, Opening, Story, Wide } from "../Pages";
import { Bar, Calendar, curly, Measure, Split, T } from "../Rows";
import { Fold } from "../Fold";
import { Ledger } from "../Ledger";
import { TermsOf, type TermsWords } from "./Terms";
import { Shut, Tab, TableBand } from "./More";
import { Ranges, Stacks } from "../aip/Parts";
import { Beside, Contracts, Cover, Dates, Days, Flows, Grid, Kilowatt, Lengths, Money, OneKw, OneOf, Prices, Queue, Rounds, Shares, Spans, Stack, Tally, Values, Wells, type Well } from "./Drawings";

export type G = typeof words;
export type Thesis = ReportText & { cards: Card[]; beliefs: Held[] };
type P = { r: Thesis; w: G };
const NB = String.fromCharCode(160);
const Src = ({ s }: { s: string }) => <T keep s={s} />;
const sum = (v: number[]) => Math.round(v.reduce((a, b) => a + b, 0) * 10) / 10;
export const slug = (n: string) => `co-${n.toLowerCase().replace(/[^a-z0-9]+/g, "-")}`;
const board = (what: string) => { const q = data.niche_scoreboard.find((x) => x.what.startsWith(what)); if (!q) throw new Error(`the scoreboard has no ${what}`); return Number(q.value); };
/** a frame whose unit may carry sources */
const Plate = ({ unit, ...q }: ComponentProps<typeof Frame>) => <Frame {...q} unit={typeof unit === "string" ? <T s={unit} /> : unit} />;
const inScope = () => { const q = data.scope_counts.find((x) => x.what.startsWith("private money of the companies in scope")); if (!q) throw new Error("no sum of the companies in scope"); return Number(q.value); };
/** a plan with a buyer and no contract on a page read: Zanskar's megawatts for Amazon */
const PLANNED = "Zanskar", n0 = (v: number) => v.toLocaleString("en-US");
export const cap = (s: string) => s[0].toUpperCase() + s.slice(1);
const degrees = (x: string) => x.replace(/ (\d+) C\b/g, " $1°C").replace(/(\d) °C/g, "$1°C").replace(/(\d+)°C/g, `$1${String.fromCharCode(0x2060)}°C`).replace(/\bmetre/g, "meter").replace(/\bre-entry/g, `re-${String.fromCharCode(0x2060)}entry`).replace(/ for wells above 210\D*C\b/, "");
/** the thesis marks its own sums with a dagger in the line; the pages set it as every other mark */
const dagger = (x: string) => x.replace(/† ?\[(?=[ST]\d)/g, " [a, ").replace(/†/g, " [a]");
const Co = ({ n }: { n: string }) => <a href={`#${slug(n)}`}>{n}</a>;
/** a page's headline, as the first page's index prints it */
const headOf = (w: G, k: string) => (w as unknown as Record<string, { head: string }>)[k].head;

/** the three shares of the niche that are one company, for the first page and for the tool's own front page */
export function OneCompany({ w, slim }: { w: G; slim?: boolean }) {
  const n = w.niche, inYear = data.capital_category.filter((q) => q.in_scope_total_v5 === "yes"), held = data.contracts_buyers.filter((q) => q.in_niche_sum === "yes" && q.seller !== PLANNED), fervo = (q: { who?: string; seller?: string }) => (q.who ?? q.seller ?? "").startsWith("Fervo");
  const nums = [[inScope(), board("of the core's money")], [sum(inYear.map((q) => q.usd_million)), sum(inYear.filter(fervo).map((q) => q.usd_million))], [sum(held.map((q) => Number(q.mw))), sum(held.filter(fervo).map((q) => Number(q.mw)))]];
  return <OneOf slim={slim} name={n.one.name} rest={n.one.rest} rows={n.one.rows.map(([title, unit], i) => ({ i, title, unit, all: nums[i][0], one: nums[i][1], ...(i === 0 ? { share: data.scope_counts.find((q) => q.what.includes("on unrounded sums"))!.value } : {}), ...(i === 2 ? { runs: board("in operation"), says: n.one.runs } : {}) })).filter((q) => !slim || q.i > 0).sort((a, b) => (slim ? 0 : (b.i === 2 ? 1 : 0) - (a.i === 2 ? 1 : 0)))} />;
}
/** For the landing page: the expected cost beside the federal estimate of 2023, and the fourteen young companies with the three that name a customer. */
/** the companies at or before a Series A, and how many of them name a customer or a partner */
export const early = (w: G): [number, number] => [data.firstcheck_table.length, Object.values(w.first.named).filter((q) => !q.startsWith("No one")).length];
export const costPair = (): [number, number] => [data.cost_kw[0].usd_per_kw, data.cost_kw[4].usd_per_kw];
export function Niche({ w }: P) {
  const n = w.niche;
  return (
    <>
      <header className="splash-head"><h1 className="splash" tabIndex={-1}>{n.head}</h1></header>
      <div className="cols c-48 hero first-drawn"><div>{n.deck.map((d) => <p key={d} className="deck"><T s={d} /></p>)}<p className="body drafted">{n.draft}</p></div>
        <div><Plate id="one" head title={n.one.title} unit={n.one.unit} colors={n.one} source={<Src s={n.one.source} />}><OneCompany w={w} /></Plate><div className="sides across">{n.sides.map(([k, t]) => <div key={k}><h2 className="kicker">{k}</h2><p><T s={t} /></p></div>)}</div></div></div>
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
const WITH_CARD = new Set(data.companies_table.map((q) => q.company)), MORE = ["Oriah Geothermal", "Exceed Geo Energy", "Invenergy Geothermal Development"];
const names = (s: string) => (s ? s.split("; ") : []);
/** one box's money by year. The file of boxes by year splits two of Fervo's first rounds over two years, where the thesis now counts each round whole in
 * one; and it still holds a company of the annex in the last box, whose row is therefore the year in scope less the other three. */
const byYear = (box: string): number[] => ["2020", "2021", "2022", "2023", "2024", "2025", "2026", "undated"].map((y, i) => {
  const at = (b: string) => { const q = data.segments_year.find((x) => x.segment === b)!, row = data.rounds_year.find((x) => String(x.year) === y)!; return sum([[q.usd_to_2020, q.usd_2021, q.usd_2022, q.usd_2023, q.usd_2024, q.usd_2025, q.usd_2026, Number(q.usd_undated)][i], b === "Build and run the wells" ? row.whole_row_fervo_usd_million - row.of_which_fervo_usd_million : 0]); };
  if (box !== "Convert and store") return at(box);
  return sum([...data.scope_year.filter((q) => (y === "2020" ? Number(q.year) <= 2020 : String(q.year) === y)).map((q) => q.in_scope_first_tier_usd_million), ...["Find the resource", "Drill, complete and measure", "Build and run the wells"].map((b) => -at(b))]);
});
export function Map({ w }: P) {
  const m = w.map, boxes = data.scope_boxes.slice(0, 4), annex = data.scope_boxes[4], y = m.years, all = inScope(), kind = (x: string) => data.map_segments.find((q) => q.company === x)?.segment.split(": ")[1];
  const list = (a: string[], show = true) => a.map((q) => <span key={q} className="nm">{WITH_CARD.has(q) || MORE.includes(q) ? <Co n={q} /> : q}{show && kind(q) && kind(q) !== "design not stated" ? <span className="note"> {kind(q)}</span> : null}</span>);
  return (
    <>
      <Opening head={m.head} deck={m.deck} />
      <Plate id="shares-of" head title={m.bar.title} unit={m.bar.unit} colors={m.bar} source={<Src s={m.source} />}><Split name="chain" parts={m.bar.parts.map(([name, keys, color]) => { const v = sum(boxes.filter((s) => keys.split("|").some((k) => s.segment.startsWith(k))).map((q) => q.first_tier_usd_million)); const at = boxes.filter((s) => keys.split("|").some((k) => s.segment.startsWith(k))); return { name, value: v, says: `${one(v)}, ${one(at.length === 1 ? Number(at[0].share_of_the_in_scope_first_tier_percent) : 100 - Number(boxes.find((q) => !at.includes(q))!.share_of_the_in_scope_first_tier_percent))}%`, color }; })} /></Plate>
      <Plate id="map" title={m.title} unit={m.unit}>
        <div className="chain"><div className="chain-row chain-heads" aria-hidden="true">{m.cols.map((c) => <span key={c}>{c}</span>)}</div>
          {boxes.map((b) => { const core = names(b.core_names), edge = names(b.not_proven_names); return (
            <div key={b.segment} className="chain-row"><div><h3>{b.segment}</h3></div>
              <p className="core" data-none={core.length ? undefined : 1}>{core.length ? <span className="only">{m.cols[1]}: </span> : null}{list(core)}</p><p className="edge" data-none={edge.length ? undefined : 1}>{edge.length ? <span className="only">{m.cols[2]}: </span> : null}{list(edge)}</p>
              <p className="chain-sum"><span className="only">{m.cols[3]}: </span><span className="fig">{one(b.first_tier_usd_million)}</span></p></div>); })}
          <div className="chain-row annex"><div><h3>{m.tests.rows[5][0]}</h3></div><p className="edge" style={{ gridColumn: "span 6" }}>{list(names(annex.names_outside_every_count), false)}</p><p className="chain-sum"><span className="only">{m.cols[3]}: </span><span className="fig" style={{ color: "var(--grey)" }}>{one(annex.first_tier_usd_million)}</span></p></div>
        </div>
      </Plate>
      <Band><Wide head={y.head} text={y.text} /><Plate id="grid" title={y.title} unit={y.unit} source={<Src s={m.source} />}><Grid total={all} hot={["2024", "2025", "2026"]} cols={y.cols} all={y.all} none={y.none} undated={y.undated} rows={boxes.map((q) => ({ name: q.segment, all: q.first_tier_usd_million, v: byYear(q.segment) }))} /></Plate></Band>
      <Band><Wide head={m.tests.head} text={m.tests.text.slice(0, 2)} /><Tab t={{ cols: m.tests.cols, rows: m.tests.rows, title: "The tests, in figures" }} /><p className="body" style={{ marginTop: 18 }}><T s={m.tests.text[2]} /></p><Shut t={{ cols: m.tests.boxCols, rows: m.tests.boxes, source: m.tests.source }} open="Open the four boxes, in figures" /></Band>
      <TableBand t={m.shows} />
    </>
  );
}

export function TheWells({ w }: P) {
  const x = w.wells, l = x.ladder, F = (s: string) => { const m = /(\d+) F/.exec(s); return m ? Number(m[1]) : 0; }, basis: Record<string, string> = { vertical: "down", "true vertical": "down", measured: "of hole", "as deep as": "at most" };
  const of: Well[] = data.wells_ladder.filter((q) => Number(q.depth_feet) > 0).map((q, i) => ({ who: q.company_or_site.replace(/ (Energy|Geosystems)$/, "").replace(/,.*$/, ""), what: l.names[i], ft: Number(q.depth_feet), basis: basis[q.kind_of_depth] ?? "", temp: F(q.temperature) ? `${/target/.test(q.temperature) ? "750°F target" : `${F(q.temperature)}°F`}` : /FORGE/.test(q.company_or_site) ? `${x.forge}°F` : "rock temperature not given", hot: F(q.temperature) || (/FORGE/.test(q.company_or_site) ? x.forge : 0), days: q.days_to_depth ? `in ${q.days_to_depth} days` : "", now: q.what_it_is, plan: /target/.test(q.temperature) }));
  return (
    <>
      <Front head={x.head} />
      <Plate id="flows" head title={x.title} unit={x.unit} colors={x} source={<Src s={x.source} />}><Flows of={x.flows} words={x} /></Plate>
      <p className="says-it">{x.contract}</p>
      <Contract x={x} full />
      <p className="body under-it"><T s={x.deck} /></p>
      <div className="cols ruled c-444 facts3">{x.facts.map(([k, v, t]) => <div key={k}><h2 className="smallhead">{k}</h2><p className="big fig">{v}</p><p className="note"><T s={t} /></p></div>)}</div>
      <Band><Wide head={x.plant.head} text={x.plant.text} /><Plate id="months" title={x.plant.title} unit={x.plant.unit} source={<Src s={x.plant.source} />}><Ranges id="plant" names={90} room={90} h={12} axis={{ lo: 0, hi: 18000, ticks: [] }} rows={x.plant.rows.map(([m, v]) => ({ name: String(m), lanes: [{ lo: 0, hi: Number(v), c: "ink", say: Number(v).toLocaleString("en-US") }] }))} /></Plate></Band>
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
      <Plate id="lengths" head title={t.title} unit={t.unit} colors={t} source={<Src s={t.source} />}><Lengths years={data.additions_annual.filter((y) => Number(y.year) <= 2025).map((y) => ({ year: Number(y.year), v: y.added_nameplate_mw, units: y.units }))} contracts={held.map((c, i) => ({ name: t.contracts[i], v: Number(c.mw), run: 0, plan: c.seller === PLANNED })).sort((a, b) => b.v - a.v).map((c, i) => ({ ...c, run: i ? 0 : board("in operation") }))} words={t} /></Plate>
      <After deck={t.deck} />
      <Band><Wide head={t.joined.head} text={t.joined.text} /><Plate id="joined" title={t.joined.cols[0]} unit="MW." source={<Src s={t.joined.source} />}><Stacks id="joined" top={1054} names={300} room={76} h={40} rows={[{ name: t.joined.rows[0][0], parts: [{ v: 36, c: "ink", say: "36" }, { v: 466, c: "grey", say: "466 under construction" }, { v: 552, c: "red-line", say: "552 neither" }], say: "1,054" }]} /><Tab t={{ cols: t.joined.cols, rows: t.joined.rows }} /></Plate><div className="cols c-66" style={{ marginTop: 18 }}>{t.joined.wires.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div></Band>
      <Band><Wide head={t.account.head} text={t.account.text} /><p className="body"><T s={t.account.planned} /></p><Shut t={t.account} open="Open the eight rows, contract by contract"><p className="note">{t.account.unit}</p></Shut></Band>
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
      <Shut t={x.cases} open="Open the six cases in figures" />
      <Band><Wide head={x.terms.head} text={x.terms.text} /><TermsOf words={x.terms.words as TermsWords} loan={data.unit_cover[1].rate_percent} /></Band>
      <Band><Wide head={y.head} text={y.text} /><Plate id="back" title={y.title} unit={y.unit} colors={y} source={<Src s={y.source} />}><OneKw sale={y.sums[0]} run={y.sums[1]} credit={y.sums[2]} cases={[]} words={y} /></Plate></Band>
      <Band><Wide head={k.head} text={k.text} /><Plate id="cover" title={k.title} unit={k.unit} colors={k} source={<Src s={k.source} />}><Spans lo={0.8} hi={1.8} ticks={[1.2, 1.6]} unit="" ends={k.ends as [string, string]} marks={k.marks.map(([v, say]) => ({ v: Number(v), say: String(say) }))} of={k.cover.map((q, i) => ({ name: k.rows[i][0], note: k.rows[i][1], lanes: [{ name: k.rows[i][0], c: "red" as const, a: Number(q[3]), b: Number(q[4]) }] }))} /></Plate></Band>
      <Band><dl className="gloss">{k.given.map(([a, b]) => <div key={a}><dt>{a}.</dt> <dd><T s={b} /></dd></div>)}</dl><Shut t={{ cols: k.cols, rows: k.cover }} open="Open the cover, year by year, in figures" /></Band>
      <Band><Wide head={x.aftertax.head} text={x.aftertax.text} /><Plate id="aftertax" title={x.aftertax.title} unit={x.aftertax.unit} colors={x} source={<Src s={x.aftertax.source} />}><Spans lo={0} hi={16} ticks={[0, 4, 8, 12, 16]} unit="%" ends={["15 years", "30 years"]} marks={[]} of={x.aftertax.rows.map(([name, a, b, c, d]) => ({ name: String(name), lanes: [{ name: x.lanes[0], c: "red" as const, a: Number(a), b: Number(c) }, { name: x.lanes[1], c: "ink" as const, a: Number(b), b: Number(d) }] }))} /></Plate><div style={{ marginTop: 26 }}><Story head={x.tax.head} text={x.tax.text} /></div></Band>
      <TableBand t={x.downside} />
      <TableBand t={x.own} open="Open the two parts of the loan" />
      <TableBand t={x.preferred} open="Open our five examples" />
      <Band><h2 className="head" style={{ marginBottom: 14 }}>{x.none.head}</h2><ul className="plain two-up">{x.none.of.map((q) => <li key={q}><T s={q} /></li>)}</ul></Band>
    </>
  );
}

/** what else the money buys: the listed incumbent, a plant that already runs, a private round */
export function Compare({ w }: P) {
  const x = w.compare, val = (s: string) => sum(s.split(" and ").map((q) => Number(q.replace(/,/g, "")))), y = x.sales, v = x.ways, spent = w.conditions.allin.rows.map((q) => [Number(q[1]), Number(q[2])]);
  return (
    <>
      <Front head={x.head} />
      <Plate id="beside" head title={x.title} unit={x.unit} colors={x} source={<Src s={x.source} />}><Beside one="Fervo" other="Ormat" of={x.rows.slice(0, 5).map(([, name, unit, a, b]) => ({ name, unit, a: val(a), b: val(b), say: [a, b] as [string, string] }))} /><div style={{ height: 22 }} /><Tab t={{ title: "The same two, measure by measure", cols: ["Beside", "Fervo", "Ormat"], rows: x.rows.slice(5).map(([, name, unit, a, b]) => [`${name}, ${unit}`, cap(a), cap(b)]) }} /></Plate>
      <After deck={x.deck} /><p className="note" style={{ marginTop: 14 }}><T s={x.note} /></p>
      <Band><div className="cols c-57"><Story head={x.basis.head} text={x.developer.nabors} /><Plate id="basis" title={x.basis.head} unit={x.basis.unit} source={<Src s={x.basis.source} />}><Ranges id="basis" names={250} room={110} axis={{ lo: 0, hi: 10000, ticks: [0, 5000, 10000].map((v) => ({ v, say: v.toLocaleString("en-US") })) }} rows={x.basis.rows.map(([name, lo, hi, c]) => ({ name: String(name), lanes: [{ lo: Number(lo), hi: Number(hi), c: lo === hi ? (c === "red" ? "red" : "dot") : String(c), say: lo === hi ? Number(lo).toLocaleString("en-US") : `${Number(lo).toLocaleString("en-US")} to ${Number(hi).toLocaleString("en-US")}` }] }))} /></Plate></div></Band>
      <Band><Wide head={y.head} text={y.text} /><Plate id="sales" title={y.title} unit={y.unit} colors={y} source={<Src s={y.source} />}><Kilowatt of={[{ group: y.groups[0], of: data.plant_sales.slice(0, 5).map((q, i) => ({ name: y.names[i][0], note: y.names[i][1], kind: (q.status === "closed" ? "sold" : "old") as "sold", v: Number(q.usd_per_kw) })) }, { group: y.groups[2], of: [{ name: y.names[7][0], note: y.names[7][1], kind: "target" as const, first: spent[0][0], v: spent[0][1] }, { name: y.names[8][0], note: y.names[8][1], kind: "target" as const, first: spent[1][0], v: spent[1][1] }] }, { group: y.groups[1], of: [{ name: y.names[5][0], note: y.names[5][1], kind: "reported" as const, v: data.cost_kw[0].usd_per_kw }, { name: y.names[6][0], note: y.names[6][1], kind: "target" as const, v: data.cost_kw[1].usd_per_kw }] }]} /></Plate></Band>
      <Band><Wide head={x.outside.head} text={x.outside.text} /><Plate id="outside" title={x.outside.title} unit={x.outside.unit} source={<Src s={x.outside.source} />}><Ranges id="outside" names={430} room={120} axis={{ lo: 0, hi: 9000, ticks: [0, 3000, 6000, 9000].map((v) => ({ v, say: v.toLocaleString("en-US") })) }} rows={x.outside.rows.map(([name, v, note], i) => { const [lo, hi] = String(v).replace(/,/g, "").split(" to ").map(Number); return { name: String(name), note: <T s={String(note)} />, lanes: [{ lo: hi ? lo : 0, hi: hi || lo, c: i ? "grey" : "ink", say: typeof v === "number" ? v.toLocaleString("en-US") : v }] }; })} /></Plate></Band>
      <Band><h2 className="head" style={{ marginBottom: 18 }}>{v.head}</h2><Ledger cap={v.head} cols={v.cols} say={[1, 2, 3]} rows={v.rows.map((r) => r.map((q, i) => (i ? <T key={i} s={q} /> : q)))} /></Band>
    </>
  );
}

export function Capital({ w }: P) {
  const c = w.capital, k = c.stack, g = c.gap, gap = (x: string) => { const q = g.lines.find((r) => String(r[0]).startsWith(x)); if (!q) throw new Error(`the bridge has no ${x}`); return Number(q[1]); }, by = yearsMoney(), loan = data.capital_category.find((q) => q.category.startsWith("federal"))!.usd_million, layers = k.layers as Record<string, string>;
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="money" head title={c.title} unit={c.unit} colors={c} source={<Src s={c.source} />}><Money parts={by.map((v, i) => ({ name: c.parts[i][0], c: c.parts[i][1], v }))} loan={{ v: loan }} words={c} /></Plate>
      <div className="cols c-66 under">{c.out.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
      <Band><Wide head={g.head} text={g.text} /><Plate id="gap" title={g.title} unit={g.unit} colors={g} source={<Src s={g.source} />}><Cover cost={gap("Left to spend on Cape Station")} cash={gap("Cash and equivalents")} loan={gap("Federal loan")} words={g} /></Plate></Band>
      <TableBand t={c.bridge} open="Open the bridge, line by line, at both costs" />
      <Band><Wide head={k.head} text={k.text} /><Plate id="stack" title={k.title} unit={k.unit} colors={k} source={<Src s={k.source} />}><Stack also={k.also} of={Object.keys(layers).map((l) => ({ layer: layers[l], c: "ink", parts: data.fervo_stack.map((q, i) => ({ ...q, name: k.names[i] })).filter((q) => q.layer === l && q.name !== "XRC").map((q) => ({ name: q.name, v: q.usd_million, lead: q.name === "Listing", firm: !/^conditional|no agreement/.test(q.where_it_stands) })) }))} /></Plate></Band>
      <Band><div className="cols c-57"><Story head={c.rounds.head} text={c.rounds.text} /><Plate id="rounds" title={c.rounds.title} unit={c.rounds.unit} colors={c.rounds} source={<Src s={c.rounds.source} />}><Rounds of={data.scope_year.filter((q) => Number(q.year) >= 2021).map((q) => ({ year: Number(q.year), one: q.of_which_fervo_usd_million, rest: q.without_fervo_usd_million, n: q.rows_counted }))} words={{ one: c.rounds.one, rest: c.rounds.all }} /></Plate></div></Band>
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
      <Band><p className="body"><a href="#committee">{e.committee.head}</a>. {e.committee.text.replace(/ The same table .*$/, "")}</p></Band>
      <Band><Wide head={v.head} text={v.text} /><Plate id="value" title={v.title} unit={v.unit} colors={v} source={<Src s={v.source} />}><Values of={data.fervo_value.map((q, i) => ({ name: v.rows[i], when: v.when[i], v: q.value_usd_million, listed: i > 2 }))} /></Plate></Band>
      <Band><h2 className="head" style={{ marginBottom: 18 }}>{x.head}</h2><Ledger cap={x.title} cols={x.cols} rows={x.rows.map((r) => r.map((q, i) => (i ? <T key={i} s={q} /> : q)))} /><p className="note" style={{ marginTop: 14 }}><T s={x.note} /></p></Band>
      <Band><div className="cols ruled c-444">{[e.developer, e.insiders, e.votes].map((q) => <Story key={q.head} head={q.head} text={q.text} />)}</div></Band>
    </>
  );
}
/** the twelve months' money in four parts: Fervo's listing, its project loan, Zanskar's, the private rounds */
export function yearsMoney() {
  const of = (k: string, w: (q: (typeof data.capital_category)[number]) => boolean = () => true) => sum(data.capital_category.filter((q) => q.in_scope_total_v5 === "yes" && q.category === k && w(q)).map((q) => q.usd_million)), fervo = (q: { who: string }) => q.who.startsWith("Fervo");
  return [of("listed shares"), of("project debt", fervo), of("project debt", (q) => !fervo(q)), of("private rounds and offerings")];
}
export const nabors = () => data.investors_multi.find((q) => q.investor === "Nabors Industries")!.which_companies.split("; ");
export const costs = () => data.cost_kw.map((q) => q.usd_per_kw);
export const coreOf = () => [...new Set(data.map_segments.filter((q) => q.scope === "core").map((q) => q.segment))].map((g) => ({ place: g, of: data.map_segments.filter((q) => q.segment === g && q.scope === "core").map((q) => q.company) })).filter((q) => q.of.length);
const Tag = ({ n, c }: { n: string; c?: string }) => <a className="tag" data-c={c} href={`#${slug(n)}`}>{n}</a>;
export function Investors({ w }: P) {
  const v = w.investors, kinds = v.kinds as Record<string, string>, multi = (n: string) => data.investors_multi.find((q) => q.investor === n), alone = (q: string) => /^(None|14 companies)/.test(q);
  const rows = v.rows.map(([name, count, all, , of, more, src]) => ({ name: String(name), count: Number(count), all: Number(all), more: String(more), src: String(src), pages: multi(String(name))?.which_rounds ?? "", of: alone(String(of)) ? (Number(count) ? v.public.rows.map((q) => q[0]) : []) : String(of).split(", ") }));
  const List = ({ of, pub }: { of: typeof rows; pub?: boolean }) => <div className="named">{of.map((q) => { const lead = !pub && /^(Nabors|Grantham)/.test(q.name), word = kinds[q.name]; return <div key={q.name} data-lead={lead ? 1 : undefined}><p><b>{q.name}</b>{word ? <span className="note"><T s={word} /></span> : null}</p><p className="fig">{q.count}</p><div className="tags">{q.of.map((n) => <Tag key={n} n={n} c={(pub ? v.public.rows.find((r) => r[0] === n)?.[1].includes("funded projects") : /round page/.test((q.pages.split(`${n} `)[1] ?? "").split(")")[0])) ? (lead ? "red" : "ink") : "open"} />)}{q.more ? <span className="note" style={{ flexBasis: "100%" }}>{q.all} with <T s={q.more} /></span> : null}</div></div>; })}</div>;
  return (
    <>
      <Opening head={v.head} deck={v.deck} />
      <Plate id="matrix" head title={v.title} unit={v.unit} colors={v} source={<Src s={v.source} />}><List of={rows.slice(1).sort((a, b) => b.count - a.count || Number(b.name[0] === "N") - Number(a.name[0] === "N"))} /><h3 className="smallhead" style={{ margin: "30px 0 4px" }}>{v.publicHead}</h3><Key of={v.publicLegend} /><List of={rows.slice(0, 1)} pub /></Plate>
      <Band><div className="cols ruled c-444">{v.text.map(([h, t]) => <Story key={h} head={h} text={t} />)}</div><p className="note" style={{ marginTop: 18 }}>{v.floor}</p></Band>
      <Band><h2 className="head">{v.public.head}</h2><Shut t={v.public} open="Open the fourteen, and who names each"><p className="note"><T s={v.public.note} /></p></Shut></Band>
    </>
  );
}

/** the first check: who is that early, how hot the rock is against what their tools are rated for, whom they could sell to, and how many wells there are */
export function First({ w }: P) {
  const f = w.first, g = f.wells, h = f.heat, u = f.buys, bare = (x: string) => x.replace(/^(none named|not on a page open to us)$/, "").replace(/; none named$/, "").replace(/^reported: /, "Reported: "), named = f.named as Record<string, string>, whom = (n: string, x: string): ReactNode => { const k = named[n]; return k && !k.startsWith("No one") ? <b className="lit">{k}</b> : <T s={x} />; };
  const stage = (n: string) => data.companies_table.find((q) => q.company === n)!.stage.split(/[,;(]/)[0].trim(), top = Math.max(...data.firstcheck_table.map((q) => q.private_money_with_the_reported_tier_usd_million));
  const money = (q: (typeof data.firstcheck_table)[number]): ReactNode => { const own = q.private_money_usd_million, all = q.private_money_with_the_reported_tier_usd_million; return all ? <span className="mbar"><i data-open={own ? undefined : 1} style={{ width: `${(62 * all) / top}%` }} /><b className="fig">{one(all)}</b></span> : ""; };
  const names1 = (n: string) => n in named && !named[n].startsWith("No one");
  const when = (q: (typeof data.firstcheck_table)[number]) => (/^none/.test(q.last_round_sum) ? "" : dated(String(q.last_round_date)).replace(/ /g, NB)), rows = [...data.firstcheck_table].sort((a, b) => Number(names1(b.company)) - Number(names1(a.company)));
  const heat = (of: string[][]) => of.map((q) => { const v = [...q[2].matchAll(/\d+/g)].map((m) => Number(m[0])); return { who: q[0], what: q[1], say: q[2], open: q[3] === "open", lo: v[0], hi: v[v.length - 1], c: (q[0] === "Fervo" ? "red" : "ink") as "red" | "ink" }; });
  return (
    <>
      <Opening head={f.head} deck={f.deck} />
      <Plate id="sixteen" title={f.strip.title}><p className="fourteen of-sixteen" role="img" aria-label={`${early(w)[0]} companies, ${early(w)[1]} of them in red`}>{Array.from({ length: early(w)[0] }, (_, i) => <i key={i} data-on={i < early(w)[1] ? 1 : undefined} />)}</p><div className="under-sixteen" style={{ gridTemplateColumns: `${early(w)[1]}fr ${early(w)[0] - early(w)[1]}fr` }}><p>{f.strip.names}</p><p><T s={f.strip.rest} /></p></div></Plate>
      <Plate id="first" head title={f.title} unit={f.unit} colors={f} source={<Src s={f.source} />}><Ledger cap={f.title} cols={f.cols} say={[2, 3, 4]} group={{ col: 9, of: rows.map((q) => f.groups[names1(q.company) ? 0 : 1]) }} rows={rows.map((q) => [<><Co n={q.company} />{okay(stage(q.company)) && !/open to us/.test(stage(q.company)) ? <span className="note stage">{STAGE[stage(q.company)] ?? cap(stage(q.company))}, block {q.block}</span> : <span className="note stage">Block {q.block}</span>}</>, money(q), cap(degrees(bare(q.what_it_sells)).replace(/^reported: /i, "")), whom(q.company, cap(bare(q.to_whom) || " ").trim()), when(q)])} /></Plate>
      <Band><Wide head={h.head} text={h.text} /><Plate id="heat" title={h.title} unit={h.unit} colors={h} source={<Src s={h.source} />}><Ranges id="heat" names={440} room={150} h={13} axis={{ lo: 50, hi: 650, ticks: [100, 200, 300, 400, 500, 600].map((v) => ({ v, say: <>{v}°C<br />{n0(Math.round(v * 1.8 + 32))}°F</> })), mark: { v: 175, say: h.guide } }} groups={[{ at: 0, say: h.groups[0] }, { at: h.rock.length, say: h.groups[1] }]} rows={[...heat(h.rock), ...heat(h.tools)].map((q) => ({ name: q.who, note: q.what, lead: q.c === "red", lanes: [{ lo: q.lo, hi: q.hi, say: q.say, c: q.lo === q.hi ? (q.open ? (q.c === "red" ? "red-ring" : "ring") : q.c === "red" ? "red" : "dot") : q.open ? "line" : "ink" }] }))} /></Plate><Shut t={{ cols: h.meets.cols, rows: h.meets.rows }} open="Open the eight wells, and what each page gives" /></Band>
      <Band><Wide head={u.head} text={u.text} /><Ledger cap={u.head} cols={u.cols} say={[2, 3]} rows={data.supplier_kinds.map((q, i) => [u.rows[i][0], q.companies_of_the_thesis.split(/[;,] /).map((n, k) => <Fragment key={n}>{k ? ", " : ""}<Co n={n.replace("'s own platform", "")} /></Fragment>), <T key="now" s={u.rows[i][1]} />, <T key="next" s={u.rows[i][2]} />])} /></Band>
      <Band><div className="cols c-57"><Story head={g.head} text={g.text} /><Plate id="tally" title={g.title} unit={g.unit} colors={g} source={<Src s={g.source} />}><Tally of={g.rows.map(([name, low, high], i) => ({ name: String(name), low: Number(low), high: Number(high), done: i < 2 }))} /></Plate></div></Band>
      <TableBand t={f.days} />
      <TableBand t={f.kinds} />
      <Band><div className="cols c-57"><Story head={f.months.head} text={f.months.text} /><Plate id="waited" title={f.months.cols[1]} unit={f.months.cols[2]} source={<Src s={f.months.source} />}><Ranges id="waited" names={230} room={40} axis={{ lo: 0, hi: 60, ticks: [0, 12, 24, 36, 48, 60].map((v) => ({ v, say: v })) }} rows={f.months.rows.map(([name, v, from]) => ({ name: <Co n={String(name)} />, note: <T s={String(from)} />, lanes: [{ lo: 0, hi: Number(v), c: v === 0 ? "dot" : "ink", say: v }] }))} /></Plate></div></Band>
      <TableBand t={f.leads} />
      <Band><div className="cols c-66"><Story head={f.public.head} text={f.public.text} /><Story head={f.proofs.head} text={f.proofs.text[1].replace(/ The same table .*$/, "")} /></div><p className="body" style={{ marginTop: 14 }}><a href="#suppliers">{cap(w.suppliers.title)}</a></p></Band>
      <TableBand t={f.people} open="Open the ten investors, and who a page names" />
      <TableBand t={f.teams} open="Open the eight, and their federal projects" />
    </>
  );
}

/** the thesis's own table gives a stage in a filing's words; these are the same facts in a reader's */
const LINE: Record<string, string> = { "Oriah Geothermal": "a resource in eastern Oregon [S4, S217]", "Exceed Geo Energy": "a closed circuit of wells [S382, S383, S384]", "Invenergy Geothermal Development": "a project near Grand View, Idaho [S217]" };
const STAGE: Record<string, string> = { raise: "Money raised, kind not given", "investment of 2022": "One investment, 2022", "federal selection only": "Chosen for a federal award", "Form D offerings": "Round, stage not given" };
const field = (c: Card, k: string) => c.fields.find((f) => f.k === k || (k === "Status" && f.k.startsWith("Status")))?.x;
const raised = (n: string) => data.companies_table.find((q) => q.company === n)!.first_tier_usd_million;
const card = (n: string) => data.startups_card.find((q) => q.company === n)!;
const NOT = /^not (given|on|stated|settled|named)/i, okay = (x?: string) => (x && !NOT.test(x) ? x : undefined);
const DAY = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], dated = (s?: string) => { const [y, m, d] = (s ?? "").split("-"); return m ? `${d ? `${Number(d)}${NB}` : ""}${DAY[Number(m) - 1]} ${y}` : y; };
function Profile({ c, fix = {} }: { c: Card; fix?: { Product?: string; Founders?: string; Now?: string } }) {
  const q = card(c.name), t = data.companies_table.find((x) => x.company === c.name)!, now = okay(field(c, "Status")), when = c.fields.find((f) => f.k.startsWith("Status, "))?.k.slice(8), rows: [string, string | undefined][] = [["Problem", okay(q.problem) && !/states no problem|safe, scalable and/.test(q.problem) ? `${cap(q.problem.replace(/^the (investor's )?page states the problem only by implication: /i, ""))} [${q.problem_source}]` : undefined], ["Product", fix.Product ?? okay(field(c, "Product")) ?? (okay(q.solution) ? `${cap(q.solution)} [${q.solution_source}]` : undefined)], ["Founders", fix.Founders ?? okay(field(c, "Founders"))?.replace(/; a later post on the company's site is titled on his stepping down as chief executive/, ", and has since stepped down, by the title of a later post on the company's site").replace(/ \(the pages read[^)]*\)/, "")], ["Raised", okay(field(c, "Money"))?.replace(" in the first tier", "").replace(/ \(page \d+\)/, "").replace(/^no round with a sum in USD/i, "No sum published")], ["Latest", fix.Now ?? now]];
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
  const s = w.startups, listed = data.origins_place.filter((q) => ["core", "in scope, not proven"].includes(q.status_v5)), first = (x: string) => (x === "Houston" ? 2 : x === "Texas" ? 1 : x === "not given" ? -1 : 0), spot = (q: (typeof data.origins_place)[number]) => (q.place === "Houston, Texas" ? "Houston" : q.place_group), groups = [...new Set(listed.map(spot))].map((g) => ({ g, of: listed.filter((q) => spot(q) === g) })).sort((a, b) => first(b.g) - first(a.g) || b.of.length - a.of.length || a.g.localeCompare(b.g)), big = groups.filter((q) => q.of.length > 1 && !(q.g in s.groups)), late = groups.filter((q) => !big.includes(q)), ordered = [...big, ...late].sort((a, b) => first(b.g) - first(a.g));
  const core = r.cards, short = Object.entries(s.why as Record<string, string>).map(([name, why]) => ({ name, why, part: why.startsWith("Annex") ? 2 : name === "Endurance Energy" ? 1 : 0 })).sort((a, b) => a.part - b.part), status = Object.fromEntries(data.companies_table.map((q) => [q.company, q.status_v5]));
  /** what each sells: the thesis's seed list for those in scope, the file of cards for the annex, the thesis's own line for the three with no card */
  const sells = (n: string) => { const f = (s.fix as Record<string, { Product?: string }>)[n]?.Product, seed = data.firstcheck_table.find((q) => q.company === n)?.what_it_sells, q = MORE.includes(n) ? undefined : card(n), t = LINE[n] ?? seed; return f ?? (t ? cap(degrees(t)) : q && !/^not given/.test(q.solution) ? `${cap(degrees(q.solution)).split(/(?<=[a-z)])[.;] |: /)[0]} [${q.solution_source}]` : ""); };
  const Row = ({ g, of }: { g: string; of: typeof data.origins_place }) => <div className="where" data-lead={g === "Houston" ? 1 : undefined}><p><b>{(s.groups as Record<string, string>)[g] ?? g}</b></p><p className="fig">{of.length}</p><div>{[...of].sort((a, b) => a.scope.localeCompare(b.scope)).map((q) => <Tag key={q.company} n={q.company} c={status[q.company] === "core" ? (g === "Houston" ? "red" : "ink") : undefined} />)}</div></div>;
  const scope = data.companies_table.filter((q) => !/^(annex|known)/.test(q.status_v5)), published = scope.filter((q) => Number(q.first_tier_usd_million) > 0).length, of27 = scope.length + MORE.length;
  const last = (q: (typeof data.companies_table)[number]) => (s.last as Record<string, string>)[q.company] ?? (/^none/.test(q.last_round_sum) ? "" : cap([/^no sum/.test(q.last_round_sum) ? "" : q.last_round_sum, okay(q.last_round_lead) ? `led by ${q.last_round_lead}` : "", /undated/.test(q.last_round_date) ? "no date given" : dated(q.last_round_date), /^no sum/.test(q.last_round_sum) ? "sum not given" : ""].filter(Boolean).join(", ")));
  const table = [...scope].sort((a, b) => Number(a.status_v5 !== "core") - Number(b.status_v5 !== "core"));
  return (
    <>
      <Opening head={s.head} deck={s.deck} />
      <Plate id="published" title={s.strip.title}><p className="fourteen of-36" role="img" aria-label={`${published} of ${of27} companies, in red`}>{Array.from({ length: of27 }, (_, i) => <i key={i} data-on={i < published ? 1 : undefined} />)}</p><div className="under-sixteen" style={{ gridTemplateColumns: `${published}fr ${of27 - published}fr` }}><p>{s.strip.yes}</p><p>{s.strip.no}</p></div></Plate>
      <section className="first-table"><h2 className="head">{s.tableHead}</h2><p className="body" style={{ margin: "8px 0 20px" }}>{s.tableNote} <T s={s.glanceNote} /></p><Ledger cap={s.tableHead} cols={s.cols} num={[4, 5]} say={[3]} group={{ col: 1, of: [...table.map((q) => q.segment.split(":")[0]), ...MORE.map(() => "Build and run the wells, with no card")], part: { at: table.findIndex((q) => q.status_v5 !== "core"), say: w.map.cols[2] } }} rows={table.map((q) => [<Co key={q.company} n={q.company} />, <>{q.segment}</>, (/open to us/.test(q.mw_contracted_or_furthest_project) && !(q.company in s.far) ? "" : <T key="far" s={cap(degrees((s.far as Record<string, string>)[q.company] ?? q.mw_contracted_or_furthest_project)).replace(/(\d) MW/g, `$1${NB}MW`)} />), last(q), q.first_tier_usd_million ? one(q.first_tier_usd_million) : "", /^\d{4}$/.test(String(q.founded)) ? q.founded : ""]).concat(MORE.map((n) => [<Co key={n} n={n} />, "", "", "", "", ""]))} /></section>
      <TableBand t={s.gaps} />
      <section className="band"><h2 className="head">{s.coreHead}</h2><p className="body" style={{ margin: "8px 0 20px" }}>{s.coreNote}</p><Fold n={core.length} rest={core.length} what="companies" say="Open every profile" className="co-cards">{core.map((c) => <Profile key={c.name} c={c} fix={(s.fix as Record<string, object>)[c.name]} />)}</Fold></section>
      <Band><Wide head={s.whereHead} text={[s.whereText]} />
      <div className="cols c-84"><Plate id="where" title={s.title} unit={s.unit} colors={s} source={<Src s={s.source} />}><div className="wheres">{ordered.map((q) => <Row key={q.g} {...q} />)}</div></Plate>
        <aside><h2 className="smallhead">{s.from.head}</h2><dl className="came">{s.from.of.map(([k, v]) => <div key={k}><dt><Co n={k} /></dt><dd><T s={v} /></dd></div>)}</dl><p className="note" style={{ marginTop: 10 }}>{s.from.note}</p></aside></div></Band>
      <section className="band"><h2 className="head">{s.shortHead}</h2><p className="body" style={{ margin: "8px 0 20px" }}><T s={s.shortNote} /></p><Ledger cap={s.shortHead} cols={s.edgeCols} say={[1, 2]} ids={short.map((c) => slug(c.name))} group={{ col: 9, of: short.map((c) => [w.map.cols[2], "Known by report only", "Annex: another business, in no count"][c.part]) }} rows={short.map((c) => [c.name, <T key="does" s={sells(c.name)} />, <T key="why" s={c.why.replace(/^Annex: /, "").replace(/^./, (q) => q.toUpperCase())} />])} /></section>
    </>
  );
}

export function Buyers({ w }: P) {
  const b = w.buyers, says = b.says.filter((_, i) => i !== 3), o = b.old, ops = [...data.fleet_operators].sort((a, c) => c.net_summer_mw - a.net_summer_mw), all = sum(ops.map((q) => q.net_summer_mw)), pct = (v: number) => Math.round((1000 * v) / all) / 10, four = ops.slice(0, 4).map((q) => pct(q.net_summer_mw));
  const parts = [...four, Math.round((100 - pct(sum(ops.slice(0, 4).map((q) => q.net_summer_mw)))) * 10) / 10].map((v, i) => ({ name: o.names[i], value: v, says: `${v.toFixed(1)}%`, color: i === 0 || i === 3 ? "cardinal" : i < 4 ? "ink" : "quiet" }));
  return (
    <>
      <Opening head={b.head} deck={b.deck} />
      <Plate id="contracts" head title={b.title} unit={b.unit} colors={b} source={<Src s={b.source} />}><Contracts lead="Google" of={data.contracts_buyers.map((q, i) => ({ seller: q.seller.replace(" (incumbent)", ""), one: i !== 1, group: q.in_niche_sum !== "yes" ? 2 : i === 1 ? 1 : 0, buyer: (b.names as Record<string, string>)[i] ?? q.buyer.replace("'s data centers", ""), mw: Number(q.mw), firm: q.in_niche_sum === "yes", runs: i === 1 ? board("in operation") : undefined, says: <T s={says[i]} />, upto: [4, 9].includes(i) ? "up to" : i === 5 ? "at least" : undefined })).filter((q) => q.mw > 0).sort((x, y) => Number(y.firm) - Number(x.firm) || Number(y.one) - Number(x.one) || y.mw - x.mw)} groups={b.groups} /></Plate>
      <Band><div className="cols c-57"><Story head={b.floor.head} text={b.floor.text} /><Plate id="prices" title={b.floor.title} unit={b.floor.unit} colors={b.floor} source={<Src s={b.floor.source} />}><Prices of={b.floor.rows.map(([name, lo, hi, c, note]) => ({ name: String(name), lo: Number(lo), hi: Number(hi), c: String(c), note: String(note) }))} /></Plate></div></Band>
      <Band><div className="cols c-57"><h2 className="head">{b.terms.head}</h2><ul className="plain">{b.terms.of.map((q) => <li key={q}><T s={q} /></li>)}</ul></div></Band>
      <Band><Wide head={b.risk.head} text={b.risk.text} /></Band>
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
