// Chain 1017 (session 49600): the new home page, as a preview at /design/home. It replaces nothing: "/" is the page it was. The roadmap
// of 31 December 2026 (docs/reviews/review-2026-12-31-design-roadmap.md, section 6a): version A's first screen with version B's cards.
// First screen: one fact over the map playing the week, a play control, five live figures that are doors into tools. Second screen:
// the day's chart and approved findings as cards in three sizes, each one sentence and one picture. 300 words at most; no sources
// section: each figure carries a mark that opens its source card (Source.tsx). The head (the mark and today's Pacific date at the top
// left, six tabs, Ask) is this page's only. Words and figures: facts.ts. Looks and motion: home.css.
import type { CSSProperties, ReactNode } from "react";
import type { Metadata } from "next";
import { IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import { Num } from "@/components/Num";
import markets from "@/data/markets.json";
import { daysAgo, latestPrices, newest, renderTime, series, storageUnits, type SeriesRow } from "@/lib/data";
import { utc } from "@/lib/format";
import { attempt, required } from "@/lib/supabase";
import { todayPacific } from "@/lib/dailyrules";
import { cards, day, fact, factSource, factWhen, mapData, weekWords, type Card } from "./facts";
import { Foot, Head } from "./Head";
import { figureOf, formOf, type Form, type SourceInfo } from "./pic";
import { Picture } from "./Picture";
import { Source, SourceCard, SourceMark } from "./Source";
import { Refresh, Tick } from "./Tick";
import { Wires } from "./Wires";
import "./home.css";

const serif = Source_Serif_4({ variable: "--f-serif", subsets: ["latin"], style: ["normal", "italic"], axes: ["opsz"] });
const sans = IBM_Plex_Sans({ variable: "--f-sans", subsets: ["latin"], weight: ["400", "500", "600"] });

// the newest prices refresh every 15 minutes (latest_prices); the rest of the page reads hourly or daily data
export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

const MINUS = String.fromCharCode(0x2212);
const usd = (v: number) => `${v < 0 ? MINUS : ""}$${Math.abs(v).toFixed(2)}`;
const gw = (mw: number, places: number) => (mw / 1000).toLocaleString("en-US", { minimumFractionDigits: places, maximumFractionDigits: places });
const monthOf = (ym: string) => `${["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][Number(ym.slice(5, 7)) - 1]} ${ym.slice(0, 4)}`;

type Trail = { values: number[]; span: string };
type Tile = { id: string; label: string; href: string; unit: string; figure: ReactNode | null; what: string; when: string; source: SourceInfo; trail: Trail | null };

/** A figure's recent run as a small line with no number on it: which way it has been going. Drawn only from rows the live set holds. */
function Spark({ values }: { values: number[] }) {
  const lo = Math.min(...values), hi = Math.max(...values), n = values.length;
  const pt = (v: number, i: number) => `${((i / (n - 1)) * 80 + 2).toFixed(1)},${(17 - ((v - lo) / (hi - lo || 1)) * 14).toFixed(1)}`;
  const [ex, ey] = pt(values[n - 1], n - 1).split(",");
  return <svg className="t-spark" viewBox="0 0 84 20" width="84" height="20" aria-hidden="true" focusable="false"><polyline points={values.map(pt).join(" ")} /><circle cx={ex} cy={ey} r="2" /></svg>;
}
/** The values of a run in time order, thinned to sixty at most; null when the read failed or holds fewer than eight. A trail is an
 *  ornament to a figure: its read may fail without failing the page (attempt), where the figure's own may not (required). */
function trailOf(r: { ok: true; data: SeriesRow[] } | { ok: false; reason: string }, last?: { ts_utc: string; value: number }): Trail | null {
  if (!r.ok) return null;
  const rows = [...r.data].sort((a, b) => a.ts_utc.localeCompare(b.ts_utc)).filter((x) => typeof x.value === "number" && Number.isFinite(x.value));
  if (rows.length < 8) return null;
  // the figure itself ends its line when it is newer than the run's last row (a table loaded daily under a price read every 15 minutes)
  const later = last && Date.parse(last.ts_utc) > Date.parse(rows[rows.length - 1].ts_utc) ? last : null;
  const step = Math.ceil(rows.length / 60), v = rows.filter((_, i) => i % step === (rows.length - 1) % step).map((x) => x.value);
  const from = day(rows[0].ts_utc), to = day((later ?? rows[rows.length - 1]).ts_utc);
  return { values: later ? [...v, later.value] : v, span: from === to ? `the line: ${from}` : `the line: ${from} to ${to}` };
}

/** The five figures, each read from the live set on this render and checked by scripts/check-values.mjs under its key. A figure the
 *  live set does not hold reads "no data"; none is ever filled in. Power is Texas's: the grids whose prices are held show none here. */
async function tiles(): Promise<Tile[]> {
  const f = markets.fuels, TEXAS = "ercot:HB_HUBAVG", rt = markets.isos.find((m) => m.main === TEXAS)?.rt, now = renderTime();
  const [latest, gas, oil, demand, fleet, powerRun, gasRun, oilRun, demandRun] = await Promise.all([
    required(latestPrices),
    required(() => newest(f.table, "eia:henry_hub", f.variable)),
    required(() => newest(f.table, "eia:wti_cushing", f.variable)),
    required(() => newest("eia930_all_demand", "eia930:US48", "demand_mw")),
    required(storageUnits),
    attempt(() => (rt ? series(rt.table, { entity: TEXAS, variable: rt.variable, market: rt.market, since: daysAgo(3, now) }) : Promise.resolve([]))),
    attempt(() => series(f.table, { entity: "eia:henry_hub", variable: f.variable, since: daysAgo(60, now) })),
    attempt(() => series(f.table, { entity: "eia:wti_cushing", variable: f.variable, since: daysAgo(60, now) })),
    attempt(() => series("eia930_all_demand", { entity: "eia930:US48", variable: "demand_mw", since: daysAgo(7, now) })),
  ]);
  const p = latest.ok ? latest.data.find((r) => r.entity === TEXAS) : undefined;
  const op = fleet.ok ? fleet.data.filter((u) => u.status === "operating") : [], opMw = Math.round(op.reduce((a, u) => a + (u.capacity_mw ?? 0), 0) * 10) / 10, vintage = op.map((u) => u.vintage ?? "").sort().pop() ?? "";
  const EIA = "U.S. Energy Information Administration";
  return [
    { id: "power", label: "Texas power", href: "/prices?tab=ercot", unit: "/MWh", what: "Texas wholesale power, ERCOT's hub average, real time",
      figure: p ? <Num check={`latest_prices|${p.entity}|${p.variable}|${p.ts_utc}`} raw={p.value}><Tick text={usd(p.value)} /></Num> : null,
      when: p ? `the interval from ${utc(p.ts_utc)}` : "not held", source: { name: "Electric Reliability Council of Texas (ERCOT)", tables: ["latest_prices"], read: "" }, trail: trailOf(powerRun, p ? { ts_utc: p.ts_utc, value: p.value } : undefined) },
    { id: "gas", label: "Natural gas", href: "/board", unit: "/MMBtu", what: "Natural gas at Henry Hub, daily spot price",
      figure: gas.ok && gas.data ? <Num check={`series|${f.table}|eia:henry_hub|${f.variable}|newest`} raw={gas.data.value}><Tick text={usd(gas.data.value)} /></Num> : null,
      when: gas.ok && gas.data ? day(gas.data.ts_utc) : "not held", source: { name: EIA, tables: [f.table], read: "" }, trail: trailOf(gasRun) },
    { id: "oil", label: "US oil", href: "/supply", unit: "/bbl", what: "Crude oil, WTI at Cushing, daily spot price",
      figure: oil.ok && oil.data ? <Num check={`series|${f.table}|eia:wti_cushing|${f.variable}|newest`} raw={oil.data.value}><Tick text={usd(oil.data.value)} /></Num> : null,
      when: oil.ok && oil.data ? day(oil.data.ts_utc) : "not held", source: { name: EIA, tables: [f.table], read: "" }, trail: trailOf(oilRun) },
    { id: "demand", label: "US demand", href: "/grid", unit: "GW", what: "Power in use across the Lower 48, the newest hour held",
      figure: demand.ok && demand.data ? <Num check="series|eia930_all_demand|eia930:US48|demand_mw|newest" raw={demand.data.value}><Tick text={gw(demand.data.value, 0)} /></Num> : null,
      when: demand.ok && demand.data ? `the hour from ${utc(demand.data.ts_utc)}` : "not held", source: { name: `${EIA}, Form EIA-930`, tables: ["eia930_all_demand"], read: "" }, trail: trailOf(demandRun) },
    { id: "batteries", label: "Batteries", href: "/storage", unit: "GW", what: "Batteries operating in the US, nameplate power, a few standby and out-of-service units among them",
      figure: fleet.ok && op.length ? <Num check="storage|mw|operating" raw={opMw}><Tick text={gw(opMw, 1)} /></Num> : null,
      when: vintage ? `EIA's list of ${monthOf(vintage)}` : "EIA's newest monthly list", source: { name: `${EIA}, monthly generator inventory (Form EIA-860M)`, tables: ["storage_capacity"], read: "" }, trail: null },
  ];
}

const vars = (o: Record<string, string | number>) => o as CSSProperties;

const NBSP = String.fromCharCode(0xa0);
/** Pairs a line may not break inside: "USD 6.29", "14 to 20 December", "362 kg". The same words, joined by spaces that do not break. */
const tied = (s: string) => s.replace(/\b(USD) (?=\d)/g, `$1${NBSP}`).replace(/(\d) to (\d+) (?=[A-Z])/g, `$1${NBSP}to${NBSP}$2${NBSP}`).replace(/(\d) (?=[A-Z][a-z]+\b[,.]?( |$))/g, `$1${NBSP}`).replace(/(\d) (?=(kg|MW|percent)\b)/g, `$1${NBSP}`);
/** A card's sentence as approved, with the one figure its picture is about set in the picture's own strong colour: the whole word
 *  that holds the figure is marked (its closing comma or full stop left outside), so no word is added, cut or split. */
function Said({ text, figure }: { text: string; figure?: string }) {
  const words = text.split(" "), is = figure ? new RegExp(`^\\D*${figure.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}\\D*$`) : null;
  const parts = words.map((w) => /^([(]*)(.*?)([.,;:)]*)$/.exec(w) ?? ["", "", w, ""]), at = is ? parts.findIndex((p) => is.test(p[2])) : -1;
  if (at < 0) return <>{tied(text)}</>;
  const before = words.slice(0, at).join(" "), after = words.slice(at + 1).join(" "), next = /^(kg|MW|percent)\b/.test(after) ? NBSP : " ";
  return <>{before && `${tied(before)}${/USD$/.test(before) ? NBSP : " "}`}{parts[at][1]}<b className="hc-fig">{parts[at][2]}</b>{parts[at][3]}{after && `${next}${tied(after)}`}</>;
}

/** One card: its picture (a link to the card's own page, stretched over the whole card), its sentence, its source mark. The card
 *  led by one figure has that figure before its picture, large. */
function CardOf({ c, form }: { c: Card; form: Form }) {
  const fig = figureOf(c.pic);
  return (
    <article data-home-card={c.id} className={`hc hc-${form}`}>
      {form === "n" && fig && <b className="hc-num" aria-hidden="true">{fig.said}</b>}
      <a href={c.href} className="hc-open" aria-labelledby={`say-${c.id}`}>
        <div className="hc-frame"><div className="hc-plate" style={vars({ viewTransitionName: `hp-${c.id}` })}><Picture pic={c.pic} /></div></div>
      </a>
      <p className="hc-say" style={vars({ viewTransitionName: `hp-say-${c.id}` })}><span id={`say-${c.id}`}><Said text={c.sentence} figure={fig?.digits} /></span><SourceMark id={`card-${c.id}`} what={c.sentence} /></p>
      <SourceCard id={`card-${c.id}`} what={`${day(c.date)} ${c.date.slice(0, 4)}`} info={c.source} />
    </article>
  );
}

export default async function Home() {
  const five = await tiles(), when = factWhen(todayPacific());
  const said = `${fact.who} ${fact.verb} ${fact.n}% ${fact.after}${when ? ` ${when}` : ""}`;
  // the sheet under the first screen: the card led by one figure takes the ink band; the day's chart and the next card stand over
  // it; of the rest, the two-sided picture (or the first) stands tall beside the others
  const feature = cards.find((c) => c.kind !== "chart" && formOf(c.pic, false) === "n"), rest = cards.filter((c) => c !== feature);
  const over = rest.slice(0, 2), under = rest.slice(2), tall = under.find((c) => c.pic.type === "diverging") ?? under[0];
  const formed = (c: Card) => <CardOf key={c.id} c={c} form={formOf(c.pic, c.kind === "chart")} />;
  return (
    <div className={`hp ${serif.variable} ${sans.variable}`} data-design="home">
      <a href="#hp-fact" className="hp-skip">Skip to the lead</a>
      <Head />

      <section className="hp-first" aria-labelledby="hp-fact">
        <Wires data={mapData} weekWords={weekWords} />
        <div className="hp-lead">
          <h1 id="hp-fact" className="hp-fact" aria-label={`${said}.`}>
            <span className="hp-l"><span>{fact.who} {fact.verb}</span></span>{" "}
            <span className="hp-l"><span><span className="hp-figure"><span className="hp-count" style={vars({ "--to": fact.n })}><span>{fact.n}</span></span>%</span> {fact.after}{!when && <SourceMark id="fact" what={said} />}</span></span>
            {when && <>{" "}<span className="hp-l"><span>{when}<SourceMark id="fact" what={said} /></span></span></>}
          </h1>
          <SourceCard id="fact" what={`${said} (${weekWords})`} info={factSource} />
        </div>
        <ul className="hp-tiles" aria-label="Right now">
        {five.map((t) => (
          <li key={t.id} className="hp-tile">
            <a href={t.href} className="hp-door" title={t.what}>
              <span className="t-label">{t.label}</span>
              {t.figure !== null && t.trail && <Spark values={t.trail.values} />}
              <span className="t-fig">{t.figure ?? <span className="t-none">no data</span>}{t.figure !== null && <small>{t.unit}</small>}</span>
            </a>
            <Source id={`tile-${t.id}`} what={t.what} info={t.source} when={t.trail ? `${t.when}; ${t.trail.span}` : t.when} />
          </li>
        ))}
        </ul>
      </section>

      <section className="hp-cards hp-over" data-home-cards="1" aria-label="From the warehouse">{over.map(formed)}</section>
      {feature && <section className="hp-band" aria-label="One figure"><div className="hp-band-in">{formed(feature)}</div></section>}
      {under.length > 0 && <section className="hp-cards hp-under" aria-label="More from the warehouse">{[tall, ...under.filter((c) => c !== tall)].map(formed)}</section>}

      <Foot />
      <Refresh />
    </div>
  );
}
