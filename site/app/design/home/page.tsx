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
import { latestPrices, newest, storageUnits } from "@/lib/data";
import { utc } from "@/lib/format";
import { required } from "@/lib/supabase";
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

type Tile = { id: string; label: string; href: string; unit: string; figure: ReactNode | null; what: string; when: string; source: SourceInfo };

/** The five figures, each read from the live set on this render and checked by scripts/check-values.mjs under its key. A figure the
 *  live set does not hold reads "no data"; none is ever filled in. Power is Texas's: the grids whose prices are held show none here. */
async function tiles(): Promise<Tile[]> {
  const f = markets.fuels, TEXAS = "ercot:HB_HUBAVG";
  const [latest, gas, oil, demand, fleet] = await Promise.all([
    required(latestPrices),
    required(() => newest(f.table, "eia:henry_hub", f.variable)),
    required(() => newest(f.table, "eia:wti_cushing", f.variable)),
    required(() => newest("eia930_all_demand", "eia930:US48", "demand_mw")),
    required(storageUnits),
  ]);
  const p = latest.ok ? latest.data.find((r) => r.entity === TEXAS) : undefined;
  const op = fleet.ok ? fleet.data.filter((u) => u.status === "operating") : [], opMw = Math.round(op.reduce((a, u) => a + (u.capacity_mw ?? 0), 0) * 10) / 10, vintage = op.map((u) => u.vintage ?? "").sort().pop() ?? "";
  const EIA = "U.S. Energy Information Administration";
  return [
    { id: "power", label: "Texas power", href: "/prices?tab=ercot", unit: "/MWh", what: "Texas wholesale power, ERCOT's hub average, real time",
      figure: p ? <Num check={`latest_prices|${p.entity}|${p.variable}|${p.ts_utc}`} raw={p.value}><Tick text={usd(p.value)} /></Num> : null,
      when: p ? `the interval from ${utc(p.ts_utc)}` : "not held", source: { name: "Electric Reliability Council of Texas (ERCOT)", tables: ["latest_prices"], read: "" } },
    { id: "gas", label: "Natural gas", href: "/board", unit: "/MMBtu", what: "Natural gas at Henry Hub, daily spot price",
      figure: gas.ok && gas.data ? <Num check={`series|${f.table}|eia:henry_hub|${f.variable}|newest`} raw={gas.data.value}><Tick text={usd(gas.data.value)} /></Num> : null,
      when: gas.ok && gas.data ? day(gas.data.ts_utc) : "not held", source: { name: EIA, tables: [f.table], read: "" } },
    { id: "oil", label: "US oil", href: "/supply", unit: "/bbl", what: "Crude oil, WTI at Cushing, daily spot price",
      figure: oil.ok && oil.data ? <Num check={`series|${f.table}|eia:wti_cushing|${f.variable}|newest`} raw={oil.data.value}><Tick text={usd(oil.data.value)} /></Num> : null,
      when: oil.ok && oil.data ? day(oil.data.ts_utc) : "not held", source: { name: EIA, tables: [f.table], read: "" } },
    { id: "demand", label: "US demand", href: "/grid", unit: "GW", what: "Power in use across the Lower 48, the newest hour held",
      figure: demand.ok && demand.data ? <Num check="series|eia930_all_demand|eia930:US48|demand_mw|newest" raw={demand.data.value}><Tick text={gw(demand.data.value, 0)} /></Num> : null,
      when: demand.ok && demand.data ? `the hour from ${utc(demand.data.ts_utc)}` : "not held", source: { name: `${EIA}, Form EIA-930`, tables: ["eia930_all_demand"], read: "" } },
    { id: "batteries", label: "Batteries", href: "/storage", unit: "GW", what: "Batteries operating in the US, nameplate power, a few standby and out-of-service units among them",
      figure: fleet.ok && op.length ? <Num check="storage|mw|operating" raw={opMw}><Tick text={gw(opMw, 1)} /></Num> : null,
      when: vintage ? `EIA's list of ${monthOf(vintage)}` : "EIA's newest monthly list", source: { name: `${EIA}, monthly generator inventory (Form EIA-860M)`, tables: ["storage_capacity"], read: "" } },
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

/** Where the day's chart leaves room for its sentence: "top" when its line keeps to the lower half over the plot's left part, so the
 *  sentence can stand in the empty quarter above it; otherwise the sentence goes under the picture. Read from the chart's own points,
 *  with the floor Picture.tsx draws a line from. */
function roomOf(c: Card): "top" | "under" {
  // a two-sided picture is sorted, its bars running right at the top and left at the foot: its upper left is empty when enough
  // of its rows run right and the first that run left are short
  if (c.pic.type === "diverging") {
    const rows = [...c.pic.rows].sort((a, b) => b.value - a.value), far = Math.max(...rows.map((r) => Math.abs(r.value))), up = rows.filter((r) => r.value >= 0).length;
    const next = rows.slice(up, up + 2).every((r) => Math.abs(r.value) / far < 0.25);
    return up / rows.length >= 0.36 && next ? "top" : "under";
  }
  if (c.pic.type !== "line" && c.pic.type !== "area") return "under";
  const v = c.pic.points.map((p) => p.value), lo = Math.min(...v), hi = Math.max(...v), floor = c.pic.type === "line" && !c.pic.zero ? lo - (hi - lo) * 0.12 : Math.min(0, lo);
  const left = v.slice(0, Math.ceil(v.length * 0.46));
  return Math.max(...left.map((q) => (q - floor) / (hi - floor || 1))) < 0.5 ? "top" : "under";
}

/** One card: its picture (a link to the card's own page, stretched over the whole card), its sentence, its source mark. The card
 *  led by one figure has that figure before its picture, large; where the figure is a whole number it climbs from the line's first
 *  value as the line is drawn (home.css), the real figure holding its place under the counter. */
function CardOf({ c, form, extra }: { c: Card; form: Form; extra?: string }) {
  const fig = figureOf(c.pic), hot = c.pic.type === "slope" ? c.pic.rows.find((r) => r.label === (c.pic as { mark?: string }).mark) ?? c.pic.rows[0] : null;
  const whole = fig && hot ? /^(\d+)(\D*)$/.exec(fig.said) : null, climbs = whole && Number(whole[1]) === Math.round(hot!.b);
  return (
    <article data-home-card={c.id} className={`hc hc-${form}${extra ? ` ${extra}` : ""}`}>
      {form === "n" && fig && (climbs
        ? <b className="hc-num" aria-hidden="true"><span className="hc-cnt" style={vars({ "--from": Math.round(hot!.a), "--to": Math.round(hot!.b) })}><span>{whole![1]}</span></span>{whole![2]}</b>
        : <b className="hc-num" aria-hidden="true">{fig.said}</b>)}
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
  // the sheet under the first screen, in four weights: the day's chart across the page; then the briefs, small, on one line; then
  // the card led by one figure, on a band of ink; and the two-sided picture (or the last card) to close on, wide
  const feature = cards.find((c) => c.kind !== "chart" && formOf(c.pic, false) === "n"), rest = cards.filter((c) => c !== feature);
  const lead = rest[0], after = rest.slice(1), closer = after.find((c) => c.pic.type === "diverging") ?? (after.length > 2 ? after[after.length - 1] : undefined);
  const briefs = after.filter((c) => c !== closer);
  const formed = (c: Card, extra?: string) => <CardOf key={c.id} c={c} form={formOf(c.pic, c.kind === "chart")} extra={extra} />;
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
              <span className="t-fig">{t.figure ?? <span className="t-none">no data</span>}{t.figure !== null && <small>{t.unit}</small>}</span>
            </a>
            <Source id={`tile-${t.id}`} what={t.what} info={t.source} when={t.when} />
          </li>
        ))}
        </ul>
      </section>

      {lead && <section className="hp-sheet hp-top" data-home-cards="1" aria-label="From the warehouse">{formed(lead, `hc-first hc-room-${roomOf(lead)}`)}</section>}
      {briefs.length > 0 && <section className="hp-sheet hp-briefs" aria-label="In brief">{briefs.map((c) => formed(c))}</section>}
      {feature && <section className="hp-band" aria-label="One figure"><div className="hp-band-in">{formed(feature)}</div></section>}
      {closer && <section className="hp-sheet hp-close" aria-label="To close">{formed(closer, `hc-room-${roomOf(closer)}`)}</section>}

      <Foot />
      <Refresh />
    </div>
  );
}
