// Chain 985 (session 33061): A problem set, direction A, "Texas against California.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/last.json";
import type { Sheet } from "../_lib/last";
import { Character } from "../_lib/parts";
import { Compare } from "./Compare";

export const metadata: Metadata = { title: { absolute: "A problem set, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="pset-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Texas against California.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a class, or anyone who likes a contest: five questions, two grids, real figures.</p>
          </header>
          <Compare sheet={data.sheet as unknown as Sheet} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Texas</strong> against <strong>California</strong>: at last, a rivalry with units.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">The whole set, with the table behind each question: <Link href="/learn/problems/know-your-grid">Know your grid</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
