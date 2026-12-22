// Chain 985 (session 33042): Energy per AI query, direction A, "How much is one question?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import more from "@/data/design985/more.json";
import type { Ai } from "../_lib/more";
import { Character } from "../_lib/parts";
import { Bulb } from "./Bulb";

export const metadata: Metadata = { title: { absolute: "Energy per AI query, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="aiq-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">How much is one question?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever has been asked at dinner: the published energy of one question to an AI, as time under a light bulb.</p>
          </header>
          <Bulb ai={more.ai as unknown as Ai[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>We light one bulb</strong> and count. No mystery, just a stopwatch.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every figure with its paper and its page: <Link href="/ai-energy">the full list</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
