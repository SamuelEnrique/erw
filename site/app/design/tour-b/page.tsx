// Chain 985 (session 33052): The tour, direction B, "One number at a time.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import final from "@/data/design985/final.json";
import type { TourStop } from "../_lib/final";
import { Character } from "../_lib/parts";
import { Figures } from "./Figures";

export const metadata: Metadata = { title: { absolute: "The tour, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="tour-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">One number at a time.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a first visit: each stop of the tour, by the figure you will find there.</p>
          </header>
          <Figures tour={final.tour as unknown as TourStop[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>If a number surprises you,</strong> that is your stop.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every stop with what to look at: <Link href="/tour">the full tour</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
