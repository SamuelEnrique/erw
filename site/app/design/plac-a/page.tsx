// Chain 985 (session 33058): Batteries in every place, direction A, "Yours against theirs.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/places.json";
import type { Place } from "../_lib/rest";
import { Character } from "../_lib/parts";
import { Two } from "./Two";

export const metadata: Metadata = { title: { absolute: "Batteries in every place, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="plac-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Yours against theirs.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever is asked how their state compares: two states, back to back.</p>
          </header>
          <Two states={data.states as unknown as Record<string, Place>} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Pick a rival.</strong> Every state has one.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">All the states and the grid areas inside them: <Link href="/storage/places">Batteries in every place</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
