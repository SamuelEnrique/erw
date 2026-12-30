// Chain 985 (session 33001): the home page, direction B, "One hundred squares". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import home from "@/data/design985/home.json";
import { facts, n0 } from "../_lib/facts";
import { Character, Counts, H2, PricesNow, doors } from "../_lib/parts";
import { Hundred, type Source } from "./Hundred";

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Home, direction B | ERW" }, robots: { index: false, follow: false } };

const by = home.day.by as Record<string, (number | null)[]>;
/** one source's megawatts an hour, from EIA's own columns; an hour below zero (a plant drawing more than it makes) counts as none */
const add = (...ids: string[]) => Array.from({ length: 24 }, (_, i) => Math.max(0, ids.reduce((a, id) => a + (by[id]?.[i] ?? 0), 0)));
// the order is the block's, from its bottom row up
const SOURCES: Source[] = [
  { id: "nuclear", name: "Nuclear", made: "Reactors made", mw: add("nuclear") },
  { id: "coal", name: "Coal", made: "Coal made", mw: add("coal") },
  { id: "gas", name: "Natural gas", made: "Gas made", mw: add("natural_gas") },
  { id: "water", name: "Hydro", made: "Falling water made", mw: add("hydro") },
  { id: "other", name: "Everything else", made: "Everything else made", mw: add("oil", "geothermal", "other") },
  { id: "wind", name: "Wind", made: "The wind made", mw: add("wind", "wind_with_battery") },
  { id: "sun", name: "Solar", made: "The sun made", mw: add("solar", "solar_with_battery") },
];
const BATTERY = Array.from({ length: 24 }, (_, i) => by.battery?.[i] ?? 0);

const WHO = [
  { id: "datacenters", who: "You are siting a datacenter", needs: "What a flat load pays, grid by grid, before anyone quotes you." },
  { id: "grid", who: "You trade or run power", needs: "Demand, supply and the flows between grids, an hour at a time." },
  { id: "research", who: "You are writing about energy", needs: "One checked finding a day, with the table under it." },
  { id: "ask", who: "You teach it, or study it", needs: "A question in plain words, and the tables that answer it." },
  { id: "thesis", who: "You are backing a company", needs: "A market report on one niche, every claim beside its source." },
];

export default async function HomeB() {
  const f = await facts(), D = Object.fromEntries(doors(f).map((d) => [d.id, d]));
  const sun = SOURCES[SOURCES.length - 1].mw, noon = Math.max(...sun);
  return (
    <Brand>
      <div className="flex flex-col gap-14" data-design="home-b">
        <div className="flex flex-col gap-7">
          <header className="grid items-end gap-x-14 gap-y-3 border-b border-rule pb-5 lg:grid-cols-[minmax(0,456px)_minmax(0,1fr)]">
            <h1 className="m-0">The US energy system, with its sources showing.</h1>
            <div>
              <p className="m-0 max-w-[62ch] text-base">The Energy Research Warehouse is for whoever gets asked where the number came from: developers, traders, lenders, regulators, reporters and students.</p>
              <p className="m-0 mt-1 text-xs text-muted"><Counts f={f} /></p>
            </div>
          </header>
          <Hundred date={home.day.date} sources={SOURCES} battery={BATTERY}
            source={<>Shares are of what generators made in the hour, rounded so that the squares come to a hundred. Source: EIA, Form EIA-930, table eia930_all_generation, the newest whole Eastern day held. <Link href="/grid">Every grid, every hour</Link></>} />
        </div>

        <section aria-labelledby="who" className="border-t border-rule pt-4">
          <h2 id="who" className={H2}>Start from what you do</h2>
          <ul className="m-0 mt-3 list-none border-t border-ink p-0">
            {WHO.map((w) => { const d = D[w.id]; return (
              <li key={w.id} className="grid gap-x-8 gap-y-1 border-b border-rule py-4 sm:grid-cols-[minmax(0,1.1fr)_minmax(0,1.4fr)_minmax(0,1fr)]">
                <p className="m-0 font-serif text-xl font-semibold leading-snug">{w.who}</p>
                <p className="m-0 text-sm">{w.needs} <Link href={d.href}>{d.title === "The grid" ? "Open the grid" : `Open ${d.title}`}</Link></p>
                <div className="sm:text-right"><p className="m-0 font-mono text-sm">{d.figure}</p><p className="m-0 mt-0.5 text-xs text-muted sm:ml-auto">{d.what}</p></div>
              </li>
            ); })}
          </ul>
        </section>

        <PricesNow f={f} />

        <section aria-labelledby="ask" className="grid items-end gap-x-14 gap-y-8 border-t border-rule pt-8 lg:grid-cols-[minmax(0,456px)_minmax(0,1fr)]">
          <Character size={96}>
            <h2 id="ask" className={H2}>Ask ERW</h2>
            <p className="m-0 mt-1 text-sm">It answers from the tables, names the ones it used, and says so when it does not hold the answer.</p>
          </Character>
          <ul className="m-0 list-none border-t border-ink p-0">
            {f.questions.slice(2, 6).map((q) => <li key={q.question} className="border-b border-rule py-2.5 text-sm"><Link href="/ask">{q.question}</Link></li>)}
          </ul>
        </section>

        <section aria-label="ERW's fun fact" className="border-t border-rule pt-4">
          <p className="m-0 max-w-[68ch] text-sm"><span className="font-semibold">The sun keeps short hours in December.</span> On {home.day.date} it peaked at {n0(noon)} MW and was above half of that for {sun.filter((v) => v > noon / 2).length} hours. Nice work if you can get it.</p>
        </section>
      </div>
    </Brand>
  );
}
