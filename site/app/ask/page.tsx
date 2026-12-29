import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { STARTERS } from "@/lib/chat/starters";
import { gridBy } from "@/lib/gridtool";
import { HELD_GRID } from "@/lib/reviewer";
import { AskWarehouse } from "./AskWarehouse";
// session 14000 (look B, the mockup "Ask"): the folds of the look parts, and the day's count the server binds at
import { Fold } from "@/components/look";
import { askReviewDay } from "@/lib/start";
import { StoredAnswer } from "./StoredAnswer";   // session 14000: the mockup's answer at the right, one stored answer
// chain 1010, AIE-15: the held-out set's counts, written by warehouse/chat/eval/heldout_summary.py from the run's grades
import heldout from "@/data/ask_heldout.json";
import { askMeasuredWhy, askMeasuredWords, type AskHeldout } from "@/lib/askmeasured";
import { Hint } from "@/components/demand/Hint";

const HELDOUT = heldout as AskHeldout;

export const metadata: Metadata = { title: "Ask" };

// Chain 805 (session 12405): /ask is a page of its own again, as chain 805's part B asks. From session 299 to here it
// redirected into the Grid tool's Ask panel (the redirect is kept in git history; the page of sessions 35 to 298 in
// app/_retired/ask-original, this page's starting point). /ask?grid=<slug> scopes the box to that grid's scoped chat
// (session 35); a held grid (PJM, MISO, NYISO, ISO-NE) is not a scope, and the page says what is held. A question carried
// in the address (q) is placed in the box and never sent: it is sent when the reader presses Ask. The Grid tool's panel
// becoming a link here is window 1's row. /ask/ercot (the reference version, session 92) is not this page and stays.
export default async function AskPage({ searchParams }: { searchParams: Promise<{ grid?: string | string[]; q?: string | string[] }> }) {
  const sp = await searchParams;
  const one = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v);
  const asked = gridBy(one(sp.grid));
  const held = asked && HELD_GRID.test(asked.slug) ? asked : null;
  const g = asked && !held && asked.slug !== "us48" ? asked : null;
  const q = (one(sp.q) ?? "").slice(0, 500);
  // session 14000 (look B, the mockup "Ask"): the question at the left in a fog panel, the answer at the right, as the
  // mockup draws it (docs/brand/lookb-artboards.md, "## Ask"). The heading's row holds the page's two views at its right
  // (Ask, and the method note it linked under the heading); the line under the heading, the mockup's no, stands at the
  // right where an answer will come until the first one does, and the hover's words are a fold under it ("What Ask can
  // answer, and what it cannot", the mockup's). The day's count is the one the server binds at (lib/start.ts
  // askReviewDay, review page question 13), where the hover gave the review link's own count.
  const perDay = askReviewDay();
  return (
    <Brand>
      <div className="text-ink" data-ask-scope={g ? `general:${g.slug}` : "general"}>
        <header className="mb-7 flex flex-wrap items-baseline justify-between gap-x-8 gap-y-3 border-b border-rule pb-[18px]">
          <h1 className="m-0 font-serif text-[38px] font-semibold leading-tight text-ink">{g ? `Ask ${g.label}` : "Ask the warehouse"}</h1>
          <nav aria-label="Views" className="flex flex-wrap gap-6 text-[15px]" data-ask-views="1">
            <span aria-current="page" className="border-b-2 border-accent pb-0.5 font-semibold">Ask</span>
            <Link href="/data/methods/ask_answers">Method note</Link>
            {g ? <Link href="/ask">Ask about the whole warehouse</Link> : null}
          </nav>
          {held ? (
            <p className="mt-1 w-full max-w-[68ch] border border-accent px-3 py-2 text-sm" role="note" data-ask-held={held.slug}>
              {held.label}&apos;s prices are held while their terms are reviewed, so this box asks about the whole warehouse. Its
              demand and generation, from the EIA, can still be asked.
            </p>
          ) : null}
        </header>
        <AskWarehouse grid={g?.slug ?? null} initial={q} starters={g ? [] : STARTERS.map((s) => s.question)}
          placeholder={g ? `For example: what was ${g.label}'s highest demand this week?` : undefined} perDay={perDay}
          intro={
            <>
            <p className="m-0 max-w-[68ch] text-base leading-relaxed" data-ask-intro="1">
              {g ? `A question about ${g.label}, answered from the warehouse's tables for it.` :"A question about ERCOT, CAISO and SPP prices, US demand and generation, or fuel spot prices, answered from the warehouse's own tables."}
              {/* chain 1010, AIE-02: what the check sends back, and what it does not prove */}
              {" "}A draft with a number that stands neither in the queries made for it, nor in their results, nor in your question is sent back. The check matches digits. It does not prove that the figure belongs to the place, the day or the unit the sentence names, so read the table beside it.
            </p>
            {/* chain 1010, AIE-15: the one time Ask was measured on questions it had not seen, from the counts file */}
            <p className="mt-3 mb-0 max-w-[68ch] text-sm leading-relaxed" data-ask-measured="1">
              {askMeasuredWords(HELDOUT)}{" "}<Hint words="How that was counted" why={askMeasuredWhy(HELDOUT)} />.
            </p>
            {g ? null : <StoredAnswer />}
            </>
          }
          about={
            <Fold label="What Ask can answer, and what it cannot" id="ask-how">
              <p className="m-0 max-w-[68ch] text-sm leading-relaxed">
                Each answer is written from queries of the tables the site reads. A figure the warehouse does not hold is said
                to be missing. Hour-by-hour prices and demand cover about the last month; the daily, monthly and yearly tables go further back. At most 10 questions an hour, and {perDay} a day.
              </p>
            </Fold>
          } />
      </div>
    </Brand>
  );
}
