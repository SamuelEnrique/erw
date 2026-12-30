// Chain 985 (session 33041): Industry, direction A, "Fifty years of factories.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import more from "@/data/design985/more.json";
import type { Ind } from "../_lib/more";
import { Character } from "../_lib/parts";
import { Fifty } from "./Fifty";

export const metadata: Metadata = { title: { absolute: "Industry, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="ind-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Fifty years of factories.</h1>
            <p className="m-0 max-w-[58ch] text-base">For an energy manager or an analyst: what American industry burns and plugs in, year by year.</p>
          </header>
          <Fifty ind={more.ind as unknown as Ind} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Coal left by the back door.</strong> It took fifty years.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every fuel, industry and state: <Link href="/industry">the full page on industry</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
