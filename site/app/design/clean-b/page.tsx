// Chain 985 (session 33029): How clean, direction B, "When to plug in.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import where from "@/data/design985/where.json";
import type { Clean } from "../_lib/where";
import { Character } from "../_lib/parts";
import { Plug } from "./Plug";

export const metadata: Metadata = { title: { absolute: "How clean, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="clean-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">When to plug in.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever counts carbon and can wait an hour: the cleanest time of day in each month.</p>
          </header>
          <Plug clean={where.clean as unknown as Clean} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Waiting is free.</strong> It is the cheapest clean power there is.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">What it costs to follow the clean hours, and how it is counted: <Link href="/grid?grid=ercot&view=clean">the full page of how clean each grid is</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
