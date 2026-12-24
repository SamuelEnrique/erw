// Energy Research Warehouse (ERW) site, chain 1002 (session 44013): the pages of the geothermal thesis, each one composed argument. The
// words are data/thesis/next-generation-geothermal.pages.json; the figures come from the thesis's own data files; the
// profiles, the beliefs and the references are the thesis's own text (lib/thesis/reportmd.ts, readThesis).
import { Fragment, type ReactNode } from "react";
import { Plate } from "@/components/news/News";
import { plain, type Card, type ReportText } from "@/lib/thesis/reportmd";
import { tableOf } from "@/lib/thesis/paper";
import data from "@/data/thesis/next-generation-geothermal.data.json";
import type words from "@/data/thesis/next-generation-geothermal.pages.json";
import { Band, Opening, Story, Wide } from "../Pages";
import { Bar, Calendar, curly, Measure, Split, T } from "../Rows";
import { Contracts, Dates, Kilowatt, Lengths, Money, OneOf, Payback, Queue, Rounds, Shares, Wells, type Well } from "./Drawings";

export type G = typeof words;
export type Thesis = ReportText & { cards: Card[] };
type P = { r: Thesis; w: G };
const Src = ({ s }: { s: string }) => <T keep s={s} />;
const sum = (v: number[]) => Math.round(v.reduce((a, b) => a + b, 0) * 10) / 10;
export const slug = (n: string) => `co-${n.toLowerCase().replace(/[^a-z0-9]+/g, "-")}`;
const board = (what: string) => { const q = data.niche_scoreboard.find((x) => x.what.startsWith(what)); if (!q) throw new Error(`the scoreboard has no ${what}`); return Number(q.value); };
export const cap = (s: string) => s[0].toUpperCase() + s.slice(1);
/** a thesis's "(page 9)" names and opens that page here */
const NAMES: Record<string, [string, string]> = { 2: ["map", "The map"], 9: ["investors", "The investors"], 16: ["unknown", "Not known"] };
const Paged = ({ s }: { s: string }) => <>{s.split(/\(page (\d+)\)/).map((q, i) => (i % 2 ? <Fragment key={i}>(<a href={`#${NAMES[q]?.[0] ?? `section-${q}`}`}>{NAMES[q]?.[1] ?? `page ${q} of the full text`}</a>)</Fragment> : <T key={i} s={q} />))}</>;
const Co = ({ n }: { n: string }) => <a href={`#${slug(n)}`}>{n}</a>;
/** a page's headline, as the first page's index prints it */
const headOf = (w: G, k: string) => (w as unknown as Record<string, { head: string }>)[k].head;

/** the three shares of the niche that are one company, for the first page and for the tool's own front page */
export function OneCompany({ w, slim }: { w: G; slim?: boolean }) {
  const n = w.niche, inYear = data.capital_category.filter((q) => q.in_niche_total === "yes"), held = data.contracts_buyers.filter((q) => q.in_niche_sum === "yes"), fervo = (q: { who?: string; seller?: string }) => (q.who ?? q.seller ?? "").startsWith("Fervo");
  const nums = [[board("venture equity"), board("of it Fervo")], [sum(inYear.map((q) => q.usd_million)), sum(inYear.filter(fervo).map((q) => q.usd_million))], [sum(held.map((q) => q.mw)), sum(held.filter(fervo).map((q) => q.mw))]];
  return <OneOf slim={slim} name={n.one.name} rest={n.one.rest} rows={n.one.rows.map(([title, unit], i) => ({ title, unit, all: nums[i][0], one: nums[i][1], ...(i === 2 ? { runs: board("in operation"), says: n.one.runs } : {}) }))} />;
}
export function Niche({ w }: P) {
  const n = w.niche;
  return (
    <>
      <header className="splash-head"><h1 className="splash" tabIndex={-1}>{n.head}</h1></header>
      <div className="cols c-48 hero"><div>{n.deck.map((d) => <p key={d} className="deck"><T s={d} /></p>)}<div className="sides">{n.sides.map(([k, t]) => <div key={k}><h2 className="kicker">{k}</h2><p>{t}</p></div>)}</div></div>
        <Plate id="one" head title={n.one.title} source={<Src s={n.one.source} />}><OneCompany w={w} /></Plate></div>
      <Band><Wide head={n.why.head} text={n.why.text} /><Plate id="dates" title={n.why.title} unit={n.why.unit}><Dates of={n.why.dates.map((d) => ({ ...d, say: <T s={d.say} /> }))} /></Plate></Band>
      <Band><nav aria-label={n.insideHead}><h2 className="kicker">{n.insideHead}</h2><ul className="inside by-two">{n.inside.map(([k, name]) => <li key={k}><a href={`#${k}`}><span className="to">{name}</span><span className="t">{headOf(w, k)}</span></a></li>)}</ul></nav></Band>
      <Band><h2 className="kicker">Words used here</h2><dl className="gloss">{n.words.map(([k, v]) => <div key={k}><dt>{k}.</dt> <dd><T s={v} /></dd></div>)}</dl></Band>
    </>
  );
}

