// Chain 985 (session 33017): Power prices, direction A, "What power costs.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import price from "@/data/design985/price.json";
import type { Day } from "../_lib/price";
import { Character } from "../_lib/parts";
import { Nine } from "./Nine";

export const metadata: Metadata = { title: { absolute: "Power prices, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="prices-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What power costs.</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone who buys power, sells it or writes about it: the wholesale price in nine places, on the newest whole day.</p>
          </header>
          <Nine hubs={price.hubs} days={price.days as unknown as Day[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The same thing, at the same hour, at nine prices.</strong> It is all electricity. The difference is where the wires stop.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every hub, every hour and the files: <Link href="/prices">the full price pages</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
