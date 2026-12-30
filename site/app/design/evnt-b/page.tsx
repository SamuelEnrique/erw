// Chain 985 (session 33060): One event, direction B, "An ordinary December, and this one.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/storms.json";
import type { Storms } from "../_lib/rest";
import { Character } from "../_lib/parts";
import { Against } from "./Against";

export const metadata: Metadata = { title: { absolute: "One event, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="evnt-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">An ordinary December, and this one.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever has to explain a storm: what one region used during Winter Storm Elliott, and what it usually uses.</p>
          </header>
          <Against storms={data as unknown as Storms} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Usual</strong> is the dashed line. It did not come home for Christmas.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Prices, plants and trade in the same days: <Link href="/events/elliott-2022">Winter Storm Elliott</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
