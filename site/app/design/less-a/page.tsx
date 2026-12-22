// Chain 985 (session 33051): Problem sets, direction A, "Class is ready.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import final from "@/data/design985/final.json";
import type { Lesson } from "../_lib/final";
import { Character } from "../_lib/parts";
import { Teach } from "./Teach";

export const metadata: Metadata = { title: { absolute: "Problem sets, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="less-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Class is ready.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever teaches energy: ten sets on real figures, with a copy for the students and one for you.</p>
          </header>
          <Teach sets={final.sets as unknown as Lesson[]} edition={final.edition} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The answers are in the teacher&apos;s copy.</strong> Guard it.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">All ten sets, live and printable: <Link href="/learn/problems">the problem sets</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
