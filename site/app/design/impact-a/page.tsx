// Chain 985 (session 33024): Local impact, direction A, "Who builds it, who stays.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import money from "@/data/design985/money.json";
import type { Jobs } from "../_lib/money";
import { Character } from "../_lib/parts";
import { Crew } from "./Crew";

export const metadata: Metadata = { title: { absolute: "Local impact, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="impact-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Who builds it, who stays.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a county, a developer or a neighbour: the jobs a power plant brings, and the ones it keeps.</p>
          </header>
          <Crew jobs={money.jobs as unknown as Jobs} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The building years are loud.</strong> Ask about the ones after.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Earnings, output, taxes and two projects side by side: <Link href="/impact">the full local impact page</Link>. How the figures are made: <Link href="/data/methods/economic_impact">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
