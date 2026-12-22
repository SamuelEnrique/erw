// Chain 985 (session 33043): One hub, direction B, "One day at a time.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import learn from "@/data/design985/learn.json";
import type { Hub } from "../_lib/learn";
import { Character } from "../_lib/parts";
import { Day } from "./Day";

export const metadata: Metadata = { title: { absolute: "One hub, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="hub-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">One day at a time.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a trader or a developer in Texas: thirty days of prices, each with its cheapest and its dearest hour.</p>
          </header>
          <Day hub={learn.hub as unknown as Hub} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Every day has a bargain.</strong> It is not always at the same hour.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Any window from a day to years, in a chart or a table: <Link href="/prices/ercot%3AHB_HUBAVG">the full page for this price</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
