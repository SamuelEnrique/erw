// Chain 985 (session 33045): The bill, direction A, "Where does the money go?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import learn from "@/data/design985/learn.json";
import type { Whole } from "../_lib/learn";
import { Character } from "../_lib/parts";
import { Five } from "./Five";

export const metadata: Metadata = { title: { absolute: "The bill, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="bill-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Where does the money go?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever pays one: five real home tariffs, and how much of each bill is the power itself.</p>
          </header>
          <Five whole={learn.whole as unknown as Whole} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The power is the small part.</strong> Everybody else on the bill is the large one.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every tariff line and a bill of your own: <Link href="/learn/bill">the full lesson</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
