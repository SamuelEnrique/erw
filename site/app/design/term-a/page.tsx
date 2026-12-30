// Chain 985 (session 33054): Terms, direction A, "Whose data is it?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import final from "@/data/design985/final.json";
import type { Sources } from "../_lib/final";
import { Character } from "../_lib/parts";
import { May } from "./May";

export const metadata: Metadata = { title: { absolute: "Terms, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="term-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Whose data is it?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever wants to reuse a figure: pick the publisher and read what its terms allow.</p>
          </header>
          <May sources={final.sources as unknown as Sources} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Somebody made this data.</strong> Say who when you use it.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every word and every source: <Link href="/terms">the full terms</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
