// Chain 985 (session 33039): Queues outside the seven grids, direction A, "The other queues.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import more from "@/data/design985/more.json";
import type { Outq } from "../_lib/more";
import { Character } from "../_lib/parts";
import { Twelve } from "./Twelve";

export const metadata: Metadata = { title: { absolute: "Queues outside the seven grids, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="outq-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">The other queues.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a developer in the West or the Southeast: who runs the line you would stand in, and how long it is.</p>
          </header>
          <Twelve outq={more.outq as unknown as Outq} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Not every line has a famous name.</strong> Some of the longest do not.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">All forty-nine queues and twenty-five states: <Link href="/queues/places">the full page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
