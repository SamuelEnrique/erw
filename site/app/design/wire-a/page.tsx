// Chain 985 (session 33032): Grid network, direction A, "Seven grids, one week.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import next from "@/data/design985/next.json";
import type { NetW } from "../_lib/next";
import { Character } from "../_lib/parts";
import { Seven } from "./Seven";

export const metadata: Metadata = { title: { absolute: "Grid network, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="wire-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Seven grids, one week.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever watches power move: what each big grid sent out or took in, hour by hour.</p>
          </header>
          <Seven net={next.net as unknown as NetW} from={next.hours[0]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>A grid is only as alone as its lines.</strong> Texas has very few of them.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">All seventy operators, prices, batteries and carbon: <Link href="/grid?view=network">the full network page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
