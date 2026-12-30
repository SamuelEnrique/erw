// Chain 985 (session 33036): Map of queues, direction A, "What became of them.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import next from "@/data/design985/next.json";
import type { Built } from "../_lib/next";
import { Character } from "../_lib/parts";
import { Fate } from "./Fate";

export const metadata: Metadata = { title: { absolute: "Map of queues, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="qmap-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What became of them.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a developer or a lender: of all who asked to connect in a year, how many run today.</p>
          </header>
          <Fate built={next.built as unknown as Built} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Asking is easy.</strong> Most of the line never reaches the window.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every queue, year and technology on the map: <Link href="/map?tab=queues">the full map of queues</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