export function Map({ w }: P) {
  const m = w.map, places = [...new Set(data.map_segments.map((q) => q.segment))], money = (s: string) => sum(data.rounds_company.filter((q) => q.segment === s).map((q) => q.venture_equity_usd_million));
  const of = (s: string, scope: string) => data.map_segments.filter((q) => q.segment === s && q.scope === scope).map((q) => q.company), list = (a: string[]) => a.map((n) => <span key={n} className="nm"><Co n={n} /></span>);
  return (
    <>
      <Opening head={m.head} deck={m.deck} />
      <Plate id="shares-of" head title={m.bar.title} unit={m.bar.unit} source={<Src s={m.source} />}><Split name="chain" parts={m.bar.parts.map(([name, keys, color]) => { const v = sum(places.filter((s) => (keys as string).split("|").some((k) => s.startsWith(k))).map(money)); return { name: name as string, value: v, says: v.toLocaleString("en-US", { minimumFractionDigits: 1 }), color: color as string }; })} /></Plate>
      <Plate id="map" title={m.title} unit={m.unit}>
        <div className="chain"><div className="chain-row chain-heads" aria-hidden="true">{m.cols.map((c) => <span key={c}>{c}</span>)}</div>
          {places.map((s) => { const v = money(s), [head, low] = s.split(": "), kind = low ? cap(low) : "", near = (m.around as Record<string, string>)[s], core = of(s, "core"), edge = of(s, "edge"); return (
            <div key={s} className="chain-row"><div><h3>{kind ? <><span className="note">{head}: </span>{kind}</> : head}</h3>{near ? <p className="note">{near}</p> : null}</div>
              <p className="core" data-none={core.length ? undefined : 1}>{list(core)}</p><p className="edge" data-none={edge.length ? undefined : 1}>{edge.length ? <span className="only">At the edge: </span> : null}{list(edge)}</p>
              <p className="chain-sum">{v ? <><span className="only">{m.cols[3]}: </span><span className="fig">{v.toLocaleString("en-US", { minimumFractionDigits: 1 })}</span></> : <span className="note">{m.none}</span>}</p></div>); })}
        </div>
      </Plate>
      <div className="cols c-66 under">{m.text.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
    </>
  );
}

export function TheWells({ w }: P) {
  const x = w.wells, F = (s: string) => { const m = /(\d+) F/.exec(s); return m ? Number(m[1]) : 0; };
  const of: Well[] = data.wells_ladder.filter((q) => Number(q.depth_feet) > 0).map((q) => ({ who: q.company, what: q.well_or_project.replace(/^pilot/, "Pilot").replace(", its 3.0 design", ""), ft: Number(q.depth_feet), basis: ({ vertical: "down", measured: "measured" } as Record<string, string>)[q.kind_of_depth] ?? "", temp: F(q.temperature) ? `${/target/.test(q.temperature) ? "750°F target" : `${F(q.temperature)}°F`}` : "temperature not given", hot: F(q.temperature), days: q.days_to_depth ? `in ${q.days_to_depth} days` : "", now: q.what_it_is, plan: /target/.test(q.temperature) }));
  return (
    <>
      <Opening head={x.head} deck={x.deck} />
      <Plate id="wells" head title={x.title} unit={x.unit} source={<Src s={x.source} />}><Wells of={of} words={x} /></Plate>
      <div className="cols c-66 under">{x.text.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
      <p className="body" style={{ marginTop: 16 }}><T s={x.more} /></p>
    </>
  );
}

export function Trends({ w }: P) {
  const t = w.trends, q = t.queue, held = data.contracts_buyers.filter((c) => c.in_niche_sum === "yes");
  return (
    <>
      <Opening head={t.head} deck={t.deck} />
      <Plate id="lengths" head title={t.title} unit={t.unit} source={<Src s={t.source} />}><Lengths years={data.additions_annual.filter((y) => Number(y.year) <= 2025).map((y) => ({ year: Number(y.year), v: y.added_nameplate_mw, units: y.units }))} contracts={held.map((c, i) => ({ name: t.contracts[i], v: c.mw, run: 0 })).sort((a, b) => b.v - a.v).map((c, i) => ({ ...c, run: i ? 0 : board("in operation") }))} words={t} /></Plate>
      <Band><div className="cols c-48"><Story head={q.head} text={q.text} /><Plate id="queue" title={q.title} unit={q.unit} source={<Src s={q.source} />}><Queue of={data.queue_entered.map((e) => ({ name: String(e.entered), all: e.mw_requested, run: e.mw_operating, open: e.mw_still_open, gone: e.mw_withdrawn, n: e.requests }))} fleet={sum(data.fleet_operators.map((f) => f.net_summer_mw))} words={q} /></Plate></div></Band>
    </>
  );
}

export function Cost({ w }: P) {
  const c = w.cost, b = c.back, old = 340e6 / 105e3, rows = data.cost_kw.map((q) => q.usd_per_kw);
  const of = c.rows.map(([name, note, kind], i) => ({ name, note, kind: kind as "reported", v: rows[i] ?? Math.round(old) }));
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="kw" head title={c.title} unit={c.unit} source={<Src s={c.source} />}><Kilowatt of={of} /></Plate>
      <Band><Wide head={b.head} text={b.text} /><Plate id="back" title={b.title} unit={b.unit} source={<Src s={b.source} />}><Payback cost={rows[0]} target={rows[1]} fee={791} n={15} words={{ ...b, at: b.at as [string, string] }} /></Plate></Band>
      <Band><h2 className="head" style={{ marginBottom: 14 }}>{c.none.head}</h2><ul className="plain two-up">{c.none.of.map((q) => <li key={q}>{q}</li>)}</ul></Band>
    </>
  );
}

export function Capital({ w }: P) {
  const c = w.capital;
  const by = yearsMoney();
  const loan = data.capital_category.find((q) => q.category.startsWith("federal"))!.usd_million, price = data.fervo_shareprice, one = (s: string) => price.find((q) => q.series_or_price === s)!;
  const sales = [...["Series A", "Series B", "Series C-1", "Series D-1", "Series D-3", "Series E-1"].map((s) => ({ name: s, when: /^not/.test(one(s).when) ? "" : one(s).when, v: one(s).price_on_listed_share_basis_usd, kind: "private" as const })),
    ...([["offering price", "Listing", "14 May 2026"], ["lowest close", "Lowest close", "5 November 2026"], ["close", "Close", "23 December 2026"]] as const).map(([s, name, when]) => ({ name, when, v: one(s).price_on_listed_share_basis_usd, kind: "listed" as const }))];
  return (
    <>
      <Opening head={c.head} deck={c.deck} />
      <Plate id="money" head title={c.title} unit={c.unit} source={<Src s={c.source} />}><Money parts={by.map((v, i) => ({ name: c.parts[i][0], c: c.parts[i][1], v }))} loan={{ v: loan }} words={c} /></Plate>
      <div className="cols c-66 under">{c.out.map((q) => <p key={q} className="body"><T s={q} /></p>)}</div>
      <Band><Wide head={c.exit.head} text={c.exit.text} /><Plate id="shares" title={c.exit.title} unit={c.exit.unit} source={<Src s={c.exit.source} />}><Shares of={sales} word={c.exit.last} /></Plate></Band>
      <Band><div className="cols c-57"><Story head={c.rounds.head} text={c.rounds.text} /><Plate id="rounds" title={c.rounds.title} unit={c.rounds.unit} source={<Src s={c.rounds.source} />}><Rounds of={data.rounds_year.filter((q) => Number(q.year) >= 2021).map((q) => ({ year: Number(q.year), one: q.of_which_fervo_usd_million, rest: q.without_fervo_usd_million, n: q.rounds_counted }))} words={{ one: c.rounds.one, rest: c.rounds.all }} /></Plate></div></Band>
    </>
  );
}

/** the twelve months' money in five parts: Fervo's listing, Fervo's project debt, other project debt, venture rounds, Form D */
export function yearsMoney() {
  const of = (k: string, w: (q: (typeof data.capital_category)[number]) => boolean = () => true) => sum(data.capital_category.filter((q) => q.in_niche_total === "yes" && q.category === k && w(q)).map((q) => q.usd_million)), fervo = (q: { who: string }) => q.who.startsWith("Fervo");
  return [of("listed shares"), of("project debt", fervo), of("project debt", (q) => !fervo(q)), of("venture rounds"), of("Form D offerings")];
}
export const nabors = () => data.investors_multi.find((q) => q.investor === "Nabors Industries")!.which_companies.split("; ");
export const costs = () => data.cost_kw.map((q) => q.usd_per_kw);
export const coreOf = () => [...new Set(data.map_segments.map((q) => q.segment))].map((g) => ({ place: g.replace(/^Build and run the wells: /, ""), of: data.map_segments.filter((q) => q.segment === g && q.scope === "core").map((q) => q.company) })).filter((q) => q.of.length);
const Tag = ({ n, c }: { n: string; c?: string }) => <a className="tag" data-c={c} href={`#${slug(n)}`}>{n}</a>;
export function Investors({ w }: P) {
  const v = w.investors, kinds = v.kinds as Record<string, string>, rows = data.investors_multi.map((q) => ({ name: q.investor, kind: kinds[q.investor], pub: /government/i.test(q.kind_of_money), of: q.which_companies.split("; ") })).sort((a, b) => b.of.length - a.of.length);
  const List = ({ pub }: { pub: boolean }) => <div className="named">{rows.filter((q) => q.pub === pub).map((q, i) => <div key={q.name} data-lead={!pub && !i ? 1 : undefined}><p><b>{q.name}</b>{q.kind ? <span className="note">{q.kind}</span> : null}</p><p className="fig">{q.of.length}</p><p className="tags">{q.of.map((n) => <Tag key={n} n={n} c={!pub && !i ? "red" : undefined} />)}</p></div>)}</div>;
  return (
    <>
      <Opening head={v.head} deck={v.deck} />
      <Plate id="matrix" head title={v.title} unit={v.unit} source={<Src s={v.source} />}><List pub={false} /><h3 className="smallhead" style={{ marginTop: 26 }}>{v.publicHead}</h3><List pub /></Plate>
      <Band><div className="cols ruled c-444">{v.text.map(([h, t]) => <Story key={h} head={h} text={t} />)}</div><p className="note" style={{ marginTop: 18 }}>{v.floor}</p></Band>
    </>
  );
}

const NONE = /^(No total\. )?(Not given|None named)[^.]*\.?$/;
const field = (c: Card, k: string) => c.fields.find((f) => f.k === k)?.x;
/** a field with something in it; what no page gives is said once, at the profile's foot */
const has = (c: Card, k: string) => { const x = field(c, k); return x && !NONE.test(x) ? x.replace(/^No total\. /, "") : undefined; };
function Profile({ c }: { c: Card }) {
  const [place, ...rest] = c.tag.split(/\. /), now = has(c, "Where it stands");
  return (
    <article className="co-card" id={slug(c.name)} tabIndex={-1}>
      <p className="co-place">{cap(place.replace(/^Build and run the wells: /, ""))}</p><h3>{c.name}</h3><p className="co-says">{rest.join(". ")}</p>
      <dl>{["Problem", "Solution", "Founders", "Raised"].map((k) => { const x = has(c, k); return x ? <div key={k}><dt>{k}</dt><dd><T s={x} /></dd></div> : null; })}{now ? <div><dt>Now</dt><dd><T s={now} /></dd></div> : null}</dl>
      <dl className="facts">{["Founded", "Place", "People"].map((k) => { const x = has(c, k); return x ? <div key={k}><dt>{k}</dt><dd><T s={x.replace(/\.$/, "")} /></dd></div> : null; })}</dl>
    </article>
  );
}
/** the core on one screen, before the profiles: a line a company */
function Glance({ core, s }: { core: Card[]; s: G["startups"] }) {
  const money = (n: string) => data.rounds_company.find((q) => q.company === n)?.venture_equity_usd_million ?? 0, short = (x?: string) => (x ? plain(x).replace(/\s*\[[^\]]*\]/g, "").replace(/[.;,].*$/, "") : "");
  return <table className="glance"><caption className="sr">{s.coreHead}</caption><thead><tr>{s.cols.map((h) => <th key={h} scope="col">{h}</th>)}</tr></thead><tbody>{core.map((c) => { const [place, ...rest] = c.tag.split(/\. /), v = money(c.name), when = short(has(c, "Founded")), at = has(c, "Place"); return (
    <tr key={c.name}><th scope="row"><Co n={c.name} /></th><td>{cap(place.replace(/^Build and run the wells: /, ""))}</td><td className="g-says">{rest.join(". ")}</td><td className="fig">{v ? v.toLocaleString("en-US", { minimumFractionDigits: 1 }) : ""}</td><td className="fig">{/^\d{4}$/.test(when) ? when : ""}</td><td>{at ? plain(at).replace(/\s*\[[^\]]*\]/g, "").replace(/\.$/, "").split(/;/)[0] : ""}</td></tr>); })}</tbody></table>;
}
export function Startups({ r, w }: P) {
  const s = w.startups, groups = [...new Set(data.origins_place.map((q) => q.place_group))].map((g) => ({ g, of: data.origins_place.filter((q) => q.place_group === g) })).sort((a, b) => b.of.length - a.of.length || a.g.localeCompare(b.g)), big = groups.filter((q) => q.of.length > 1 && !/^(not given|outside)/i.test(q.g)), late = groups.filter((q) => !big.includes(q));
  const core = r.cards.filter((c) => !c.edge), edge = r.cards.filter((c) => c.edge);
  const Row = ({ g, of }: { g: string; of: typeof data.origins_place }) => <div className="where" data-lead={g === "Texas" ? 1 : undefined}><p><b>{(w.startups.groups as Record<string, string>)[g] ?? g}</b></p><p className="fig">{of.length}</p><div>{[...of].sort((a, b) => a.scope.localeCompare(b.scope)).map((q) => <Tag key={q.company} n={q.company} c={q.scope === "core" ? (g === "Texas" ? "red" : "ink") : undefined} />)}</div></div>;
  return (
    <>
      <Opening head={s.head} deck={s.deck} />
      <div className="cols c-84"><Plate id="where" head title={s.title} unit={s.unit} source={<Src s={s.source} />}><div className="wheres">{[...big, ...late].map((q) => <Row key={q.g} {...q} />)}</div></Plate>
        <aside><h2 className="smallhead">{s.from.head}</h2><dl className="came">{s.from.of.map(([k, v]) => <div key={k}><dt><Co n={k} /></dt><dd><T s={v} /></dd></div>)}</dl><p className="note" style={{ marginTop: 10 }}>{s.from.note}</p></aside></div>
      <section className="band"><h2 className="head">{s.coreHead}</h2><p className="body" style={{ margin: "8px 0 20px" }}>{s.coreNote}</p><Glance core={core} s={s} /><p className="note" style={{ margin: "10px 0 34px" }}><T s={s.glanceNote} /></p><div className="co-cards">{core.map((c) => <Profile key={c.name} c={c} />)}</div></section>
      <section className="band"><h2 className="head" style={{ marginBottom: 20 }}>{s.edgeHead}</h2><div className="co-edge">{edge.map((c) => { const [place, why, ...rest] = c.tag.split(/(?<=\.) /); return (
        <article key={c.name} id={slug(c.name)} tabIndex={-1}><p className="co-place">{cap(place.replace(/\.$/, "").replace(/^Build and run the wells: /, ""))}</p><h3>{c.name}</h3><p className="co-why">{[why, ...rest].join(" ")}</p>{c.fields.filter((f) => !NONE.test(f.x)).map((f) => <p key={f.k} className="co-line">{f.k === "Problem and solution" ? null : <><b>{f.k === "Where it stands" ? "Now" : f.k}.</b> </>}<T s={f.x} /></p>)}</article>); })}</div></section>
    </>
  );
}

