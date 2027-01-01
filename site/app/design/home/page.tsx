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
import { Wordmark } from "@/components/Wordmark";
import markets from "@/data/markets.json";
import { latestPrices, newest, storageUnits } from "@/lib/data";
import { todayPacific } from "@/lib/dailyrules";
import { utc } from "@/lib/format";
import { required } from "@/lib/supabase";
import { Edition } from "../front/Edition";
import { cards, day, fact, factSource, mapData, weekWords } from "./facts";
import type { SourceInfo } from "./pic";
import { Picture } from "./Picture";
import { Source } from "./Source";
import { Refresh, Tick } from "./Tick";
import { Wires } from "./Wires";
import "./home.css";

const serif = Source_Serif_4({ variable: "--f-serif", subsets: ["latin"], style: ["normal", "italic"], axes: ["opsz"] });
const sans = IBM_Plex_Sans({ variable: "--f-sans", subsets: ["latin"], weight: ["400", "500", "600"] });

// the newest prices refresh every 15 minutes (latest_prices); the rest of the page reads hourly or daily data
export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

/** The six tabs of the roadmap's menu (section 6b), each at its section's first page. About and Data are in the foot. */
const TABS: [string, string][] = [["Prices", "/board"], ["Grid", "/grid"], ["Build", "/map"], ["Tools", "/cost-of-power/battery"], ["News", "/research"], ["Learn", "/tour"]];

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

/** A card's size and its plate, by its place: the day's chart is the large one, on ink; the findings take two middles and five smalls. */
const SIZE = ["l", "m", "s", "s", "m", "s", "s", "s"], TONE = ["ink", "fog", "paper", "cardinal", "fog", "paper", "fog", "paper"];
const vars = (o: Record<string, string | number>) => o as CSSProperties;

export default async function Home() {
  const today = todayPacific(), five = await tiles();
  return (
    <div className={`hp ${serif.variable} ${sans.variable}`} data-design="home">
      <a href="#hp-fact" className="hp-skip">Skip to the lead</a>
      <header className="hp-head" data-home-head="1">
        <Edition day={today} />
        <nav aria-label="Sections"><ul>{TABS.map(([name, href]) => <li key={name}><a href={href}>{name}</a></li>)}</ul></nav>
        <a href="/ask" className="hp-ask"><span>Ask</span></a>
      </header>

      <section className="hp-first" aria-labelledby="hp-fact">
        <Wires data={mapData} weekWords={weekWords} />
        <div className="hp-lead">
          <h1 id="hp-fact" className="hp-fact">
            <span className="hp-l"><span>{fact.who}</span></span>{" "}
            <span className="hp-l"><span>{fact.verb} <span className="hp-count" style={vars({ "--to": fact.n })}><span>{fact.n}</span></span>%</span></span>{" "}
            <span className="hp-l"><span>{fact.after}</span></span>
          </h1>
          <Source id="fact" what={`${fact.who} ${fact.verb} ${fact.n}% ${fact.after}, ${weekWords}`} info={factSource} />
        </div>
      </section>

      <ul className="hp-tiles" aria-label="Right now">
        {five.map((t, i) => (
          <li key={t.id} className="hp-tile" style={vars({ "--i": i })}>
            <a href={t.href} className="hp-door" title={t.what}>
              <span className="t-label">{t.label}</span>
              <span className="t-fig">{t.figure ?? <span className="t-none">no data</span>}{t.figure !== null && <small>{t.unit}</small>}</span>
            </a>
            <Source id={`tile-${t.id}`} what={t.what} info={t.source} when={t.when} />
          </li>
        ))}
      </ul>

      <section className="hp-cards" aria-label="From the warehouse">
        {cards.map((c, i) => (
          <article key={c.id} className={`hc hc-${SIZE[i] ?? "s"} hc-${TONE[i] ?? "paper"}`}>
            <a href={c.href} className="hc-open">
              <div className="hc-frame"><div className="hc-plate" style={vars({ viewTransitionName: `hp-${c.id}` })}><Picture pic={c.pic} /></div></div>
              <p className="hc-say">{c.sentence}</p>
            </a>
            <p className="hc-meta"><time dateTime={c.date}>{day(c.date)}</time><Source id={`card-${c.id}`} what={c.sentence} info={c.source} /></p>
          </article>
        ))}
      </section>

      <footer className="hp-foot" data-home-foot="1">
        <Wordmark height={18} />
        <nav aria-label="About the warehouse"><a href="/about">About</a><a href="/data">Data</a></nav>
      </footer>
      <Refresh />
    </div>
  );
}
