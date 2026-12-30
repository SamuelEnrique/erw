// Chain 985 (session 33001): the home page, direction C, "The year's bill". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import home from "@/data/design985/home.json";
import { facts } from "../_lib/facts";
import { Character, Counts, H2, PricesNow, doors } from "../_lib/parts";
import { YearBill, type Year } from "./YearBill";

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Home, direction C | ERW" }, robots: { index: false, follow: false } };

const WORDS: Record<string, string> = { ercot: "the North load zone (LZ_NORTH)", caiso: "the SP15 trading hub", spp: "the North hub" };
const YEARS = Object.fromEntries(Object.entries(home.years).map(([id, y]) => [id, { ...y, words: WORDS[id] }])) as Record<string, Year>;

const WAYS = [
  { title: "Look it up", line: "Every hour, every grid whose license allows it.", ids: ["grid", "datacenters"] },
  { title: "Ask it", line: "In plain words, or one finding a day.", ids: ["ask", "research"] },
  { title: "Make the case", line: "On one niche, with the footnotes attached.", ids: ["thesis"] },
];

export default async function HomeC() {
  const f = await facts(), D = Object.fromEntries(doors(f).map((d) => [d.id, d]));
  return (
    <Brand>
      <div className="flex flex-col gap-14" data-design="home-c">
        <YearBill years={YEARS}
          head={
            <header className="flex flex-col justify-between gap-4">
              <h1 className="m-0">What a year of US power costs, hour by hour.</h1>
              <Character size={56}>
                <p className="m-0 text-base">ERW is for anyone who has to put a number on US energy and stand behind it: the developer, the lender, the planner, the reporter, the class.</p>
              </Character>
            </header>
          }
          source={<>Wholesale energy only. Source: each grid&apos;s own real-time prices, computed as the Datacenters page computes them. <Link href="/data/methods/datacenter_cost">Method note</Link></>} />

        <section aria-labelledby="ways" className="border-t border-rule pt-4">
          <h2 id="ways" className={H2}>Three ways to use the warehouse</h2>
          <p className="m-0 mt-1 text-sm text-muted"><Counts f={f} /></p>
          <div className="mt-5 grid gap-x-10 gap-y-8 md:grid-cols-3">
            {WAYS.map((w) => (
              <div key={w.title} className="border-t border-ink pt-3">
                <h3 className="m-0 font-serif text-xl font-semibold">{w.title}</h3>
                <p className="m-0 text-sm">{w.line}</p>
                <ul className="m-0 mt-2 list-none p-0">
                  {w.ids.map((id) => { const d = D[id]; return (
                    <li key={id} className="border-t border-rule py-3 first:border-t-0">
                      <Link href={d.href} className="text-base font-semibold">{d.title}</Link>
                      <p className="m-0 text-sm">{d.line}</p>
                      <p className="m-0 mt-1.5 font-mono text-sm">{d.figure}</p>
                      <p className="m-0 text-xs text-muted">{d.what}</p>
                    </li>
                  ); })}
                </ul>
              </div>
            ))}
          </div>
        </section>

        <PricesNow f={f} />
      </div>
    </Brand>
  );
}
