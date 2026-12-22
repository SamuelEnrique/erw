// Chain 985 (session 33003): Research, direction B, "Where does it end?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { approvedFindings } from "@/lib/daily";
import { dayWords } from "@/lib/dailyrules";
import { Character, H2 } from "../_lib/parts";
import { pair, run } from "../_lib/finding";
import { Guess, type Card } from "./Guess";

export const metadata: Metadata = { title: { absolute: "Research, direction B | ERW" }, robots: { index: false, follow: false } };

// one question for each finding that runs over years; the answer is the finding's own last figure
const ASK: Record<string, { q: string; short: string }> = {
  datacenter_construction: { q: "How much did the US spend building private datacenters in 2025, in USD billion?", short: "Datacenter building" },
  us_generation_mix: { q: "Coal once made half of US electricity. What share did it make in 2025?", short: "Coal power" },
  lng_share_of_gas: { q: "What share of its natural gas did the US send abroad as LNG in 2025?", short: "Gas exports" },
  ercot_midday_price: { q: "West Texas at midday: what did power cost in 2025, as a percent of its own all-hours price?", short: "The midday price" },
  power_co2_per_mwh: { q: "How much CO2 came with a megawatt-hour of US power in 2022?", short: "CO2 a megawatt-hour" },
  virginia_commercial_electricity: { q: "Virginia's commercial customers include its datacenters. How much power did they buy in 2024?", short: "Virginia's demand" },
  us_share_world_liquids: { q: "What share of the world's oil and other liquids did the US produce in 2025?", short: "Oil" },
  queue_wait_to_operation: { q: "How many years had the typical plant that opened in 2025 waited since it asked to connect?", short: "The wait to connect" },
  gasoline_over_crude: { q: "How far above crude oil did a barrel of gasoline sell in 2025, in USD?", short: "Gasoline over crude" },
};

export default function ResearchB() {
  const all = approvedFindings();
  const cards: Card[] = Object.keys(ASK).flatMap((id) => {
    const f = all.find((x) => x.id === id), r = f ? run(f) : null;
    return f && r ? [{ id, ...ASK[id], ...r, title: f.title, sentence: f.sentence, source: f.source, day: dayWords(f.date) }] : [];
  });
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="research-b">
        <div className="flex flex-col gap-6">
        <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
          <h1 className="m-0">Research: guess first.</h1>
          <p className="m-0 max-w-[60ch] text-base">For anyone who talks about energy for a living, and would rather be wrong here than on stage. One finding a day, each with its chart and its source.</p>
        </header>
        <Guess cards={cards} />
        </div>
        <section className="border-t border-rule pt-4">
          <h2 className={H2}>Every finding so far</h2>
          <ul className="m-0 mt-3 list-none border-t border-ink p-0">
            {all.map((f) => { const p = pair(f); return (
              <li key={f.id} className="grid gap-x-8 gap-y-1 border-b border-rule py-3 md:grid-cols-[150px_minmax(0,1fr)_220px]">
                <span className="text-sm text-muted">{dayWords(f.date)}<br />{f.topic}</span>
                <span className="max-w-[68ch] text-sm">{f.sentence}</span>
                {p ? <span className="font-mono text-xs leading-relaxed md:text-right">{p.at}: {p.a}<br />{p.bt}: {p.b}</span> : null}
              </li>
            ); })}
          </ul>
        </section>
        <section className="border-t border-rule pt-8">
          <Character size={96}><p className="m-0 max-w-[62ch] text-sm"><strong>Nobody keeps score.</strong> The guess stays on your screen and goes nowhere. The answers have publishers, and each has its data. <Link href="/research">The longer studies are in the library</Link></p></Character>
        </section>
      </div>
    </Brand>
  );
}
