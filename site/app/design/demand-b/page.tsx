// Chain 985 (session 33020): Demand growth, direction B, "Which hours grew.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import use from "@/data/design985/use.json";
import type { Area } from "../_lib/use";
import { Character } from "../_lib/parts";
import { Hours } from "./Hours";

export const metadata: Metadata = { title: { absolute: "Demand growth, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="demand-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Which hours grew.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever plans, builds or finances for load: not only how much more, but at what time of day.</p>
          </header>
          <Hours areas={use.demand.areas as unknown as Area[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The country has grown in its sleep.</strong> By day, a roof with panels asks the grid for less.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every year, every hour and the weather behind it: <Link href="/demand">the full demand page</Link>. How it is counted: <Link href="/data/methods/demand_growth">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
