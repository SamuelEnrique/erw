// Chain 985 (session 33003): Ask, direction A, "Twelve rows, one answer". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/ask.json";
import { STARTERS } from "@/lib/chat/starters";
import { Character, H2 } from "../_lib/parts";
import { Adding, type Asked } from "./Adding";

export const metadata: Metadata = { title: { absolute: "Ask, direction A | ERW" }, robots: { index: false, follow: false } };

export default function AskA() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="ask-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Ask, and see the working.</h1>
            <p className="m-0 max-w-[60ch] text-base">For people who need one figure on US power or fuel, and will be asked where it came from. A question in plain words, answered from published tables.</p>
          </header>
          <Adding asked={data.asked as Asked[]} />
        </div>
        <section className="grid gap-x-14 gap-y-10 border-t border-rule pt-4 lg:grid-cols-2">
          <div>
            <h2 className={H2}>Eight to start with</h2>
            <ul className="m-0 mt-3 list-none border-t border-ink p-0">
              {STARTERS.map((s) => <li key={s.question} className="border-b border-rule py-2.5 text-sm"><Link href="/ask">{s.question}</Link></li>)}
            </ul>
          </div>
          <div>
            <h2 className={H2}>And three it turned down</h2>
            <ul className="m-0 mt-3 list-none border-t border-ink p-0">
              {data.refused.map((r) => <li key={r.id} className="border-b border-rule py-3 text-sm"><p className="m-0 font-semibold">{r.question}</p><p className="m-0 mt-1">{r.answer.split(". ").slice(0, r.answer.startsWith("Not in the warehouse:") ? 1 : 2).join(". ").replace(/\.$/, "")}.</p></li>)}
            </ul>
            <div className="mt-6"><Character size={72}><p className="m-0 text-sm"><strong>&quot;I do not hold that&quot; is an answer.</strong> It is given more often than you might like, and never with a number attached.</p></Character></div>
          </div>
        </section>
      </div>
    </Brand>
  );
}
