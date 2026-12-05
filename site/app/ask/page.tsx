import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { Tip } from "@/components/tool/ToolPage";
import { STARTERS } from "@/lib/chat/starters";
import { gridBy } from "@/lib/gridtool";
import { HELD_GRID } from "@/lib/reviewer";
import { AskWarehouse } from "./AskWarehouse";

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
  return (
    <Brand>
      <div className="border border-rule bg-white px-3 py-5 text-ink sm:px-6" data-ask-scope={g ? `general:${g.slug}` : "general"}>
        <header className="mb-6 border-b border-rule pb-4">
          <h1 className="font-serif text-3xl text-accent">{g ? `Ask ${g.label}` : "Ask the warehouse"}</h1>
          <p className="mt-2 max-w-[68ch] font-serif text-xl leading-snug">
            {g ? `A question about ${g.name}, answered from the warehouse's tables for ${g.label}.` : "A question about ERCOT, CAISO and SPP prices, US demand and generation, or fuel spot prices, answered from the warehouse's own tables."}
            {" "}Every figure is checked against the results of the queries made for it.
            <Tip label="how Ask answers" id="ask-how">
              Each answer is written from queries of the tables the site reads. A number that cannot be traced to a query is
              not shown, and a figure the warehouse does not hold is said to be missing. Power prices and demand cover about the
              last month. At most 10 questions an hour, and 20 a day for each review link.
            </Tip>
          </p>
          {held ? (
            <p className="mt-3 max-w-[68ch] border border-accent px-3 py-2 text-sm" role="note" data-ask-held={held.slug}>
              {held.label}&apos;s prices are held while their terms are reviewed, so this box asks about the whole warehouse. Its
              demand and generation, from the EIA, can still be asked.
            </p>
          ) : null}
          <p className="mt-3 text-sm">
            <Link href="/data/methods/ask_answers">Method note</Link>
            {g ? <>{" | "}<Link href="/ask">Ask about the whole warehouse</Link></> : null}
          </p>
        </header>
        <AskWarehouse grid={g?.slug ?? null} initial={q} starters={g ? [] : STARTERS.map((s) => s.question)}
          placeholder={g ? `For example: what was ${g.label}'s highest demand this week?` : undefined} />
      </div>
    </Brand>
  );
}
