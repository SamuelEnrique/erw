// Chain 985 (session 33038): Storage owners, direction B, "How few hands?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import more from "@/data/design985/more.json";
import type { Own } from "../_lib/more";
import { Character } from "../_lib/parts";
import { Hands } from "./Hands";

export const metadata: Metadata = { title: { absolute: "Storage owners, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="own-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">How few hands?</h1>
            <p className="m-0 max-w-[58ch] text-base">For a lender or a buyer: how much of each grid&apos;s batteries its largest owners hold.</p>
          </header>
          <Hands own={more.own as unknown as Own} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>A small market</strong> is one where everybody knows who picks up the phone.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every owner, by grid: <Link href="/storage?tab=owners">the full table of owners</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
