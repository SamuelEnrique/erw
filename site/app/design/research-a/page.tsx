// Chain 985 (session 33003): Research, direction A, "The answer first". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import "@/components/research/motion/motion.css";
import { approvedFindings } from "@/lib/daily";
import { Character } from "../_lib/parts";
import { Fortnight } from "./Fortnight";

export const metadata: Metadata = { title: { absolute: "Research, direction A | ERW" }, robots: { index: false, follow: false } };

export default function ResearchA() {
  const all = approvedFindings();
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="research-a">
        <div className="flex flex-col gap-6">
        <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
          <h1 className="m-0">Research</h1>
          <p className="m-0 max-w-[60ch] text-base">For the reporter on deadline and the analyst who has to defend a slide: one finding a day on energy, with its chart, its publisher and its data.</p>
        </header>
        <Fortnight all={all} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Every one of these was read by a person before you.</strong> A finding is worked out two ways from its table, and shown once somebody has said yes to it. The rest wait.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Quote any of them. Name the publisher first, then the Energy Research Warehouse (ERW), and take the CSV with you. <Link href="/research">The longer studies are in the library</Link></p>
        </section>
      </div>
    </Brand>
  );
}
