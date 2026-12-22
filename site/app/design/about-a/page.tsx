// Chain 985 (session 33016): About, direction A, "What can you find out here?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/about.json";
import type { About } from "../_lib/about";
import { Character } from "../_lib/parts";
import { Asked } from "./Asked";

export const metadata: Metadata = { title: { absolute: "About, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="about-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What can you find out here?</h1>
            <p className="m-0 max-w-[58ch] text-base">The Energy Research Warehouse is a live, citable record of the US energy system, for anyone who needs a number and wants to know where it came from.</p>
          </header>
          <Asked about={data as unknown as About} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>We are a warehouse, not an oracle.</strong> The numbers were here before we were. We keep them in order, and we say who counted.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Built at Stanford by Samuel Enrique Camacho, with Ben Domingue and Khalid Osman. How a publisher&apos;s file becomes a table, and every table and source: <Link href="/data">Data and methods</Link>. The terms: <Link href="/terms">Terms</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
