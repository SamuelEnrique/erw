// Chain 985 (session 33057): Grid conditions, direction A, "How hard is the grid working?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/cond.json";
import type { Cond } from "../_lib/rest";
import { Character } from "../_lib/parts";
import { Tight } from "./Tight";

export const metadata: Metadata = { title: { absolute: "Grid conditions, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="cond-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">How hard is the grid working?</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever has to act on a tight day: California now, each day against the same month of other years.</p>
          </header>
          <Tight cond={data as unknown as Cond} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Ninety-nine of 100</strong> sounds like an exam. It is a queue of full power lines.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">The hours behind each day, and the other six grids: <Link href="/conditions">Grid conditions</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
