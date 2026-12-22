// Chain 985 (session 33013): Map, direction A, "Every plant still running.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/map.json";
import { outline } from "../_lib/outline";
import type { Plants } from "../_lib/who";
import { Character } from "../_lib/parts";
import { Still } from "./Still";

export const metadata: Metadata = { title: { absolute: "Map, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="map-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Every plant still running.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever is choosing a site, lending on one or living beside one: every power plant in the country, in the order it opened.</p>
          </header>
          <Still f={data as unknown as Plants} outline={outline} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>These are the survivors.</strong> The oldest of them is dated 1891. It has outlived every forecast made about it, and most of the forecasters.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Find one plant, or everything near an address: <Link href="/map">the full map</Link>. Where the list comes from: <Link href="/data/methods/map">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
