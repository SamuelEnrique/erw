// Chain 985 (session 33001): the home page, direction A, "The exchange". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import home from "@/data/design985/home.json";
import { facts, n0 } from "../_lib/facts";
import { Character, Counts, DoorTable, H2, PricesNow } from "../_lib/parts";
import { Exchange } from "./Exchange";

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Home, direction A | ERW" }, robots: { index: false, follow: false } };

export default async function HomeA() {
  const f = await facts();
  const { links, hours, us_demand } = home.flows;
  // the closing fact, computed from the same week the map plays
  const sum = (l: { mw: (number | null)[] }) => l.mw.reduce<number>((a, v) => a + Math.abs(v ?? 0), 0);
  const inner = links.filter((l) => !l.abroad), all = inner.reduce((a, l) => a + sum(l), 0);
  const texas = inner.filter((l) => l.a === "TEX" || l.b === "TEX").reduce((a, l) => a + sum(l), 0);
  return (
    <Brand>
      <div className="flex flex-col gap-14" data-design="home-a">
        <Exchange map={home.map} regions={home.regions} hours={hours} demand={us_demand} links={links}
          head={
            <header className="flex flex-col gap-3">
              <h1 className="m-0">The live, citable record of the US energy system.</h1>
              <p className="m-0 text-base">For people who buy power, build it, trade it or report on it, and want a number they can cite.</p>
              <p className="m-0 text-xs text-muted"><Counts f={f} /></p>
            </header>
          }
          source={<>Regions are EIA&apos;s, their names set where they fit; the grey lines are states. Dashed lines cross to Canada or Mexico and are not in the total. Source: EIA, Form EIA-930, tables eia930_all_interchange and eia930_all_demand, {hours[0].slice(0, 10)} to {hours[hours.length - 1].slice(0, 10)}. <Link href="/data/methods/grid_network">Method note</Link></>} />

        <PricesNow f={f} />

        <section aria-labelledby="tools" className="grid gap-x-12 gap-y-6 border-t border-rule pt-4 lg:grid-cols-[336px_minmax(0,1fr)]">
          <div>
            <h2 id="tools" className={H2}>Five tools, one warehouse</h2>
            <p className="m-0 mt-2 text-sm">They read the same tables, so a price on one of them is the price on all of them.</p>
          </div>
          <DoorTable f={f} />
        </section>

        <section aria-label="ERW's fun fact" className="border-t border-rule pt-8">
          <Character>
            <p className="m-0 font-serif text-xl font-semibold">Texas keeps its power to itself.</p>
            <p className="m-0 mt-1 max-w-[60ch] text-sm">Its ties to the rest of the country carried {((100 * texas) / all).toFixed(1)} percent of all the power that crossed between regions that week: {n0(texas)} of {n0(all)} MWh. Everything is bigger there except the extension cord.</p>
          </Character>
        </section>
      </div>
    </Brand>
  );
}
