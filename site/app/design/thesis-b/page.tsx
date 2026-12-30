// Chain 985 (session 33002): Thesis Builder, direction B, "The sieve". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/thesis.json";
import { EXPECT_MIN, STAGES } from "@/lib/thesis/progress";
import { runsOffWords } from "@/lib/thesis/runwords";
import { Character, H2 } from "../_lib/parts";
import type { Niche } from "../_lib/thesis";
import { Sieve } from "./Sieve";

export const metadata: Metadata = { title: { absolute: "Thesis Builder, direction B | ERW" }, robots: { index: false, follow: false } };

export default function ThesisB() {
  return (
    <Brand>
      <div className="flex flex-col gap-14" data-design="thesis-b">
        <div className="flex flex-col gap-6">
          <header className="grid gap-x-14 gap-y-3 lg:grid-cols-[minmax(0,456px)_minmax(0,1fr)]">
            <h1 className="m-0">Thesis Builder: name a niche, see what is known.</h1>
            <p className="m-0 self-end text-base">For investors and founders who will be asked how they know. A report on one energy niche, from published series and cited pages, in {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes.</p>
          </header>
          <Sieve catalog={data.catalog} niches={data.niches as Niche[]} />
        </div>
        <section aria-labelledby="holds" className="border-t border-rule pt-4">
          <h2 id="holds" className={H2}>Then it is written, in seven parts</h2>
          <ol className="m-0 mt-4 grid list-none gap-x-8 gap-y-6 p-0 sm:grid-cols-2 lg:grid-cols-4">
            {STAGES.map((s, i) => (
              <li key={s.id} className="border-t border-ink pt-2"><h3 className="m-0 font-serif text-lg font-semibold"><span className="mr-2 font-mono text-sm font-normal text-muted">{i + 1}</span>{s.label}</h3><p className="m-0 mt-1 text-sm">{s.line}</p></li>
            ))}
            <li className="border-t border-rule pt-2"><button type="button" disabled className="min-h-[44px] w-full border border-rule bg-white px-5 text-sm text-muted opacity-60">Write the report</button><p className="m-0 mt-2 text-xs text-muted">{runsOffWords(0)}</p></li>
          </ol>
        </section>
        <section aria-label="What it will not do" className="border-t border-rule pt-6">
          <Character><p className="m-0 font-serif text-xl font-semibold">It does not pick winners.</p><p className="m-0 mt-1 max-w-[60ch] text-sm">No company is searched for or ranked, no market size is forecast, and a number no source holds is not shown. No finished report is listed yet: one appears once a person has read it against its sources. <Link href="/data/methods/thesis">Method note</Link></p></Character>
        </section>
      </div>
    </Brand>
  );
}
