// Chain 985 (session 33030): Exchange, direction B, "Next door.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import where from "@/data/design985/where.json";
import type { Trade } from "../_lib/where";
import { Character } from "../_lib/parts";
import { Partners } from "./Partners";

export const metadata: Metadata = { title: { absolute: "Exchange, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="trade-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Next door.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever follows power across borders: one region, and who it buys from and sells to.</p>
          </header>
          <Partners trade={where.trade as unknown as Trade} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Good lines make good neighbors.</strong> Texas keeps a high fence.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every border, hour by hour: <Link href="/grid?grid=ercot&view=exchange">the full exchange page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
