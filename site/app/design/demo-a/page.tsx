// Chain 985 (session 33063): Demos, direction A, "Three tools, ten seconds.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/last.json";
import type { DemoData } from "../_lib/last";
import { Character } from "../_lib/parts";
import { Side } from "./Side";

export const metadata: Metadata = { title: { absolute: "Demos, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="demo-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Three tools, ten seconds.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever wants to see it work before reading a word.</p>
          </header>
          <Side demos={data.demos as unknown as DemoData} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Ten seconds</strong> is long, for a lightbulb.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every page there is: <Link href="/">the home page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
