// Chain 985 (session 33002): Thesis Builder, direction A, "The line comes first". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/thesis.json";
import { EXPECT_MIN, RUN_STEPS, STAGES } from "@/lib/thesis/progress";
import { Character, H2 } from "../_lib/parts";
import type { Niche } from "../_lib/thesis";
import { LineFirst } from "./LineFirst";

export const metadata: Metadata = { title: { absolute: "Thesis Builder, direction A | ERW" }, robots: { index: false, follow: false } };

export default function ThesisA() {
  return (
    <Brand>
      <div className="flex flex-col gap-14" data-design="thesis-a">
        <LineFirst niches={data.niches as Niche[]} head={
          <header className="flex flex-col gap-3">
            <h1 className="m-0">Thesis Builder</h1>
            <p className="m-0 text-base">For an investor or a founder with one energy niche in mind: a market report in {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes, every claim beside its source.</p>
          </header>
        } />
        <section aria-labelledby="holds" className="grid gap-x-12 gap-y-4 border-t border-rule pt-4 lg:grid-cols-[336px_minmax(0,1fr)]">
          <div><h2 id="holds" className={H2}>What a report holds</h2><p className="m-0 mt-2 text-sm">Seven parts, the same seven each time, so two niches can be read side by side.</p></div>
          <ol className="m-0 list-none border-t border-ink p-0">
            {STAGES.map((s) => (
              <li key={s.id} className="grid gap-x-6 border-b border-rule py-3 sm:grid-cols-[110px_minmax(0,1fr)_170px]">
                <span className="text-base font-semibold">{s.label}</span><span className="text-sm">{s.line}</span><span className="text-xs text-muted sm:text-right">{s.reads || "Cited sources"}</span>
              </li>
            ))}
          </ol>
        </section>
        <section aria-labelledby="works" className="border-t border-rule pt-4">
          <h2 id="works" className={H2}>How a run works</h2>
          <ol className="m-0 mt-4 grid list-none gap-x-10 gap-y-5 p-0 sm:grid-cols-2 lg:grid-cols-4">
            {RUN_STEPS.map((s, i) => (
              <li key={s.id} className="border-t border-ink pt-2"><span className="font-mono text-sm text-muted">{i + 1}</span><p className="m-0 text-sm font-semibold">{s.label}</p><p className="m-0 text-sm">{s.line}</p></li>
            ))}
          </ol>
        </section>
        <section aria-label="Finished reports" className="border-t border-rule pt-6">
          <Character><p className="m-0 font-serif text-xl font-semibold">A trend with no line under it is an opinion.</p><p className="m-0 mt-1 max-w-[56ch] text-sm">So a trend is drawn only when a real series measures it. No finished report is listed yet either: one appears here once a person has read it against its sources. <Link href="/data/methods/thesis">Method note</Link></p></Character>
        </section>
      </div>
    </Brand>
  );
}
