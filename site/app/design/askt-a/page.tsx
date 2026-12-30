// Chain 985 (session 33050): Ask ERCOT, direction A, "Five questions, already answered.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import askrows from "@/data/design985/askrows.json";
import type { Told } from "../_lib/final";
import { Character } from "../_lib/parts";
import { Answered } from "./Answered";

export const metadata: Metadata = { title: { absolute: "Ask ERCOT, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="askt-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Five questions, already answered.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever needs one Texas figure: what a question looks like, and what comes back.</p>
          </header>
          <Answered ask={askrows.ask as unknown as Told[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Ask it plainly.</strong> It also says no when no is the answer.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Ask your own: <Link href="/ask/ercot">the question page for ERCOT</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