export function Buyers({ w }: P) {
  const b = w.buyers, o = b.old, ops = [...data.fleet_operators].sort((a, c) => c.net_summer_mw - a.net_summer_mw), all = sum(ops.map((q) => q.net_summer_mw)), pct = (v: number) => Math.round((1000 * v) / all) / 10, four = ops.slice(0, 4).map((q) => pct(q.net_summer_mw));
  const parts = [...four, Math.round((100 - pct(sum(ops.slice(0, 4).map((q) => q.net_summer_mw)))) * 10) / 10].map((v, i) => ({ name: o.names[i], value: v, says: `${v.toFixed(1)}%`, color: i < 4 ? "ink" : "quiet" }));
  return (
    <>
      <Opening head={b.head} deck={b.deck} />
      <Plate id="contracts" head title={b.title} unit={b.unit} source={b.source}><Contracts lead="Google" of={data.contracts_buyers.map((q, i) => ({ seller: q.seller.replace(" (incumbent)", ""), buyer: q.buyer.replace("'s data centers", ""), mw: q.mw, firm: q.in_niche_sum === "yes", runs: i === 1 ? board("in operation") : undefined, says: <T s={b.says[i]} />, upto: [5, 8].includes(i) ? "up to" : i === 6 ? "about" : undefined })).sort((x, y) => Number(y.firm) - Number(x.firm) || y.mw - x.mw)} /></Plate>
      <Band><Wide head={o.head} text={o.text} /><Plate id="fleet" title={o.title} unit={o.unit} source={<Src s={o.source} />}><Split parts={parts} name="fleet" /></Plate></Band>
    </>
  );
}

