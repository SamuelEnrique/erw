// Chain 985 (session 33044): Research card, direction A, "Does gas still set the price?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import learn from "@/data/design985/learn.json";
import type { Gas } from "../_lib/learn";
import { Character } from "../_lib/parts";
import { Often } from "./Often";

export const metadata: Metadata = { title: { absolute: "Research card, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="card-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Does gas still set the price?</h1>
            <p className="m-0 max-w-[58ch] text-base">For a trader or an analyst: how often power sold for less than a gas plant&apos;s fuel costs.</p>
          </header>
          <Often gas={learn.gas as unknown as Gas} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Below that line,</strong> something cheaper is running the show.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">The card with its data and its code: <Link href="/research/card/gas_sets_price">the full research card</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
