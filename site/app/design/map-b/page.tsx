// Chain 985 (session 33013): Map, direction B, "What is coming.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/map.json";
import { outline } from "../_lib/outline";
import type { Plants } from "../_lib/who";
import { Character } from "../_lib/parts";
import { Coming } from "./Coming";

export const metadata: Metadata = { title: { absolute: "Map, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="map-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What is coming.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever is choosing a site, lending on one or about to live beside one: every plant somebody has told the government they will open, and when.</p>
          </header>
          <Coming f={data as unknown as Plants} outline={outline} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>A plan is not a plant.</strong> Some of these will slip a year. Some will slip off the map. We keep the ones the owners still swear by.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Find one plant, or everything near an address: <Link href="/map">the full map</Link>. Where the list comes from: <Link href="/data/methods/map">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
