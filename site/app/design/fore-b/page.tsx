// Chain 985 (session 33031): Forecast, direction B, "Thirteen regions, three guesses.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import next from "@/data/design985/next.json";
import type { Score } from "../_lib/next";
import { Character } from "../_lib/parts";
import { Thirteen } from "./Thirteen";

export const metadata: Metadata = { title: { absolute: "Forecast, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="fore-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Thirteen regions, three guesses.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a trader or a grid analyst: our forecast, the grid operator&apos;s and yesterday repeated, hour by hour.</p>
          </header>
          <Thirteen score={next.score as unknown as Score} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The bar to beat is yesterday.</strong> It costs nothing and it is seldom far off.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Demand and price for every place, day by day, with every score: <Link href="/forecast">the full forecast page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
