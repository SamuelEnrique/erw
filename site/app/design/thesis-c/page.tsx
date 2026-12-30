// Chain 985 (session 33002): Thesis Builder, direction C, "Every number, traced". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/thesis.json";
import { EXPECT_MIN, RUN_STEPS, STAGES } from "@/lib/thesis/progress";
import { Character, H2 } from "../_lib/parts";
import type { Niche } from "../_lib/thesis";
import { Traced } from "./Traced";

export const metadata: Metadata = { title: { absolute: "Thesis Builder, direction C | ERW" }, robots: { index: false, follow: false } };

export default function ThesisC() {
  return (
    <Brand>
      <div className="flex flex-col gap-14" data-design="thesis-c">
        <div className="flex flex-col gap-7">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-4 border-b border-rule pb-5">
            <h1 className="m-0">Thesis Builder</h1>
            <Character size={48}><p className="m-0 max-w-[62ch] text-base">For the investor who reads the footnotes, and the founder who has to write them. One energy niche, {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes, no number without a row behind it.</p></Character>
          </header>
          <Traced niches={data.niches as Niche[]} />
        </div>
        <section className="grid gap-x-14 gap-y-10 border-t border-rule pt-4 lg:grid-cols-2">
          <div>
            <h2 className={H2}>Contents of a report</h2>
            <ol className="m-0 mt-3 list-none border-t border-ink p-0">
              {STAGES.map((s, i) => <li key={s.id} className="grid grid-cols-[28px_minmax(0,1fr)] gap-x-2 border-b border-rule py-2.5"><span className="font-mono text-sm text-muted">{i + 1}</span><span className="text-sm"><strong>{s.label}.</strong> {s.line}</span></li>)}
            </ol>
          </div>
          <div>
            <h2 className={H2}>How it gets written</h2>
            <ol className="m-0 mt-3 list-none border-t border-ink p-0">
              {RUN_STEPS.map((s, i) => <li key={s.id} className="grid grid-cols-[28px_minmax(0,1fr)] gap-x-2 border-b border-rule py-2.5"><span className="font-mono text-sm text-muted">{i + 1}</span><span className="text-sm"><strong>{s.label}.</strong> {s.line}</span></li>)}
            </ol>
          </div>
        </section>
        <p className="m-0 max-w-[68ch] border-t border-rule pt-4 text-sm"><strong>No finished report is listed yet.</strong> One appears here once a person has read it against its sources, which takes longer than writing it. <Link href="/data/methods/thesis">Method note</Link></p>
      </div>
    </Brand>
  );
}
