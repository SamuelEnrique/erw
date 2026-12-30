// Chain 985 (session 33036): Map of queues, direction B, "Twenty years of asking.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import next from "@/data/design985/next.json";
import type { Built } from "../_lib/next";
import { Character } from "../_lib/parts";
import { Years } from "./Years";

export const metadata: Metadata = { title: { absolute: "Map of queues, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="qmap-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Twenty years of asking.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a developer or a lender: one queue, year by year, and what became of every request.</p>
          </header>
          <Years built={next.built as unknown as Built} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Everybody wants a plug.</strong> Few ever get one.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every queue, year and technology on the map: <Link href="/map?tab=queues">the full map of queues</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
