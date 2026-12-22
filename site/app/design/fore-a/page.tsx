// Chain 985 (session 33031): Forecast, direction A, "How good is the guess?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import next from "@/data/design985/next.json";
import type { Score } from "../_lib/next";
import { Character } from "../_lib/parts";
import { Guess } from "./Guess";

export const metadata: Metadata = { title: { absolute: "Forecast, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="fore-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">How good is the guess?</h1>
            <p className="m-0 max-w-[58ch] text-base">For a trader or a grid analyst: how far off our forecast of tomorrow&apos;s demand is, and how far off the grid operator&apos;s own is.</p>
          </header>
          <Guess score={next.score as unknown as Score} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>We forecast tomorrow and publish how wrong we were.</strong> It keeps us humble.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Demand and price for every place, day by day, with every score: <Link href="/forecast">the full forecast page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