export function Believe({ r, w }: P) {
  const b = w.believe, t = tableOf(r, 15, "The belief", "Evidence for", "Evidence against"), col = (h: string, x: ReactNode) => <div><p className="only">{h}</p><p className="cell">{x}</p></div>;
  return (
    <><Opening head={b.head} deck={b.deck} />
      <div><div className="belief four heads" aria-hidden="true" data-heads="1">{b.cols.map((c) => <span key={c}>{c}</span>)}</div>
        {t.rows.map((q, i) => { const name = curly(plain(q[0]).replace(/^\d+\. /, "").replace(/\.$/, "")); return <section key={name} className="belief four" aria-label={name}><div><h2 className="subhead" style={{ fontSize: 22 }}><span className="n">{i + 1}</span>{name}</h2></div>{col(b.cols[1], <Paged s={q[1]} />)}{col(b.cols[2], <Paged s={q[2]} />)}{col(b.cols[3], <Paged s={q[3]} />)}</section>; })}</div>
      <p className="body" style={{ marginTop: 22 }}>{b.note}</p></>
  );
}

export function Unknown({ w }: P) {
  const u = w.unknown;
  return (
    <>
      <Opening head={u.head} deck={u.deck} />
      <Plate id="calendar" head title={u.title} unit={u.unit}><Calendar of={u.of} open /></Plate>
      <Band><div className="cols c-57"><div><h2 className="head">{u.gave.head}</h2><ul className="plain" style={{ marginTop: 14 }}>{u.gave.none.map((q) => <li key={q}>{q}</li>)}</ul></div>
        <Plate id="gave" title={u.gave.title}><Measure name="gave" of={29} filled rows={u.gave.rows.map(([k, v]) => ({ name: String(k), v: Number(v), say: `${v} of 29`, color: "ink" }))} /></Plate></div></Band>
      <Band><Wide head={u.shut.head} text={u.shut.text} /></Band>
    </>
  );
}
