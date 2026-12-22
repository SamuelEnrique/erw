// Chain 985 (session 33003): Ask, direction B, "How far back can you ask?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import data from "@/data/design985/ask.json";
import { STARTERS } from "@/lib/chat/starters";
import { Character, H2 } from "../_lib/parts";
import { Reach, type Subject } from "./Reach";

export const metadata: Metadata = { title: { absolute: "Ask, direction B | ERW" }, robots: { index: false, follow: false } };

// the ready question of each subject: the page's own starters, or one this box has answered on record
const READY: Record<string, string> = {
  ...Object.fromEntries([["ercot_large_load_status", 0], ["interconnection_durations_summary", 1], ["ercot_hub_prices_daily", 2], ["eia930_ba_demand_hourly", 3], ["iso_curtailment_monthly", 4], ["cost_of_power_monthly", 6]].map(([t, i]) => [t, STARTERS[i as number].question])),
  carbon_intensity_monthly: data.asked.find((a) => a.id === "s302:q19")!.question,
};

export default function AskB() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="ask-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What do you want to know?</h1>
            <p className="m-0 max-w-[60ch] text-base">Ask is for anyone with a question about US power or fuel and no afternoon to spend in spreadsheets. It answers from published tables, and names them.</p>
          </header>
          <Reach subjects={data.subjects.map((s) => ({ ...s, ready: READY[s.table] ?? null })) as Subject[]} />
        </div>
        <section className="grid gap-x-14 gap-y-8 border-t border-rule pt-4 lg:grid-cols-[minmax(0,1fr)_minmax(0,1fr)]">
          <div>
            <h2 className={H2}>Where it stops</h2>
            <ul className="m-0 mt-3 list-none border-t border-ink p-0">
              {data.refused.map((r) => <li key={r.id} className="border-b border-rule py-3 text-sm"><p className="m-0 font-semibold">{r.question}</p><p className="m-0 mt-1">{r.answer.split(". ").slice(0, r.answer.startsWith("Not in the warehouse:") ? 1 : 2).join(". ").replace(/\.$/, "")}.</p></li>)}
            </ul>
          </div>
          <div className="self-end"><Character size={96}><p className="m-0 max-w-[52ch] text-sm"><strong>It does not do the future.</strong> The tables hold what happened. Anyone who offers you July&apos;s price in December is selling something.</p></Character></div>
        </section>
      </div>
    </Brand>
  );
}
