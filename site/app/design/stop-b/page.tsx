// Chain 985 (session 33062): One stop of the tour, direction B, "Three things to do here.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/last.json";
import type { Mix } from "../_lib/last";
import { Character } from "../_lib/parts";
import { Three } from "./Three";

export const metadata: Metadata = { title: { absolute: "One stop of the tour, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="stop-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Three things to do here.</h1>
            <p className="m-0 max-w-[58ch] text-base">Stop 8 of 16, about 40 seconds: every region of the grid, starting with Tennessee.</p>
          </header>
          <Three mix={data.regions as unknown as Mix} names={data.names} trade={data.trade as unknown as { year: number; with: [string, number][] }} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Three steps,</strong> and none of them is a dance.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">The list of stops: <Link href="/tour">the tour</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
