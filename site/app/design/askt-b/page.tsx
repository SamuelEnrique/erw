// Chain 985 (session 33050): Ask ERCOT, direction B, "Where did that number come from?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import askrows from "@/data/design985/askrows.json";
import type { Told } from "../_lib/final";
import { Character } from "../_lib/parts";
import { Follow } from "./Follow";

export const metadata: Metadata = { title: { absolute: "Ask ERCOT, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="askt-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Where did that number come from?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever needs one Texas figure, and has to stand behind it.</p>
          </header>
          <Follow ask={askrows.ask as unknown as Told[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Every answer has rows under it.</strong> Go and count them.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Ask your own: <Link href="/ask/ercot">the question page for ERCOT</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
