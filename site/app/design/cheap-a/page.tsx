// Chain 985 (session 33019): Where power is cheap, direction A, "Where power is cheap.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import price from "@/data/design985/price.json";
import type { Cheap } from "../_lib/price";
import { Character } from "../_lib/parts";
import { Rank } from "./Rank";

export const metadata: Metadata = { title: { absolute: "Where power is cheap, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="cheap-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Where power is cheap.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever is choosing where to put a load: the average wholesale price in 13 places in Texas, California and the Plains.</p>
          </header>
          <Rank cheap={price.cheap as unknown as Cheap} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Cheap is a place and a month.</strong> Ask about both before you sign.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Sort it, compare two places and see the hours: <Link href="/prices/compare">the full comparison</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
